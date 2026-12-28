#!/usr/bin/env python3
"""Build a fast, lightweight standalone Sanfoundry MCQ sprint module for IO Technical.

Input: the verified JSO corpus plus newly harvested Sanfoundry pages (same --extra
files as build_sanfoundry_io.py). Selects a deterministic high-yield subset of
verified MCQs across all 12 technical units, with explanations and diverse source
pages preferred. Output: public/sanfoundry-informatics-officer-fast-mcq-test.html
(a single small offline file with timed sprint, study, attempt tracking & reset).
"""

from __future__ import annotations

import argparse
import base64
import gzip
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_sanfoundry_io as base  # noqa: E402

ROOT = base.ROOT
OUT_HTML = ROOT / "public" / "sanfoundry-informatics-officer-fast-mcq-test.html"
PER_UNIT = 45  # 12 units × 45 = 540 high-yield verified MCQs


def select_fast_bank(raw: dict, per_unit: int = PER_UNIT) -> tuple[list[list], dict]:
    """Deterministically pick a diverse, explanation-rich subset of technical MCQs."""
    out_raw, counts = base.build_rows(raw, {"TECH1", "TECH2", "TECH3"})
    S, Q = out_raw["s"], out_raw["q"]
    by_unit: dict[str, list[dict]] = defaultdict(list)
    for r in Q:
        if len(r) > 9 and r[9]:
            continue  # figure/code missing in scraped text; keep fast bank answerable
        if base.is_missing_context(r[0], r[1]):
            continue
        by_unit[S[r[4]]].append({
            "q": r[0], "o": r[1], "a": r[2], "e": r[3],
            "unit": S[r[4]], "src": S[r[6]], "title": S[r[7]],
        })

    selected: list[list] = []
    for unit in sorted(by_unit):
        pool = by_unit[unit]
        # Prefer questions with explanations, then spread evenly across source pages.
        by_src: dict[str, list[dict]] = defaultdict(list)
        for item in pool:
            by_src[item["src"]].append(item)
        sources = sorted(by_src)
        for items in by_src.values():
            items.sort(key=lambda x: hashlib.sha1((x["q"] + x["src"]).encode("utf8")).hexdigest())

        picks: list[dict] = []
        # Round-robin across sources so no single page dominates; explanations first.
        for prefer_exp in (True, False):
            tier_sources = {
                s: [x for x in by_src[s] if bool(x["e"]) == prefer_exp]
                for s in sources
            }
            cursors = {s: 0 for s in sources}
            while len(picks) < per_unit:
                added = 0
                for s in sources:
                    tier = tier_sources[s]
                    while cursors[s] < len(tier):
                        cand = tier[cursors[s]]
                        cursors[s] += 1
                        picks.append(cand)
                        added += 1
                        break
                if not added:
                    break
            if len(picks) >= per_unit:
                break
        for item in picks[:per_unit]:
            selected.append([
                item["q"], item["o"], item["a"], item["e"][:420],
                item["unit"], item["title"], item["src"],
            ])
    return selected, counts


HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sanfoundry IO Technical — Fast Sprint</title>
<style>
:root{--bg:#f6f8fc;--panel:#fff;--line:#e2e8f0;--ink:#0f172a;--muted:#64748b;--accent:#2563eb;--accent-bg:#eff6ff;--good:#15803d;--good-bg:#dcfce7;--bad:#b91c1c;--bad-bg:#fee2e2;--amber:#b45309;--amber-bg:#fef3c7;--mono:ui-monospace,SFMono-Regular,Menlo,monospace}
*{box-sizing:border-box}body{margin:0;font:15px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--ink)}
.shell{max-width:1040px;margin:0 auto;padding:18px 16px 48px}
header{display:flex;flex-wrap:wrap;align-items:center;gap:12px;justify-content:space-between;margin-bottom:14px}
.brand{display:flex;align-items:center;gap:11px}
.mark{width:42px;height:42px;border-radius:12px;background:linear-gradient(135deg,#2563eb,#0ea5e9);color:#fff;font-weight:900;display:grid;place-items:center;font-size:15px}
h1{margin:0;font-size:1.18rem;letter-spacing:-.02em}.sub{margin:2px 0 0;font-size:.78rem;color:var(--muted)}
.tabs{display:flex;gap:6px;flex-wrap:wrap}
.tab{border:1px solid var(--line);background:var(--panel);color:var(--muted);padding:7px 14px;border-radius:9px;cursor:pointer;font-weight:700;font-size:.83rem}
.tab.active{background:var(--accent);border-color:var(--accent);color:#fff}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px;margin-top:12px;box-shadow:0 1px 2px rgba(15,23,42,.04)}
.row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.btn{border:1px solid var(--line);background:var(--panel);color:var(--ink);padding:7px 13px;border-radius:9px;cursor:pointer;font-weight:650;font-size:.82rem}
.btn:hover{border-color:var(--accent);color:var(--accent)}
.btn.primary{background:var(--accent);border-color:var(--accent);color:#fff}
.btn.danger{color:var(--bad);border-color:rgba(185,28,28,.3)}
.btn.sm{padding:5px 10px;font-size:.78rem}
select,input[type=search]{border:1px solid var(--line);background:var(--panel);color:var(--ink);padding:7px 10px;border-radius:9px;font-size:.83rem;min-width:130px}
.pill{border:1px solid var(--line);background:var(--panel);color:var(--muted);padding:5px 10px;border-radius:999px;cursor:pointer;font-size:.78rem;font-weight:650}
.pill.active{background:var(--accent-bg);border-color:var(--accent);color:var(--accent)}
.pill.wrong.active{background:var(--bad-bg);border-color:var(--bad);color:var(--bad)}
.pill.correct.active{background:var(--good-bg);border-color:var(--good);color:var(--good)}
.pill.bm.active{background:var(--amber-bg);border-color:var(--amber);color:var(--amber)}
.cnt{font-family:var(--mono);font-size:.74rem;opacity:.8;margin-left:3px}
.meta{font-size:.78rem;color:var(--muted)}
.qhead{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:10px}
.tag{font-family:var(--mono);font-size:.7rem;padding:2px 7px;border-radius:6px;background:var(--accent-bg);color:var(--accent);font-weight:700}
.timer{font-family:var(--mono);font-weight:800;font-size:.9rem;margin-left:auto;color:var(--ink)}
.qtext{font-size:1.06rem;font-weight:700;margin:4px 0 14px;white-space:pre-wrap}
.opts{display:grid;gap:8px}
.opt{display:flex;gap:10px;align-items:flex-start;text-align:left;border:1px solid var(--line);background:var(--panel);border-radius:10px;padding:10px 12px;cursor:pointer;font-size:.9rem;color:var(--ink);width:100%}
.opt:hover:not(:disabled){border-color:var(--accent);background:var(--accent-bg)}
.opt:disabled{cursor:default}
.opt .letter{font-family:var(--mono);font-weight:800;color:var(--accent);flex:none}
.opt.ok{background:var(--good-bg);border-color:var(--good);color:#14532d}
.opt.no{background:var(--bad-bg);border-color:var(--bad);color:#7f1d1d}
.fb{margin-top:12px;padding:11px 13px;border-radius:10px;font-size:.86rem;background:var(--accent-bg);border:1px solid rgba(37,99,235,.2)}
.fb.bad{background:var(--bad-bg);border-color:rgba(185,28,28,.25)}
.fb.good{background:var(--good-bg);border-color:rgba(21,128,61,.25)}
.fb b{display:block;margin-bottom:4px}.exp{margin:6px 0 0;color:#334155;white-space:pre-wrap}
.src{display:inline-block;margin-top:8px;font-size:.75rem;color:var(--accent);text-decoration:none}
.bar{height:7px;border-radius:99px;background:var(--line);overflow:hidden;margin:8px 0}
.bar>i{display:block;height:100%;background:linear-gradient(90deg,#2563eb,#0ea5e9)}
.card{border:1px solid var(--line);border-radius:11px;padding:12px 14px;margin-top:9px;background:#fff}
.card .qtext{font-size:.94rem;margin:6px 0 9px}
.card .opts{grid-template-columns:1fr 1fr;gap:6px}
.card .opt{padding:7px 9px;font-size:.82rem}
table{width:100%;border-collapse:collapse;font-size:.83rem;margin-top:8px}
th,td{text-align:left;padding:8px 9px;border-bottom:1px solid var(--line)}
th{font-size:.72rem;text-transform:uppercase;letter-spacing:.04em;color:var(--muted)}
.num{font-family:var(--mono);text-align:right}
.summary{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px;margin:12px 0}
.stat{background:var(--accent-bg);border:1px solid rgba(37,99,235,.18);border-radius:10px;padding:10px 12px}
.stat b{display:block;font-size:1.35rem;font-family:var(--mono)}
.stat span{font-size:.74rem;color:var(--muted)}
.note{font-size:.8rem;color:var(--muted);margin:6px 0 0}
@media(max-width:640px){.card .opts{grid-template-columns:1fr}.shell{padding:12px 10px 32px}}
</style>
</head>
<body>
<div class="shell">
  <header>
    <div class="brand">
      <div class="mark">FAST</div>
      <div><h1>Sanfoundry IO Technical · Fast Sprint</h1>
      <p class="sub" id="subtitle">Loading…</p></div>
    </div>
    <nav class="tabs" aria-label="Views">
      <button class="tab active" data-tab="sprint">⚡ Sprint</button>
      <button class="tab" data-tab="study">📖 Study</button>
      <button class="tab" data-tab="progress">📊 Progress</button>
    </nav>
  </header>
  <main id="main"></main>
</div>
<script id="bank" type="application/json">__BANK__</script>
<script>
(() => {
'use strict';
const STORAGE_KEY = 'finna-sanfoundry-io-fast-mcq-test-v1';
const PROGRESS_PREFIX = 'sanfoundry-io-fast-progress-';
const BANK = JSON.parse(document.getElementById('bank').textContent);
const LETTERS = 'ABCD';
const keyOf = q => 'Q' + q[0];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmt = n => Number(n).toLocaleString('en-IN');

function loadState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) {
      const d = JSON.parse(raw);
      return { picks: d.picks || {}, revealed: d.revealed || {}, bookmarks: d.bookmarks || {} };
    }
  } catch {}
  return { picks: {}, revealed: {}, bookmarks: {} };
}
const state = loadState();
function save() {
  try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch {}
}
function statusOf(q) {
  const k = keyOf(q);
  const p = state.picks[k];
  if (p === undefined && !state.revealed[k]) return 'unattempted';
  if (p === undefined) return 'revealed';
  return p === q[2] ? 'correct' : 'wrong';
}
function shuffle(arr) {
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}
const unitNames = [...new Set(BANK.map(q => q[4]))].sort();
const papers = [...new Set(unitNames.map(u => u.split(' · ')[0]))].sort();
const unitOf = q => q[4];
const paperOf = q => q[4].split(' · ')[0];

let tab = 'sprint';
let sprint = null; // { list, idx, answers: {key: pick}, started, ended, secs, timerId }
let study = { paper: '', unit: '', status: 'all', query: '', limit: 20 };

function setTab(next) {
  tab = next;
  if (tab !== 'sprint' && sprint && sprint.timerId) { clearInterval(sprint.timerId); sprint.timerId = null; }
  document.querySelectorAll('.tab').forEach(b => b.classList.toggle('active', b.dataset.tab === tab));
  render();
}
document.querySelectorAll('.tab').forEach(b => b.addEventListener('click', () => setTab(b.dataset.tab)));

function statCounts(list) {
  const s = { total: list.length, unattempted: 0, attempted: 0, correct: 0, wrong: 0, bookmarked: 0 };
  for (const q of list) {
    const st = statusOf(q);
    if (st === 'unattempted') s.unattempted++; else s.attempted++;
    if (st === 'correct') s.correct++;
    if (st === 'wrong') s.wrong++;
    if (state.bookmarks[keyOf(q)]) s.bookmarked++;
  }
  return s;
}
function scopeList(paper = '', unit = '') {
  return BANK.filter(q => (!paper || paperOf(q) === paper) && (!unit || unitOf(q) === unit));
}

function startSprint(n, mode = 'unattempted', keepWrongPool = null) {
  let pool = keepWrongPool || scopeList(study.paper, study.unit);
  if (mode === 'unattempted' && !keepWrongPool) {
    const fresh = pool.filter(q => statusOf(q) === 'unattempted');
    if (fresh.length >= Math.min(n, 5)) pool = fresh;
  }
  if (mode === 'wrong' && !keepWrongPool) pool = pool.filter(q => statusOf(q) === 'wrong');
  if (!pool.length) return;
  sprint = {
    list: shuffle(pool).slice(0, Math.min(n, pool.length)),
    idx: 0, answers: {}, started: Date.now(), ended: false, secs: 0, timerId: null,
  };
  sprint.timerId = setInterval(() => {
    if (!sprint || sprint.ended) return;
    sprint.secs = Math.floor((Date.now() - sprint.started) / 1000);
    const el = document.getElementById('timer');
    if (el) el.textContent = clock(sprint.secs);
  }, 500);
  setTab('sprint');
}
function clock(s) { return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); }
function stopTimer() { if (sprint && sprint.timerId) { clearInterval(sprint.timerId); sprint.timerId = null; } }

function renderSprint() {
  if (!sprint || !sprint.list.length) {
    return `<section class="panel">
      <h2 style="margin:0 0 6px">⚡ Quick timed sprint</h2>
      <p class="note">A small high-yield set drawn from the ${fmt(BANK.length)} verified technical MCQs (12 units). Answers are recorded instantly — revisit them anytime in Study or retry only your wrong ones.</p>
      <div class="row" style="margin-top:14px">
        <select id="spPaper"><option value="">All papers</option>${papers.map(p => `<option ${study.paper===p?'selected':''}>${esc(p)}</option>`).join('')}</select>
        <select id="spUnit"><option value="">All units</option>${unitNames.filter(u=>!study.paper||u.startsWith(study.paper)).map(u => `<option ${study.unit===u?'selected':''}>${esc(u)}</option>`).join('')}</select>
        <button class="btn primary" data-sprint="10">Sprint 10</button>
        <button class="btn" data-sprint="25">Sprint 25</button>
        <button class="btn" data-sprint="50">Sprint 50</button>
      </div>
      <div class="row" style="margin-top:10px">
        <button class="btn danger" data-sprint-wrong="1">Retry wrong only</button>
        <button class="btn" data-goto-study="1">Browse all ${fmt(BANK.length)} MCQs →</button>
      </div>
    </section>`;
  }
  if (sprint.ended) {
    const correct = sprint.list.filter(q => sprint.answers[keyOf(q)] === q[2]).length;
    const wrong = sprint.list.length - correct;
    const pct = Math.round(100 * correct / sprint.list.length);
    const wrongList = sprint.list.filter(q => sprint.answers[keyOf(q)] !== q[2]);
    return `<section class="panel">
      <h2 style="margin:0 0 4px">Sprint complete</h2>
      <p class="note">Time ${clock(sprint.secs)} · ${fmt(sprint.list.length)} questions</p>
      <div class="summary">
        <div class="stat"><b>${pct}%</b><span>Accuracy</span></div>
        <div class="stat"><b style="color:var(--good)">${correct}</b><span>Correct</span></div>
        <div class="stat"><b style="color:var(--bad)">${wrong}</b><span>Wrong</span></div>
        <div class="stat"><b>${clock(sprint.secs)}</b><span>Time</span></div>
      </div>
      <div class="row">
        ${wrongList.length ? `<button class="btn danger" data-retry-wrong="1">Retry ${wrongList.length} wrong</button>` : ''}
        <button class="btn primary" data-sprint="25">New 25-question sprint</button>
        <button class="btn" data-end-sprint="1">Back to start</button>
        <button class="btn" data-goto-study="1">Review in Study</button>
      </div>
    </section>`;
  }
  const q = sprint.list[sprint.idx];
  const k = keyOf(q);
  const picked = sprint.answers[k];
  const done = picked !== undefined;
  const ok = done && picked === q[2];
  const pct = Math.round(100 * sprint.idx / sprint.list.length);
  return `<section class="panel">
    <div class="qhead">
      <span class="tag">${esc(unitOf(q))}</span>
      <span class="meta">Q ${sprint.idx + 1} / ${sprint.list.length}</span>
      <span class="timer" id="timer">${clock(sprint.secs)}</span>
    </div>
    <div class="bar"><i style="width:${pct}%"></i></div>
    <div class="qtext">${esc(q[0])}</div>
    <div class="opts">
      ${q[1].map((o, i) => {
        let cls = 'opt';
        if (done) { if (i === q[2]) cls += ' ok'; else if (i === picked) cls += ' no'; }
        return `<button type="button" class="${cls}" data-pick="${i}" ${done ? 'disabled' : ''}><span class="letter">${LETTERS[i]}.</span><span>${esc(o)}</span></button>`;
      }).join('')}
    </div>
    ${done ? `<div class="fb ${ok ? 'good' : 'bad'}">
      <b>${ok ? '✓ Correct' : '✗ Wrong — correct answer: ' + LETTERS[q[2]] + '. ' + esc(q[1][q[2]])}</b>
      ${q[3] ? `<p class="exp">${esc(q[3])}</p>` : ''}
      <a class="src" href="${esc(q[6])}" target="_blank" rel="noopener">Source: ${esc(q[5])} ↗</a>
    </div>` : ''}
    <div class="row" style="margin-top:14px">
      ${done ? `<button class="btn primary" data-next="1">${sprint.idx + 1 >= sprint.list.length ? 'See result →' : 'Next question →'}</button>` : '<span class="note">Pick an option — answer and explanation appear immediately.</span>'}
      <button class="btn sm" data-bm="${esc(k)}">${state.bookmarks[k] ? '★ Bookmarked' : '☆ Bookmark'}</button>
      <button class="btn sm danger" data-end-sprint="1">End sprint</button>
    </div>
  </section>`;
}

function renderStudy() {
  const pool = scopeList(study.paper, study.unit);
  const counts = statCounts(pool);
  const q = study.query.trim().toLowerCase();
  const list = pool.filter(item => {
    const st = statusOf(item);
    if (study.status === 'unattempted' && st !== 'unattempted') return false;
    if (study.status === 'attempted' && st === 'unattempted') return false;
    if (study.status === 'wrong' && st !== 'wrong') return false;
    if (study.status === 'correct' && st !== 'correct') return false;
    if (study.status === 'bookmarked' && !state.bookmarks[keyOf(item)]) return false;
    if (q && !(item[0] + ' ' + item[1].join(' ') + ' ' + item[4]).toLowerCase().includes(q)) return false;
    return true;
  });
  const shown = list.slice(0, study.limit);
  const pills = [
    ['unattempted', 'Unattempted', counts.unattempted, ''],
    ['all', 'All', counts.total, ''],
    ['attempted', 'Attempted', counts.attempted, ''],
    ['wrong', 'Wrong', counts.wrong, 'wrong'],
    ['correct', 'Correct', counts.correct, 'correct'],
    ['bookmarked', 'Bookmarked', counts.bookmarked, 'bm'],
  ];
  return `<section class="panel">
    <div class="row">
      <select id="stPaper"><option value="">All papers</option>${papers.map(p => `<option ${study.paper===p?'selected':''}>${esc(p)}</option>`).join('')}</select>
      <select id="stUnit"><option value="">All units</option>${unitNames.filter(u=>!study.paper||u.startsWith(study.paper)).map(u => `<option ${study.unit===u?'selected':''}>${esc(u)}</option>`).join('')}</select>
      <input id="stQuery" type="search" placeholder="Search questions…" value="${esc(study.query)}" style="flex:1;min-width:170px">
    </div>
    <div class="row" style="margin-top:10px">
      ${pills.map(([key, label, n, cls]) => `<button class="pill ${cls} ${study.status===key?'active':''}" data-status="${key}">${label}<span class="cnt">${fmt(n)}</span></button>`).join('')}
    </div>
    <div class="bar"><i style="width:${counts.total ? Math.round(100 * counts.attempted / counts.total) : 0}%"></i></div>
    <div class="meta">${fmt(counts.attempted)} attempted · ${fmt(counts.unattempted)} unattempted · ${fmt(counts.wrong)} wrong in scope</div>
    ${shown.map(item => {
      const k = keyOf(item), st = statusOf(item), rev = !!state.revealed[k], pick = state.picks[k];
      return `<article class="card">
        <div class="row"><span class="tag">${esc(unitOf(item))}</span>
          <span class="meta" style="font-family:var(--mono)">${st === 'wrong' ? '✗ Wrong' : st === 'correct' ? '✓ Correct' : st === 'revealed' ? '👁 Revealed' : '○ Unattempted'}</span>
          <button class="btn sm" style="margin-left:auto" data-bm="${esc(k)}">${state.bookmarks[k] ? '★' : '☆'}</button>
        </div>
        <div class="qtext">${esc(item[0])}</div>
        <div class="opts">${(rev || pick !== undefined) ? item[1].map((o, i) => {
          let cls = 'opt'; if (i === item[2]) cls += ' ok'; else if (i === pick) cls += ' no';
          return `<div class="${cls}"><span class="letter">${LETTERS[i]}.</span><span>${esc(o)}</span></div>`;
        }).join('') : item[1].map((o, i) => `<button class="opt" data-study-pick="${esc(k)}" data-pick="${i}"><span class="letter">${LETTERS[i]}.</span><span>${esc(o)}</span></button>`).join('')}</div>
        ${(rev || pick !== undefined) ? `${item[3] ? `<p class="exp" style="font-size:.82rem;color:#334155">${esc(item[3])}</p>` : ''}
          <a class="src" href="${esc(item[6])}" target="_blank" rel="noopener">Source: ${esc(item[5])} ↗</a>` :
          `<button class="btn sm" style="margin-top:8px" data-reveal="${esc(k)}">Reveal answer</button>`}
      </article>`;
    }).join('')}
    ${shown.length === 0 ? '<p class="note">No questions match this filter.</p>' : ''}
    ${list.length > shown.length ? `<div class="row" style="margin-top:12px"><button class="btn primary" data-load-more="1">Load 20 more (${fmt(list.length - shown.length)} left)</button></div>` : ''}
  </section>`;
}

function renderProgress() {
  const all = statCounts(BANK);
  const rows = unitNames.map(u => {
    const s = statCounts(scopeList('', u));
    const pct = s.total ? Math.round(100 * s.attempted / s.total) : 0;
    return `<tr><td>${esc(u)}</td><td class="num">${s.total}</td><td class="num">${s.attempted}</td><td class="num">${s.unattempted}</td><td class="num" style="color:var(--bad)">${s.wrong}</td><td class="num">${pct}%</td></tr>`;
  }).join('');
  return `<section class="panel">
    <h2 style="margin:0 0 4px">📊 Progress &amp; data</h2>
    <p class="note">Attempts, reveals and bookmarks are saved automatically in this browser (separate from the full technical bank).</p>
    <div class="summary">
      <div class="stat"><b>${fmt(all.total)}</b><span>Fast bank MCQs</span></div>
      <div class="stat"><b>${fmt(all.attempted)}</b><span>Attempted</span></div>
      <div class="stat"><b>${fmt(all.unattempted)}</b><span>Unattempted</span></div>
      <div class="stat"><b style="color:var(--bad)">${fmt(all.wrong)}</b><span>Wrong</span></div>
      <div class="stat"><b style="color:var(--good)">${fmt(all.correct)}</b><span>Correct</span></div>
      <div class="stat"><b>${fmt(all.bookmarked)}</b><span>Bookmarked</span></div>
    </div>
    <table><thead><tr><th>Unit</th><th class="num">Total</th><th class="num">Attempted</th><th class="num">Unattempted</th><th class="num">Wrong</th><th class="num">Done %</th></tr></thead><tbody>${rows}</tbody></table>
    <div class="row" style="margin-top:14px">
      <button class="btn" data-export="1">Export progress</button>
      <label class="btn" style="display:inline-flex;align-items:center">Import progress<input id="impFile" type="file" accept=".json,application/json" style="display:none"></label>
      <button class="btn danger" data-reset-scope="1">Reset current scope</button>
      <button class="btn danger" data-reset-all="1">Reset ALL progress</button>
    </div>
  </section>`;
}

function render() {
  document.getElementById('subtitle').textContent =
    `${fmt(BANK.length)} high-yield verified MCQs from the verified technical bank · 12 units · timed sprint & attempt tracking`;
  const main = document.getElementById('main');
  main.innerHTML = tab === 'sprint' ? renderSprint() : tab === 'study' ? renderStudy() : renderProgress();
  if (sprint && !sprint.ended) {
    const sp = document.getElementById('spPaper'); const su = document.getElementById('spUnit');
    if (sp) sp.addEventListener('change', () => { study.paper = sp.value; study.unit = ''; render(); });
    if (su) su.addEventListener('change', () => { study.unit = su.value; render(); });
  } else {
    const stP = document.getElementById('stPaper'); const stU = document.getElementById('stUnit'); const stQ = document.getElementById('stQuery');
    if (stP) stP.addEventListener('change', () => { study.paper = stP.value; study.unit = ''; study.limit = 20; render(); });
    if (stU) stU.addEventListener('change', () => { study.unit = stU.value; study.limit = 20; render(); });
    if (stQ) stQ.addEventListener('input', () => { study.query = stQ.value; study.limit = 20; const pos = stQ.selectionStart; render(); const el = document.getElementById('stQuery'); if (el) { el.focus(); el.setSelectionRange(pos, pos); } });
  }
  const imp = document.getElementById('impFile');
  if (imp) imp.addEventListener('change', () => {
    const f = imp.files && imp.files[0]; if (!f) return;
    const r = new FileReader();
    r.onload = () => {
      try {
        const d = JSON.parse(String(r.result || '{}'));
        if (d.picks && typeof d.picks === 'object') Object.assign(state.picks, d.picks);
        if (d.revealed && typeof d.revealed === 'object') Object.assign(state.revealed, d.revealed);
        if (d.bookmarks && typeof d.bookmarks === 'object') Object.assign(state.bookmarks, d.bookmarks);
        save(); render(); alert('Progress imported and merged.');
      } catch { alert('Could not read that progress file.'); }
    };
    r.readAsText(f);
  });
}

document.addEventListener('click', e => {
  const btn = e.target.closest('button'); if (!btn) return;
  const k = btn.dataset.bm;
  if (k) { state.bookmarks[k] ? delete state.bookmarks[k] : state.bookmarks[k] = true; save(); render(); return; }
  const rev = btn.dataset.reveal;
  if (rev) { state.revealed[rev] = true; save(); render(); return; }
  const spk = btn.dataset.studyPick;
  if (spk && btn.dataset.pick !== undefined) { state.picks[spk] = Number(btn.dataset.pick); save(); render(); return; }
  if (sprint && !sprint.ended && btn.dataset.pick !== undefined && sprint.list[sprint.idx]) {
    const q = sprint.list[sprint.idx];
    const pick = Number(btn.dataset.pick);
    if (sprint.answers[keyOf(q)] === undefined) {
      sprint.answers[keyOf(q)] = pick;
      state.picks[keyOf(q)] = pick;
      save(); render();
    }
    return;
  }
  if (btn.dataset.next) {
    if (sprint.idx + 1 >= sprint.list.length) { sprint.ended = true; stopTimer(); }
    else sprint.idx++;
    render(); return;
  }
  if (btn.dataset.endSprint) { sprint = null; stopTimer(); render(); return; }
  if (btn.dataset.sprint) { startSprint(Number(btn.dataset.sprint)); return; }
  if (btn.dataset.sprintWrong || btn.dataset.retryWrong) {
    const wrong = BANK.filter(q => statusOf(q) === 'wrong');
    if (btn.dataset.retryWrong) startSprint(wrong.length, 'wrong', wrong);
    else startSprint(Math.min(25, wrong.length), 'wrong', wrong);
    return;
  }
  if (btn.dataset.gotoStudy) { setTab('study'); return; }
  if (btn.dataset.status) { study.status = btn.dataset.status; study.limit = 20; render(); return; }
  if (btn.dataset.loadMore) { study.limit += 20; render(); return; }
  if (btn.dataset.export) {
    const blob = new Blob([JSON.stringify({ version: 1, exportedAt: new Date().toISOString(), ...state })], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url; a.download = 'sanfoundry-io-fast-progress-' + new Date().toISOString().slice(0, 10) + '.json';
    a.click(); URL.revokeObjectURL(url); return;
  }
  if (btn.dataset.resetScope) {
    const pool = scopeList(study.paper, study.unit);
    if (!confirm(`Reset progress for ${fmt(pool.length)} questions in the current scope?`)) return;
    for (const q of pool) { const key = keyOf(q); delete state.picks[key]; delete state.revealed[key]; }
    save(); render(); return;
  }
  if (btn.dataset.resetAll) {
    if (!confirm(`Reset ALL progress, bookmarks and answers across the ${fmt(BANK.length)} fast-bank questions?`)) return;
    state.picks = {}; state.revealed = {}; state.bookmarks = {};
    save(); render(); return;
  }
});
render();
})();
</script>
</body>
</html>
"""


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--extra", nargs="*", default=[])
    ap.add_argument("--per-unit", type=int, default=PER_UNIT)
    args = ap.parse_args()

    raw = base.load_corpus()
    if args.extra:
        added, skipped = base.merge_extras(raw, base.load_extras(args.extra))
        print(f"Merged {added:,} new verified questions ({skipped:,} duplicates skipped)")
    bank, counts = select_fast_bank(raw, args.per_unit)
    blob = json.dumps(bank, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")
    html = HTML.replace("__BANK__", blob)
    OUT_HTML.write_text(html, encoding="utf8")
    print(f"Wrote {OUT_HTML} ({OUT_HTML.stat().st_size:,} bytes)")
    print(f"Selected {len(bank):,} high-yield MCQs across {len(set(r[4] for r in bank))} technical units")
    for pid, _ in base.PAPERS:
        if pid in ("TECH1", "TECH2", "TECH3"):
            print(f"  {pid}: " + ", ".join(f"U{num}={counts[f'{pid}-{num}']}" for num, _ in base.UNITS[pid]))


if __name__ == "__main__":
    main()
