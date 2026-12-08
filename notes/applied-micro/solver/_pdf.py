"""Render solver.json as a clickable PDF (one page per node, internal links).
Run after _build.py:  python3 notes/applied-micro/solver/_pdf.py
Writes Exam-Question-Solver.pdf next to this file."""
import json, os, re, html, subprocess, collections

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, '..', 'figures')
D = json.load(open(os.path.join(HERE, 'solver.json')))
N, START = D['nodes'], D['start']

# canonical path (BFS over choice options)
paths = {START: [START]}; q = collections.deque([START])
while q:
    i = q.popleft()
    for o in N[i].get('options') or []:
        if o['to'] in N and o['to'] not in paths:
            paths[o['to']] = paths[i] + [o['to']]; q.append(o['to'])
order = list(paths)  # BFS order = page order
order += [k for k in N if k not in paths]

def m(s):
    s = html.escape(str(s or ''))
    s = re.sub(r'\^\{([^}]*)\}', r'<sup>\1</sup>', s)
    s = re.sub(r'\^(-?[0-9A-Za-z.]+)', r'<sup>\1</sup>', s)
    s = re.sub(r'_\{([^}]*)\}', r'<sub>\1</sub>', s)
    s = re.sub(r'_([0-9A-Za-z]+)', r'<sub>\1</sub>', s)
    s = re.sub(r'⟨=\s*([^⟩]*)⟩', lambda g: '<span class="gl">(= ' + g.group(1) + ')</span>', s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![*\w])\*([^*]+)\*(?![*\w])', r'<em>\1</em>', s)
    return s

def block(s):
    out = []
    for p in str(s or '').strip().split('\n\n'):
        lines = p.split('\n')
        if len(lines) >= 2 and all(l.strip().startswith('|') for l in lines):
            rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in lines if not re.match(r'^\s*\|[\s:|-]+\|\s*$', l)]
            head, body = rows[0], rows[1:]
            t = '<table class="mx"><tr>' + ''.join(f'<th>{m(c)}</th>' for c in head) + '</tr>'
            for r in body:
                t += '<tr>' + ''.join((f'<th>{m(c)}</th>' if i == 0 else f'<td>{m(c)}</td>') for i, c in enumerate(r)) + '</tr>'
            out.append(t + '</table>')
        elif all(re.match(r'^\s*(\d+\.|-)\s', l) for l in lines):
            tag = 'ol' if re.match(r'^\s*\d+\.', lines[0]) else 'ul'
            out.append(f'<{tag}>' + ''.join('<li>' + m(re.sub(r'^\s*(\d+\.|-)\s+', '', l)) + '</li>' for l in lines) + f'</{tag}>')
        else:
            out.append('<p>' + '<br>'.join(m(l) for l in lines) + '</p>')
    return ''.join(out)

def starstr(n):
    return '★' * n + '☆' * (5 - n)

def freqline(f):
    if not f: return ''
    r, o, st = f['recent'], f['old'], f['stars']
    txt = (f'Seen in {r} of the 15 exams since 2016' if r else 'Not in a past exam yet — from the lectures') + (f' (+ {o} older)' if o else '')
    return f'<div class="freq"><span class="stars s{st}">{starstr(st)}</span> {txt}</div>'

def exline(l):
    if isinstance(l, dict):
        return f'<div class="exl"><div class="sym">{m(l["s"])}</div><div class="num">{m(l["n"])}</div></div>'
    return f'<div class="exl"><div class="num">{m(l)}</div></div>'

def examples_of(t):
    n = N[t]
    if n['type'] == 'choice': return [o['label'] for o in n['options']]
    return list(n.get('spot') or [])[:3]

def crumbs(i):
    p = paths.get(i, [START, i])
    parts = []
    for j in p[:-1]:
        parts.append(f'<a href="#{j}">{m(N[j].get("short") or N[j]["title"])}</a>')
    parts.append(f'<span>{m(N[i].get("short") or N[i]["title"])}</span>')
    up = p[-2] if len(p) > 1 else None
    home = f'<a class="home" href="#{up}">← Back</a>' if up else ''
    return '<div class="crumbs"><span>' + ' › '.join(parts) + '</span>' + home + '</div>'

def page(i):
    n = N[i]; h = [f'<section class="page" id="{i}">', crumbs(i)]
    if n['type'] == 'choice':
        h.append(f'<h1 class="q">{m(n["title"])}</h1>')
        if n.get('help'): h.append(f'<div class="help">{block(n["help"])}</div>')
        for o in n['options']:
            stars = f' <span class="stars s{o["stars"]}">{starstr(o["stars"])}</span>' if o.get('stars') is not None else ''
            h.append(f'<div class="opt"><div class="top"><a class="lab" href="#{o["to"]}">{m(o["label"])} <span class="arr">→</span></a>{stars}</div>'
                     + (f'<p class="note">⚠️ {m(o["note"])}</p>' if o.get("note") else '')
                     + (f'<p class="desc">{m(o.get("cue"))}</p>' if o.get("cue") else '')
                     + '</div>')
    else:
        if n.get('tag'): h.append(f'<div class="tag">{m(n["tag"])}</div>')
        h.append(f'<h1>{m(n["title"])}</h1>')
        h.append(freqline(n.get('freq')))
        if n.get('note'): h.append(f'<div class="note">⚠️ {m(n["note"])}</div>')
        if n.get('spot'): h.append('<div class="box spot"><div class="bl">How you spot it</div><ul>' + ''.join(f'<li>{m(x)}</li>' for x in n['spot']) + '</ul></div>')
        if n.get('goal'): h.append(f'<div class="box goal"><div class="bl">What you are looking for</div><p>{m(n["goal"])}</p></div>')
        if n.get('symbols'):
            h.append('<div class="box syms"><div class="bl">🔣 Symbols on this page</div><div class="symgrid">' +
                     ''.join(f'<div class="sy"><b>{m(x["s"])}</b> = {m(x["m"])}</div>' for x in n['symbols']) + '</div></div>')
        if n.get('figBefore') and os.path.exists(os.path.join(HERE, 'fig', n['figBefore'])):
            h.append(f'<figure><img src="file://{os.path.join(HERE, "fig", n["figBefore"])}">' + (f'<figcaption>{m(n.get("figBeforeCaption"))}</figcaption>' if n.get('figBeforeCaption') else '') + '</figure>')
        if n.get('steps'):
            st = ''.join(f'<li><div class="st">{m(s["t"])}</div>' + (('<div class="mt">' + ''.join(f'<div>{m(l)}</div>' for l in s['m']) + '</div>') if s.get('m') else '')
                         + ''.join(f'<a class="forgot" href="#{t["to"]}">↪ {m(t["q"])} <b>Click here</b></a>' for t in s.get('tools', [])) + '</li>' for s in n['steps'])
            h.append(f'<div class="box steps"><div class="bl">Steps</div><ol>{st}</ol></div>')
        if n.get('write'):
            h.append(f'<div class="box write"><div class="bl">✍️ Answer you can write</div>{block(n["write"])}</div>')
        if n.get('traps'): h.append('<div class="box trap"><div class="bl">Watch out</div><ul>' + ''.join(f'<li>{m(x)}</li>' for x in n['traps']) + '</ul></div>')
        figp = next((q for q in [os.path.join(HERE, 'fig', n.get('fig') or ''), os.path.join(FIG, n.get('fig') or '')] if n.get('fig') and os.path.exists(q)), None)
        if figp:
            h.append(f'<figure><img src="file://{os.path.abspath(figp)}">' + (f'<figcaption>{m(n.get("figCaption"))}</figcaption>' if n.get('figCaption') else '') + '</figure>')
        for e in n.get('examples') or []:
            ga = ((f'<div class="given"><span class="gl2">📥 Given</span>{block(e["given"])}</div>' if e.get('given') else '') +
                  (f'<div class="asked"><span class="gl2">❓ Asked</span>{block(e["asked"])}</div>' if e.get('asked') else ''))
            h.append('<div class="box ex"><div class="src">' + m(e.get('src')) + '</div>' + (ga or block(e.get('q'))) +
                     (('<div class="mt">' + ''.join(exline(l) for l in e.get('lines')) + '</div>') if e.get('lines') else '') +
                     (f'<div class="after"><div class="al">{m(e.get("afterLabel") or "New matrix")}</div>{block(e["after"])}</div>' if e.get('after') else '') +
                     ((f'<div class="ans">✓ {m(e["ans"])}</div>' if '\n' not in e['ans'] else f'<div class="ans">✓ Answer{block(e["ans"])}</div>') if e.get('ans') else '') + '</div>')
        if n.get('next'): h.append('<div class="related">Related: ' + ' · '.join(f'<a href="#{x["to"]}">{m(x["label"])} →</a>' for x in n['next'] if x['to'] in N) + '</div>')
    h.append('</section>'); return ''.join(h)

# index page (A–Z by topic) — Cmd+F friendly
groups = collections.OrderedDict()
for i in order:
    if N[i]['type'] == 'recipe': groups.setdefault(N[i].get('tag') or 'Other', []).append(i)
idx = ['<section class="page" id="index"><div class="crumbs"><span></span><a class="home" href="#start">← Back</a></div><h1 class="q">All question types (A–Z list)</h1>',
       '<p class="help">Click any line to jump to it. Or Cmd+F a word from the exam question.</p>']
for g, ids in groups.items():
    idx.append(f'<h2>{m(g)}</h2><div class="idx">' + ''.join(f'<a href="#{i}"><b>{m(N[i]["title"])}</b> {(chr(32) + starstr(N[i]["freq"]["stars"])) if N[i].get("freq") else ""}<span>{" · ".join(m(x) for x in N[i].get("spot") or [])}</span></a>' for i in ids) + '</div>')
idx.append('</section>')

cover = ('<section class="cover"><h1>Applied Micro<br>Exam Question Solver</h1>'
         '<p>Start at <b>"What is the question about?"</b>, click the option that matches your exam question, and follow the links until you reach the recipe.</p>'
         '<p class="big"><a href="#start">→ Start</a> &nbsp;&nbsp; <a href="#index">☰ All question types</a></p>'
         '<p class="small">Every page has a path at the top — click it to go back.</p></section>')

css = '''
@page { size: A4; margin: 16mm 15mm; }
body { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; color:#1a1a1a; font-size: 14.5pt; line-height: 1.5; }
a { color:#1f4e79; text-decoration:none; }
.page, .cover { page-break-before: always; }
#start { page-break-before: avoid; }
.cover { text-align:center; padding-top: 70mm; page-break-before: avoid; }
.cover h1 { font-family: Georgia, serif; font-size: 34pt; color:#1f4e79; line-height:1.2; }
.cover p { font-size: 15pt; max-width: 150mm; margin: 14px auto; }
.cover .big { font-size: 20pt; font-weight:700; margin-top: 30px; } .cover .small { color:#5b6572; font-size:12pt; }
.crumbs { font-size: 11pt; color:#5b6572; border-bottom: 1px solid #dfe4ea; padding-bottom: 6px; margin-bottom: 14px; }
.crumbs { display:flex; justify-content:space-between; align-items:center; gap: 12px; }
.crumbs a { font-weight: 600; }
.bottomback { text-align: right; margin-top: 14px; page-break-before: avoid; }
.home { flex: 0 0 auto; background:#1f4e79; color:#fff; border-radius: 8px; padding: 5px 12px; font-size: 11.5pt; }
h1 { font-family: Georgia, serif; font-size: 22pt; margin: 6px 0 14px; line-height: 1.2; }
h1.q { color:#1f4e79; font-size: 27pt; margin-bottom: 18px; }
h2 { font-family: Georgia, serif; color:#1f4e79; font-size: 16pt; margin: 18px 0 6px; }
.help { color:#5b6572; } .help p { margin: 0 0 8px; }
.opt { display:block; border: 2.5px solid #c9d3df; border-radius: 14px; padding: 14px 20px 12px; margin: 0 0 14px; background:#fbfcfe; page-break-inside: avoid; color:#1a1a1a; }
.opt .lab { display:block; font-weight: 700; color:#1f4e79; font-size: 18pt; line-height:1.25; }
.opt .exs { margin: 6px 0 0; padding-left: 20px; columns: 2; column-gap: 24px; font-size: 12.5pt; color:#3d4651; } .opt .exs li { margin: 0 0 3px; break-inside: avoid; }
.opt .arr { font-size: 18pt; color:#2c6aa8; }
.tag { display:inline-block; background:#eaf1f8; color:#1f4e79; font-weight:700; font-size:10pt; letter-spacing:.5px; text-transform:uppercase; padding: 2px 10px; border-radius: 12px; }
.box { border: 1px solid #dfe4ea; border-left: 5px solid #c9d3df; border-radius: 8px; padding: 8px 14px; margin: 0 0 12px; page-break-inside: avoid; }
.bl { font-size: 10pt; font-weight: 800; letter-spacing:.5px; text-transform: uppercase; color:#5b6572; margin-bottom: 4px; }
.box ul, .box ol { margin: 0; padding-left: 22px; } .box li { margin: 0 0 6px; } .box p { margin: 0; }
.spot { border-left-color:#38a169; } .goal { border-left-color:#2c6aa8; font-weight:600; } .trap { border-left-color:#e08a1e; background:#fffaf3; }
.steps { border-left-color:#1f4e79; } .steps li { margin-bottom: 9px; }
.mt { font-family: Georgia, serif; background:#f5f8fc; border-radius: 6px; padding: 6px 12px; margin-top: 5px; font-size: 14pt; }
.ex { border-left-color:#a35200; } .src { font-size:10pt; font-weight:700; color:#a35200; margin-bottom: 4px; }
.ex p { font-family: Georgia, serif; margin: 0 0 4px; }
.ans { margin-top: 6px; font-weight: 400; color:#176a38; background:#effaf3; border-radius: 6px; padding: 5px 10px; }
table.mx { border-collapse: collapse; margin: 4px 0 6px; font-family: Georgia, serif; }
table.mx th, table.mx td { border: 1.2px solid #c9d3df; padding: 3px 12px; text-align:center; } table.mx th { background:#eaf1f8; color:#1f4e79; }
figure { text-align:center; margin: 6px 0 12px; page-break-inside: avoid; } figure img { max-width: 100%; max-height: 95mm; }
figcaption { font-size: 11pt; color:#5b6572; }
.related { font-size: 12pt; margin-top: 8px; }
.idx a { display:block; padding: 4px 0; border-bottom: 1px dotted #dfe4ea; page-break-inside: avoid; color:#1a1a1a; }
.idx b { color:#1f4e79; font-size: 13pt; } .idx span { display:block; font-size: 10.5pt; color:#5b6572; }
#start h1.q { font-size: 20pt; margin: 0 0 4px; } #start .help { font-size: 11pt; margin-bottom: 4px; }
#start .crumbs { margin-bottom: 4px; } #start .opt { padding: 4px 12px 3px; margin: 0 0 5px; border-width: 2px; } #start .lab { font-size: 13.5pt; } #start .note { font-size: 10pt; margin: 0; } #start .exs { font-size: 10pt; margin-top: 1px; line-height: 1.3; } #start .exs li { margin: 0; }
.opt .desc { margin: 4px 0 2px; font-size: 13pt; color:#3d4651; line-height: 1.4; } #start .desc { font-size: 10.5pt; margin: 0; line-height: 1.25; }
.exl { margin: 0 0 7px; page-break-inside: avoid; } .exl:last-child { margin-bottom: 0; }
.sym { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; font-size: 11pt; color:#2c6aa8; font-weight: 600; }
.num { font-size: 14pt; }
.write { border-left-color:#2f9e5b; background:#f4fbf6; } .write p { margin: 0 0 8px; } .write ol, .write ul { margin: 0 0 8px; padding-left: 24px; } .write li { margin: 0 0 6px; }
.write table.mx { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; font-size: 11.5pt; } .write table.mx td, .write table.mx th { text-align: left; padding: 4px 8px; }
em { color:#5b6572; }
.gl { font-weight: normal; font-style: normal; color:#7a8591; font-size: .82em; }
.freq { font-size: 11.5pt; color:#5b6572; margin: -6px 0 12px; } .stars { color:#e0a800; letter-spacing: 1px; font-size: 13pt; } .stars.s0 { color:#c9d3df; }
.opt .top { display:flex; justify-content:space-between; align-items:baseline; gap: 12px; } .opt .stars { flex: 0 0 auto; font-size: 13pt; }
.note { color:#b4541a; font-weight: 600; font-size: 11.5pt; margin: -6px 0 12px; } .opt .note { margin: 2px 0 0; font-size: 11pt; }
.forgot { display:block; font-size: 10.5pt; color:#2c6aa8; margin-top: 4px; } .forgot b { text-decoration: underline; }
.help table.mx { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; font-size: 10.5pt; margin: 4px 0 8px; } .help table.mx td, .help table.mx th { text-align: left; padding: 3px 8px; } .help p { font-size: 12pt; }
.after { margin-top: 8px; } .after .al { font-size: 10.5pt; font-weight: 700; color:#2c6aa8; margin-bottom: 2px; } .after table.mx td strong { color:#176a38; }
.given, .asked { margin: 4px 0 6px; } .gl2 { display:block; font-size: 10.5pt; font-weight: 800; color:#5b6572; letter-spacing:.3px; text-transform: uppercase; } .asked { background:#fff8e6; border-radius: 6px; padding: 4px 10px; } .asked p, .given p { margin: 0 0 3px; }
.syms { border-left-color:#7a3db8; } .symgrid { columns: 2; column-gap: 18px; font-size: 10.5pt; line-height: 1.35; } .sy { break-inside: avoid; margin: 0 0 3px; } .sy b { font-family: Georgia, serif; font-size: 11.5pt; }
sup, sub { font-size: .7em; } code { font-size: .9em; }
'''
doc = f'<!doctype html><html><head><meta charset="utf-8"><title>Applied Micro — Exam Question Solver</title><style>{css}</style></head><body>{"".join(page(i) for i in order)}{"".join(idx)}</body></html>'
hp = os.path.join(HERE, '_solver.html'); open(hp, 'w').write(doc)
pdf = os.path.join(HERE, 'Exam-Question-Solver.pdf')
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                '--allow-file-access-from-files', f'--print-to-pdf={pdf}', 'file://' + hp], check=True, stderr=subprocess.DEVNULL)
os.remove(hp)
print('wrote', pdf, os.path.getsize(pdf) // 1024, 'KB')
