#!/usr/bin/env python3
"""Build a standalone Sanfoundry MCQ practice app for MPSC Informatics Officer.

Input: the verified, already-scraped Sanfoundry corpus embedded in
public/sanfoundry-jso-mcq-test.html (56,949 questions from 5,410 source pages),
or a JSON export with the same {"s": [...], "q": [...] } shape.

Each question is mapped to one of the 26 units of the five Informatics Officer
papers notified by the ICT Department on 30 July 2026
(No. A-12038/68/2025-ICT). No questions are invented and no source text is
rewritten; unmapped/off-syllabus items are left out.

Output: public/sanfoundry-informatics-officer-mcq-test.html, or with
--technical-only: public/sanfoundry-informatics-officer-technical-mcq-test.html
(Technical Papers I-III only, single offline file).
"""

from __future__ import annotations

import argparse
import base64
import gzip
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JSO_HTML = ROOT / "public" / "sanfoundry-jso-mcq-test.html"
OUT_HTML = ROOT / "public" / "sanfoundry-informatics-officer-mcq-test.html"
PROVIDED_JSON = Path("/tmp/opencode/sf-jso-raw.json")
RESTORE_PATH = ROOT / "tools" / "informatics-officer-build" / "sanfoundry-restored-context.json.gz"

PAPERS = [
    ("GE", "General English (100 marks)"),
    ("GS", "General Studies (100 marks)"),
    ("TECH1", "Technical Paper I (200 marks)"),
    ("TECH2", "Technical Paper II (200 marks)"),
    ("TECH3", "Technical Paper III (200 marks)"),
]

UNITS = {
    "GE": [
        ("1", "Precis writing"),
        ("2", "Letter writing"),
        ("3", "Comprehension of given passages (MCQ)"),
        ("4", "Grammar: parts of speech (MCQ)"),
        ("5", "Correct usage and vocabularies (MCQ)"),
        ("6", "Formation of sentence (MCQ)"),
    ],
    "GS": [
        ("1", "Current events of state, national and international importance"),
        ("2", "History of India and Indian National Movement"),
        ("3", "Indian and World Geography"),
        ("4", "Indian Polity and Governance"),
        ("5", "Economic and Social Development"),
        ("6", "Environmental Ecology, Biodiversity and Climate"),
        ("7", "General Science"),
        ("8", "Mizo culture, heritage and society"),
    ],
    "TECH1": [
        ("1", "Discrete Mathematics"),
        ("2", "Computer Architecture and Organization"),
        ("3", "Data Structures and Algorithms"),
        ("4", "Operating System"),
    ],
    "TECH2": [
        ("1", "Object Oriented Programming"),
        ("2", "Web Technologies"),
        ("3", "Database Management Systems"),
        ("4", "Cloud Computing"),
    ],
    "TECH3": [
        ("1", "Computer Networks"),
        ("2", "Software Engineering"),
        ("3", "Artificial Intelligence & Machine Learning"),
        ("4", "Cybersecurity"),
    ],
}

UNIT_LABEL = {
    (p, n): f"{p} · U{n} {title}"
    for p, us in UNITS.items()
    for n, title in us
}

# Explicit DSA algorithm pages that live outside the "data-structure-*" slug family.
DSA_ALGORITHMS = {
    "bellman-ford-algorithm", "chans-algorithm", "dijkstras-algorithm",
    "disjoint-set-data-structure", "euclids-algorithm", "fleurs-algorithm",
    "floyds-cycle-finding-algorithm", "greedy-algorithms", "kargers-algorithm",
    "kruskals-algorithm", "prims-algorithm", "interpolation-searching-algorithm",
    "quick-search-algorithm", "rabin-karp-algorithm", "strassens-algorithm",
    "substring-searching-algorithm",
}


def load_corpus() -> dict:
    if PROVIDED_JSON.exists():
        return json.loads(PROVIDED_JSON.read_text(encoding="utf8"))
    html = JSO_HTML.read_text(encoding="utf8")
    m = re.search(r'atob\("([^"]+)"\)', html)
    if not m:
        raise RuntimeError("Could not find embedded Sanfoundry corpus")
    return json.loads(gzip.decompress(base64.b64decode(m.group(1))).decode("utf8"))


EXTRA_CATEGORY = {
    "TECH2-1": "Object Oriented Programming",
    "TECH2-2": "Web Technologies",
    "TECH2-4": "Cloud Computing",
    "TECH3-2": "Software Engineering",
    "TECH3-3": "Artificial Intelligence & Machine Learning",
}

FIG_REF = re.compile(
    r"(\b(shown below|given below|following figure|above figure|below figure|in the (given )?figure|the (given )?figure|"
    r"venn diagram|shaded area|diagram below|diagram given|graph given|as shown in|figure shown|figure depicts)\b)",
    re.I,
)
FIG_VISUAL = re.compile(
    r"\b(figure|diagram|graph|venn|image|picture|chart|shaded|collinear|coinitial|vectors|triangle|circle|square|"
    r"polygon|lattice|tree|edges|regions|areas|nodes|vertices|arrows|axes|line segment|cube|dice|box|shape)\b",
    re.I,
)
FIG_TEXT_OK = re.compile(
    r"(figure of speech|sentence|passage|paragraph|word|phrase|statement|table|code|program|query|function|relation|"
    r"expression|set|text|letter|number|terms|case|scenario|rule|condition|data|list|options|format|nouns|adjective|"
    r"verb|preposition|article|clause|syllable|rhyme|metaphor|simile)",
    re.I,
)
CODE_REF = re.compile(
    r"(\boutput of the following\b|\bwhat (will|would) be the output\b|\bwhat is the output\b|"
    r"\bvalue of .{0,25} in (the )?following (python |c |java |perl |javascript )?(program|code|statement|expression)\b|"
    r"\bfollowing code\b|\bcode snippet\b|"
    r"\b(the )?following (python |c |c\+\+ |java |sql |perl |javascript |php |ruby |bash )?(program|code|code snippet)\b|"
    r"\bcode (given|shown) below\b|\bprogram (given|shown) below\b|\bthis (program|code)\b|\bgiven program\b|"
    r"\bfollowing python (statement|expression|function)\b)",
    re.I,
)
CODE_PRESENT = re.compile(
    r"(\bdef \b|\bint\s+\w|\bvoid\s+main|\bclass\s+\w|\bprintf\b|\bcout\b|\bfor\s*\(|\bif\s*\(|\bwhile\s*\(|"
    r"#include|System\.out|\bprint\(|\bmain\s*\(|\breturn\b|\becho\b|\bscanf\b|\bcin\b|\bstruct\b|\bfloat\b|"
    r"\bdouble\b|\bchar\b|\bpublic\b|\bstatic\b|\bSELECT\b|\bendl\b|\bsizeof\b|\bswitch\b|\bimport\b|"
    r"\bfunct\d|\bfunc\w*\(|\bx\s*=|\by\s*=|\bprint\s*\(|\bprint\s+[\'\"]|\bset\b\s*\(|\blen\(|\brange\(|\binput\(|"
    r"\bSUM\(|\bCOUNT\()",
    re.I,
)


def is_missing_context(question: str, options: list[str]) -> bool:
    """True when the stem refers to a figure/code block that is not present in text."""
    full = question + " " + " ".join(options)
    if FIG_REF.search(question) and FIG_VISUAL.search(question) and not FIG_TEXT_OK.search(question):
        return True
    if CODE_REF.search(question) and not CODE_PRESENT.search(full):
        return True
    return False


def qkey(question: str, options: list[str]) -> tuple:
    norm = lambda s: re.sub(r"\s+", " ", str(s or "")).strip().lower()
    return (norm(question), tuple(norm(o) for o in options))


def load_extras(paths: list[str]) -> list[dict]:
    items = []
    for p in paths:
        text = Path(p).read_text(encoding="utf8").strip()
        if text.startswith("["):
            items.extend(json.loads(text))
        else:
            items.extend(json.loads(line) for line in text.splitlines() if line.strip())
    return items


def merge_extras(raw: dict, extras: list[dict]) -> tuple[int, int]:
    """Append verified, deduplicated extra scraped questions to the raw corpus."""
    S, Q = raw["s"], raw["q"]
    sidx = {v: i for i, v in enumerate(S)}
    known = {qkey(r[0], r[1]) for r in Q}
    added = skipped = 0

    def sid(value: str) -> int:
        if value not in sidx:
            sidx[value] = len(S)
            S.append(value)
        return sidx[value]

    for e in extras:
        opts = e.get("o") or []
        if len(opts) != 4 or not e.get("q") or not isinstance(e.get("a"), int):
            continue
        k = qkey(e["q"], opts)
        if k in known:
            skipped += 1
            continue
        url = str(e.get("url", ""))
        title = str(e.get("title", "")).replace(" - Sanfoundry", "").strip()
        unit = map_unit("", title, url, title)
        if not unit:
            continue
        cat = EXTRA_CATEGORY.get(unit, "Sanfoundry MCQ")
        known.add(k)
        Q.append([
            e["q"], opts, e["a"], str(e.get("exp", "")),
            sid(cat), sid(title), sid(url), sid(title), sid(cat),
        ])
        added += 1
    return added, skipped


def load_restored(paths: list[str]) -> dict:
    """Load verified figure/code context recovered from archived Sanfoundry pages."""
    out: dict = {}
    for p in paths:
        path = Path(p)
        if not path.exists():
            continue
        if path.suffix == ".gz":
            data = json.loads(gzip.decompress(path.read_bytes()).decode("utf8"))
        else:
            data = json.loads(path.read_text(encoding="utf8"))
        for k, v in data.items():
            if isinstance(v, dict) and (v.get("code") or v.get("imgs")):
                # Normalize key through qkey so whitespace/case differences never miss
                try:
                    q, opts = json.loads(k)
                    out[qkey(q, opts)] = v
                except Exception:
                    pass
    return out


def map_unit(cat: str, topic: str, url: str, title: str) -> str | None:
    """Map one verified Sanfoundry page/question to an IO syllabus unit."""
    u = url.lower()
    t = topic.lower()
    c = cat.lower()

    # ---- General English -------------------------------------------------
    if c in ("english grammar", "english vocabulary & communication"):
        if "precis" in u:
            return "GE-1"
        if any(k in u for k in ("letter-writing", "letters-", "letter-format", "formal-letter")):
            return "GE-2"
        if any(k in u or k in t for k in ("comprehension", "passage")):
            return "GE-3"
        if any(k in u for k in (
            "sentence", "active-", "passive-", "voice", "narration", "speech",
            "tense", "conditional", "subjunctive", "conjunction", "clause",
            "transformation", "synthesis", "analysis", "interrogative",
            "exclamatory", "affirmative", "negative", "combination-",
        )):
            return "GE-6"
        if any(k in u for k in (
            "parts-of-speech", "article", "preposition", "modal", "auxiliary",
            "adjective", "adverb", "noun", "pronoun", "verb", "determiner",
            "gerund", "infinitive", "participle", "non-finite",
        )):
            return "GE-4"
        return "GE-5"

    # ---- General Studies -------------------------------------------------
    if c == "indian history" or "history" in u:
        return "GS-2"
    if c == "geography" or "geography" in u:
        return "GS-3"
    if c == "indian polity" or any(k in u for k in ("polity", "civics", "political-science", "constitution")):
        return "GS-4"
    if c == "economics" or "economics" in u:
        return "GS-5"
    if c == "environmental science" or any(k in u for k in ("environment", "biodiversity", "climate")):
        return "GS-6"
    if c in ("physics", "chemistry", "biology & forensic biology") and re.search(r"class-(9|10|11|12)", u):
        return "GS-7"

    # ---- Technical Paper I -----------------------------------------------
    if c == "discrete mathematics":
        return "TECH1-1"
    if c == "computer organization & architecture":
        return "TECH1-2"
    if c.startswith("operating systems"):
        return "TECH1-4"
    if "data-structure" in u or "data_structure" in u or any(k in u for k in DSA_ALGORITHMS):
        return "TECH1-3"

    # ---- Technical Paper II ----------------------------------------------
    if c in ("database management", "sql"):
        return "TECH2-3"
    if "cloud-computing" in u and c != "applied chemistry":
        return "TECH2-4"
    if any(k in u for k in (
        "concepts-oop", "object-oriented", "java-questions", "java-mcqs",
        "cplusplus-", "1000-python", "1000-c-plus-plus", "stl-algorithms",
    )):
        return "TECH2-1"
    if any(k in u for k in (
        "web-fundementals", "web-fundamentals", "php-overview", "putting-php-work",
        "web-technology", "html-", "css-", "javascript-", "php-", "bootstrap-",
        "angular-js", "react-js", "vue-js", "jq-", "jquery-", "ajax-",
    )):
        return "TECH2-2"

    # ---- Technical Paper III ---------------------------------------------
    if c in ("cyber security", "cryptography & hashing"):
        return "TECH3-4"
    if c in ("computer networks", "mobile computing"):
        return "TECH3-1"
    if c == "network security":
        if any(k in u for k in ("secure-shell", "secure-socket", "wireless-security", "802.11i")):
            return "TECH3-4"
        return "TECH3-1"
    if "software-engineering" in u or "software engineering" in t:
        return "TECH3-2"
    if any(k in u for k in (
        "artificial-intelligence", "fuzzy-techniques", "machine-learning",
        "expert-system", "neural-networks", "data-mining", "data-science",
    )) or re.search(r'(?:^|/)ai-', u):
        return "TECH3-3"
    if c == "computer fundamentals" and any(k in u for k in ("network-security", "encryption", "client-server")):
        return "TECH3-4" if "security" in u or "encryption" in u else "TECH3-1"

    return None


def build_rows(raw: dict, papers: set[str] | None = None,
               restored: dict | None = None) -> tuple[dict, Counter]:
    S = raw["s"]
    Q = raw["q"]
    restored = restored or {}
    out_strings: list[str] = []
    index: dict[str, int] = {}
    counts: Counter = Counter()

    def sid(value: str) -> int:
        if value not in index:
            index[value] = len(out_strings)
            out_strings.append(value)
        return index[value]

    rows = []
    for r in Q:
        cat, topic, url, title = S[r[4]], S[r[5]], S[r[6]], S[r[7]]
        unit_key = map_unit(cat, topic, url, title)
        if not unit_key:
            continue
        p, n = unit_key.split("-")
        if papers is not None and p not in papers:
            continue
        rest = restored.get(qkey(r[0], r[1]))
        code = str(rest.get("code") or "") if rest else ""
        img_ids = [sid(u) for u in (rest.get("imgs") or [])] if rest else []
        missing = 1 if is_missing_context(r[0], r[1]) else 0
        if missing and (code or img_ids):
            # Only clear the flag when the restored item actually resolves the
            # specific figure/code reason it was flagged for.
            fig_missing = bool(FIG_REF.search(r[0]) and FIG_VISUAL.search(r[0]) and not FIG_TEXT_OK.search(r[0]))
            code_missing = bool(CODE_REF.search(r[0]) and not CODE_PRESENT.search(r[0] + " " + " ".join(r[1])))
            if (not fig_missing or img_ids) and (not code_missing or code):
                missing = 0
                counts["__restored__"] += 1
        rows.append([
            r[0], r[1], r[2], r[3],
            sid(UNIT_LABEL[(p, n)]), sid(topic),
            sid(url), sid(title), sid(cat),
            missing, code, img_ids,
        ])
        counts[unit_key] += 1
        if missing:
            counts["__missing__"] += 1

    return {"s": out_strings, "q": rows}, counts


def make_coverage_html(total: int, counts: Counter, papers: set[str] | None = None,
                       base_total: int = 56949, extra_added: int = 0) -> str:
    sel_papers = [(pid, pname) for pid, pname in PAPERS if papers is None or pid in papers]
    paper_rows = []
    for pid, pname in sel_papers:
        us = UNITS[pid]
        n = sum(counts[f"{pid}-{num}"] for num, _ in us)
        paper_rows.append(
            f"<tr><td><b>{pid}</b> · {pname}</td><td>{len(us)}</td>"
            f"<td>{n:,}</td><td>{'✓ mapped' if n else '— gap'}</td></tr>"
        )
    unit_rows = []
    for pid, _ in sel_papers:
        for num, title in UNITS[pid]:
            c = counts[f"{pid}-{num}"]
            cls = ' class="gap"' if c == 0 else (' class="thin"' if c < 30 else "")
            unit_rows.append(
                f"<li{cls}><span>{UNIT_LABEL[(pid, num)]}</span><b>{c:,}</b></li>"
            )
    gap_labels = [
        UNIT_LABEL[(pid, num)]
        for pid, _ in sel_papers for num, _ in UNITS[pid]
        if counts[f"{pid}-{num}"] < 30
    ]
    gaps = (
        ", ".join(gap_labels) + " have zero or thin (<30) Sanfoundry coverage in the merged corpus."
        if gap_labels else "All syllabus units have at least 30 mapped Sanfoundry MCQs."
    )
    missing_n = counts.pop("__missing__", 0)
    restored_n = counts.pop("__restored__", 0)
    provenance = (
        f"Built from the <b>{base_total:,} verified Sanfoundry MCQs</b> already scraped in the JSO Cyber Forensic "
        f"corpus (5,410 source pages)"
        + (f" plus <b>{extra_added:,} newly fetched verified MCQs</b> from additional Sanfoundry chapter pages"
           if extra_added else "")
        + f". <b>{total:,}</b> questions were searched and mapped to the Informatics Officer syllabus below; "
          "every card keeps its original Sanfoundry question, options, answer, explanation and source link. "
          "No questions were invented."
        + (f" <b>{restored_n:,}</b> figure/code-dependent questions were restored verbatim from archived Sanfoundry page snapshots (embedded figures and exact code snippets)."
           if restored_n else "")
        + (f" <b>{missing_n:,}</b> remaining questions reference a figure/code block still unavailable in text; they are marked <b>⚠ Missing context</b>, excluded from scoring, and link to the original Sanfoundry source."
           if missing_n else "")
    )
    return f"""
  <section class="panel coverage-panel" aria-label="Coverage and provenance">
    <div class="panel-head">
      <h2>📌 Corpus, mapping &amp; coverage gaps</h2>
      <span class="cov-note">ICT Department syllabus · A-12038/68/2025-ICT, 30 July 2026</span>
    </div>
    <p class="cov-lead">{provenance}</p>
    <p class="cov-lead warn">
      <b>Live Sanfoundry search status:</b> the non-interactive <code>sanfoundry-mcq-saver</code> stack
      (cloudscraper / curl_cffi / headless Chromium) is Cloudflare-blocked (403). Additional chapter pages
      were discovered via the cleared desktop browser and fetched from archived snapshots of Sanfoundry
      pages, preserving each original source URL; deduplication removed repeated questions.
    </p>
    <div class="cov-grid">
      <table class="cov-table">
        <thead><tr><th>Paper</th><th>Units</th><th>Mapped MCQs</th><th>Status</th></tr></thead>
        <tbody>{''.join(paper_rows)}</tbody>
      </table>
      <div>
        <div class="cov-subhead">Unit-wise counts <span class="legend">· <em>gap</em> = 0 questions · <em>thin</em> = &lt;30</span></div>
        <ul class="cov-units">{''.join(unit_rows)}</ul>
      </div>
    </div>
    <p class="cov-lead gaps">
      <b>Known gaps:</b> {gaps} Use the Informatics Officer study app's own
      question bank for those units.
    </p>
  </section>
"""


def make_js(jso_app_js: str, total: int, storage_key: str, progress_prefix: str) -> str:
    js = jso_app_js
    js = js.replace("finna-sanfoundry-jso-mcq-test-v1", storage_key)
    js = js.replace("56,949", f"{total:,}")
    js = js.replace("sanfoundry-jso-progress-", progress_prefix)
    js = js.replace('[q.question, q.category, q.topic, q.sourceTitle, q.answerDisplay, q.explanation, ...(q.options || [])]',
                    '[q.question, q.code || "", q.category, q.topic, q.sourceTitle, q.sfCategory, q.answerDisplay, q.explanation, q.sourceUrl, ...(q.options || [])]')

    # Missing figure/code context handling (text-only scrape; source link preserved).
    js = js.replace(
        """function isWrong(q) {
  if (!isRevealed(q)) return false;
  const c = correctIndex(q), s = selectedIndex(q);
  return c >= 0 && s >= 0 && s !== c;
}""",
        """function isWrong(q) {
  if (!isRevealed(q)) return false;
  const c = correctIndex(q), s = selectedIndex(q);
  return c >= 0 && s >= 0 && s !== c;
}
function isMissing(q) { return !!q.missing; }""",
        1,
    )
    js = js.replace(
        """function computeStats(list) {
  let total = list.length, attempted = 0, correct = 0, wrong = 0, bookmarked = 0;
  for (let i = 0; i < total; i++) {
    const q = list[i];
    if (isBookmarked(q)) bookmarked++;
    if (isRevealed(q)) {
      attempted++;
      const c = correctIndex(q), s = selectedIndex(q);
      if (c >= 0 && s >= 0) {
        if (s === c) correct++;
        else wrong++;
      }
    }
  }
  const unattempted = total - attempted;
  const graded = correct + wrong;
  const pct = total ? Math.round((attempted / total) * 100) : 0;
  const acc = graded ? Math.round((correct / graded) * 100) : null;
  return { total, attempted, unattempted, correct, wrong, graded, bookmarked, pct, acc };
}""",
        """function computeStats(list) {
  let total = list.length, attempted = 0, correct = 0, wrong = 0, bookmarked = 0, missing = 0;
  for (let i = 0; i < total; i++) {
    const q = list[i];
    if (isBookmarked(q)) bookmarked++;
    if (isMissing(q)) { missing++; continue; }
    if (isRevealed(q)) {
      attempted++;
      const c = correctIndex(q), s = selectedIndex(q);
      if (c >= 0 && s >= 0) {
        if (s === c) correct++;
        else wrong++;
      }
    }
  }
  const answerable = total - missing;
  const unattempted = answerable - attempted;
  const graded = correct + wrong;
  const pct = answerable ? Math.round((attempted / answerable) * 100) : 0;
  const acc = graded ? Math.round((correct / graded) * 100) : null;
  return { total, answerable, attempted, unattempted, correct, wrong, graded, bookmarked, missing, pct, acc };
}""",
        1,
    )
    js = js.replace(
        """function filteredQuestions(ignoreSessionKeep = false) {
  const scoped = scopedQuestions();
  const st = state.status || 'all';
  if (st === 'all') return scoped;
  return scoped.filter(q => {
    if (st === 'unattempted') return !isRevealed(q) || (!ignoreSessionKeep && sessionKeepIds.has(q.id));
    if (st === 'attempted') return isRevealed(q);
    if (st === 'wrong') return isWrong(q);
    if (st === 'correct') return isCorrect(q);
    if (st === 'bookmarked') return isBookmarked(q);
    return true;
  });
}""",
        """function filteredQuestions(ignoreSessionKeep = false) {
  const scoped = scopedQuestions();
  const st = state.status || 'all';
  if (st === 'all') return scoped;
  return scoped.filter(q => {
    if (st === 'missing') return isMissing(q);
    if (isMissing(q)) return false;
    if (st === 'unattempted') return !isRevealed(q) || (!ignoreSessionKeep && sessionKeepIds.has(q.id));
    if (st === 'attempted') return isRevealed(q);
    if (st === 'wrong') return isWrong(q);
    if (st === 'correct') return isCorrect(q);
    if (st === 'bookmarked') return isBookmarked(q);
    return true;
  });
}""",
        1,
    )
    js = js.replace(
        """function pickOption(id, index) {
  const k = 'q' + id;
  state.selected[k] = index;
  state.revealed[k] = true;""",
        """function pickOption(id, index) {
  const _q = QUESTIONS_BY_ID.get(id);
  if (_q && _q.missing) return;
  const k = 'q' + id;
  state.selected[k] = index;
  state.revealed[k] = true;""",
        1,
    )
    js = js.replace(
        """  const pills = [
    { key: 'unattempted', label: 'Unattempted', count: scopedStats.unattempted, cls: '' },
    { key: 'all', label: 'All', count: scopedStats.total, cls: '' },
    { key: 'attempted', label: 'Attempted', count: scopedStats.attempted, cls: '' },
    { key: 'wrong', label: 'Wrong', count: scopedStats.wrong, cls: 'wrong' },
    { key: 'correct', label: 'Correct', count: scopedStats.correct, cls: 'correct' },
    { key: 'bookmarked', label: 'Bookmarked', count: scopedStats.bookmarked, cls: 'bookmarked' }
  ];""",
        """  const pills = [
    { key: 'unattempted', label: 'Unattempted', count: scopedStats.unattempted, cls: '' },
    { key: 'all', label: 'All', count: scopedStats.total, cls: '' },
    { key: 'attempted', label: 'Attempted', count: scopedStats.attempted, cls: '' },
    { key: 'wrong', label: 'Wrong', count: scopedStats.wrong, cls: 'wrong' },
    { key: 'correct', label: 'Correct', count: scopedStats.correct, cls: 'correct' },
    { key: 'bookmarked', label: 'Bookmarked', count: scopedStats.bookmarked, cls: 'bookmarked' },
    { key: 'missing', label: 'Missing context', count: scopedStats.missing || 0, cls: 'wrong' }
  ];""",
        1,
    )
    js = js.replace(
        """  const options = q.options || [];
  const optionsHtml = options.length
    ? `<ol class="options">${options.map((opt, i) => `
      <li><button type="button" class="${optionClasses(q, i)}" data-id="${q.id}" data-option="${i}">
        <span class="letter">${letter(i)}</span><span>${escapeHtml(opt)}</span>
      </button></li>`).join('')}</ol>`
    : `<div class="no-options">No separate options detected; use “Reveal answer”.</div>`;""",
        """  const options = q.options || [];
  const missingNote = q.missing ? `<div class="no-options" style="background:var(--amber-bg);border:1px solid rgba(217,119,6,.25);color:#92400e">⚠ Figure/code missing in scraped text. Use the source link to view the original diagram or code snippet. This question is excluded from scoring.</div>` : '';
  const optionsHtml = options.length
    ? `${missingNote}<ol class="options">${options.map((opt, i) => `
      <li><button type="button" class="${optionClasses(q, i)}" data-id="${q.id}" data-option="${i}" ${q.missing ? 'disabled' : ''}>
        <span class="letter">${letter(i)}</span><span>${escapeHtml(opt)}</span>
      </button></li>`).join('')}</ol>`
    : `${missingNote}<div class="no-options">${q.missing ? 'Missing figure/code context — open source to answer this question.' : 'No separate options detected; use “Reveal answer”.'}</div>`;""",
        1,
    )
    js = js.replace(
        """  let statusChip = '';
  let cardCls = 'question-card';
  if (revealed) {
    cardCls += ' revealed';
    if (isCorrect(q)) { cardCls += ' is-correct'; statusChip = '<span class="status-chip ok">✓ Correct</span>'; }
    else if (isWrong(q)) { cardCls += ' is-wrong'; statusChip = '<span class="status-chip bad">✗ Wrong</span>'; }
    else { statusChip = '<span class="status-chip rev">Revealed</span>'; }
  }""",
        """  let statusChip = '';
  let cardCls = 'question-card';
  if (q.missing) { cardCls += ' revealed'; statusChip = '<span class="status-chip rev" style="background:var(--amber-bg);color:#92400e">⚠ Missing context</span>'; }
  else if (revealed) {
    cardCls += ' revealed';
    if (isCorrect(q)) { cardCls += ' is-correct'; statusChip = '<span class="status-chip ok">✓ Correct</span>'; }
    else if (isWrong(q)) { cardCls += ' is-wrong'; statusChip = '<span class="status-chip bad">✗ Wrong</span>'; }
    else { statusChip = '<span class="status-chip rev">Revealed</span>'; }
  }""",
        1,
    )
    js = js.replace(
        """    <div class="reveal-row">
      <button type="button" class="btn primary reveal-btn" data-id="${q.id}">${revealed ? 'Hide answer' : 'Reveal answer'}</button>
      ${selected >= 0 ? `<span class="progress-label">Picked <b>${letter(selected)}</b>${revealed && correct >= 0 ? (selected === correct ? ' · Correct' : ' · Incorrect') : ''}</span>` : ''}
    </div>""",
        """    <div class="reveal-row">
      ${q.missing ? `<a class="btn primary" href="${escapeHtml(q.sourceUrl)}" target="_blank" rel="noopener noreferrer">Open source ↗</a><span class="progress-label">Original Sanfoundry page has the figure/code.</span>` : `<button type="button" class="btn primary reveal-btn" data-id="${q.id}">${revealed ? 'Hide answer' : 'Reveal answer'}</button>`}
      ${!q.missing && selected >= 0 ? `<span class="progress-label">Picked <b>${letter(selected)}</b>${revealed && correct >= 0 ? (selected === correct ? ' · Correct' : ' · Incorrect') : ''}</span>` : ''}
    </div>""",
        1,
    )
    # Render restored code blocks and embedded figure images in question cards
    # (both Practice and List views call renderQuestionCard).
    anchor = '  const options = q.options || [];\n  const missingNote ='
    assert anchor in js, "renderQuestionCard options anchor not found"
    js = js.replace(anchor,
        '  const contextHtml = `${q.code ? `<pre class="qcode">${escapeHtml(q.code)}</pre>` : \'\'}`\n'
        '    + `${(q.images && q.images.length) ? `<div class="qfigs">${q.images.map((src, k) => `<img class="qimg" src="${src}" alt="Question figure ${k + 1}" loading="lazy">`).join(\'\')}</div>` : \'\'}`;\n'
        + anchor, 1)
    q_anchor = '    <h2 class="question-text">${escapeHtml(q.question)}</h2>\n    ${optionsHtml}'
    assert q_anchor in js, "renderQuestionCard question-text anchor not found"
    js = js.replace(q_anchor,
        '    <h2 class="question-text">${escapeHtml(q.question)}</h2>\n'
        '    ${contextHtml}\n    ${optionsHtml}', 1)

    js = js.replace("All categories", "All units")
    js = js.replace("categories started", "units started")
    js = js.replace("Categories Overview", "Syllabus Units Overview")
    js = js.replace("No categories match this filter.", "No syllabus units match this filter.")
    js = js.replace("← All Categories", "← All Units")
    js = js.replace("Sources in Category", "Sanfoundry pages in unit")
    js = js.replace("'All Categories'", "'All Units'")
    js = js.replace("All ${fmt(cd.sourceList.length)} sources in ${escapeHtml(state.category)}",
                    "All ${fmt(cd.sourceList.length)} Sanfoundry topics in this unit")
    js = js.replace("All sources (${fmt(TOTAL_SOURCES)} — pick category to narrow)",
                    "All Sanfoundry topics (${fmt(TOTAL_SOURCES)} — pick unit to narrow)")
    js = js.replace('title="Filter strictly to this category"', 'title="Filter strictly to this syllabus unit"')
    js = js.replace('title="Filter strictly to this source"', 'title="Filter strictly to this Sanfoundry topic"')
    js = js.replace('title="Clear category"', 'title="Clear unit"')

    # Add paper-level navigation on top of the 26 category (unit) scopes.
    js = js.replace(
        "  category: '',\n  source: '',",
        "  paper: '',\n  category: '',\n  source: '',",
        1,
    )
    js = js.replace(
        "      category: state.category,\n      source: state.source,",
        "      paper: state.paper,\n      category: state.category,\n      source: state.source,",
        1,
    )
    js = js.replace(
        "    if (saved.category && CATEGORY_DATA.has(saved.category)) state.category = saved.category;",
        "    if (saved.paper && PAPERS.includes(saved.paper)) state.paper = saved.paper;\n"
        "    if (saved.category && CATEGORY_DATA.has(saved.category)) state.category = saved.category;",
        1,
    )
    js = js.replace(
        "function save() {",
        "const PAPERS = [...new Set(CATEGORIES.map(c => c.split(' · ')[0]))].sort();\n"
        "const categoriesForPaper = p => p ? CATEGORIES.filter(c => c.startsWith(p + ' · ')) : CATEGORIES;\n"
        "function setPaper(p) {\n"
        "  state.paper = PAPERS.includes(p) ? p : '';\n"
        "  state.category = '';\n"
        "  state.source = '';\n"
        "  state.limit = 80;\n"
        "  state.focusId = null;\n"
        "  sessionKeepIds.clear();\n"
        "  save();\n"
        "  rebuildScopeSelects();\n"
        "  render();\n"
        "}\n"
        "function save() {",
        1,
    )
    js = js.replace(
        "  state.category = '';\n  state.source = '';\n  state.query = '';",
        "  state.paper = '';\n  state.category = '';\n  state.source = '';\n  state.query = '';",
        1,
    )
    js = js.replace(
        "  const catOpts = [`<option value=\"\">All units (${CATEGORIES.length})</option>`];\n  for (const c of CATEGORIES) {",
        "  const pOpts = [`<option value=\"\">All papers (${PAPERS.length})</option>`];\n"
        "  for (const p of PAPERS) pOpts.push(`<option value=\"${escapeHtml(p)}\">${escapeHtml(p)} (${categoriesForPaper(p).length} units)</option>`);\n"
        "  $('paperFilter').innerHTML = pOpts.join('');\n"
        "  $('paperFilter').value = state.paper || '';\n"
        "  const visCats = categoriesForPaper(state.paper);\n"
        "  const catOpts = [`<option value=\"\">All units (${visCats.length})</option>`];\n  for (const c of visCats) {",
        1,
    )
    js = js.replace(
        "  const hasScope = !!(state.category || state.source || (state.query || '').trim());",
        "  const hasScope = !!(state.paper || state.category || state.source || (state.query || '').trim());",
        1,
    )
    js = js.replace(
        "  if (state.category) {\n    crumbs.push(`<span class=\"scope-tag\">",
        "  if (state.paper) {\n    crumbs.push(`<span class=\"scope-tag\"><span>${escapeHtml(state.paper)}</span><button type=\"button\" data-clear=\"paper\" title=\"Clear paper\">×</button></span>`);\n  }\n"
        "  if (state.category) {\n    crumbs.push(`<span class=\"scope-tag\">",
        1,
    )
    js = js.replace(
        "  let catRows = CATEGORIES.map(name => {",
        "  let catRows = categoriesForPaper(state.paper).map(name => {",
        1,
    )
    js = js.replace(
        "Categories Overview (${catRows.length} / ${CATEGORIES.length})",
        "Syllabus Units Overview (${catRows.length} / ${categoriesForPaper(state.paper).length})",
        1,
    )
    js = js.replace(
        "  if (btn.dataset.clear === 'category') {",
        "  if (btn.dataset.clear === 'paper') {\n    setPaper('');\n    return;\n  }\n  if (btn.dataset.clear === 'category') {",
        1,
    )
    js = js.replace(
        "  $('categoryFilter').addEventListener('change',",
        "  $('paperFilter').addEventListener('change', () => setPaper($('paperFilter').value));\n"
        "  $('categoryFilter').addEventListener('change',",
        1,
    )
    js = js.replace(
        "window.CATEGORIES = CATEGORIES;",
        "window.PAPERS = PAPERS;\nwindow.CATEGORIES = CATEGORIES;",
        1,
    )
    # Expose Sanfoundry subject in compact list / card metadata where helpful.
    js = js.replace(
        "<span>${escapeHtml(q.category)}</span>",
        "<span>${escapeHtml(q.category)}</span>\n          <span>${escapeHtml(q.sfCategory)}</span>",
        1,
    )
    js = js.replace(
        """  // Global header stats
  const globalStats = computeStats(QUESTIONS);
  $('globalDone').textContent = fmt(globalStats.attempted);
  $('globalTotal').textContent = fmt(globalStats.total);
  $('globalPct').textContent = globalStats.pct + '%';""",
        """  // Global header stats
  const globalStats = computeStats(QUESTIONS);
  $('globalDone').textContent = fmt(globalStats.attempted);
  $('globalTotal').textContent = fmt(globalStats.answerable ?? globalStats.total);
  $('globalPct').textContent = globalStats.pct + '%';""",
        1,
    )
    return js


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--technical-only", action="store_true",
                    help="build a Technical Papers I-III only standalone (excludes GE and GS)")
    ap.add_argument("--extra", nargs="*", default=[],
                    help="additional verified Sanfoundry scrape JSON / JSONL files to merge")
    ap.add_argument("--restore", nargs="*", default=[str(RESTORE_PATH)] if RESTORE_PATH.exists() else [],
                    help="restored figure/code context JSON extracted from archived Sanfoundry pages")
    args = ap.parse_args()
    technical = args.technical_only
    papers = {"TECH1", "TECH2", "TECH3"} if technical else None
    out_html = (
        ROOT / "public" / "sanfoundry-informatics-officer-technical-mcq-test.html"
        if technical else OUT_HTML
    )
    storage_key = (
        "finna-sanfoundry-io-technical-mcq-test-v1" if technical
        else "finna-sanfoundry-informatics-officer-mcq-test-v1"
    )
    progress_prefix = (
        "sanfoundry-io-technical-progress-" if technical
        else "sanfoundry-informatics-officer-progress-"
    )
    title = ("Sanfoundry MCQ — IO Technical Papers I-III" if technical
             else "Sanfoundry MCQ — MPSC Informatics Officer")
    heading = ("Sanfoundry Informatics Officer · Technical Papers" if technical
               else "Sanfoundry Informatics Officer MCQ Bank")
    subtitle = ("ICT Dept. syllabus (30 July 2026) · Technical I-III (600 marks), 12 units · offline, self-contained"
                if technical else
                "ICT Dept. syllabus (30 July 2026) · 5 papers, 26 units · offline, self-contained")
    scope_label = "technical-paper" if technical else "Informatics Officer"

    jso = JSO_HTML.read_text(encoding="utf8")
    css = jso[jso.find("<style>") : jso.find("</style>") + 8]
    css = css.replace("</style>", """
/* IO-specific additions */
.scope-controls{grid-template-columns:minmax(130px,.7fr) minmax(200px,1.2fr) minmax(200px,1.2fr) minmax(170px,1fr) auto}
.coverage-panel{background:linear-gradient(180deg,#fff,#f8fafc)}
.cov-note{font-size:.76rem;color:var(--muted)}
.cov-lead{margin:8px 0;font-size:.86rem;color:#334155}
.cov-lead.warn{background:var(--amber-bg);border:1px solid rgba(217,119,6,.25);border-radius:10px;padding:9px 12px;color:#78350f}
.cov-lead.gaps{background:#eff6ff;border:1px solid rgba(37,99,235,.18);border-radius:10px;padding:9px 12px;color:#1e3a8a}
.cov-lead code{font-family:var(--mono);font-size:.82em}
.cov-grid{display:grid;grid-template-columns:minmax(260px,.9fr) minmax(300px,1.1fr);gap:16px;margin-top:12px}
.cov-table{width:100%;border-collapse:collapse;font-size:.84rem}
.cov-table th,.cov-table td{text-align:left;padding:7px 9px;border-bottom:1px solid var(--line)}
.cov-table th{font-size:.74rem;text-transform:uppercase;letter-spacing:.04em;color:var(--muted)}
.cov-subhead{font-weight:800;font-size:.86rem;margin-bottom:8px}
.cov-subhead .legend{font-weight:500;color:var(--muted);font-size:.78rem}
.cov-units{list-style:none;margin:0;padding:0;display:grid;gap:4px;max-height:330px;overflow:auto}
.cov-units li{display:flex;justify-content:space-between;gap:10px;padding:5px 9px;border:1px solid var(--line);border-radius:8px;background:#fff;font-size:.8rem}
.cov-units li.gap{background:var(--bad-bg);border-color:rgba(185,28,28,.25);color:var(--bad)}
.cov-units li.thin{background:var(--amber-bg);border-color:rgba(217,119,6,.25)}
pre.qcode{margin:0 0 12px;padding:12px 14px;background:#0f172a;color:#e2e8f0;border-radius:10px;font-family:var(--mono);font-size:.85rem;line-height:1.5;overflow-x:auto;white-space:pre;tab-size:4}
.qfigs{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 12px}
.qimg{max-width:100%;max-height:420px;border:1px solid var(--line);border-radius:10px;background:#fff;padding:6px;object-fit:contain}
@media (max-width:960px){.scope-controls{grid-template-columns:1fr 1fr}.cov-grid{grid-template-columns:1fr}}
@media (max-width:600px){.scope-controls{grid-template-columns:1fr}}
</style>""")

    raw = load_corpus()
    base_total = len(raw["q"])
    extra_added = extra_skipped = 0
    if args.extra:
        extras = load_extras(args.extra)
        extra_added, extra_skipped = merge_extras(raw, extras)
        print(f"Merged {extra_added:,} new verified questions ({extra_skipped:,} duplicates skipped) from {len(args.extra)} extra file(s)")
    restored = load_restored(args.restore)
    if args.restore:
        print(f"Loaded {len(restored):,} restored figure/code contexts from {len(args.restore)} file(s)")
    out_raw, counts = build_rows(raw, papers, restored)
    total = len(out_raw["q"])
    blob = base64.b64encode(gzip.compress(json.dumps(out_raw, separators=(",", ":"), ensure_ascii=False).encode("utf8"), mtime=0)).decode("ascii")

    app_js = jso[jso.find("const STORAGE_KEY") : jso.find("</script>", jso.find("const STORAGE_KEY"))]
    app_js = app_js.rsplit("})();", 1)[0].rstrip()
    app_js = make_js(app_js, total, storage_key, progress_prefix)
    coverage = make_coverage_html(total, counts, papers, base_total, extra_added)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Offline standalone Sanfoundry MCQ study app mapped to the {scope_label} papers of the MPSC Informatics Officer syllabus (ICT Department notification, 30 July 2026).">
<title>{title}</title>
{css}
</head>
<body>
<div class="shell">
  <header class="app-header">
    <div class="brand-row">
      <div class="brand-mark">IO</div>
      <div>
        <h1>{heading}</h1>
        <p class="subtitle">{subtitle}</p>
      </div>
    </div>
    <nav class="view-tabs" aria-label="Views">
      <button type="button" class="tab-btn" data-view="dashboard">📊 Dashboard</button>
      <button type="button" class="tab-btn" data-view="focus">🎯 Practice</button>
      <button type="button" class="tab-btn" data-view="list">📋 List</button>
    </nav>
    <div class="header-mini-stat">
      <span><b id="globalDone">0</b> / <b id="globalTotal">0</b> (<b id="globalPct">0%</b>)</span>
    </div>
  </header>

  {coverage}

  <section class="scope-bar" aria-label="Strict Scope Filters">
    <div class="scope-controls">
      <select id="paperFilter" class="select" aria-label="Paper"></select>
      <select id="categoryFilter" class="select" aria-label="Syllabus unit"></select>
      <select id="sourceFilter" class="select" aria-label="Sanfoundry source page"></select>
      <input id="search" class="search" type="search" placeholder="Search within current scope…" autocomplete="off">
      <button id="clearFilters" class="btn ghost" type="button">Clear scope</button>
    </div>
    <div id="scopeBanner" class="scope-banner"></div>
  </section>

  <div id="appContent">
    <div class="empty">Loading {total:,} syllabus-mapped Sanfoundry questions…</div>
  </div>

  <footer class="utility-row">
    <div>
      Self-contained offline bank · {total:,} verified Sanfoundry MCQs mapped to the Informatics Officer syllabus · Progress saved in browser localStorage.
      <span id="shownCount"></span>
    </div>
    <div class="utility-btns">
      <button id="exportProgress" class="btn sm ghost" type="button">Export progress</button>
      <button id="importProgress" class="btn sm ghost" type="button">Import progress</button>
      <input id="importFile" type="file" accept="application/json" style="display:none">
      <button id="resetScopeBtn" class="btn sm danger" type="button">Reset scope</button>
      <button id="resetAllBtn" class="btn sm danger" type="button">Reset all</button>
    </div>
  </footer>
</div>
<script>
window.__appReady = (async () => {{
const bytes = Uint8Array.from(atob("{blob}"), c => c.charCodeAt(0));
const RAW = JSON.parse(await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).text());
const STR = RAW.s;
const QUESTIONS = RAW.q.map((r, i) => ({{
  id: i + 1,
  question: r[0],
  options: r[1],
  correctIndex: r[2],
  explanation: r[3],
  missing: r[9] === 1,
  code: r[10] || '',
  images: (r[11] || []).map(si => STR[si]),
  category: STR[r[4]],
  topic: STR[r[5]],
  sourceUrl: STR[r[6]],
  sourceTitle: STR[r[7]],
  sfCategory: STR[r[8]],
  answer: r[2] >= 0 && r[2] < 4 ? 'abcd'[r[2]] : '',
  answerDisplay: r[2] >= 0 && r[1] && r[1][r[2]] != null ? String.fromCharCode(65 + r[2]) + '. ' + r[1][r[2]] : ''
}}));

const QUESTIONS_BY_ID = new Map();
const CATEGORY_DATA = new Map();
const SOURCE_TO_CATEGORY = new Map();
for (const q of QUESTIONS) {{
  QUESTIONS_BY_ID.set(q.id, q);
  let cd = CATEGORY_DATA.get(q.category);
  if (!cd) {{
    cd = {{ name: q.category, questions: [], sources: new Map(), sourceList: [] }};
    CATEGORY_DATA.set(q.category, cd);
  }}
  cd.questions.push(q);
  let sd = cd.sources.get(q.topic);
  if (!sd) {{
    sd = {{ name: q.topic, category: q.category, questions: [] }};
    cd.sources.set(q.topic, sd);
    cd.sourceList.push(sd);
    SOURCE_TO_CATEGORY.set(q.topic, q.category);
  }}
  sd.questions.push(q);
}}
const CATEGORIES = [...CATEGORY_DATA.keys()].sort((a, b) => a.localeCompare(b));
for (const cd of CATEGORY_DATA.values()) cd.sourceList.sort((a, b) => a.name.localeCompare(b.name));
const SOURCES = [...SOURCE_TO_CATEGORY.keys()].sort((a, b) => a.localeCompare(b));
const TOTAL_SOURCES = SOURCES.length;

{app_js}
}})();
window.__appReady.then(() => {{ window.__appDone = true; }});
</script>
</body>
</html>
"""
    out_html.write_text(html, encoding="utf8")
    print(f"Wrote {out_html} ({out_html.stat().st_size:,} bytes)")
    real_units = sum(1 for k in counts if not k.startswith('__'))
    print(f"Mapped {total:,} of {len(raw['q']):,} verified Sanfoundry MCQs across {real_units} units")
    for pid, _ in PAPERS:
        if papers is not None and pid not in papers:
            continue
        print(f"  {pid}: " + ", ".join(f"U{num}={counts[f'{pid}-{num}']}" for num, _ in UNITS[pid]))


if __name__ == "__main__":
    main()
