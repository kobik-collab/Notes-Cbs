"""Compress out/<id>.mp4 -> web/<id>.mp4 and write web/videos.json (titles + chapters) for the site.
Run after build.py render:  python3 -I make_web.py"""
import json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
S = sorted(json.load(open(os.path.join(HERE, 'scripts.json')))['videos'], key=lambda v: v['id'])
os.makedirs(os.path.join(HERE, 'web'), exist_ok=True)
out = []
for v in S:
    src = os.path.join(HERE, 'out', v['id'] + '.mp4'); dst = os.path.join(HERE, 'web', v['id'] + '.mp4')
    tf = os.path.join(HERE, 'work', v['id'], 'timing.json')
    if not (os.path.exists(src) and os.path.exists(tf)): continue
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-c:v', 'libx264', '-preset', 'slow', '-crf', '27',
                        '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', dst], check=True)
    T = {s['id']: s for s in json.load(open(tf))['scenes']}
    chapters, last = [], None
    for sc in v['scenes']:
        vis = sc.get('visual') or {}
        if sc['kind'] in ('thinker', 'clash', 'exam', 'title') or (sc['kind'] == 'hook' and not chapters):
            label = {'exam': 'How to use this in the exam'}.get(sc['kind']) or (vis.get('who') and f"{vis['who']} — {vis.get('headline','')}") or vis.get('headline') or sc['id']
            if label != last and sc['id'] in T:
                t = int(T[sc['id']]['start']); chapters.append({'t': t, 'at': f'{t // 60}:{t % 60:02d}', 'label': label}); last = label
    num = int(v['id'].split('-')[0])
    out.append({'id': v['id'], 'title': (f"Start here: {v['title']}" if num == 0 else f"{num}. {v['title']}"), 'subtitle': v.get('subtitle', ''), 'file': v['id'] + '.mp4', 'chapters': chapters})
    print(v['id'], os.path.getsize(dst) // 1024 // 1024, 'MB', len(chapters), 'chapters')
json.dump({'videos': out}, open(os.path.join(HERE, 'web', 'videos.json'), 'w'), ensure_ascii=False, indent=1)
