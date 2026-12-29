// Study Notes — tiny hash-routed single-page app over manifest.json.
// Routes:  #/                      -> subject grid
//          #/<subject>             -> subject reader (first doc previewed)
//          #/<subject>/<partSlug>  -> subject reader with that part previewed
//          #/<subject>/full        -> subject reader with the full doc previewed

const app = document.getElementById('app');
let DATA = null;

const esc = (s) => String(s).replace(/[&<>"']/g, (c) => (
  { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]
));

// Minimal inline markdown for card text: **bold**, *italic*, `code`.
function mdInline(s) {
  return esc(s)
    .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
    .replace(/\*([^*]+)\*/g, '<em>$1</em>')
    .replace(/`([^`]+)`/g, '<code>$1</code>');
}
// Render a GitHub-style markdown table (block of |-delimited lines) to HTML.
function mdTable(block) {
  const rows = block.split('\n').filter((l) => l.trim());
  const cells = (line) => line.replace(/^\s*\|/, '').replace(/\|\s*$/, '').split('|').map((c) => c.trim());
  const head = cells(rows[0]);
  const body = rows.slice(2).map(cells); // rows[1] is the |---|---| separator
  const th = head.map((c) => `<th>${mdInline(c)}</th>`).join('');
  const tr = body.map((r) => `<tr>${r.map((c) => `<td>${mdInline(c)}</td>`).join('')}</tr>`).join('');
  return `<table class="fc-table"><thead><tr>${th}</tr></thead><tbody>${tr}</tbody></table>`;
}
// Block-level: blank lines -> blocks; a table block -> <table>, else <p> with <br>.
function mdBlock(s) {
  return String(s).split(/\n\n+/).map((p) => {
    const lines = p.split('\n');
    const isTable = lines.length >= 2 && lines[0].includes('|') && /^\s*\|?[\s:|-]*-[\s:|-]*\|?\s*$/.test(lines[1]);
    return isTable ? mdTable(p) : `<p>${mdInline(p).replace(/\n/g, '<br>')}</p>`;
  }).join('');
}
const fmtSize = (kb) => (kb >= 1024 ? (kb / 1024).toFixed(1) + ' MB' : kb + ' KB');
const fileIcon = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/></svg>';
const dlIcon = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="M7 10l5 5 5-5"/><path d="M12 15V3"/></svg>';

// Per-section icons: each "<div class='part' id='part-N'>" banner in a master doc
// tags its lectures with that section, so each part shows a distinct icon in the list.
const svgWrap = (inner) => `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${inner}</svg>`;
const sectionIcons = {
  'part-1': svgWrap('<path d="M3 21h18"/><path d="M12 3l8 5H4z"/><path d="M5 21V10"/><path d="M9.5 21V10"/><path d="M14.5 21V10"/><path d="M19 21V10"/>'),   // institutions (bank/columns)
  'part-2': svgWrap('<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>'),  // IR (globe)
  'part-3': svgWrap('<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><line x1="4" y1="22" x2="4" y2="15"/>'),   // EU (flag)
  'part-4': svgWrap('<path d="M14.7 6.3a4 4 0 0 0 5 5l-7.9 7.9a2.1 2.1 0 1 1-3-3z"/><circle cx="17" cy="7" r="1.5"/>'),   // Tools (wrench)
};

async function boot() {
  try {
    const res = await fetch('manifest.json', { cache: 'no-cache' });
    DATA = await res.json();
  } catch (e) {
    app.innerHTML = '<div class="loading">Could not load notes manifest.</div>';
    return;
  }
  window.addEventListener('hashchange', route);
  route();
}

function parseHash() {
  const raw = location.hash.replace(/^#\/?/, '');
  return raw.split('/').filter(Boolean).map(decodeURIComponent);
}

function route() {
  const seg = parseHash();
  const subjectSlug = seg[0];
  if (!subjectSlug) return renderHome();
  const subject = DATA.subjects.find((s) => s.slug === subjectSlug);
  if (!subject) return renderHome();
  if (seg[1] === 'cards') {
    const part = docList(subject).find((d) => d.slug === seg[2]);
    if (part && part.flashcards) { renderFlashcards(subject, part); return; }
    // fall through to reader if no deck for that slug
    renderSubject(subject, seg[2]);
    window.scrollTo(0, 0);
    return;
  }
  if (seg[1] === 'map') {
    const map = (subject.maps || []).find((m) => m.slug === seg[2]);
    if (map) { renderMap(subject, map); return; }
    renderSubject(subject);
    window.scrollTo(0, 0);
    return;
  }
  if (seg[1] === 'solve' && subject.solver) {
    renderSolver(subject, seg.slice(2));
    return;
  }
  if (seg[1] === 'quiz') {
    const part = (subject.parts || []).find((p) => p.slug === seg[2] && p.exercises);
    const bank = (subject.exerciseBanks || []).find((b) => b.slug === seg[2]);
    const quiz = part ? { ...part.exercises, title: part.title, slug: part.slug } : bank;
    if (quiz) { renderQuiz(subject, quiz); return; }
    renderSubject(subject);
    window.scrollTo(0, 0);
    return;
  }
  renderSubject(subject, seg[1]);
  window.scrollTo(0, 0);
}

function renderHome() {
  const cards = DATA.subjects.map((s) => {
    const parts = s.parts.length;
    const meta = `${parts} ${parts === 1 ? 'lecture' : 'lectures'}${s.full ? ' · full notes' : ''}`;
    return `
      <a class="subject-card" href="#/${encodeURIComponent(s.slug)}">
        <span class="sc-accent"></span>
        <h2>${esc(s.name)}</h2>
        ${s.note ? `<span class="badge">${esc(s.note)}</span>` : ''}
        ${s.hasFlashcards ? '<span class="badge badge-cards">◧ Flashcards</span>' : ''}
        ${s.solver ? '<span class="badge badge-solver">➜ Exam solver</span>' : ''}
        ${s.hasExercises ? '<span class="badge badge-quiz">✎ Exercises</span>' : ''}
        ${s.maps && s.maps.length ? '<span class="badge badge-map">◉ Concept maps</span>' : ''}
        <div class="sc-meta">${esc(meta)}</div>
      </a>`;
  }).join('');

  app.innerHTML = `
    <section class="hero">
      <h1>Study Notes</h1>
      <p>Exam-ready notes compiled from course readings and lectures. Pick a subject to preview
         or download the full document — or just the lecture you need.</p>
    </section>
    <section class="subject-grid">${cards}</section>`;
}

function docList(subject) {
  const docs = [];
  (subject.videos || []).forEach((v) => docs.push({ ...v, full: false, video: true, label: 'Video' }));
  if (subject.solver && subject.solver.doc) docs.push({ ...subject.solver.doc, full: false, solverDoc: true, label: 'Exam solver' });
  if (subject.full) docs.push({ ...subject.full, slug: 'full', full: true, label: 'Full document' });
  subject.parts.forEach((p) => docs.push({ ...p, full: false, label: 'Lecture' }));
  (subject.extras || []).forEach((e) => docs.push({ ...e, full: false, extra: true, label: 'Exam case bank' }));
  return docs;
}

function renderSubject(subject, partSlug) {
  const docs = docList(subject);
  const selected = docs.find((d) => d.slug === partSlug) || docs[0] || null;

  const fullItems = docs.filter((d) => d.full);
  const extraItems = docs.filter((d) => d.extra);
  const solverItems = docs.filter((d) => d.solverDoc);
  const videoItems = docs.filter((d) => d.video);
  const partItems = docs.filter((d) => !d.full && !d.extra && !d.solverDoc && !d.video);

  const itemHtml = (d) => `
    <button class="doc-item ${d.full ? 'full' : ''} ${d.solverDoc ? 'solver-item' : ''} ${selected && d.slug === selected.slug ? 'active' : ''}"
            data-slug="${esc(d.slug)}">
      <span class="doc-icon${d.solverDoc ? ' solver-icon' : ''}">${d.video ? '▶' : d.solverDoc ? '➜' : ((d.section && sectionIcons[d.section]) || fileIcon)}</span>
      <span class="doc-text">
        <span class="doc-title">${esc(d.full ? subject.name + ' — Full notes' : d.title)}</span>
        <span class="doc-sub">${fmtSize(d.sizeKB)} · ${d.video ? `video · ${(d.chapters || []).length} chapters` : 'PDF'}${d.solverDoc ? ' · clickable links · bring to the exam' : ''}${d.flashcards ? ` · ◧ ${d.flashcards.count} cards` : ''}${d.exercises ? ` · ✎ ${d.exercises.count} exercises` : ''}</span>
      </span>
    </button>`;

  const maps = subject.maps || [];
  const mapHtml = (m) => `
    <a class="doc-item map-item" href="#/${encodeURIComponent(subject.slug)}/map/${encodeURIComponent(m.slug)}">
      <span class="doc-icon map-icon">◉</span>
      <span class="doc-text">
        <span class="doc-title">${esc(m.title)}</span>
        <span class="doc-sub">${esc(m.part || 'Concept map')} · interactive</span>
      </span>
    </a>`;

  const banks = subject.exerciseBanks || [];
  const bankHtml = (b) => `
    <a class="doc-item quiz-item" href="#/${encodeURIComponent(subject.slug)}/quiz/${encodeURIComponent(b.slug)}">
      <span class="doc-icon quiz-icon">✎</span>
      <span class="doc-text">
        <span class="doc-title">${esc(b.title)}</span>
        <span class="doc-sub">${b.count} questions · interactive · answers revealed as you go</span>
      </span>
    </a>`;

  const solverHtml = subject.solver ? `
    ${solverItems.map(itemHtml).join('')}
    <a class="doc-item solver-item solver-web" href="#/${encodeURIComponent(subject.slug)}/solve">
      <span class="doc-icon solver-icon">➜</span>
      <span class="doc-text">
        <span class="doc-title">Web version (same content)</span>
        <span class="doc-sub">${subject.solver.count} question types · click-through in the browser</span>
      </span>
    </a>` : '';

  const listHtml = `
    <div class="doc-list">
      ${videoItems.length ? `<div class="doc-group-label">Topic videos</div>${videoItems.map(itemHtml).join('')}` : ''}
      ${solverHtml ? `<div class="doc-group-label">Exam question solver</div>${solverHtml}` : ''}
      ${maps.length ? `<div class="doc-group-label">Concept maps</div>${maps.map(mapHtml).join('')}` : ''}
      ${banks.length ? `<div class="doc-group-label">Assignment bank</div>${banks.map(bankHtml).join('')}` : ''}
      ${fullItems.length ? `<div class="doc-group-label">Complete notes</div>${fullItems.map(itemHtml).join('')}` : ''}
      ${extraItems.length ? `<div class="doc-group-label">Exam case bank</div>${extraItems.map(itemHtml).join('')}` : ''}
      ${partItems.length ? `<div class="doc-group-label">By lecture</div>${partItems.map(itemHtml).join('')}` : ''}
    </div>`;

  const previewHtml = selected && selected.video ? `
    <div class="preview-bar">
      <span class="pv-title">${esc(selected.title)}</span>
      <a class="btn" href="${esc(selected.mp4)}" download>${dlIcon} Download</a>
    </div>
    <div class="video-wrap">
      <video class="video-player" controls preload="metadata" src="${esc(selected.mp4)}"></video>
      ${(selected.chapters || []).length ? `<div class="chapters"><div class="doc-group-label">Chapters</div>${selected.chapters.map((c) => `<button class="chap" data-t="${c.t}"><span class="chap-at">${esc(c.at)}</span> ${esc(c.label)}</button>`).join('')}</div>` : ''}
    </div>
  ` : selected ? `
    <div class="preview-bar">
      <span class="pv-title">${esc(selected.full ? subject.name + ' — Full notes' : selected.title)}</span>
      ${selected.exercises ? `<a class="btn btn-quiz" href="#/${encodeURIComponent(subject.slug)}/quiz/${encodeURIComponent(selected.slug)}">✎ Do ${selected.exercises.count} exercises</a>` : ''}
      ${selected.flashcards ? `<a class="btn btn-cards" href="#/${encodeURIComponent(subject.slug)}/cards/${encodeURIComponent(selected.slug)}">◧ Study ${selected.flashcards.count} flashcards</a>` : ''}
      <a class="btn" href="${esc(selected.pdf)}" download>${dlIcon} Download</a>
    </div>
    <iframe class="preview-frame" title="PDF preview" src="${esc(selected.pdf)}#view=Fit&zoom=page-fit"></iframe>
  ` : `<div class="preview-empty">No documents available yet for this subject.</div>`;

  app.innerHTML = `
    <div class="reader">
      <div class="reader-left">
        <a class="backbtn" href="#/">← Back to subjects</a>
        <div class="crumbs"><a href="#/">Subjects</a> &nbsp;›&nbsp; ${esc(subject.name)}</div>
        <div class="subject-head"><h1>${esc(subject.name)}</h1></div>
        ${listHtml}
      </div>
      <div class="preview">${previewHtml}</div>
    </div>`;

  app.querySelectorAll('.doc-item').forEach((btn) => {
    btn.addEventListener('click', () => {
      location.hash = `#/${encodeURIComponent(subject.slug)}/${encodeURIComponent(btn.dataset.slug)}`;
    });
  });
  const vid = app.querySelector('.video-player');
  app.querySelectorAll('.chap').forEach((b) => b.addEventListener('click', () => { if (vid) { vid.currentTime = Number(b.dataset.t); vid.play(); } }));
}

// ---- exercises / quiz (interactive assignment bank) -------------------------
let QUIZ = null;

// Math-aware inline renderer: superscripts (x^{0.5}, Y^2), subscripts (p_x, Q_1),
// **bold**, `code`. Escapes HTML first, then injects <sup>/<sub> tags.
function mathInline(s) {
  s = esc(String(s == null ? '' : s));
  s = s.replace(/\^\{([^}]*)\}/g, '<sup>$1</sup>').replace(/\^(-?[0-9A-Za-z.]+)/g, '<sup>$1</sup>');
  s = s.replace(/_\{([^}]*)\}/g, '<sub>$1</sub>').replace(/_([0-9A-Za-z]+)/g, '<sub>$1</sub>');
  s = s.replace(/`([^`]+)`/g, '<code>$1</code>');
  s = s.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
  s = s.replace(/⟨=\s*([^⟩]*)⟩/g, '<span class="gl">(= $1)</span>');
  return s;
}
function mathBlock(s) {
  return String(s == null ? '' : s).trim().split(/\n{2,}/)
    .map((p) => `<p>${mathInline(p).replace(/\n/g, '<br>')}</p>`).join('');
}

async function renderQuiz(subject, quizRef) {
  app.innerHTML = '<div class="loading">Loading exercises…</div>';
  let data;
  try {
    const res = await fetch(quizRef.json, { cache: 'no-cache' });
    data = await res.json();
  } catch (e) {
    app.innerHTML = `<div class="loading">Could not load exercises. <a href="#/${esc(subject.slug)}">Back</a></div>`;
    return;
  }
  const questions = shuffleOpts(Array.isArray(data.questions) ? data.questions : []);
  QUIZ = { subject, ref: quizRef, data, questions, pos: 0, picked: null, revealed: false, score: 0, done: new Set() };
  drawQuiz();
}

// Shuffle each question's answer options (so the correct one isn't always first).
function shuffleOpts(qs) {
  return qs.map((qq) => {
    const o = [...(qq.options || [])];
    for (let i = o.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [o[i], o[j]] = [o[j], o[i]]; }
    return { ...qq, options: o };
  });
}

function pickQuizOption(i) {
  if (!QUIZ || QUIZ.revealed) return;
  QUIZ.picked = i; QUIZ.revealed = true;
  const q = QUIZ.questions[QUIZ.pos];
  if (q.options[i] && q.options[i].correct && !QUIZ.done.has(QUIZ.pos)) QUIZ.score++;
  QUIZ.done.add(QUIZ.pos);
  drawQuiz();
}
function nextQuizQ() { if (QUIZ && QUIZ.pos < QUIZ.questions.length) { QUIZ.pos++; QUIZ.picked = null; QUIZ.revealed = false; drawQuiz(); window.scrollTo(0, 0); } }
function prevQuizQ() { if (QUIZ && QUIZ.pos > 0) { QUIZ.pos--; QUIZ.picked = null; QUIZ.revealed = false; drawQuiz(); window.scrollTo(0, 0); } }
function restartQuiz() { if (!QUIZ) return; QUIZ.questions = shuffleOpts(QUIZ.questions); QUIZ.pos = 0; QUIZ.picked = null; QUIZ.revealed = false; QUIZ.score = 0; QUIZ.done = new Set(); drawQuiz(); window.scrollTo(0, 0); }

function drawQuiz() {
  const { subject, ref, data, questions } = QUIZ;
  const total = questions.length;
  const backHref = `#/${esc(subject.slug)}`;
  const header = `
    <div class="fc-head">
      <a class="backbtn" href="${backHref}">← Back</a>
      <div class="crumbs"><a href="#/">Subjects</a> &nbsp;›&nbsp; <a href="${backHref}">${esc(subject.name)}</a> &nbsp;›&nbsp; <span>Exercises</span></div>
      <h1 class="fc-title">${esc(data.title || ref.title || 'Exercises')}</h1>
      ${data.intro ? `<div class="fc-sub">${mathInline(data.intro)}</div>` : ''}
    </div>`;

  let body;
  if (QUIZ.pos >= total) {
    const pct = total ? Math.round((QUIZ.score / total) * 100) : 0;
    body = `
      <div class="fc-done">
        <div class="fc-done-mark">${pct >= 70 ? '✓' : '✎'}</div>
        <h2>Finished — ${QUIZ.score} / ${total} correct (${pct}%)</h2>
        <div class="fc-done-actions">
          <button class="btn" id="qz-restart">↻ Restart</button>
          <a class="btn btn-ghost" href="${backHref}">Back to notes</a>
        </div>
      </div>`;
  } else {
    const q = questions[QUIZ.pos];
    const topics = (data.topics) || {};
    const tl = q.topic ? (topics[q.topic] || q.topic) : '';
    const pct = Math.round((QUIZ.pos / total) * 100);
    const opts = (q.options || []).map((o, i) => {
      let cls = 'quiz-opt';
      if (QUIZ.revealed) { if (o.correct) cls += ' correct'; else if (i === QUIZ.picked) cls += ' wrong'; else cls += ' dim'; }
      const mark = QUIZ.revealed
        ? (o.correct ? '<span class="quiz-mark ok">✓</span>' : (i === QUIZ.picked ? '<span class="quiz-mark no">✗</span>' : '<span class="quiz-mark"></span>'))
        : '<span class="quiz-mark"></span>';
      return `<button class="${cls}" data-opt="${i}" ${QUIZ.revealed ? 'disabled' : ''}>${mark}<span class="quiz-opt-text">${mathInline(o.text)}</span></button>`;
    }).join('');
    body = `
      <div class="fc-progress"><div class="fc-progress-bar" style="width:${pct}%"></div></div>
      <div class="fc-count">Question ${QUIZ.pos + 1} / ${total} &nbsp;·&nbsp; ${QUIZ.score} correct${tl ? ` &nbsp;·&nbsp; <span class="quiz-topic">${esc(tl)}</span>` : ''}</div>
      <div class="quiz-card">
        <div class="quiz-prompt">${mathBlock(q.prompt)}</div>
        <div class="quiz-opts">${opts}</div>
        ${QUIZ.revealed && q.explanation ? `<div class="quiz-expl"><strong>Solution.</strong> ${mathBlock(q.explanation)}</div>` : ''}
      </div>
      <div class="fc-controls">
        <button class="btn btn-ghost" id="qz-prev" ${QUIZ.pos === 0 ? 'disabled' : ''}>← Prev</button>
        ${QUIZ.revealed ? `<button class="btn btn-good" id="qz-next">${QUIZ.pos + 1 >= total ? 'Finish' : 'Next →'}</button>` : `<span class="quiz-hint">pick an answer</span>`}
        <button class="btn btn-ghost" id="qz-skip">Skip →</button>
      </div>`;
  }
  app.innerHTML = `<div class="flashcards quizpage">${header}${body}</div>`;
  const on = (id, fn) => { const el = document.getElementById(id); if (el) el.addEventListener('click', fn); };
  app.querySelectorAll('.quiz-opt').forEach((b) => b.addEventListener('click', () => pickQuizOption(Number(b.dataset.opt))));
  on('qz-next', nextQuizQ); on('qz-skip', nextQuizQ); on('qz-prev', prevQuizQ); on('qz-restart', restartQuiz);
}

// ---- exam-question solver (click-through decision tree) ---------------------
// Route: #/<subject>/solve/<id>/<id>/...  — the path of node ids is the breadcrumb.
// Node types: "choice" (a question with option cards) and "recipe" (how to solve).
const SOLVER_CACHE = {};

async function loadSolver(subject) {
  if (SOLVER_CACHE[subject.slug]) return SOLVER_CACHE[subject.slug];
  const res = await fetch(subject.solver.json, { cache: 'no-cache' });
  const data = await res.json();
  // canonical path to every node (BFS from start) for cross-links
  const paths = { [data.start]: [data.start] };
  const queue = [data.start];
  while (queue.length) {
    const id = queue.shift();
    const n = data.nodes[id];
    (n && n.options || []).forEach((o) => {
      if (data.nodes[o.to] && !paths[o.to]) { paths[o.to] = [...paths[id], o.to]; queue.push(o.to); }
    });
  }
  data._paths = paths;
  data._base = subject.solver.json.replace(/solver\.json$/, '');
  SOLVER_CACHE[subject.slug] = data;
  return data;
}

// Solver text block: paragraphs with math, plus |-tables (payoff matrices).
function svBlock(s) {
  return String(s == null ? '' : s).trim().split(/\n{2,}/).map((p) => {
    const lines = p.split('\n');
    if (lines.length >= 2 && lines.every((l) => l.trim().startsWith('|'))) {
      const rows = lines.filter((l) => !/^\s*\|[\s:|-]+\|\s*$/.test(l))
        .map((l) => l.trim().replace(/^\||\|$/g, '').split('|').map((c) => c.trim()));
      const [head, ...body] = rows;
      return `<table class="sv-table"><thead><tr>${head.map((c) => `<th>${mathInline(c)}</th>`).join('')}</tr></thead><tbody>${
        body.map((r) => `<tr>${r.map((c, i) => i === 0 ? `<th>${mathInline(c)}</th>` : `<td>${mathInline(c)}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
    }
    if (lines.every((l) => /^\s*(\d+\.|-)\s/.test(l))) {
      const tag = /^\s*\d+\./.test(lines[0]) ? 'ol' : 'ul';
      return `<${tag}>${lines.map((l) => `<li>${mathInline(l.replace(/^\s*(\d+\.|-)\s+/, ''))}</li>`).join('')}</${tag}>`;
    }
    return `<p>${mathInline(p).replace(/\n/g, '<br>').replace(/(^|[^*\w])\*([^*]+)\*(?![*\w])/g, '$1<em>$2</em>')}</p>`;
  }).join('');
}

async function renderSolver(subject, ids) {
  app.innerHTML = '<div class="loading">Loading…</div>';
  let data;
  try { data = await loadSolver(subject); }
  catch (e) { app.innerHTML = `<div class="loading">Could not load the solver. <a href="#/${esc(subject.slug)}">Back</a></div>`; return; }
  const N = data.nodes;
  const root = `#/${encodeURIComponent(subject.slug)}/solve`;
  const href = (path) => `${root}/${path.map(encodeURIComponent).join('/')}`;
  const M = (s) => mathInline(s);

  if (ids[0] === '_all') { drawSolverIndex(subject, data, href, root); window.scrollTo(0, 0); return; }
  let path = ids.length ? ids.filter((id) => N[id]) : [data.start];
  if (!path.length || path.length !== ids.length && ids.length) path = data._paths[ids[ids.length - 1]] || [data.start];
  const id = path[path.length - 1];
  const node = N[id];

  const crumbs = path.map((pid, i) => {
    const t = esc(N[pid].short || N[pid].title);
    return i === path.length - 1 ? `<span>${t}</span>` : `<a href="${href(path.slice(0, i + 1))}">${t}</a>`;
  }).join(' <span class="sv-sep">›</span> ');
  const up = path.length > 1 ? href(path.slice(0, -1)) : `#/${encodeURIComponent(subject.slug)}`;
  const linkTo = (to) => (node.options || []).some((o) => o.to === to) ? href([...path, to]) : href(data._paths[to] || [to]);

  let body = '';
  if (node.type === 'choice') {
    const opts = (node.options || []).map((o) => {
      return `
      <div class="sv-opt">
        <div class="sv-opt-top"><a class="sv-opt-label" href="${linkTo(o.to)}">${M(o.label)} <span class="sv-opt-arrow">→</span></a>${o.stars != null ? `<span class="sv-stars s${o.stars}">${'★'.repeat(o.stars)}${'☆'.repeat(5 - o.stars)}</span>` : ''}</div>
        ${o.note ? `<p class="sv-note">⚠️ ${M(o.note)}</p>` : ''}
        ${o.cue ? `<p class="sv-opt-desc">${M(o.cue)}</p>` : ''}
      </div>`;
    }).join('');
    body = `
      <h1 class="sv-q">${M(node.title)}</h1>
      ${node.help ? `<div class="sv-help">${svBlock(node.help)}</div>` : ''}
      <div class="sv-opts">${opts}</div>
      ${id === data.start ? `<a class="sv-all" href="${root}/_all">☰ See every question type on one page (good for Cmd+F)</a>` : ''}`;
  } else {
    const box = (cls, label, inner) => inner ? `<section class="sv-box ${cls}"><div class="sv-box-label">${label}</div>${inner}</section>` : '';
    const list = (arr) => arr && arr.length ? `<ul class="sv-list">${arr.map((x) => `<li>${M(x)}</li>`).join('')}</ul>` : '';
    const steps = (node.steps || []).map((s, i) => `
      <li class="sv-step">
        <span class="sv-step-n">${i + 1}</span>
        <div class="sv-step-body">
          <div class="sv-step-t">${M(s.t)}</div>
          ${(s.m || []).length ? `<div class="sv-math">${s.m.map((l) => `<div>${M(l)}</div>`).join('')}</div>` : ''}
          ${(s.tools || []).map((t) => `<a class="sv-forgot" href="${linkTo(t.to)}">↪ ${M(t.q)} <b>Click here</b></a>`).join('')}
        </div>
      </li>`).join('');
    const ex = (node.examples || (node.example ? [node.example] : [])).map((e) => `
      <div class="sv-ex">
        <div class="sv-ex-src">${esc(e.src || 'Exam example')}</div>
        ${(e.given || e.asked) ? `${e.given ? `<div class="sv-given"><div class="sv-gl">📥 Given</div>${svBlock(e.given)}</div>` : ''}${e.asked ? `<div class="sv-asked"><div class="sv-gl">❓ Asked</div>${svBlock(e.asked)}</div>` : ''}` : `<div class="sv-ex-q">${svBlock(e.q)}</div>`}
        <details class="sv-ex-sol">
          <summary>Try it first — then click to see the solution</summary>
          ${(e.lines || []).length ? '' : ''}<div class="sv-math"${(e.lines || []).length ? '' : ' style="display:none"'}>${(e.lines || []).map((l) => (l && typeof l === 'object')
            ? `<div class="sv-exl"><div class="sv-sym">${M(l.s)}</div><div>${M(l.n)}</div></div>`
            : `<div class="sv-exl"><div>${M(l)}</div></div>`).join('')}</div>
          ${e.after ? `<div class="sv-after"><div class="sv-after-label">${M(e.afterLabel || 'New matrix')}</div>${svBlock(e.after)}</div>` : ''}
          ${e.ans ? (e.ans.includes('\n') ? `<div class="sv-ans">✅ Answer${svBlock(e.ans)}</div>` : `<div class="sv-ans">✅ ${M(e.ans)}</div>`) : ''}
        </details>
      </div>`).join('');
    const fig = node.fig ? `<figure class="sv-fig"><img src="${esc(data._base + 'fig/' + node.fig)}" alt="${esc(node.figCaption || '')}">${node.figCaption ? `<figcaption>${M(node.figCaption)}</figcaption>` : ''}</figure>` : '';
    const next = (node.next || []).filter((x) => N[x.to]).map((x) => `<a class="sv-next" href="${linkTo(x.to)}">${M(x.label)} →</a>`).join('');
    body = `
      ${node.tag ? `<div class="sv-tag">${esc(node.tag)}</div>` : ''}
      <h1 class="sv-title">${M(node.title)}</h1>
      ${node.freq ? `<div class="sv-freq"><span class="sv-stars s${node.freq.stars}">${'★'.repeat(node.freq.stars)}${'☆'.repeat(5 - node.freq.stars)}</span> ${node.freq.recent ? `Seen in ${node.freq.recent} of the 15 exams since 2016` : 'Not in a past exam yet — from the lectures'}${node.freq.old ? ` (+ ${node.freq.old} older)` : ''}</div>` : ''}
      ${node.note ? `<div class="sv-note">⚠️ ${M(node.note)}</div>` : ''}
      ${box('sv-spot', '👀 How you spot it', list(node.spot))}
      ${box('sv-goal', '🎯 What you are looking for', node.goal ? `<p>${M(node.goal)}</p>` : '')}
      ${(node.symbols || []).length ? `<section class="sv-box sv-syms"><div class="sv-box-label">🔣 Symbols on this page</div><div class="sv-symgrid">${node.symbols.map((x) => `<div><b>${M(x.s)}</b> = ${M(x.m)}</div>`).join('')}</div></section>` : ''}
      ${node.figBefore ? `<figure class="sv-fig"><img src="${esc(data._base + 'fig/' + node.figBefore)}" alt="">${node.figBeforeCaption ? `<figcaption>${M(node.figBeforeCaption)}</figcaption>` : ''}</figure>` : ''}
      ${steps ? `<section class="sv-box sv-steps-box"><div class="sv-box-label">🪜 Steps</div><ol class="sv-steps">${steps}</ol></section>` : ''}
      ${fig}
      ${node.write ? `<section class="sv-box sv-write"><div class="sv-box-label">✍️ Answer you can write</div>${svBlock(node.write)}</section>` : ''}
      ${box('sv-trap', '⚠️ Watch out', list(node.traps))}
      ${ex ? `<section class="sv-box sv-ex-box"><div class="sv-box-label">📝 From past exams</div>${ex}</section>` : ''}
      ${next ? `<section class="sv-box sv-next-box"><div class="sv-box-label">🔗 Related</div><div class="sv-nexts">${next}</div></section>` : ''}`;
  }

  app.innerHTML = `
    <div class="solver">
      <div class="sv-head">
        <a class="sv-home" href="${up}">← Back</a>
        <div class="crumbs"><a href="#/${encodeURIComponent(subject.slug)}">${esc(subject.name)}</a> <span class="sv-sep">›</span> ${crumbs}</div>
      </div>
      ${body}
    </div>`;
  window.scrollTo(0, 0);
}

function drawSolverIndex(subject, data, href, root) {
  const N = data.nodes;
  const groups = {};
  Object.entries(N).filter(([, n]) => n.type === 'recipe').forEach(([id, n]) => {
    (groups[n.tag || 'Other'] ||= []).push([id, n]);
  });
  const html = Object.entries(groups).map(([tag, items]) => `
    <section class="sv-idx-group">
      <h2>${esc(tag)}</h2>
      ${items.map(([id, n]) => `
        <a class="sv-idx-item" href="${href(data._paths[id] || [id])}">
          <span class="sv-idx-title">${mathInline(n.title)}</span>
          ${(n.spot || []).length ? `<span class="sv-idx-spot">👀 ${n.spot.map(mathInline).join(' · ')}</span>` : ''}
        </a>`).join('')}
    </section>`).join('');
  app.innerHTML = `
    <div class="solver">
      <div class="sv-head">
        <a class="backbtn" href="${root}">← Back</a>
        <div class="crumbs"><a href="#/${encodeURIComponent(subject.slug)}">${esc(subject.name)}</a> <span class="sv-sep">›</span> <a href="${root}">Solver</a> <span class="sv-sep">›</span> <span>All question types</span></div>
      </div>
      <h1 class="sv-q">Every question type</h1>
      <div class="sv-help"><p>Press <strong>Cmd+F</strong> and type a word from the exam question (e.g. "budget", "price cap", "min{", "TC").</p></div>
      ${html}
    </div>`;
}

// ---- flashcards -------------------------------------------------------------

let DECK = null;              // { subject, part, meta, all, order, pos, flipped, known, filter }
let deckKeyHandler = null;

async function renderFlashcards(subject, part) {
  app.innerHTML = '<div class="loading">Loading flashcards…</div>';
  let meta;
  try {
    const res = await fetch(part.flashcards.json, { cache: 'no-cache' });
    meta = await res.json();
  } catch (e) {
    app.innerHTML = `<div class="loading">Could not load flashcards. <a href="#/${esc(subject.slug)}/${esc(part.slug)}">Back</a></div>`;
    return;
  }
  const cards = Array.isArray(meta.cards) ? meta.cards : [];
  DECK = {
    subject, part, meta, all: cards,
    typeLabels: meta.cardTypes || {},
    filter: 'all', shuffled: false,
    order: [], pos: 0, flipped: false, hintShown: false, known: new Set(),
  };
  buildQueue();
  drawDeck();

  if (deckKeyHandler) window.removeEventListener('keydown', deckKeyHandler);
  deckKeyHandler = (e) => {
    if (!DECK) return;
    if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); flipCard(); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); nextCard(); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); prevCard(); }
    else if (e.key.toLowerCase() === 'g') { rate(true); }
    else if (e.key.toLowerCase() === 'a') { rate(false); }
    else if (e.key.toLowerCase() === 'h') { showHint(); }
    else if (e.key.toLowerCase() === 's') { toggleShuffle(); }
  };
  window.addEventListener('keydown', deckKeyHandler);
}

function filteredCards() {
  if (!DECK) return [];
  return DECK.filter === 'all' ? DECK.all : DECK.all.filter((c) => c.type === DECK.filter);
}

function buildQueue() {
  const cards = filteredCards();
  let idx = cards.map((_, i) => i);
  if (DECK.shuffled) {
    // deterministic-enough shuffle (no crypto needed for study order)
    for (let i = idx.length - 1; i > 0; i--) {
      const j = Math.floor(((i * 2654435761) % (i + 1)));
      [idx[i], idx[j]] = [idx[j], idx[i]];
    }
  }
  DECK._cards = cards;
  DECK.order = idx;
  DECK.pos = 0;
  DECK.flipped = false;
  DECK.hintShown = false;
  DECK.known = new Set();
}

function currentCard() {
  if (!DECK || DECK.pos >= DECK.order.length) return null;
  return DECK._cards[DECK.order[DECK.pos]];
}

function flipCard() { if (DECK && currentCard()) { DECK.flipped = !DECK.flipped; drawDeck(); } }
function showHint() { if (DECK && currentCard()) { DECK.hintShown = true; drawDeck(); } }
function nextCard() { if (DECK && DECK.pos < DECK.order.length) { DECK.pos++; DECK.flipped = false; DECK.hintShown = false; drawDeck(); } }
function prevCard() { if (DECK && DECK.pos > 0) { DECK.pos--; DECK.flipped = false; DECK.hintShown = false; drawDeck(); } }
function rate(good) {
  if (!DECK) return;
  const card = currentCard();
  if (!card) return;
  if (good) DECK.known.add(card.id);
  else { DECK.order.push(DECK.order[DECK.pos]); }  // requeue "Again" cards at the end
  DECK.pos++;
  DECK.flipped = false;
  DECK.hintShown = false;
  drawDeck();
}
function toggleShuffle() { if (!DECK) return; DECK.shuffled = !DECK.shuffled; buildQueue(); drawDeck(); }
function setFilter(f) { if (!DECK) return; DECK.filter = f; buildQueue(); drawDeck(); }
function restartDeck() { if (!DECK) return; buildQueue(); drawDeck(); }

function drawDeck() {
  const { subject, part, meta } = DECK;
  const total = DECK.order.length;
  const uniqueTotal = filteredCards().length;
  const card = currentCard();

  const types = Array.from(new Set(DECK.all.map((c) => c.type)));
  const chip = (val, label, count) => `
    <button class="chip ${DECK.filter === val ? 'active' : ''}" data-filter="${esc(val)}">
      ${esc(label)}<span class="chip-n">${count}</span>
    </button>`;
  const chips = [chip('all', 'All', DECK.all.length)]
    .concat(types.map((t) => chip(t, DECK.typeLabels[t] || t, DECK.all.filter((c) => c.type === t).length)))
    .join('');

  const header = `
    <div class="fc-head">
      <a class="backbtn" href="#/${esc(subject.slug)}/${esc(part.slug)}">← Back</a>
      <div class="crumbs">
        <a href="#/">Subjects</a> &nbsp;›&nbsp;
        <a href="#/${esc(subject.slug)}/${esc(part.slug)}">${esc(subject.name)}</a> &nbsp;›&nbsp;
        <span>Flashcards</span>
      </div>
      <h1 class="fc-title">${esc(meta.lectureTitle || part.title)}</h1>
      <div class="fc-sub">${esc(meta.part || '')}${meta.readings ? ' · ' + esc(meta.readings) : ''}</div>
      <div class="fc-chips">${chips}</div>
    </div>`;

  let body;
  if (!card) {
    body = `
      <div class="fc-done">
        <div class="fc-done-mark">✓</div>
        <h2>Deck complete</h2>
        <p>You marked <strong>${DECK.known.size}</strong> of <strong>${uniqueTotal}</strong> cards as known.</p>
        <div class="fc-done-actions">
          <button class="btn" id="fc-restart">↻ Restart deck</button>
          <a class="btn btn-ghost" href="#/${esc(subject.slug)}/${esc(part.slug)}">Back to notes</a>
        </div>
      </div>`;
  } else {
    const done = DECK.pos;
    const pct = total ? Math.round((done / total) * 100) : 0;
    const typeLabel = DECK.typeLabels[card.type] || card.type;
    body = `
      <div class="fc-progress"><div class="fc-progress-bar" style="width:${pct}%"></div></div>
      <div class="fc-count">Card ${DECK.pos + 1} / ${total} &nbsp;·&nbsp; ${DECK.known.size} known &nbsp;·&nbsp;
        <button class="fc-linkbtn" id="fc-shuffle">${DECK.shuffled ? '✓ shuffled' : 'shuffle'}</button> ·
        <button class="fc-linkbtn" id="fc-restart2">restart</button>
      </div>

      <div class="fc-card ${DECK.flipped ? 'flipped' : ''} type-${esc(card.type)}" id="fc-card" tabindex="0">
        <div class="fc-card-inner">
          <div class="fc-face fc-front">
            <span class="fc-type">${esc(typeLabel)}</span>
            <div class="fc-text">${mdBlock(card.front)}</div>
            ${card.hint ? (DECK.hintShown
              ? `<div class="fc-hint">💡 ${mdInline(card.hint)}</div>`
              : `<button class="fc-hint-btn" id="fc-hint">💡 Show hint <span class="kbd">H</span></button>`) : ''}
            <div class="fc-tap">tap / space to flip</div>
          </div>
          <div class="fc-face fc-back">
            <span class="fc-type">Answer</span>
            <div class="fc-text">${mdBlock(card.back)}</div>
            ${card.source ? `<div class="fc-source">${esc(card.source)}</div>` : ''}
          </div>
        </div>
      </div>

      <div class="fc-controls">
        <button class="btn btn-ghost" id="fc-prev" ${DECK.pos === 0 ? 'disabled' : ''}>← Prev</button>
        ${DECK.flipped
          ? `<button class="btn btn-again" id="fc-again">Again <span class="kbd">A</span></button>
             <button class="btn btn-good" id="fc-good">Got it <span class="kbd">G</span></button>`
          : `<button class="btn btn-flip" id="fc-flip">Flip <span class="kbd">Space</span></button>`}
        <button class="btn btn-ghost" id="fc-next" ${DECK.pos >= total ? 'disabled' : ''}>Next →</button>
      </div>
      <div class="fc-help">Shortcuts: <span class="kbd">Space</span> flip · <span class="kbd">←</span>/<span class="kbd">→</span> move · <span class="kbd">H</span> hint · <span class="kbd">G</span> got it · <span class="kbd">A</span> again · <span class="kbd">S</span> shuffle</div>`;
  }

  app.innerHTML = `<div class="flashcards">${header}${body}</div>`;

  // wire events
  app.querySelectorAll('.chip').forEach((b) => b.addEventListener('click', () => setFilter(b.dataset.filter)));
  const on = (id, fn) => { const el = document.getElementById(id); if (el) el.addEventListener('click', fn); };
  on('fc-card', flipCard);
  on('fc-flip', flipCard);
  const hintBtn = document.getElementById('fc-hint');
  if (hintBtn) hintBtn.addEventListener('click', (e) => { e.stopPropagation(); showHint(); });
  on('fc-prev', prevCard);
  on('fc-next', nextCard);
  on('fc-good', () => rate(true));
  on('fc-again', () => rate(false));
  on('fc-shuffle', toggleShuffle);
  on('fc-restart', restartDeck);
  on('fc-restart2', restartDeck);
  window.scrollTo(0, 0);
}

// ---- concept maps (Mermaid) -------------------------------------------------

let mermaidPromise = null;
let mmCounter = 0;
function loadMermaid() {
  if (!mermaidPromise) {
    mermaidPromise = import('https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs')
      .then((mod) => {
        const mermaid = mod.default;
        mermaid.initialize({
          startOnLoad: false, securityLevel: 'loose', theme: 'default',
          flowchart: { curve: 'basis', htmlLabels: true, useMaxWidth: false },
          fontFamily: '"Helvetica Neue", Helvetica, "Segoe UI", Arial, sans-serif',
        });
        return mermaid;
      });
  }
  return mermaidPromise;
}

async function renderMap(subject, map) {
  app.innerHTML = `
    <div class="mapview">
      <a class="backbtn" href="#/${esc(subject.slug)}">← Back</a>
      <div class="crumbs">
        <a href="#/">Subjects</a> &nbsp;›&nbsp;
        <a href="#/${esc(subject.slug)}">${esc(subject.name)}</a> &nbsp;›&nbsp;
        <span>Concept map</span>
      </div>
      <div class="mm-head">
        <div>
          <h1 class="mm-title">${esc(map.title)}</h1>
          <div class="mm-sub">${esc(map.part || '')} · drag to pan · scroll or use the buttons to zoom</div>
        </div>
        <div class="mm-toolbar">
          <button class="mm-btn" id="mm-out">−</button>
          <button class="mm-btn" id="mm-in">+</button>
          <button class="mm-btn mm-btn-wide" id="mm-fit">Fit</button>
        </div>
      </div>
      <div class="mm-stage" id="mm-stage">
        <div class="mm-canvas" id="mm-canvas"><div class="loading">Rendering map…</div></div>
      </div>
    </div>`;
  window.scrollTo(0, 0);

  let code;
  try {
    code = await (await fetch(map.mmd, { cache: 'no-cache' })).text();
  } catch (e) {
    document.getElementById('mm-canvas').innerHTML = '<div class="loading">Could not load the map source.</div>';
    return;
  }
  let mermaid;
  try {
    mermaid = await loadMermaid();
  } catch (e) {
    document.getElementById('mm-canvas').innerHTML = '<div class="loading">Could not load the diagram renderer (offline?).</div>';
    return;
  }
  const canvas = document.getElementById('mm-canvas');
  if (!canvas) return; // user navigated away
  try {
    const { svg } = await mermaid.render(`mm-graph-${++mmCounter}`, code);
    canvas.innerHTML = svg;
  } catch (e) {
    canvas.innerHTML = `<div class="loading">Map failed to render.<br><small>${esc(String(e.message || e))}</small></div>`;
    return;
  }

  // ---- zoom + pan -----------------------------------------------------------
  const stage = document.getElementById('mm-stage');
  const svgEl = canvas.querySelector('svg');
  if (!svgEl) return;
  svgEl.removeAttribute('height');
  svgEl.style.maxWidth = 'none';
  let scale = 1, tx = 0, ty = 0;
  const apply = () => { canvas.style.transform = `translate(${tx}px, ${ty}px) scale(${scale})`; };
  const fit = () => {
    const sb = stage.getBoundingClientRect();
    const gb = svgEl.getBoundingClientRect();
    const raw = gb.width / (scale || 1);
    const rawH = gb.height / (scale || 1);
    scale = Math.min((sb.width - 32) / raw, (sb.height - 32) / rawH, 1.4);
    if (!isFinite(scale) || scale <= 0) scale = 1;
    tx = (sb.width - raw * scale) / 2;
    ty = 20;
    apply();
  };
  const zoom = (factor, cx, cy) => {
    const sb = stage.getBoundingClientRect();
    const px = (cx ?? sb.width / 2) - tx;
    const py = (cy ?? sb.height / 2) - ty;
    const ns = Math.min(Math.max(scale * factor, 0.2), 4);
    tx -= px * (ns / scale - 1);
    ty -= py * (ns / scale - 1);
    scale = ns;
    apply();
  };
  document.getElementById('mm-in').onclick = () => zoom(1.2);
  document.getElementById('mm-out').onclick = () => zoom(1 / 1.2);
  document.getElementById('mm-fit').onclick = fit;
  stage.onwheel = (e) => { e.preventDefault(); const r = stage.getBoundingClientRect(); zoom(e.deltaY < 0 ? 1.1 : 1 / 1.1, e.clientX - r.left, e.clientY - r.top); };
  let dragging = false, lx = 0, ly = 0;
  stage.onpointerdown = (e) => { dragging = true; lx = e.clientX; ly = e.clientY; stage.setPointerCapture(e.pointerId); stage.classList.add('grabbing'); };
  stage.onpointermove = (e) => { if (!dragging) return; tx += e.clientX - lx; ty += e.clientY - ly; lx = e.clientX; ly = e.clientY; apply(); };
  stage.onpointerup = (e) => { dragging = false; stage.classList.remove('grabbing'); };
  fit();
}

boot();
