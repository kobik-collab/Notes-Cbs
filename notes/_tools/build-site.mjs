#!/usr/bin/env node
// Build the study-notes website into ../../docs (served by GitHub Pages).
//
// What it does:
//   1. Scans notes/<subject>/ for a master "*-Notes.md" (the full doc).
//   2. Splits each master into per-lecture / per-week .md files at every top-level
//      "# " heading (except the master title) and renders each to its own PDF using
//      the existing md2pdf.sh pipeline (linkify -> pandoc -> headless Chrome).
//   3. Copies the master PDF + all per-part PDFs into docs/pdfs/<subject>/.
//   4. Writes docs/manifest.json describing every subject, its full doc and parts.
//
// The static site (docs/index.html + docs/assets/*) reads manifest.json at runtime.
//
// Usage:
//   node notes/_tools/build-site.mjs            # build everything (regenerates part PDFs)
//   node notes/_tools/build-site.mjs --no-pdf   # only rebuild manifest + copy existing PDFs

import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const TOOLS = __dirname;                          // notes/_tools
const NOTES = path.resolve(TOOLS, '..');          // notes
const ROOT = path.resolve(NOTES, '..');           // repo root
const DOCS = path.join(ROOT, 'docs');
const PDF_OUT = path.join(DOCS, 'pdfs');
const FLASH_OUT = path.join(DOCS, 'flashcards');
const EX_OUT = path.join(DOCS, 'exercises');
const SOLVER_OUT = path.join(DOCS, 'solver');
const MAP_OUT = path.join(DOCS, 'mindmaps');

const NO_PDF = process.argv.includes('--no-pdf');

// Nice display names when we can't derive one from the master title.
const NAME_OVERRIDES = {
  'applied-micro': 'Applied Microeconomics',
};

const log = (...a) => console.log(...a);
const kb = (p) => Math.round(fs.statSync(p).size / 1024);

function slugify(s) {
  const m = s.match(/^\s*(Lecture|Week|Chapter|Part)\s+(\d+)/i);
  if (m) return `${m[1].toLowerCase()}-${m[2]}`;
  return s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 60) || 'part';
}

// Split a master .md into { title, parts:[{title, body}] }. The first "# " heading
// is the document title; every subsequent "# " heading starts a new part.
function splitMaster(md) {
  const lines = md.split('\n');
  let docTitle = null;
  const parts = [];
  let cur = null;
  let section = null;                         // tracks the current "<div class='part' id='part-N'>" banner
  for (const line of lines) {
    const sec = line.match(/<div class="part"[^>]*\bid="(part-[0-9]+)"[^>]*>/);
    if (sec) { section = sec[1]; continue; }  // e.g. "part-2"; subsequent lectures inherit it
    const h1 = line.match(/^# (?!#)(.*)/);
    if (h1) {
      if (docTitle === null) { docTitle = h1[1].trim(); continue; }
      cur = { title: h1[1].trim(), lines: [line], section };
      parts.push(cur);
      continue;
    }
    if (cur) cur.lines.push(line);
    // lines before the first part (byline, Overview map) are dropped from part PDFs
  }
  return {
    title: (docTitle || '').replace(/\s*—\s*Master Notes\s*$/i, '').trim(),
    parts: parts.map((p) => ({ title: p.title, body: p.lines.join('\n').trim(), section: p.section })),
  };
}

function renderPdf(mdPath, title) {
  const args = [path.join(TOOLS, 'md2pdf.sh'), mdPath];
  if (title) args.push(title);           // clean PDF title (else md2pdf uses the file name)
  execFileSync('bash', args, { stdio: 'pipe' });
  return mdPath.replace(/\.md$/, '.pdf');
}

function outDir_pdf(slug) { const d = path.join(PDF_OUT, slug); fs.mkdirSync(d, { recursive: true }); return d; }
function ensureDir(d) { fs.mkdirSync(d, { recursive: true }); }
function rel(p) { return path.relative(DOCS, p).split(path.sep).join('/'); }

// ---- discover subjects -------------------------------------------------------
const subjects = fs.readdirSync(NOTES, { withFileTypes: true })
  .filter((d) => d.isDirectory() && !d.name.startsWith('_') && !d.name.startsWith('.'))
  .map((d) => d.name)
  .sort();

ensureDir(PDF_OUT);
const manifest = { generatedAt: new Date().toISOString(), subjects: [] };

for (const slug of subjects) {
  const dir = path.join(NOTES, slug);
  const files = fs.readdirSync(dir);
  const masterMd = files.find((f) => /-Notes\.md$/.test(f));
  const outDir = path.join(PDF_OUT, slug);
  ensureDir(outDir);

  let name = NAME_OVERRIDES[slug];
  const subj = { slug, name: name || null, full: null, parts: [] };

  if (masterMd) {
    const masterPath = path.join(dir, masterMd);
    const { title, parts } = splitMaster(fs.readFileSync(masterPath, 'utf8'));
    subj.name = subj.name || title || slug;

    // full doc: rebuild the master PDF (so styling/title fixes apply), unless --no-pdf.
    let masterPdf = masterPath.replace(/\.md$/, '.pdf');
    if (!NO_PDF) masterPdf = renderPdf(masterPath, `${subj.name} — Full notes`);
    if (fs.existsSync(masterPdf)) {
      const dest = path.join(outDir, path.basename(masterPdf));
      fs.copyFileSync(masterPdf, dest);
      subj.full = { title: `${subj.name} — Full notes`, pdf: rel(dest), sizeKB: kb(dest) };
    }

    // per-part PDFs
    for (const part of parts) {
      const pslug = slugify(part.title);
      const destPdf = path.join(outDir, `${pslug}.pdf`);
      if (!NO_PDF) {
        // write a temp .md in the SUBJECT ROOT so relative figures/ paths resolve
        const tmpMd = path.join(dir, `_part-${pslug}.md`);
        const header = `<p class="byline">${subj.name} — Master Notes · by Jakob V. Stangel</p>\n\n`;
        fs.writeFileSync(tmpMd, part.body.replace(/\n/, `\n${header}`));
        try {
          const builtPdf = renderPdf(tmpMd, part.title);
          fs.copyFileSync(builtPdf, destPdf);
          fs.rmSync(builtPdf, { force: true });
        } finally {
          fs.rmSync(tmpMd, { force: true });
        }
      }
      if (fs.existsSync(destPdf)) {
        subj.parts.push({ slug: pslug, title: part.title, pdf: rel(destPdf), sizeKB: kb(destPdf), section: part.section || null });
        log(`  ✓ ${slug}/${pslug}`);
      }
    }
  } else {
    // No master doc yet — treat each standalone chapter .md as a part.
    const chapterMds = files.filter((f) => f.endsWith('.md')).sort();
    subj.name = subj.name || slug;
    for (const f of chapterMds) {
      const mdPath = path.join(dir, f);
      const title = fs.readFileSync(mdPath, 'utf8').match(/^# (.*)/m)?.[1] || f;
      const pslug = slugify(title);
      let pdf = mdPath.replace(/\.md$/, '.pdf');
      if (!NO_PDF) pdf = renderPdf(mdPath, title);
      if (fs.existsSync(pdf)) {
        const dest = path.join(outDir, `${pslug}.pdf`);
        fs.copyFileSync(pdf, dest);
        subj.parts.push({ slug: pslug, title, pdf: rel(dest), sizeKB: kb(dest) });
        log(`  ✓ ${slug}/${pslug}`);
      }
    }
    subj.note = 'In progress';
  }

  // ---- extras: standalone "*case-bank.md" docs (e.g. exam cheat sheets) ---------
  // Picked up even when a master exists (loose .md files are otherwise ignored).
  const extraMds = files.filter((f) => /case-bank\.md$/i.test(f)).sort();
  if (extraMds.length) {
    const extras = [];
    for (const f of extraMds) {
      const mdPath = path.join(dir, f);
      const title = fs.readFileSync(mdPath, 'utf8').match(/^# (.*)/m)?.[1] || f;
      const pslug = f.replace(/\.md$/, '');          // e.g. ir-exam-case-bank
      let pdf = mdPath.replace(/\.md$/, '.pdf');
      if (!NO_PDF) pdf = renderPdf(mdPath, title);
      if (fs.existsSync(pdf)) {
        const dest = path.join(outDir, `${pslug}.pdf`);
        fs.copyFileSync(pdf, dest);
        extras.push({ slug: pslug, title, pdf: rel(dest), sizeKB: kb(dest) });
        log(`  ✓ ${slug}/extra ${pslug}`);
      }
    }
    if (extras.length) subj.extras = extras;
  }
  // ---- course videos: notes/<subject>/video/*-web.mp4 (+ chapters.txt "m:ss  Title") ----
  const vidDir = path.join(dir, 'video');
  if (fs.existsSync(vidDir)) {
    const mp4s = fs.readdirSync(vidDir).filter((f) => /-web\.mp4$/i.test(f)).sort();
    const chapTxt = path.join(vidDir, 'chapters.txt');
    const chapters = fs.existsSync(chapTxt)
      ? fs.readFileSync(chapTxt, 'utf8').split('\n').map((l) => l.match(/^\s*(\d+):(\d\d)\s+(.+)$/)).filter(Boolean)
          .map((x) => ({ t: Number(x[1]) * 60 + Number(x[2]), at: `${x[1]}:${x[2]}`, label: x[3].trim() }))
      : [];
    const videos = [];
    for (const f of mp4s) {
      const vOut = path.join(DOCS, 'videos', slug); ensureDir(vOut);
      const vslug = f.replace(/-web\.mp4$/i, '').toLowerCase();
      const dest = path.join(vOut, `${vslug}.mp4`);
      fs.copyFileSync(path.join(vidDir, f), dest);
      videos.push({ slug: `video-${vslug}`, title: f.replace(/-web\.mp4$/i, '').replace(/-/g, ' ').replace(/^PET /, 'PET — '), mp4: rel(dest), sizeKB: kb(dest), chapters });
      log(`  ✓ ${slug}/video ${vslug}`);
    }
    // topic videos: video/topics/web/videos.json (+ <id>.mp4) from video/topics/make_web.py
    const topicIdx = path.join(vidDir, 'topics', 'web', 'videos.json');
    if (fs.existsSync(topicIdx)) {
      const vOut = path.join(DOCS, 'videos', slug); ensureDir(vOut);
      for (const v of JSON.parse(fs.readFileSync(topicIdx, 'utf8')).videos || []) {
        const srcMp4 = path.join(vidDir, 'topics', 'web', v.file);
        if (!fs.existsSync(srcMp4)) continue;
        const dest = path.join(vOut, v.file);
        fs.copyFileSync(srcMp4, dest);
        videos.push({ slug: `video-${v.id}`, title: v.title, subtitle: v.subtitle, mp4: rel(dest), sizeKB: kb(dest), chapters: v.chapters || [] });
        log(`  ✓ ${slug}/video ${v.id}`);
      }
    }
    if (videos.length) subj.videos = videos;
  }
  // ---- extras: offline exam source index (PET: solver/Exam-Source-Index.pdf from solver/_build.py)
  const srcIdx = path.join(dir, 'solver', 'Exam-Source-Index.pdf');
  if (fs.existsSync(srcIdx)) {
    const dest = path.join(outDir, 'exam-source-index.pdf');
    fs.copyFileSync(srcIdx, dest);
    (subj.extras = subj.extras || []).push({ slug: 'exam-source-index', title: 'Exam Source Index — who thought what, where to quote it (PDF)', pdf: rel(dest), sizeKB: kb(dest) });
    log(`  ✓ ${slug}/extra exam-source-index`);
  }

  // ---- flashcards: notes/<subject>/flashcards/<part-slug>.json -----------------
  // Each JSON's filename must match a part slug (e.g. lecture-1.json ↔ the "lecture-1" part).
  const flashDir = path.join(dir, 'flashcards');
  if (fs.existsSync(flashDir)) {
    const flashOut = path.join(FLASH_OUT, slug);
    let attached = 0;
    for (const f of fs.readdirSync(flashDir).filter((f) => f.endsWith('.json')).sort()) {
      const srcPath = path.join(flashDir, f);
      let deck;
      try {
        deck = JSON.parse(fs.readFileSync(srcPath, 'utf8'));
      } catch (e) {
        log(`  ! skipped ${slug}/flashcards/${f}: invalid JSON (${e.message})`);
        continue;
      }
      const cardSlug = f.replace(/\.json$/, '');
      ensureDir(flashOut);
      const dest = path.join(flashOut, f);
      fs.copyFileSync(srcPath, dest);
      const count = Array.isArray(deck.cards) ? deck.cards.length : 0;
      const part = subj.parts.find((p) => p.slug === cardSlug);
      if (part) part.flashcards = { json: rel(dest), count };
      else log(`  ! flashcards ${slug}/${f}: no part named "${cardSlug}" (deck served but not linked)`);
      attached++;
      log(`  ✓ ${slug}/${cardSlug} — ${count} flashcards`);
    }
    if (attached) subj.hasFlashcards = true;
  }

  // ---- exercises / assignment banks: notes/<subject>/exercises/<name>.json -------
  // Each JSON is a quiz (multiple-choice calculation questions). If <name> matches a
  // part slug it attaches to that lecture; otherwise it becomes a subject-level bank.
  const exDir = path.join(dir, 'exercises');
  if (fs.existsSync(exDir)) {
    const exOut = path.join(EX_OUT, slug);
    for (const f of fs.readdirSync(exDir).filter((f) => f.endsWith('.json')).sort()) {
      const srcPath = path.join(exDir, f);
      let data;
      try { data = JSON.parse(fs.readFileSync(srcPath, 'utf8')); }
      catch (e) { log(`  ! skipped ${slug}/exercises/${f}: invalid JSON (${e.message})`); continue; }
      const exSlug = f.replace(/\.json$/, '');
      ensureDir(exOut);
      const dest = path.join(exOut, f);
      fs.copyFileSync(srcPath, dest);
      const count = Array.isArray(data.questions) ? data.questions.length : 0;
      const part = subj.parts.find((p) => p.slug === exSlug);
      if (part) part.exercises = { json: rel(dest), count };
      else (subj.exerciseBanks ||= []).push({ slug: exSlug, title: data.title || exSlug, json: rel(dest), count });
      subj.hasExercises = true;
      log(`  ✓ ${slug}/exercises ${exSlug} — ${count} questions`);
    }
  }

  // ---- concept maps: notes/<subject>/mindmaps/<slug>.mmd (Mermaid source) --------
  // Header comment lines set metadata: "%% title: ...", "%% part: ...", "%% order: N".
  const mapDir = path.join(dir, 'mindmaps');
  if (fs.existsSync(mapDir)) {
    const mapOut = path.join(MAP_OUT, slug);
    const maps = [];
    for (const f of fs.readdirSync(mapDir).filter((f) => f.endsWith('.mmd')).sort()) {
      const srcPath = path.join(mapDir, f);
      const src = fs.readFileSync(srcPath, 'utf8');
      const meta = (re) => (src.match(re)?.[1] || '').trim();
      const mapSlug = f.replace(/\.mmd$/, '');
      ensureDir(mapOut);
      const dest = path.join(mapOut, f);
      fs.copyFileSync(srcPath, dest);
      maps.push({
        slug: mapSlug,
        title: meta(/^%%\s*title:\s*(.+)$/m) || mapSlug,
        part: meta(/^%%\s*part:\s*(.+)$/m) || null,
        order: Number(meta(/^%%\s*order:\s*(.+)$/m)) || 0,
        mmd: rel(dest),
      });
      log(`  ✓ ${slug}/map ${mapSlug}`);
    }
    if (maps.length) {
      maps.sort((a, b) => a.order - b.order);
      subj.maps = maps;
    }
  }

  // ---- exam-question solver: notes/<subject>/solver/solver.json -------------------
  // A click-through decision tree ("what is the question about?" → type → recipe).
  // Figures referenced by recipe nodes ("fig": "x.png") are copied from figures/.
  const solverSrc = path.join(dir, 'solver', 'solver.json');
  if (fs.existsSync(solverSrc)) {
    let data = null;
    try { data = JSON.parse(fs.readFileSync(solverSrc, 'utf8')); }
    catch (e) { log(`  ! skipped ${slug}/solver: invalid JSON (${e.message})`); }
    if (data) {
      const outDir = path.join(SOLVER_OUT, slug);
      ensureDir(path.join(outDir, 'fig'));
      const dest = path.join(outDir, 'solver.json');
      fs.copyFileSync(solverSrc, dest);
      const nodes = Object.values(data.nodes || {});
      for (const n of nodes) {
        for (const f of [n.fig, n.figBefore].filter(Boolean)) {
          const figSrc = [path.join(dir, 'solver', 'fig', f), path.join(dir, 'figures', f)].find((p) => fs.existsSync(p));
          if (figSrc) fs.copyFileSync(figSrc, path.join(outDir, 'fig', f));
          else log(`  ! solver figure missing: ${f}`);
        }
      }
      const count = nodes.filter((n) => n.type === 'recipe').length;
      subj.solver = { json: rel(dest), title: data.title || 'Exam question solver', count };
      // printable/offline version (clickable PDF made by solver/_pdf.py)
      const solverPdf = path.join(dir, 'solver', 'Exam-Question-Solver.pdf');
      if (fs.existsSync(solverPdf)) {
        const pdfDest = path.join(outDir_pdf(slug), 'exam-question-solver.pdf');
        fs.copyFileSync(solverPdf, pdfDest);
        subj.solver.doc = { slug: 'exam-question-solver', title: 'Exam Question Solver (PDF)', pdf: rel(pdfDest), sizeKB: kb(pdfDest) };
      }
      log(`  ✓ ${slug}/solver — ${count} question types`);
    }
  }

  manifest.subjects.push(subj);
  log(`✓ ${subj.name}: ${subj.parts.length} part(s)${subj.full ? ' + full doc' : ''}`);
}

ensureDir(DOCS);
fs.writeFileSync(path.join(DOCS, 'manifest.json'), JSON.stringify(manifest, null, 2));
log(`\nWrote ${path.relative(ROOT, path.join(DOCS, 'manifest.json'))} (${manifest.subjects.length} subjects)`);
