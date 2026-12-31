#!/usr/bin/env python3
"""PET topic videos: scripts.json -> narrated, animated 1920x1080 MP4s.

Usage (run from anywhere, ideally with `python3 -I`):

    python3 -I build.py tts     <video-id|all> [--engine auto|kokoro|eleven|say] [--cache-only]
    python3 -I build.py compose <video-id|all>
    python3 -I build.py render  <video-id|all>
    python3 -I build.py all     <video-id|all> [--engine ...]
    python3 -I build.py list
    python3 -I build.py status      # ElevenLabs cache coverage + which videos are rendered

Steps
  tts      One mp3 per scene in work/<id>/audio/sNN.mp3 plus work/<id>/timing.json.
           Engines: kokoro (default, free, local Kokoro-82M via `hyperframes tts`),
           eleven (ElevenLabs API, key in ~/.config/elevenlabs/key), say (macOS).
           Audio is cached in work/_tts_cache by a hash of text + voice + settings,
           so re-runs never regenerate (or re-bill) a scene.
  compose  Builds a HyperFrames project in work/<id>/project/ from scripts.json +
           timing.json, using composition.template.html (HTML + GSAP, seekable).
  render   Renders the silent picture with `npx hyperframes render`, mixes voice +
           music bed with ffmpeg and writes out/<id>.mp4.

Current setup: 01-02 use cached ElevenLabs audio (`all 01 --engine eleven --cache-only`
never calls the API); 03-20 use Kokoro (`all 03 --engine kokoro`). `status` shows the
ElevenLabs cache coverage and which videos are rendered. 00 (course overview, "Start here")
and 21 (the exam essay) are appended after 20 in scripts.json and use Kokoro; kickers and
"Next up" follow the id number, so 00 -> 01 -> ... -> 20 -> 21.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

# ----------------------------------------------------------------- configuration
VOICE_ID = "JBFqnCBsd6RMkjVDRZzb"          # ElevenLabs "George", warm British narrator
ELEVEN_MODEL = "eleven_multilingual_v2"
ELEVEN_SETTINGS = {"stability": 0.45, "similarity_boost": 0.8, "style": 0.35, "use_speaker_boost": True}
ELEVEN_FORMAT = "mp3_44100_128"
KEY_FILE = Path.home() / ".config" / "elevenlabs" / "key"

SAY_VOICE = "Daniel"
SAY_RATE = 185

KOKORO_VOICE = "af_heart"    # free local Kokoro-82M voice via `hyperframes tts`
KOKORO_SPEED = 1.0
KOKORO_PYTHON = Path.home() / ".venvs" / "kokoro" / "bin" / "python"
KOKORO_WORKERS = 4           # scenes voiced in parallel

DEFAULT_ENGINE = "kokoro"    # used by --engine auto (ElevenLabs only when asked for)

BREATH = 0.35        # silence after each scene's narration
LEAD_IN = 0.9        # picture before the first word
VOICE_DELAY = 0.12   # each scene's voice starts this long after its cut
END_CARD = 3.2       # end card after the last scene
FPS = 30

HF_VERSION = "0.10.81"
MUSIC_DIR = Path.home() / ".claude" / "skills" / "brag" / "assets" / "music"
MUSIC_TRACKS = [
    "happy-beats-business-moves-vol-1-by-ende-dot-app.mp3",
    "happy-beats-business-moves-vol-12-by-ende-dot-app.mp3",
    "happy-beats-business-moves-vol-9-by-ende-dot-app.mp3",
    "happy-beats-business-moves-vol-11-by-ende-dot-app.mp3",
    "happy-beats-business-moves-vol-10-by-ende-dot-app.mp3",
]
MUSIC_UNDER_VOICE_DB = -24.0   # music bed level relative to the voice
MUSIC_END_DB = -12.0           # music lifts on the end card
MUSIC_CREDIT = "Music: “Happy Beats / Business Moves” by ende.app"

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE / "scripts.json"
TEMPLATE = HERE / "composition.template.html"
WORK = HERE / "work"
OUT = HERE / "out"
CACHE = WORK / "_tts_cache"


def tool(name):
    for cand in (shutil.which(name), f"/opt/homebrew/bin/{name}", f"/usr/local/bin/{name}"):
        if cand and Path(cand).exists():
            return cand
    sys.exit(f"error: {name} not found")


FFMPEG = tool("ffmpeg")
FFPROBE = tool("ffprobe")

# ----------------------------------------------------------------- eras / palette
INK = "#1B2A4A"
EXAM_ACC = "#2F7D46"
ERAS = [  # (upper bound year, name, accent)
    (500, "Antiquity", "#C0532F"),       # terracotta
    (1680, "Early modern", "#B8860B"),   # ochre
    (1800, "Enlightenment", "#167A7A"),  # teal
    (1900, "19th century", "#A8233A"),   # crimson
    (2000, "20th century", "#2D5BA6"),   # navy / blue
    (99999, "Today", "#2F7D46"),         # green
]


def era_of(year):
    if not year:
        return None
    m = re.search(r"\d{1,4}", year)
    if not m:
        return None
    n = int(m.group(0))
    if "BC" in year:
        return ERAS[0]
    for upper, name, acc in ERAS:
        if n < upper:
            return (upper, name, acc)
    return ERAS[-1]


def initials(who):
    w = re.sub(r"\(.*?\)", "", who or "").strip()
    groups = [g.strip() for g in re.split(r"\s*(?:,|&|/|\band\b)\s*", w) if g.strip()]
    groups = [g for g in groups if g[0].isupper()]
    if len(groups) > 1:
        return "".join(g.split()[-1][0] for g in groups[:3]).upper()
    if not groups:
        return "?"
    parts = [p for p in re.split(r"[\s]+", groups[0]) if p and p[0].isupper()]
    if len(parts) >= 2:
        return (parts[0][0] + parts[-1][0]).upper()
    return parts[0][0].upper() if parts else "?"


def split_year(year):
    """'384–322 BC' -> ('', '384', '–322 BC')."""
    if not year:
        return "", "", ""
    m = re.search(r"\d{1,4}", year)
    if not m:
        return year, "", ""
    return year[: m.start()], m.group(0), year[m.end():]


# ----------------------------------------------------------------- text helpers
SENT_RE = re.compile(r"(?<=[.!?])[\"”’']?\s+(?=[A-Z0-9\"“‘'(])")


def sentences(text):
    return [s.strip() for s in SENT_RE.split(text.strip()) if s.strip()]


def chunk_caption(s, limit=86):
    """Split a sentence into caption chunks of <= limit chars at natural breaks."""
    if len(s) <= limit:
        return [s]
    mid = len(s) / 2
    best = None
    for m in re.finditer(r"(?:[,;:]|\s[–—-])\s", s):
        cut = m.end()
        score = abs(cut - mid)
        if best is None or score < best[0]:
            best = (score, cut)
    if best is None or best[1] < 15 or best[1] > len(s) - 15:
        words = s.split()
        acc, cut = 0, 0
        for i, w in enumerate(words):
            acc += len(w) + 1
            if acc >= mid:
                cut = len(" ".join(words[: i + 1])) + 1
                break
        best = (0, cut)
    a, b = s[: best[1]].strip(), s[best[1]:].strip()
    return chunk_caption(a, limit) + chunk_caption(b, limit)


def caption_chunks(narration):
    out = []
    for s in sentences(narration):
        out.extend(chunk_caption(s))
    # merge tiny fragments into a neighbour
    merged = []
    for c in out:
        if merged and (len(c) < 16 or len(merged[-1]) < 16) and len(merged[-1]) + len(c) + 1 <= 92:
            merged[-1] = merged[-1] + " " + c
        else:
            merged.append(c)
    return merged


def norm_words(text):
    return re.findall(r"[a-z0-9']+", text.lower().replace("’", "'"))


def quote_window(narration, quote):
    """Fraction (start, end) of the narration (by chars) where the quote is spoken."""
    nw = norm_words(narration)
    qw = norm_words(quote)
    if not nw or not qw:
        return 0.2, 0.85
    # character offsets of each narration word, in the normalised word stream
    lens = [len(w) + 1 for w in nw]
    total = float(sum(lens))
    cum = [0]
    for L in lens:
        cum.append(cum[-1] + L)
    for k in (4, 3, 2):
        probe = qw[:k]
        if len(probe) < k:
            continue
        for i in range(len(nw) - k + 1):
            if nw[i:i + k] == probe:
                end_i = min(len(nw), i + len(qw))
                # try to find the last words of the quote for the end
                tail = qw[-2:]
                for j in range(len(nw) - 1, i, -1):
                    if nw[j - 1:j + 1] == tail:
                        end_i = j + 1
                        break
                return cum[i] / total, cum[end_i] / total
    return 0.2, 0.85


def quote_phrases(quote):
    parts = re.split(r"(?<=[,;:.?!—])\s+", quote.strip())
    phrases = []
    for p in parts:
        w = p.split()
        while len(w) > 7:
            n = 5 if len(w) > 9 else len(w) // 2
            phrases.append(" ".join(w[:n]))
            w = w[n:]
        if w:
            phrases.append(" ".join(w))
    return phrases


# ----------------------------------------------------------------- io helpers
def load_videos():
    return json.loads(SCRIPTS.read_text(encoding="utf-8"))["videos"]


SPECIAL_KICKERS = {0: "Start here", 21: "The exam essay"}   # not counted in "Video N of 20"


def vnum(video):
    """Number from the id prefix: '00-course-overview' -> 0, '21-exam-essay' -> 21."""
    m = re.match(r"(\d+)-", video["id"])
    return int(m.group(1)) if m else None


def select(videos, which):
    if which == "all":
        return videos
    hits = [v for v in videos if v["id"] == which or v["id"].startswith(which + "-") or v["id"].split("-")[0] == which]
    if not hits:
        sys.exit(f"error: no video '{which}'. Known: " + ", ".join(v["id"] for v in videos))
    return hits


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.stderr.write(r.stdout[-4000:] + "\n" + r.stderr[-4000:] + "\n")
        raise SystemExit(f"error: command failed: {cmd[0]} ... (exit {r.returncode})")
    return r


def duration(path):
    r = run([FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)])
    return float(r.stdout.strip())


# ----------------------------------------------------------------- TTS
def read_key():
    try:
        k = KEY_FILE.read_text(encoding="utf-8").strip()
        return k or None
    except OSError:
        return None


def cache_name(engine, text):
    if engine == "kokoro":
        ident = json.dumps({"e": "kokoro", "v": KOKORO_VOICE, "s": KOKORO_SPEED, "t": text}, sort_keys=True)
    elif engine == "eleven":
        ident = json.dumps({"e": "eleven", "v": VOICE_ID, "m": ELEVEN_MODEL, "s": ELEVEN_SETTINGS, "f": ELEVEN_FORMAT, "t": text}, sort_keys=True)
    else:
        ident = json.dumps({"e": "say", "v": SAY_VOICE, "r": SAY_RATE, "t": text}, sort_keys=True)
    return hashlib.sha256(ident.encode("utf-8")).hexdigest()[:24] + ".mp3"


def tts_eleven(key, text, prev_text, next_text, dest):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}?output_format={ELEVEN_FORMAT}"
    body = {"text": text, "model_id": ELEVEN_MODEL, "voice_settings": ELEVEN_SETTINGS}
    if prev_text:
        body["previous_text"] = prev_text
    if next_text:
        body["next_text"] = next_text
    data = json.dumps(body).encode("utf-8")
    last = None
    for attempt in range(4):
        req = urllib.request.Request(url, data=data, method="POST", headers={
            "xi-api-key": key, "Content-Type": "application/json", "Accept": "audio/mpeg"})
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                audio = resp.read()
            if len(audio) < 1000:
                raise RuntimeError("suspiciously small audio response")
            tmp = dest.with_suffix(".part")
            tmp.write_bytes(audio)
            tmp.replace(dest)
            return
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace")[:300]
            last = f"HTTP {e.code}: {msg}"
            if e.code in (400, 401, 402, 403, 404, 422):
                break
        except Exception as e:  # network hiccup
            last = str(e)
        time.sleep(2 + attempt * 3)
    hint = ""
    if last and "quota" in last:
        hint = ("\n  ElevenLabs quota used up. Scenes already generated stay cached (never re-billed);"
                "\n  re-run when the quota resets, or use --engine say for a placeholder voice now."
                "\n  `python3 -I build.py status` shows what is still missing.")
    raise SystemExit(f"error: ElevenLabs TTS failed ({last}){hint}")


def tts_say(text, dest):
    with tempfile.TemporaryDirectory() as td:
        txt = Path(td) / "t.txt"
        aiff = Path(td) / "t.aiff"
        txt.write_text(text, encoding="utf-8")
        run(["say", "-v", SAY_VOICE, "-r", str(SAY_RATE), "-f", str(txt), "-o", str(aiff)])
        run([FFMPEG, "-y", "-v", "error", "-i", str(aiff), "-ar", "44100", "-ac", "1", "-c:a", "libmp3lame", "-b:a", "160k", str(dest)])


def tts_kokoro(text, dest):
    with tempfile.TemporaryDirectory() as td:
        txt = Path(td) / "t.txt"
        wav = Path(td) / "t.wav"
        txt.write_text(text, encoding="utf-8")
        env = dict(os.environ, HYPERFRAMES_PYTHON=str(KOKORO_PYTHON))
        last = None
        for attempt in range(3):
            r = subprocess.run(["npx", "-y", f"hyperframes@{HF_VERSION}", "tts", "--text-file", str(txt),
                                "--voice", KOKORO_VOICE, "--speed", str(KOKORO_SPEED), "-o", str(wav)],
                               cwd=td, env=env, capture_output=True, text=True)
            if r.returncode == 0 and wav.exists() and wav.stat().st_size > 1000:
                break
            last = (r.stdout + r.stderr)[-800:]
            time.sleep(1 + attempt)
        else:
            raise SystemExit(f"error: Kokoro TTS failed: {last}")
        tmp = dest.with_suffix(".part.mp3")
        run([FFMPEG, "-y", "-v", "error", "-i", str(wav), "-ar", "44100", "-ac", "1", "-c:a", "libmp3lame", "-b:a", "160k", str(tmp)])
        tmp.replace(dest)


def resolve_engine(pref):
    if pref == "auto":
        pref = DEFAULT_ENGINE
        if pref == "kokoro" and not KOKORO_PYTHON.exists():
            pref = "say"
    if pref == "kokoro" and not KOKORO_PYTHON.exists():
        sys.exit(f"error: --engine kokoro but {KOKORO_PYTHON} is missing")
    return pref


def cmd_tts(video, engine_pref, cache_only=False):
    engine = resolve_engine(engine_pref)
    key = None
    if engine == "eleven":
        key = read_key()
        if not key and not cache_only:
            sys.exit(f"error: --engine eleven but no key at {KEY_FILE}")
    vid = video["id"]
    wd = WORK / vid
    ad = wd / "audio"
    ad.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    scenes = video["scenes"]
    billed = 0
    t = 0.0
    rows = []
    missing = [sc["narration"].strip() for sc in scenes
               if not (CACHE / cache_name(engine, sc["narration"].strip())).exists()]
    if missing and cache_only:
        sys.exit(f"error: --cache-only: {vid} has {len(missing)} uncached {engine} scenes; nothing was generated")
    if engine == "kokoro" and missing:
        from concurrent.futures import ThreadPoolExecutor
        print(f"  [{vid}] Kokoro: voicing {len(missing)} scenes ({KOKORO_VOICE}, speed {KOKORO_SPEED})", flush=True)
        with ThreadPoolExecutor(max_workers=KOKORO_WORKERS) as ex:
            list(ex.map(lambda tx: tts_kokoro(tx, CACHE / cache_name("kokoro", tx)), missing))
    for i, sc in enumerate(scenes):
        text = sc["narration"].strip()
        cached = CACHE / cache_name(engine, text)
        if not cached.exists():
            if engine == "eleven":
                prev_t = scenes[i - 1]["narration"] if i > 0 else None
                next_t = scenes[i + 1]["narration"] if i + 1 < len(scenes) else None
                print(f"  [{vid}] s{i+1:02d} ElevenLabs ({len(text)} chars)", flush=True)
                tts_eleven(key, text, prev_t, next_t, cached)
                billed += len(text)
            else:
                tts_say(text, cached)
        dst = ad / f"s{i+1:02d}.mp3"
        shutil.copyfile(cached, dst)
        a = duration(dst)
        lead = LEAD_IN if i == 0 else VOICE_DELAY
        dur = round(lead + a + BREATH, 3)
        rows.append({"id": sc["id"], "file": f"audio/s{i+1:02d}.mp3", "start": round(t, 3), "dur": dur,
                     "voice_at": round(t + lead, 3), "audio": round(a, 3)})
        t += dur
    voice = {"eleven": VOICE_ID, "kokoro": f"kokoro:{KOKORO_VOICE}@{KOKORO_SPEED}"}.get(engine, f"say:{SAY_VOICE}@{SAY_RATE}")
    timing = {"video": vid, "engine": engine, "voice": voice,
              "scenes": rows, "end_start": round(t, 3), "total": round(t + END_CARD, 3)}
    (wd / "timing.json").write_text(json.dumps(timing, indent=1), encoding="utf-8")
    print(f"  [{vid}] tts done: engine={engine}, {len(rows)} scenes, {timing['total']:.1f}s"
          + (f", billed {billed} chars" if engine == "eleven" else ""), flush=True)
    return billed


# ----------------------------------------------------------------- compose
def infer_highlight(scenes, i, items, prev_h):
    """For a scene without its own highlight: match the thinker's name against the
    timeline items, else fill a single gap before the next highlighted scene."""
    v = scenes[i]["visual"]
    who = (v.get("who") or "").lower()
    if who:
        best = None
        for k, item in enumerate(items):
            toks = [t for t in re.findall(r"[a-z\u00c0-\u017f']+", item.lower()) if len(t) >= 4]
            hits = sum(1 for t in toks if t in who)
            if hits and (best is None or hits > best[0] or (hits == best[0] and k >= prev_h)):
                best = (hits, k)
        if best:
            return best[1]
    nxt = next((s["visual"]["highlight"] for s in scenes[i + 1:]
                if s["visual"].get("timeline") == items and s["visual"].get("highlight") is not None), None)
    prev_who = (scenes[i - 1]["visual"].get("who") or "").lower()
    if nxt is not None and nxt - prev_h == 2 and who and who != prev_who and scenes[i]["kind"] != "quote":
        return prev_h + 1
    return prev_h


def build_data(video, timing, videos):
    scenes = video["scenes"]
    rows = timing["scenes"]
    if len(rows) != len(scenes) or any(r["id"] != s["id"] for r, s in zip(rows, scenes)):
        sys.exit(f"error: timing.json for {video['id']} is stale; re-run tts")

    # distinct timelines (by content) and era colours per timeline item
    tl_ids, timelines = {}, []
    for s in scenes:
        tlist = s["visual"].get("timeline")
        if tlist and tuple(tlist) not in tl_ids:
            tl_ids[tuple(tlist)] = len(timelines)
            timelines.append({"items": tlist, "colors": [None] * len(tlist)})
    for s in scenes:
        v = s["visual"]
        if v.get("timeline") and v.get("highlight") is not None and v.get("year"):
            e = era_of(v["year"])
            if e:
                timelines[tl_ids[tuple(v["timeline"])]]["colors"][v["highlight"]] = e[2]

    # era per scene: own year, else previous, else next
    eras = [era_of(s["visual"].get("year")) for s in scenes]
    first = next((e for e in eras if e), ERAS[4])
    carry = None
    filled = []
    for e in eras:
        carry = e or carry
        filled.append(carry or first)

    out_scenes, caps = [], []
    prev_mini = None
    stripe_flip = 0
    for i, (s, r) in enumerate(zip(scenes, rows)):
        v = dict(s["visual"])
        kind = s["kind"]
        era = filled[i]
        acc = era[2]
        if kind == "exam":
            acc = EXAM_ACC
        elif kind == "timeline":
            acc = INK
        v0 = round(r["voice_at"] - r["start"], 3)
        vd = r["audio"]
        pre, num, suf = split_year(v.get("year"))
        d = {"id": s["id"], "kind": kind, "start": r["start"], "dur": r["dur"], "v0": v0, "vd": vd,
             "acc": acc, "eraName": era[1], "visual": v,
             "initials": initials(v.get("who")) if v.get("who") else ("?" if (v.get("headline") or "").strip().endswith("?") else (v.get("headline") or "?")[0].upper()),
             "yearPre": pre, "yearNum": num, "yearSuf": suf, "phrases": [], "items": [], "winner": False}
        tlist = v.get("timeline")
        if tlist:
            d["tl"] = {"tid": tl_ids[tuple(tlist)]}
        # persistent mini timeline: own highlight, or carried through thinker/clash/quote
        mini = None
        if tlist and v.get("highlight") is not None and kind in ("thinker", "clash", "quote"):
            mini = {"tid": tl_ids[tuple(tlist)], "h": int(v["highlight"])}
        elif kind in ("thinker", "clash", "quote") and prev_mini and not tlist:
            mini = dict(prev_mini)
            mini["h"] = infer_highlight(scenes, i, timelines[mini["tid"]]["items"], prev_mini["h"])
        d["mini"] = mini

        # transition into this scene
        if i == 0:
            trans = "none"
        elif kind == "quote":
            trans = "iris"
        elif kind == "thinker" and mini and prev_mini and prev_mini["tid"] == mini["tid"] and scenes[i - 1]["kind"] == "thinker":
            trans = "slide"
        else:
            trans = "stripesL" if stripe_flip % 2 == 0 else "stripesR"
            stripe_flip += 1
        d["trans"] = trans
        prev_mini = mini

        # quote phrases synced to where the quote sits in the narration
        if kind == "quote" and v.get("quote"):
            f0, f1 = quote_window(s["narration"], v["quote"])
            phr = quote_phrases(v["quote"])
            total = float(sum(len(p) + 1 for p in phr))
            acc_c = 0
            for p in phr:
                frac = f0 + (f1 - f0) * 0.9 * (acc_c / total)
                d["phrases"].append({"text": p, "t": round(v0 + frac * vd - 0.45, 3)})
                acc_c += len(p) + 1
        # exam checklist items = narration sentences (minus the stock opener)
        if kind == "exam":
            sents = sentences(s["narration"])
            total = float(sum(len(x) + 1 for x in sents))
            acc_c = 0
            items = []
            for x in sents:
                if not re.match(r"how to use this in the exam", x, re.I):
                    items.append({"text": x, "t": round(v0 + (acc_c / total) * vd, 3)})
                acc_c += len(x) + 1
            while len(items) > 4:  # merge the two shortest neighbours
                k = min(range(len(items) - 1), key=lambda j: len(items[j]["text"]) + len(items[j + 1]["text"]))
                items[k] = {"text": items[k]["text"] + " " + items[k + 1]["text"], "t": items[k]["t"]}
                del items[k + 1]
            d["items"] = items
        if kind == "clash":
            d["winner"] = not (v.get("headline") or "").strip().endswith("?")

        # captions: proportional by characters over the scene's audio
        chunks = caption_chunks(s["narration"])
        total = float(sum(len(c) + 1 for c in chunks))
        acc_c = 0
        for j, c in enumerate(chunks):
            t0 = r["voice_at"] + (acc_c / total) * vd
            acc_c += len(c) + 1
            t1 = r["voice_at"] + (acc_c / total) * vd
            if j == len(chunks) - 1:
                t1 = min(r["start"] + r["dur"] - 0.05, t1 + 0.25)
            caps.append({"t0": round(t0, 3), "t1": round(t1, 3), "text": c, "lift": mini is None})
        out_scenes.append(d)

    # numbering comes from the id prefix, not the list position: 00 is "Start here",
    # 01-20 are the topic videos, 21 is the essay video (both appended after 20 in scripts.json)
    idx = [v["id"] for v in videos].index(video["id"])
    num = vnum(video)
    topics = sum(1 for v in videos if vnum(v) is not None and vnum(v) not in SPECIAL_KICKERS)
    if num is None:
        kicker, nxt = "PET", (videos[idx + 1] if idx + 1 < len(videos) else None)
    else:
        kicker = f"PET · {SPECIAL_KICKERS[num]}" if num in SPECIAL_KICKERS else f"PET · Video {num} of {topics}"
        nxt = next((v for v in videos if vnum(v) == num + 1), None)
    voice_credit = {"eleven": "Narration: ElevenLabs “George”",
                    "kokoro": "Narration: Kokoro-82M (open-source TTS)"}.get(
                        timing["engine"], "Narration: placeholder voice (macOS Daniel)")
    return {
        "id": video["id"], "title": video["title"], "subtitle": video.get("subtitle"),
        "kicker": kicker,
        "next": f"{vnum(nxt) if vnum(nxt) is not None else idx + 2} · {nxt['title']}" if nxt else None,
        "credits": f"{voice_credit}   ·   {MUSIC_CREDIT}",
        "total": timing["total"], "endStart": timing["end_start"], "seed": 7 + idx * 13,
        "scenes": out_scenes, "caps": caps, "timelines": timelines,
    }


def cmd_compose(video, videos):
    vid = video["id"]
    wd = WORK / vid
    tf = wd / "timing.json"
    if not tf.exists():
        sys.exit(f"error: {tf} missing; run tts first")
    timing = json.loads(tf.read_text(encoding="utf-8"))
    data = build_data(video, timing, videos)
    proj = wd / "project"
    proj.mkdir(parents=True, exist_ok=True)
    html = TEMPLATE.read_text(encoding="utf-8")
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = html.replace("__TOTAL__", f"{data['total']:.3f}").replace("__DATA__", blob)
    (proj / "index.html").write_text(html, encoding="utf-8")
    (proj / "meta.json").write_text(json.dumps({"id": vid, "name": video["title"]}, indent=2), encoding="utf-8")
    (proj / "hyperframes.json").write_text(json.dumps({
        "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
        "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=2), encoding="utf-8")
    (proj / "package.json").write_text(json.dumps({"name": vid, "private": True, "type": "module", "scripts": {
        "dev": f"npx --yes hyperframes@{HF_VERSION} preview",
        "check": f"npx --yes hyperframes@{HF_VERSION} check",
        "render": f"npx --yes hyperframes@{HF_VERSION} render"}}, indent=2), encoding="utf-8")
    print(f"  [{vid}] composed {proj / 'index.html'} ({data['total']:.1f}s, {len(data['scenes'])} scenes, {len(data['caps'])} captions)", flush=True)


# ----------------------------------------------------------------- render
def mix_audio(video, timing, dest, idx):
    wd = WORK / video["id"]
    total = timing["total"]
    inputs, filters = [], []
    for k, r in enumerate(timing["scenes"]):
        inputs += ["-i", str(wd / r["file"])]
        ms = int(round(r["voice_at"] * 1000))
        filters.append(f"[{k}:a]aformat=sample_rates=44100:channel_layouts=stereo,adelay={ms}|{ms}[v{k}]")
    n = len(timing["scenes"])
    filters.append("".join(f"[v{k}]" for k in range(n)) + f"amix=inputs={n}:normalize=0:dropout_transition=0,"
                   f"apad=whole_dur={total:.3f},atrim=0:{total:.3f},loudnorm=I=-16:TP=-1.5:LRA=11[voice]")
    # music: chain tracks (cross-faded) until long enough
    order = MUSIC_TRACKS[idx % len(MUSIC_TRACKS):] + MUSIC_TRACKS[: idx % len(MUSIC_TRACKS)]
    chain, have = [], 0.0
    while have < total + 2 and len(chain) < 12:
        f = MUSIC_DIR / order[len(chain) % len(order)]
        chain.append(f)
        have += duration(f) - (3 if len(chain) > 1 else 0)
    base = n
    for f in chain:
        inputs += ["-i", str(f)]
    prev = f"[{base}:a]"
    for j in range(1, len(chain)):
        filters.append(f"{prev}[{base + j}:a]acrossfade=d=3:c1=tri:c2=tri[m{j}]")
        prev = f"[m{j}]"
    end_start = timing["end_start"]
    under = MUSIC_UNDER_VOICE_DB
    lift = MUSIC_END_DB
    vol = (f"if(lt(t,{end_start - 0.5:.3f}),{under},"
           f"if(lt(t,{end_start + 0.7:.3f}),{under}+({lift}-({under}))*(t-{end_start - 0.5:.3f})/1.2,{lift}))")
    filters.append(f"{prev}aformat=sample_rates=44100:channel_layouts=stereo,atrim=0:{total:.3f},asetpts=N/SR/TB,"
                   f"loudnorm=I=-16:TP=-2:LRA=11,volume='pow(10,({vol})/20)':eval=frame,"
                   f"afade=t=in:st=0:d=2.5,afade=t=out:st={max(0, total - 2.5):.3f}:d=2.5[music]")
    filters.append("[voice][music]amix=inputs=2:normalize=0:dropout_transition=0,alimiter=limit=0.95[out]")
    cmd = [FFMPEG, "-y", "-v", "error"] + inputs + ["-filter_complex", ";".join(filters), "-map", "[out]",
                                                    "-ar", "48000", "-c:a", "aac", "-b:a", "192k", str(dest)]
    run(cmd)


def cmd_render(video, videos):
    vid = video["id"]
    wd = WORK / vid
    proj = wd / "project"
    if not (proj / "index.html").exists():
        sys.exit(f"error: {proj}/index.html missing; run compose first")
    timing = json.loads((wd / "timing.json").read_text(encoding="utf-8"))
    idx = [v["id"] for v in videos].index(vid)
    OUT.mkdir(parents=True, exist_ok=True)
    silent = wd / "silent.mp4"
    t0 = time.time()
    print(f"  [{vid}] rendering picture ({timing['total']:.1f}s at {FPS} fps)...", flush=True)
    for attempt, workers in enumerate(["auto", "3", "2", "1"]):  # Chrome sometimes times out a screenshot: retry with fewer workers
        if silent.exists():
            silent.unlink()
        r = subprocess.run(["npx", "-y", f"hyperframes@{HF_VERSION}", "render", "-o", str(silent), "--fps", str(FPS),
                            "--quality", "looks", "--crf", "20", "--workers", workers], cwd=proj, capture_output=True, text=True)
        if r.returncode == 0 and silent.exists():
            break
        print(f"  [{vid}] render attempt {attempt + 1} failed, retrying...", flush=True)
    else:
        sys.stderr.write(r.stdout[-6000:] + "\n" + r.stderr[-6000:])
        sys.exit(f"error: hyperframes render failed for {vid}")
    t1 = time.time()
    mix = wd / "mix.m4a"
    mix_audio(video, timing, mix, idx)
    final = OUT / f"{vid}.mp4"
    run([FFMPEG, "-y", "-v", "error", "-i", str(silent), "-i", str(mix), "-map", "0:v:0", "-map", "1:a:0",
         "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", str(final)])
    t2 = time.time()
    stats = {"video": vid, "duration_s": round(duration(final), 2), "picture_render_s": round(t1 - t0, 1),
             "audio_mux_s": round(t2 - t1, 1), "engine": timing["engine"], "mb": round(final.stat().st_size / 1e6, 1)}
    (wd / "render-stats.json").write_text(json.dumps(stats, indent=1), encoding="utf-8")
    print(f"  [{vid}] wrote {final} ({stats['duration_s']}s, {stats['mb']} MB) in {t2 - t0:.0f}s", flush=True)


# ----------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["tts", "compose", "render", "all", "list", "status"])
    ap.add_argument("which", nargs="?", default="all", help="video id (e.g. 01-economic-thinking or 01) or 'all'")
    ap.add_argument("--engine", choices=["auto", "kokoro", "eleven", "say"], default="auto",
                    help=f"TTS engine (auto = {DEFAULT_ENGINE}; ElevenLabs only when asked for)")
    ap.add_argument("--cache-only", action="store_true",
                    help="never generate audio: fail if any scene is not already cached (e.g. --engine eleven with no quota)")
    a = ap.parse_args()
    videos = load_videos()
    if a.step == "status":
        total_missing = 0
        for v in videos:
            have = [(CACHE / cache_name("eleven", s["narration"].strip())).exists() for s in v["scenes"]]
            miss = sum(len(s["narration"].strip()) for s, h in zip(v["scenes"], have) if not h)
            total_missing += miss
            tf = WORK / v["id"] / "timing.json"
            eng = json.loads(tf.read_text(encoding="utf-8"))["engine"] if tf.exists() else "-"
            mp4 = "yes" if (OUT / f"{v['id']}.mp4").exists() else "no"
            print(f"{v['id']:28s} ElevenLabs cached {sum(have):2d}/{len(have):2d}  missing {miss:5d} chars  timing={eng:6s} mp4={mp4}")
        print(f"ElevenLabs characters still needed for all videos: {total_missing}")
        return
    if a.step == "list":
        for v in videos:
            chars = sum(len(s["narration"].strip()) for s in v["scenes"])
            print(f"{v['id']:28s} {len(v['scenes']):2d} scenes  {chars:5d} chars  {v['title']}")
        return
    todo = select(videos, a.which)
    billed = 0
    for v in todo:
        if a.step in ("tts", "all"):
            billed += cmd_tts(v, a.engine, a.cache_only)
        if a.step in ("compose", "all"):
            cmd_compose(v, videos)
        if a.step in ("render", "all"):
            cmd_render(v, videos)
    if billed:
        print(f"ElevenLabs characters billed this run: {billed}")


if __name__ == "__main__":
    main()
