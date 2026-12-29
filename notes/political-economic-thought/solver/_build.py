"""PET Exam Source Index — merge thought cards + tool/writing pages into a clickable PDF.

Run:  python3 notes/political-economic-thought/solver/_build.py
Reads  cards/*.json   ({"sources": [...], "cards": [...]})  — who thought what, where to quote it
       pages/*.json   (lists of "choice"/"page" nodes)      — analytical tools, how to write the paper
       angles.json    (optional: curated angle menus per theme)
Writes index.json (all nodes) and Exam-Source-Index.pdf next to this file.
"""
import json, os, re, html, glob, subprocess, collections

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

# ---------------------------------------------------------------- data
SOURCES, CARDS = {}, []
for f in sorted(glob.glob(os.path.join(HERE, 'cards', '*.json'))):
    d = json.load(open(f))
    for s in d.get('sources', []):
        SOURCES.setdefault(s['id'], s)
    for c in d.get('cards', []):
        c['_group'] = os.path.basename(f)[:-5]
        CARDS.append(c)
PAGES = []
for f in sorted(glob.glob(os.path.join(HERE, 'pages', '*.json'))):
    PAGES += json.load(open(f))
def _opt(name, default):
    f = os.path.join(HERE, name)
    return json.load(open(f)) if os.path.exists(f) else default
LINES = _opt('lines.json', {}).get('lines', [])
REFS = _opt('refs.json', {})
for k, r in REFS.items():          # clean copy-paste references override the card agents' drafts
    if k in SOURCES:
        SOURCES[k]['intext'] = r.get('intext') or SOURCES[k].get('intext')
        SOURCES[k]['ref'] = r.get('ref'); SOURCES[k]['ref_italic'] = r.get('ref_italic'); SOURCES[k]['ref_note'] = r.get('note')
ANGLES = json.load(open(os.path.join(HERE, 'angles.json'))) if os.path.exists(os.path.join(HERE, 'angles.json')) else {}

THEMES = [
    ('democracy', 'Democracy & "the people"', 'Who should rule, and how? Democracy vs other forms of government, representation, the majority, who counts as "the people", populism.'),
    ('state', 'The state — origins, purpose, power', 'Why do we have a state, what is it for, how strong should it be? Sovereignty, the social contract, forms of government, the "strong state".'),
    ('liberty', 'Liberty, rights & the individual', 'What is freedom and how is it protected? Rights, toleration, the harm principle, freedom from vs freedom to, freedom vs equality.'),
    ('markets', 'Markets, wealth & their problems', 'Where does wealth come from? Trade, value, the invisible hand — and the problems markets create (exploitation, monopoly, instability) and how to fix them.'),
    ('crisis', 'Crises, unemployment & economic policy', 'Why do economies crash and what should governments do? Depressions, unemployment, money, Keynes vs Hayek vs Friedman, 1930s vs 2008.'),
    ('growth', 'Growth, limits & sustainability', 'Can growth go on for ever? Population, diminishing returns, the stationary state, resources, the Jevons paradox, degrowth and the doughnut.'),
    ('inequality', 'Class, inequality & social justice', 'Who gets what, and is it fair? Class conflict, distribution, poverty, the social question, welfare, oligarchy.'),
    ('nation', 'Nation, race & "the Other"', 'What is a nation and why does it matter? Nationalism, race thinking, fascism, the friend–enemy logic, populism\'s "true people".'),
    ('gender', 'Gender & equality of the sexes', 'Should women have the same rights? Education, the vote, marriage, the public/private split.'),
    ('international', 'War, empire & international order', 'Why do states go to war and what keeps peace? Anarchy, power, the balance of power, imperialism, Lebensraum, international law, trade between nations.'),
    ('human-nature', 'Human nature, society & morality', 'What are people like, and what holds society together? Self-interest vs sympathy, reason vs passion, community, religion, social facts.'),
    ('method', 'Method — how we study politics & economics', 'How do we know? Theory vs history, ideology vs theory, social facts, ideal types, paradigms — and the split between economics and political science.'),
]
THEME_LABEL = {t: l for t, l, _ in THEMES}

ORDER = ['Module 1', 'Module 2', 'Exercise class 1', 'Module 3', 'Module 4', 'Exercise class 2', 'Module 5', 'Exercise class 3',
         'Module 6', 'Exercise class 4', 'Module 7', 'Exercise class 5', 'Module 8', 'Module 9', 'Module 10', 'Exercise class 6',
         'Module 11', 'Module 12', 'Exercise class 7', 'Module 13', 'Exercise class 8', 'Module 14', 'Exercise class 9']

def unit_rank(mod):
    s = (mod or '').lower()
    s = re.sub(r'\b(?:ec|ex\.?|exercise)\s*(\d+)', r'exercise class \1', s)
    s = re.sub(r'\bexercise class class', 'exercise class', s)
    s = re.sub(r'\bm(?:od)?\.?\s*(\d+)', r'module \1', s)
    best = 999
    for i, u in enumerate(ORDER):
        if re.search(r'\b' + re.escape(u.lower()) + r'\b(?!\d)', s):
            best = min(best, i)
    return best

# ---------------------------------------------------------------- nodes
N = collections.OrderedDict()
def tid(t): return 't-' + t
def cid(c): return 'c-' + c['id']

thinkers = collections.OrderedDict()
for c in CARDS:
    t = thinkers.setdefault(c['thinker_id'], {'name': c['thinker'], 'dates': c.get('dates', ''), 'cards': [], 'mods': []})
    t['cards'].append(c)
    if c.get('module') and c['module'] not in t['mods']: t['mods'].append(c['module'])
    if not t['dates'] and c.get('dates'): t['dates'] = c['dates']
for t in thinkers.values():
    t['rank'] = min(unit_rank(c.get('module')) for c in t['cards'])
    t['cards'].sort(key=lambda c: c['topic'])

def surname(name):
    parts = re.sub(r'\(.*?\)', '', name).replace('&', ' ').split()
    return (parts[-1] if parts else name).lower()

LINE_GROUPS = ['Economics', 'Politics & the state', 'Society & identity', 'Big debates']
start = {'id': 'start', 'type': 'start', 'title': 'What is your essay question about?', 'short': 'Start',
         'help': 'Pick the topic. You get the **timeline**: who started it, what they thought, why, and how it broke with what came before (≤25 words a step). Click a step for the full card with quotes, page numbers and the reference ready to copy.',
         'options': [{'label': l['title'], 'cue': l.get('asks', [''])[0], 'to': 'line-' + l['id'], 'group': l.get('group', 'Big debates')} for l in LINES]}
start['extra'] = [
    {'label': '🗂 Browse by theme', 'cue': 'Every card on a theme (democracy, state, markets, nation…), grouped by thinker.', 'to': 'themes'},
    {'label': '🧰 Analytical tools', 'cue': 'How to analyse, compare and discuss ideas — the moves that turn description into an argument.', 'to': 'tools'},
    {'label': '✍️ How to write the paper', 'cue': 'Structure, requirements, referencing, time plan and checklists.', 'to': 'writing'},
    {'label': '👤 All thinkers A–Z', 'cue': 'Jump straight to a thinker and see everything they argued.', 'to': 'thinkers'},
    {'label': '📚 All sources & how to cite them', 'cue': 'Every reading: Chicago entry, in-text form, which PDF, how its page numbers work.', 'to': 'sources'},
    {'label': '🔎 Keyword finder', 'cue': 'A–Z of key terms (social contract, invisible hand, surplus value…) → the cards that use them.', 'to': 'keywords'},
]
N['start'] = start
N['themes'] = {'id': 'themes', 'type': 'choice', 'title': 'Browse by theme', 'short': 'Themes',
               'help': 'Each theme lists every thinker and card on it, in course order.',
               'options': [{'label': l, 'cue': cue, 'to': 'theme-' + t} for t, l, cue in THEMES]}
LINE_OF = collections.defaultdict(list)   # card id -> [(line, step index)]
for l in LINES:
    N['line-' + l['id']] = dict(l, id='line-' + l['id'], type='line', short=l['title'])
    for i, st in enumerate(l.get('steps', [])):
        LINE_OF[st.get('card')].append((l, i))

for t, label, cue in THEMES:
    cs = [c for c in CARDS if t in (c.get('themes') or [])]
    cs.sort(key=lambda c: (thinkers[c['thinker_id']]['rank'], c['thinker'], c['topic']))
    N['theme-' + t] = {'id': 'theme-' + t, 'type': 'theme', 'title': label, 'short': label.split(' —')[0].split(',')[0],
                       'help': cue, 'theme': t, 'cards': [c['id'] for c in cs], 'angles': ANGLES.get(t)}

for k, t in sorted(thinkers.items(), key=lambda kv: (kv[1]['rank'], kv[1]['name'])):
    N[tid(k)] = {'id': tid(k), 'type': 'thinker', 'title': t['name'], 'short': t['name'], 'tk': k}
for c in CARDS:
    N[cid(c)] = dict(c, type='card', short=c['topic'], title=f"{c['thinker']} — {c['topic']}")
N['thinkers'] = {'id': 'thinkers', 'type': 'thinkers', 'title': 'All thinkers A–Z', 'short': 'Thinkers A–Z'}
N['sources'] = {'id': 'sources', 'type': 'sources', 'title': 'All sources & how to cite them', 'short': 'Sources'}
N['keywords'] = {'id': 'keywords', 'type': 'keywords', 'title': 'Keyword finder (A–Z)', 'short': 'Keywords'}
for p in PAGES:
    N[p['id']] = p

# parents for breadcrumbs / Back (first parent wins, in this order)
parent = {}
def setp(child, par):
    if child in N and child not in parent and child != 'start': parent[child] = par
for o in start['options'] + start['extra']: setp(o['to'], 'start')
for o in N['themes']['options']: setp(o['to'], 'themes')
for p in PAGES:
    if p['type'] == 'choice':
        for o in p.get('options', []): setp(o['to'], p['id'])
for t, _, _ in THEMES:
    for c in N['theme-' + t]['cards']: pass
for c in CARDS:  # card → its thinker page
    setp(cid(c), tid(c['thinker_id']))
for k in thinkers: setp(tid(k), 'thinkers')

def path(i):
    p = [i]
    while p[-1] in parent and len(p) < 8: p.append(parent[p[-1]])
    if p[-1] != 'start': p.append('start')
    return list(reversed(p))

json.dump({'title': 'PET — Exam Source Index', 'start': 'start', 'nodes': N}, open(os.path.join(HERE, 'index.json'), 'w'), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- render helpers
def m(s):
    s = html.escape(str(s or ''))
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![*\w])\*([^*\n]+)\*(?![*\w])', r'<em>\1</em>', s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    return s

def block(s):
    out = []
    for p in str(s or '').strip().split('\n\n'):
        lines = [l for l in p.split('\n') if l.strip()]
        if not lines: continue
        if len(lines) >= 2 and all(l.strip().startswith('|') for l in lines):
            rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in lines if not re.match(r'^\s*\|[\s:|-]+\|\s*$', l)]
            t = '<table class="mx"><tr>' + ''.join(f'<th>{m(c)}</th>' for c in rows[0]) + '</tr>'
            for r in rows[1:]: t += '<tr>' + ''.join(f'<td>{m(c)}</td>' for c in r) + '</tr>'
            out.append(t + '</table>')
        elif all(re.match(r'^\s*(\d+\.|-|•)\s', l) for l in lines):
            tag = 'ol' if re.match(r'^\s*\d+\.', lines[0]) else 'ul'
            out.append(f'<{tag}>' + ''.join('<li>' + m(re.sub(r'^\s*(\d+\.|-|•)\s+', '', l)) + '</li>' for l in lines) + f'</{tag}>')
        else:
            out.append('<p>' + '<br>'.join(m(l) for l in lines) + '</p>')
    return ''.join(out)

def link(to, label, cls=''):
    if to in N or (to.startswith('src-') and to[4:] in SOURCES): return f'<a class="{cls}" href="#{to}">{label}</a>'
    return f'<span class="{cls} dead">{label}</span>'

def resolve_contrast(x):
    k = x.get('thinker_id') or ''
    if k not in thinkers:
        nk = k.replace('-', '')
        alt = [kk for kk in thinkers if kk.replace('-', '') == nk] or [kk for kk in thinkers if k and (kk.endswith(k) or k.endswith(kk))]
        k = alt[0] if alt else k
    if k in thinkers and x.get('topic_hint'):
        words = set(re.findall(r'[a-z]{4,}', x['topic_hint'].lower()))
        best = max(thinkers[k]['cards'], key=lambda c: len(words & set(re.findall(r'[a-z]{4,}', (c['topic'] + ' ' + ' '.join(c.get('keywords', []))).lower()))))
        return cid(best), k
    return tid(k), k

def crumbs(i):
    p = path(i)
    parts = [link(j, m(N[j].get('short') or N[j]['title'])) for j in p[:-1]] + [f'<span>{m(N[i].get("short") or N[i]["title"])}</span>']
    up = p[-2] if len(p) > 1 else None
    home = f'<a class="home" href="#{up}">← Back</a>' if up else ''
    return '<div class="crumbs"><span>' + ' › '.join(parts) + '</span>' + home + '</div>'

def src_cite(q):
    s = SOURCES.get(q.get('source'))
    it = (s or {}).get('intext') or q.get('source')
    pg = q.get('page') or ''
    pg_txt = pg if re.match(r'^(PDF|slide|ch|§|para|sec|bk|book)', pg, re.I) else (f'{pg}' if pg else '')
    cite = f'({it}{", " + pg_txt if pg_txt else ""})'
    where = ''
    if s:
        where = f'{link("src-" + s["id"], m(s.get("short") or s["id"]))}' + (f' · file: <i>{m(s.get("file"))}</i>' if s.get('file') else '')
    return cite, where

def refhtml(s):
    r = s.get('ref') or re.sub(r'\s*\[check[^\]]*\]', '', s.get('chicago') or '').replace('*', '')
    r = html.escape(r)
    it = s.get('ref_italic')
    if it and html.escape(it) in r: r = r.replace(html.escape(it), f'<i>{html.escape(it)}</i>', 1)
    elif not s.get('ref'):  # draft entry: italicise *…* from markdown
        r = html.escape(re.sub(r'\s*\[check[^\]]*\]', '', s.get('chicago') or ''))
        r = re.sub(r'\*([^*]+)\*', r'<i>\1</i>', r)
    return r.replace('\n', '<br>')

def opt(to, label, cue='', right=''):
    return (f'<div class="opt"><div class="top">{link(to, m(label) + " <span class=arr>→</span>", "lab")}{right}</div>'
            + (f'<p class="desc">{m(cue)}</p>' if cue else '') + '</div>')

# ---------------------------------------------------------------- pages
def page(i):
    n = N[i]; ty = n['type']
    h = [f'<section class="page" id="{i}">', crumbs(i)]
    if ty == 'choice':
        h.append(f'<h1 class="q">{m(n["title"])}</h1>')
        if n.get('help'): h.append(f'<div class="help">{block(n["help"])}</div>')
        for o in n['options']: h.append(opt(o['to'], o['label'], o.get('cue')))
        if n.get('extra'):
            h.append('<div class="extra">' + ''.join(opt(o['to'], o['label'], o.get('cue')) for o in n['extra']) + '</div>')
    elif ty == 'start':
        h.append(f'<h1 class="q">{m(n["title"])}</h1><div class="help">{block(n["help"])}</div>')
        groups = [g for g in LINE_GROUPS if any(o['group'] == g for o in n['options'])] + sorted({o['group'] for o in n['options']} - set(LINE_GROUPS))
        h.append('<div class="lgrid">')
        for g in groups:
            h.append(f'<div class="lgroup"><div class="lgl">{m(g)}</div>' + ''.join(link(o['to'], m(o['label']) + ' →', 'lopt') for o in n['options'] if o['group'] == g) + '</div>')
        h.append('</div><div class="extra">' + ''.join(opt(o['to'], o['label'], o.get('cue')) for o in n['extra']) + '</div>')
    elif ty == 'line':
        h.append(f'<div class="tag">Timeline</div><h1 class="q">{m(n["title"])}</h1>')
        if n.get('asks'): h.append('<div class="box spot"><div class="bl">Exam questions like</div><ul>' + ''.join(f'<li>{m(a)}</li>' for a in n['asks']) + '</ul></div>')
        if n.get('summary'): h.append(f'<div class="box goal"><div class="bl">The big arc</div><p>{m(n["summary"])}</p></div>')
        h.append('<div class="tl">')
        for i, st in enumerate(n.get('steps', [])):
            c = N.get('c-' + str(st.get('card')))
            who = link('c-' + str(st.get('card')), m(st.get('who') or (c or {}).get('thinker', '?')) + ' →', 'tlw')
            also = [x for x in st.get('also') or [] if 'c-' + x in N]
            h.append(f'<div class="tls"><div class="tln">{i + 1}</div><div class="tlb"><div class="tlh"><span class="tlwhen">{m(st.get("when"))}</span> {who}'
                     + (f' <span class="shift">{m(st.get("shift"))}</span>' if st.get('shift') else '') + '</div>'
                     + f'<p>{m(st.get("text"))}</p>'
                     + (('<div class="tla">More: ' + ' · '.join(link('c-' + x, m(N['c-' + x]['thinker'] + ' — ' + N['c-' + x]['topic'])) for x in also) + '</div>') if also else '')
                     + '</div></div>')
        h.append('</div>')
        if n.get('debate'): h.append(f'<div class="box contrast"><div class="bl">⚖️ The fault line — build your thesis on it</div><p>{m(n["debate"])}</p></div>')
        h.append('<div class="related">Then: ' + link('tools', '🧰 pick an analytical tool →') + ' · ' + link('writing', '✍️ how to write it →') + '</div>')
    elif ty == 'theme':
        h.append(f'<h1 class="q">{m(n["title"])}</h1><div class="help">{block(n["help"])}</div>')
        if n.get('angles'):
            h.append('<h2>Angles — common ways a question on this theme is framed</h2>')
            for a in n['angles']:
                h.append(f'<div class="angle"><div class="al2">{m(a["label"])}</div>' + (f'<p class="desc">{m(a.get("cue"))}</p>' if a.get('cue') else '')
                         + '<div class="pick">' + ' · '.join(link('c-' + x, m(N['c-' + x]['thinker'] if 'c-' + x in N else x)) for x in a.get('cards', [])) + '</div></div>')
            h.append('<h2>Everyone on this theme (in course order)</h2>')
        cur = None
        for x in n['cards']:
            c = N['c-' + x]
            if c['thinker_id'] != cur:
                cur = c['thinker_id']; t = thinkers[cur]
                h.append(f'<div class="th">{link(tid(cur), m(t["name"]))} <span class="dates">{m(t["dates"])} · {m(c.get("module"))}</span></div>')
            h.append(f'<div class="row">{link("c-" + x, m(c["topic"]) + " →", "rl")}<span class="pos">{m(c.get("position"))}</span></div>')
    elif ty == 'thinker':
        t = thinkers[n['tk']]
        h.append(f'<h1 class="q">{m(t["name"])}</h1><div class="meta">{m(t["dates"])} · {m(" / ".join(t["mods"]))}</div>')
        h.append('<div class="help"><p>What this thinker argued, topic by topic. Each card has the quotes and pages.</p></div>')
        for c in t['cards']:
            chips = ' '.join(f'<span class="chip">{m(THEME_LABEL.get(x, x).split(" —")[0].split(",")[0])}</span>' for x in c.get('themes', []))
            h.append(opt(cid(c), c['topic'], c.get('position'), f'<span class="chips">{chips}</span>'))
        srcs = sorted({q.get('source') for c in t['cards'] for q in (c.get('quotes') or []) + (c.get('secondary') or []) if q.get('source') in SOURCES})
        if srcs:
            h.append('<div class="box cite"><div class="bl">Sources to quote from</div><ul>' + ''.join(f'<li>{link("src-" + s, m(SOURCES[s].get("short")))}</li>' for s in srcs) + '</ul></div>')
    elif ty == 'card':
        chips = ' '.join(link('theme-' + x, m(THEME_LABEL.get(x, x).split(' —')[0].split(',')[0]), 'chip') for x in n.get('themes', []))
        h.append(f'<div class="chips">{chips}</div><h1>{link(tid(n["thinker_id"]), m(n["thinker"]))} <span class="sub">— {m(n["topic"])}</span></h1>')
        h.append(f'<div class="meta">{m(n.get("dates"))} · {m(n.get("module"))}' + ' · full write-up: Political-Economic-Thought-Notes.pdf' + '</div>')
        for l, k in LINE_OF.get(n['id'], []):
            steps = l['steps']
            prv = f' · ← {link("c-" + steps[k - 1]["card"], m(steps[k - 1].get("who")))}' if k > 0 and 'c-' + steps[k - 1]['card'] in N else ''
            nxt = f' · {link("c-" + steps[k + 1]["card"], m(steps[k + 1].get("who")))} →' if k + 1 < len(steps) and 'c-' + steps[k + 1]['card'] in N else ''
            h.append(f'<div class="tlnav">Timeline: {link("line-" + l["id"], "<b>" + m(l["title"]) + "</b>")} (step {k + 1} of {len(steps)}){prv}{nxt}</div>')
        if n.get('position'): h.append(f'<div class="box goal"><div class="bl">Position in one line</div><p>{m(n["position"])}</p></div>')
        if n.get('thought'): h.append(f'<div class="box"><div class="bl">What they argued</div>{block(n["thought"])}</div>')
        if n.get('argument'): h.append('<div class="box steps"><div class="bl">The argument, step by step</div><ol>' + ''.join(f'<li>{m(s)}</li>' for s in n['argument']) + '</ol></div>')
        if n.get('context'): h.append(f'<div class="box ctx"><div class="bl">Context</div>{block(n["context"])}</div>')
        def qblock(qs, label, cls):
            out = f'<div class="box {cls}"><div class="bl">{label}</div>'
            for q in qs:
                cite, where = src_cite(q)
                s = SOURCES.get(q.get('source')) or {}
                out += (f'<div class="qi"><blockquote>“{m(q.get("text"))}”</blockquote>'
                        + (f'<div class="use">Use it: {m(q.get("use"))}</div>' if q.get('use') else '')
                        + f'<div class="copy"><div class="cl">In-text</div><div class="cv">{html.escape(cite)}</div>'
                        + f'<div class="cl">Reference list</div><div class="cv ref">{refhtml(s)}</div></div>'
                        + (f'<div class="qc">{where}</div>' if where else '') + '</div>')
            return out + '</div>'
        if n.get('quotes'): h.append(qblock(n['quotes'], '📌 Quote it — primary text', 'quote'))
        if n.get('secondary'): h.append(qblock(n['secondary'], '📖 What the course reading says about them', 'quote sec'))
        if n.get('contrast'):
            li = []
            for x in n['contrast']:
                to, k = resolve_contrast(x)
                nm = thinkers[k]['name'] if k in thinkers else (x.get('thinker_id') or '?')
                li.append(f'<li>{link(to, "<b>" + m(nm) + "</b>" + (" — " + m(x.get("topic_hint")) if x.get("topic_hint") else ""))}: {m(x.get("why"))}</li>')
            h.append('<div class="box contrast"><div class="bl">⚖️ Compare / contrast with</div><ul>' + ''.join(li) + '</ul></div>')
        used = []
        for q in (n.get('quotes') or []) + (n.get('secondary') or []):
            if q.get('source') in SOURCES and q['source'] not in used: used.append(q['source'])
        if used:
            h.append('<div class="box cite"><div class="bl">Bibliography entry (Chicago author-date)</div>' + ''.join(f'<p>{refhtml(SOURCES[s])}</p>' for s in used) + '</div>')
        if n.get('keywords'): h.append('<div class="kw">Keywords: ' + ' · '.join(m(k) for k in n['keywords']) + '</div>')
    elif ty == 'page':
        if n.get('section'): h.append(f'<div class="tag">{m({"tools": "Analytical tool", "writing": "Writing the paper"}.get(n["section"], n["section"]))}</div>')
        h.append(f'<h1>{m(n["title"])}</h1>')
        if n.get('what'): h.append(f'<div class="box goal"><div class="bl">What it is</div>{block(n["what"])}</div>')
        if n.get('when'): h.append('<div class="box spot"><div class="bl">When to use it</div><ul>' + ''.join(f'<li>{m(x)}</li>' for x in n['when']) + '</ul></div>')
        if n.get('how'): h.append('<div class="box steps"><div class="bl">How — step by step</div><ol>' + ''.join(f'<li>{m(x)}</li>' for x in n['how']) + '</ol></div>')
        if n.get('example'):
            e = n['example']; h.append(f'<div class="box ex"><div class="src">{m(e.get("label") or "Worked example")}</div>{block(e.get("body"))}</div>')
        if n.get('template'): h.append(f'<div class="box write"><div class="bl">✍️ Template you can use</div>{block(n["template"])}</div>')
        if n.get('traps'): h.append('<div class="box trap"><div class="bl">Watch out</div><ul>' + ''.join(f'<li>{m(x)}</li>' for x in n['traps']) + '</ul></div>')
        if n.get('links'): h.append('<div class="related">See also: ' + ' · '.join(link(x['to'], m(x['label']) + ' →') for x in n['links']) + '</div>')
    elif ty == 'thinkers':
        h.append('<h1 class="q">All thinkers A–Z</h1><div class="help"><p>Click a name. Or Cmd+F the name.</p></div><div class="idx">')
        for k, t in sorted(thinkers.items(), key=lambda kv: surname(kv[1]['name'])):
            h.append(f'<a href="#{tid(k)}"><b>{m(t["name"])}</b> <i>{m(t["dates"])}</i><span>{m(" / ".join(t["mods"]))} — ' + ' · '.join(m(c['topic']) for c in t['cards']) + '</span></a>')
        h.append('</div>')
    elif ty == 'sources':
        h.append('<h1 class="q">All sources & how to cite them</h1><div class="help"><p>In-text: (Author year, page). Bibliography: Chicago author-date, alphabetical. Slides: (Lund, PET Lecture XX, 2026, slide YY).</p></div>')
        for s in sorted(SOURCES.values(), key=lambda s: (s.get('ref') or s.get('chicago') or s['id']).lower()):
            users = [c for c in CARDS if any(q.get('source') == s['id'] for q in (c.get('quotes') or []) + (c.get('secondary') or []))]
            h.append(f'<div class="box srcbox" id="src-{s["id"]}"><div class="bl">{m(s.get("short"))}</div><p class="chi">{refhtml(s)}</p>' + (f'<p class="small">Note: {m(s.get("ref_note"))}</p>' if s.get('ref_note') else '') + f''
                     f'<p class="small">In-text: <b>({m(s.get("intext"))}, page)</b> · pages assigned: {m(s.get("pages"))} · {m(s.get("module"))}</p>'
                     + (f'<p class="small">PDF on your USB: <i>{m(s.get("file"))}</i></p>' if s.get('file') else '')
                     + (f'<p class="small">Page numbers: {m(s.get("page_note"))}</p>' if s.get('page_note') else '')
                     + (('<p class="small">Used on: ' + ' · '.join(link(cid(c), m(c['thinker'] + ' — ' + c['topic'])) for c in users) + '</p>') if users else '') + '</div>')
    elif ty == 'keywords':
        h.append('<h1 class="q">Keyword finder (A–Z)</h1><div class="help"><p>Cmd+F any term from your question.</p></div><div class="idx kwi">')
        kw = collections.defaultdict(list)
        for c in CARDS:
            for k in c.get('keywords') or []: kw[k.strip()].append(c)
        for k in sorted(kw, key=lambda s: s.lower()):
            h.append(f'<div class="kwr"><b>{m(k)}</b> → ' + ' · '.join(link(cid(c), m(c['thinker'])) for c in kw[k]) + '</div>')
        h.append('</div>')
    h.append('</section>')
    return ''.join(h)

def order():
    o = ['start'] + ['line-' + l['id'] for l in LINES] + ['themes'] + ['theme-' + t for t, _, _ in THEMES]
    for p in PAGES:
        if p['id'] == 'tools': o.append('tools'); o += [x['to'] for x in p['options'] if x['to'] in N]
    for p in PAGES:
        if p['id'] == 'writing': o.append('writing'); o += [x['to'] for x in p['options'] if x['to'] in N]
    o += [p['id'] for p in PAGES if p['id'] not in o]
    o.append('thinkers')
    for k, t in sorted(thinkers.items(), key=lambda kv: (kv[1]['rank'], kv[1]['name'])):
        o.append(tid(k)); o += [cid(c) for c in t['cards']]
    o += ['sources', 'keywords']
    seen = set(); return [x for x in o if x in N and not (x in seen or seen.add(x))]

css = open(os.path.join(HERE, '_style.css')).read()
NAV = [('start', 'Topics', 'Pick your exam question: a timeline of who said what, why, and what changed.'),
       ('themes', 'Themes', 'Every card on a theme (democracy, state, markets, nation...), by thinker.'),
       ('thinkers', 'Thinkers A–Z', 'Jump to one thinker and everything they argued.'),
       ('sources', 'Sources & references', 'Every reading with its in-text cite and reference-list entry.'),
       ('tools', 'Analytical tools', 'How to compare, analyse and argue instead of describe.'),
       ('writing', 'Writing the paper', 'Structure, requirements, referencing and checklists.')]
cover = ('<section class="cover"><div class="eyebrow">Political &amp; Economic Thought · Final exam 2027</div>'
         '<h1>Exam Source Index</h1>'
         '<p class="lede">Who thought what, on which topic, and exactly where you can quote it from.</p>'
         '<div class="navgrid">' + ''.join(f'<a class="navbtn" href="#{i}"><span class="nt">{html.escape(t)}</span><span class="nd">{html.escape(d)}</span></a>' for i, t, d in NAV) + '</div>'
         f'<p class="small">{len(CARDS)} thought cards · {len(thinkers)} thinkers · {len(SOURCES)} sources · every page has a path at the top and a Back button</p></section>')
doc = f'<!doctype html><html><head><meta charset="utf-8"><title>PET — Exam Source Index</title><style>{css}</style></head><body>{cover}{"".join(page(i) for i in order())}</body></html>'
EMOJI = re.compile('[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200D\u20E3]')
doc = re.sub(r'(>)\s+', r'\1', EMOJI.sub('', doc).replace('  ', ' ')) if False else EMOJI.sub('', doc)
hp = os.path.join(HERE, '_index.html'); open(hp, 'w').write(doc)
pdf = os.path.join(HERE, 'Exam-Source-Index.pdf')
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--allow-file-access-from-files',
                f'--print-to-pdf={pdf}', 'file://' + hp], check=True, stderr=subprocess.DEVNULL)
if not os.environ.get('KEEP_HTML'): os.remove(hp)
# shrink + linearize ("fast web view") so browsers show page 1 before the whole file has downloaded
import shutil
if shutil.which('qpdf'):
    tmp = pdf + '.lin'
    subprocess.run(['qpdf', '--linearize', '--object-streams=generate', '--compress-streams=y', '--recompress-flate',
                    '--compression-level=9', pdf, tmp], check=True)
    os.replace(tmp, pdf)
dead = sorted({x for x in re.findall(r'class="[^"]*dead[^"]*">([^<]*)<', doc)})
print(f'wrote {pdf} ({os.path.getsize(pdf)//1024} KB) — {len(CARDS)} cards, {len(thinkers)} thinkers, {len(SOURCES)} sources, {len(PAGES)} pages; dead links: {len(dead)}')
if dead: print('  dead:', dead[:30])
