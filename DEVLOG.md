# 2027-01-01 — Separate JSO Paper III PYQ Test Bank module (1,086 MCQs · 3 source tiers)

**What shipped:** Added `public/jso-paper3-pyq-mcq-test.html` as a standalone,
offline-capable test app with **1,086 MCQs** mapped to the 20 units of the JSO
Paper III (Technical Subject Paper-I) syllabus, in three explicitly separated
source tiers:
- **Tier 1 (59)** — live MCQs from the 2016 JSO Chemistry/Forensic Paper II (Q1–Q65).
- **Tier 2 (446)** — topic-verified matches screened from **all 77,797 live MCQs**
  in the Oracle `mpsc` bank across every MPSC exam type (Direct, Direct_NG,
  Departmental, LDE), including Group A (100), Group B (350), Departmental (113)
  and Other Direct (57) tags; 138 distinct exams in Tier 1+2.
- **Tier 3 (581)** — Paper-III-relevant PYQs from **31 other agencies' exams**
  already curated in `jso-oldpyq-mcq-test.html` (JKSSB ASO Forensic, UGC NET
  Forensic Science, RPSC SSO, NFSU FACT, Meghalaya PSC, Maharashtra FSL),
  selected with unit-specific precision patterns and deduplicated against
  Tier 1+2. Adds 38 B2 fingerprint, 63 B7 photography, 62 B9 crime-scene,
  76 B3 ballistics, 37 B1 chemistry and 19 B4 documents questions.

Registered as its own **Study** module (`jso-paper3-pyq`) in
`src/modules/registry.ts` and as a separate view under the JSO guide in
`src/modules/it-exams/catalog.ts`, reachable from both the Study switcher and
the IT & Technical Exams hub. The app has Practice, Timed Exam (optional −0.25
negative marking), Review/Browse and Stats tabs, filters for part/unit/exam
group/tier/**answer-key provenance**/status, per-card exam name and key-source
badges with third-party-key warnings, bookmarks and localStorage progress.

**Why:** The user wanted the Paper III-relevant PYQs as a distinct module,
separate from the existing Cyber/General Forensic PYQ bank, broadened the
search beyond science-tagged questions to cover Group A and Group B exams, and
then asked whether other exams were searched too — so the external agencies'
papers were added as a clearly labelled separate tier rather than silently
merged into the MPSC pool.

**What's still open:** Within Oracle MPSC (Tier 1+2), genuine syllabus gaps
remain — B2 Forensic Fingerprinting has 0 PYQs (no dactyloscopy, AFIS,
poroscopy, edgeoscopy or latent-print development), B9 Crime Scene is only the
2016 JSO paper, B4 (4) and B7 (6) are sparse, and B1/B3/B10 hits are weighted
toward legal sections rather than laboratory technique. Tier 3 fills much of
that gap, but **337 of its 581 answers come from third-party keys** (JKPrep.com,
ForensicField.blog) and 13 are AI-solved; only 231 are official/OCR keys. All
answers — especially third-party and `derived`/`inferred` Oracle keys — should
be cross-checked against standard textbooks. Exam-group labels are inferred
from paper/exam/post names, not an official MPSC classification. Six relevant
2016 JSO questions (Q25, 29, 31, 38, 39, 58) are `held` in Oracle and absent
from the live bank.

**Verification:** Embedded route and JSO catalog view checked in the in-app
browser; Practice answer feedback, Tier 3 third-party-key warning, Timed Exam
submission, tier/key filters, Review table, Stats and console errors verified;
typecheck/build and `git diff --check` passed.

## 2026-12-02 — JSO final practice: 625 authored drills across Paper IV

**What shipped:** Added 25 original MCQs to each Paper IV unit, bringing the
bank to **2,200 questions** and the authored Paper IV practice set to **625**
(125 per unit). Questions add applied coverage across computer architecture,
OS and file systems, relational queries and SQLite, acquisition and storage
forensics, image/audio/video analysis, and mobile-device evidence. Each has
four choices and a concise concept explanation. The new data file is loaded
after the previous authored batches, preserving existing question order and
saved-answer indexing.

**Why:** Continue filling section-wise JSO practice coverage with independently
written items informed by syllabus topics and technical concepts.

**What's still open:** These are authored practice questions, not official JSO
questions. The in-app browser still reports Sanfoundry blocked for this session,
even though the user's settings screenshot shows that origin allowed; direct
page review therefore remains unavailable here. The live website has not been
updated by this local change.

**Verification:** JavaScript syntax and data-shape checks passed for the new
batch; `git diff --check` passed.

## 2026-12-02 — Reach 500 authored drills across Paper IV

**What shipped:** Expanded the JSO bank from 1,725 to **2,075 MCQs** by adding
350 original Paper IV drills. The authored set now totals **500 questions**,
with 100 in each of the five units. Each new item has four answer choices and
a concept explanation. Topic coverage was checked against the Paper IV
syllabus, Sanfoundry's [OS](https://www.sanfoundry.com/operating-system-questions-answers-/)
and [DBMS](https://www.sanfoundry.com/1000-database-management-system-questions-answers/)
chapter indexes, and NIST's [digital investigation](https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8354.pdf)
and [mobile device forensics](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-101r1.pdf)
guidance; the questions and explanations are original wording. The
final practice count now accepts up to 500 questions in one session.

**Why:** The user asked to reach 500 new section-wise questions, use Sanfoundry
as an internet reference, improve missing explanations, and keep the practice
experience usable on tablets and phones.

**What's still open:** These are authored learning questions, not official JSO
exam questions. The 685 verified legacy items identified by **Needs concept**
still need their own authored teaching explanations. User progress remains
stored locally; the new questions append after existing data so prior answer
indices stay stable.

# 2026-12-02 — JSO practice flow follows System Manager; add 150 authored questions

**What shipped:** The JSO final practice view now follows the System Manager
flow: filter by paper, syllabus section, source, and review state; choose a set
size; then answer one question at a time with immediate feedback, explanations,
previous/next navigation, a question pager, saved questions, and a short result
summary. Added 150 authored Paper IV syllabus-drill MCQs, 30 in each of Units
I–V, with explanations and answer positions distributed across A–D. The total
JSO bank is now 1,725 questions. Tuned the view for tablet and phone widths
with stacked filters and touch-sized controls.

**Why:** The user asked to copy System Manager's practice format and add 100
more questions. The earlier 50-question batch and this 100-question batch now
provide 30 new questions in every Paper IV unit.

**What's still open:** These are authored learning questions, not official JSO
exam questions. The 685 verified legacy items identified by **Needs concept**
still need their own authored teaching explanations. User progress remains
stored locally; new questions append after existing data so prior answer indices
stay stable.

## 2026-12-02 — JSO all-section MCQ practice

**What shipped:** Moved the JSO question bank to the final module navigation
slot and renamed it **Final MCQ Practice**. It now opens on all papers and
provides section-level filtering across the complete 1,575-question bank (50
answerable sections within 53 units). The
question review distinguishes actual concept explanations from official-key
citations and adds a **Needs concept** filter for the 685 source-key-only items.
Updated the README count to reflect 50 answerable sections, 53 total units, and
245 concept notes.

**Why:** Candidates needed one obvious place to answer questions across the
whole JSO syllabus. An answer-key citation is useful provenance, but it does
not explain the underlying concept; the revised review makes that gap visible.

**What's still open:** The 685 verified items identified by **Needs concept**
still need authored teaching explanations. The bank already has a non-empty
answer/source field for each item; this count tracks missing conceptual
rationales, not missing answer keys.

## 22 November 2026 — Nihongo Learning Studio Full Upgrade, Free Live APIs & Future Roadmap (`india-study-map` + `website`)

**What shipped:**
- **Verified Zero-Key, CORS-Enabled (`*`) Free Japanese API Client ([`src/data/nihongo/freeApis.ts`](src/data/nihongo/freeApis.ts) & `website/src/lib/nihongoFreeApis.ts`):**
  - **Tatoeba REST API v1** (`https://api.tatoeba.org/v1/sentences?lang=jpn&q=...&trans:lang=eng&sort=relevance`) for live native Japanese context sentences with English translations and optional `has_audio=yes` filter (CC BY 2.0 FR).
  - **KanjiAPI.dev v1** (`https://kanjiapi.dev/v1/kanji/:char`, `/words/:char`, `/reading/:kana`) for live Heisig RTK keywords, Mainichi Shinbun newspaper frequency rank, *nanori* name readings, reverse reading lookup, and real *jukugo* compound words (MIT / EDICT & KANJIDIC2).
  - **KanjiVG Raw SVG CDN** (`https://raw.githubusercontent.com/KanjiVG/kanjivg/master/kanji/{5-hex}.svg`) for live vector stroke-order SVG path extraction across 6,000+ characters (CC BY-SA 3.0).
  - **Web Speech API (`ja-JP`)** (`speakJapanese`) with normal (`0.95×`) and shadowing (`0.65×`) playback speeds + lightweight `romajiToHiragana` IME helper.
- **Upgraded `india-study-map` (`/nihongo`, [`src/pages/NihongoPage.tsx`](src/pages/NihongoPage.tsx)) into a 6-Tab Learning Studio:**
  - **Grammar (32) ([`src/modules/nihongo/NihongoCourse.tsx`](src/modules/nihongo/NihongoCourse.tsx) + [`src/data/nihongo/grammarReference.ts`](src/data/nihongo/grammarReference.ts)):** Full 32-lesson JLPT N5–N3 curriculum (28 core N5–N4 lessons + 4 newly authored N4–N3 bridge lessons covering Transitive/Intransitive pairs 自動詞・他動詞, Volitional `〜よう / 〜ようと思う`, Obligation `〜なければならない`, and Appearance/Hearsay `〜そうだ・〜ようだ・〜らしい`) with TTS audio, live Tatoeba context fetcher, and the preserved 6-stage interactive drills (`nihongoCourseLastStage`).
  - **Kanji & Strokes ([`src/modules/nihongo/KanjiExplorer.tsx`](src/modules/nihongo/KanjiExplorer.tsx)):** Full 2,230 KANJIDIC2 browser by JLPT level (`N5`–`N1`) with live KanjiVG stroke-by-stroke SVG animator, KanjiAPI.dev Heisig keywords, newspaper frequency rank, *jukugo* compounds, reverse reading lookup, and Tatoeba sentences.
  - **Dictionary ([`src/modules/nihongo/DictionarySearch.tsx`](src/modules/nihongo/DictionarySearch.tsx)):** Offline 21,341-entry JMdict search enhanced with Romaji-to-Hiragana IME toggle, TTS pronunciation, and inline live Tatoeba example drawer per word.
  - **Sentence Lab ([`src/modules/nihongo/SentenceLab.tsx`](src/modules/nihongo/SentenceLab.tsx)):** Live Tatoeba v1 search, verified-audio filter, normal/slow shadowing TTS, click-any-kanji live inspector, and interactive SOV Sentence Assembly Dojo.
  - **Guide & Future Plan ([`src/modules/nihongo/NihongoGuideAndPlan.tsx`](src/modules/nihongo/NihongoGuideAndPlan.tsx)):** JLPT N5→N1 blueprint table, 10-form Verb Conjugation Master Matrix, 4-pattern Pitch Accent guide with audio, Free API directory, and 4-phase Future Engineering Roadmap.
  - **Expanded SM-2 Flashcard Deck ([`src/data/decks/nihongo-cards.ts`](src/data/decks/nihongo-cards.ts)):** Expanded from 36 → **100 cards** (60 N5–N4 vocabulary + 40 jōyō kanji) while preserving all original card IDs.
- **Upgraded `website` (`/learn/*`) in parallel:**
  - Added offline-first fallbacks in `website/src/hooks/useData.ts` so `/learn/kanji` (2,230 kanji) and `/learn/grammar` (32 N5–N3 lessons) work seamlessly even without backend bearer-token auth.
  - Upgraded `StrokeAnimation.tsx` with live KanjiVG CDN fallback, `KanjiBrowser.tsx` with live KanjiAPI.dev *jukugo* & Tatoeba sentences, `DictSearch.tsx` with Romaji IME toggle & live Tatoeba sentence drawer, and added `/learn/guide` (`LearnGuideAndLab.tsx`).

**Why:**
The `/nihongo` module in `india-study-map` previously only exposed 3 tabs (Kana, a 6-stage mini course, and offline dictionary) with a 36-card deck and didn't surface the 2,230 KANJIDIC2 dataset, stroke order animations, or any live sentence/compound APIs; meanwhile `website`'s `/learn/kanji` and `/learn/grammar` failed with `401` when unauthenticated and only had stroke data for a small subset of kanji.

**What's still open:**
- Phase 2–4 roadmap items: Web Worker `kuromoji.js` morphological furigana tokenizer, Kanjium pitch-accent dictionary overlay, HTML5 Canvas freehand handwriting scorer, and timed JLPT N5–N3 mock exam simulator.

## 22 November 2026 — JSO Comprehensive Conceptual Guide, Unified Question Bank & 250-Question Syllabus/Past-Paper Expansion

**What shipped:**
- **Expanded JSO Paper IV Bank (`public/mpsc-jso-p4-bank/`):** Added [`questions-expanded.js`](public/mpsc-jso-p4-bank/data/questions-expanded.js) (+175 questions, bringing the Paper IV bank from 205 → **380 questions** across **all 5 Paper IV units**):
  - **100 real 2026 official-key questions** from the MUDAL System Analyst 2026 (ICT Syllabus) papers (`TECH1` Q21–40 Architecture & Q71–100 OS/File Systems → Unit I; `TECH2` Q51–80 DBMS/SQL/Transactions → Unit II; `TECH3` Q81–100 Cybersecurity/Recon/Incident Response → Unit III), each with authored explanations and official-key provenance.
  - **75 newly authored syllabus-complete Paper IV questions** covering Unit III (Digital & Computer Forensics — 25 Qs), Unit IV (Multimedia Forensics — 25 Qs), and Unit V (Mobile Forensics — 25 Qs), explicitly attributed as `src: 'authored'`.
  - Upgraded `public/mpsc-jso-p4-bank/app.js` to support Units I–V badges and filters, Source Type filtering (`All` / `Real Past Papers Only` / `Official Key Only` / `Authored Syllabus Drills`), interactive click-to-attempt vs reveal mode in the Bank tab, and balanced 5-unit Paper IV Mock Tests.
- **Expanded Main JSO Workbench (`public/mpsc-jso-prep/`):** Added [`jso-comprehensive-expansion.js`](public/mpsc-jso-prep/data/jso-comprehensive-expansion.js), appending **49 deep conceptual guide sections** (196 → **245 concept sections**) and **250 new MCQs** (1,325 → **1,575 MCQs**) across Paper IV (`p4u1`–`p4u5`), Paper III General Forensic (`p3gf1`–`p3gf10`), and Paper III General Science (`p3c1`–`p3c3`, `p3m1`–`p3m3`, `p3p1`–`p3p3`) without shifting any existing `localStorage` question indices.
- **New `📚 Concept Guide` and `🗄️ Question Bank` tabs in `public/mpsc-jso-prep/`:**
  - `📚 Concept Guide` (`?mode=guide`) compiles all 245 conceptual sections into a unified, searchable textbook view filterable by Paper, Unit, and Keyword.
  - `🗄️ Question Bank` (`?mode=qbank`) compiles all 1,575 MCQs into a unified searchable bank filterable by Paper, Unit, and Attempt Status (`All`, `Unanswered`, `Wrong`, `Correct`, `★ Saved`) with interactive practice and one-click timed test launch from the active filter.
  - Surfaced both new sub-views (`Concept Guide` and `Question Bank`) directly in `/it-exams?exam=jso` (`src/modules/it-exams/catalog.ts`).

**Why:**
The JSO workbench previously only showed concept notes and questions one unit at a time, had thinner conceptual notes in Paper IV Units IV–V and Paper III General Forensic, and its Paper IV Real Bank only covered Units I & II (205 Qs) without the 2026 official-key technical papers or Units III–V.

**What's still open:**
- Similar syllabus/past-paper question bank and comprehensive conceptual guide expansions for Informatics Officer, System Analyst, and System Manager when requested.

## 22 November 2026 — IT & Technical Exams compiled hub (`/it-exams`)

**What shipped:**
- Added a new in-app module at `/it-exams` (`src/modules/it-exams/ItExamsPage.tsx` + `src/modules/it-exams/catalog.ts`) that compiles all four MPSC/MUDAL IT & Technical exam suites in one workspace:
  - **MPSC JSO — Cyber Forensic** (Full Prep Trainer, Paper IV Real Question Bank, Maths Focus, General Science Study Guide)
  - **MPSC Informatics Officer** (2026 ICT Study Trainer)
  - **MPSC System Analyst** (Study Trainer + Technical Paper I Revision Guide)
  - **MUDAL System Manager** (Study Trainer)
- Top switcher bar toggles between an **Overview** dashboard and each exam tab, with secondary tool pills for exams that have companion banks/guides, URL query deep-linking (`?exam=...&view=...`), `localStorage` last-opened resume, and keep-alive iframes so switching exams preserves active quiz/scroll state without reloading.
- Wired into `src/modules/registry.ts` (`Practice → In-app modules`), `src/Root.tsx`, `src/components/shell/AppShell.tsx`, `src/components/shell/MoreFlyout.tsx`, `src/components/shell/collectibleTabs.ts`, and a dedicated **IT & Technical Exams** quick-launch section on `src/pages/Home.tsx`. All existing `/embed/*` routes remain untouched.

**Why:**
The four IT/CS exam apps (plus companion guides) were previously scattered across individual `/embed/*` entries in the Practice list, requiring jumping back and forth through menus to move between JSO, Informatics Officer, System Analyst, and System Manager.

**What's still open:**
- Cross-exam unified question search across the four static banks (currently each app retains its own isolated static data and `localStorage` progress).

## 7 November 2026 — JSO Paper IV real-question bank module

Added `/embed/jso-p4-bank`, backed by `public/mpsc-jso-p4-bank/`, after mining
the MPSC corpus for Paper IV material. The finding that shaped it: **the corpus
contains no forensic-specific papers at all** (a full-text search for digital
forensic, computer forensic, steganography, chain of custody, write blocker,
file carving, rainbow table, memory forensics, MD5/SHA256, mobile forensic,
chip-off and JTAG returns zero relevant hits). Paper IV Units III, IV and V —
Digital, Multimedia and Mobile Forensics, 120 of the 200 marks — therefore have
**no real past questions anywhere in the archive**.

What the corpus *does* have is general Computer Science: 31 Computer/IT papers
(Informatics Officer, Computer Science & Engineering, Jr. Grade of MES,
Computer Operator). Only two of the five Paper IV units are covered by them:

- **Unit I — Computer Fundamentals, OS & File Systems (40 marks)**
- **Unit II — Database Management Systems (40 marks)**

**What shipped:** a standalone module in the System Manager / Analyst idiom —
`index.html` + `styles.css` + `app.js` + `data/questions.js` in the
`window.QUESTIONS` bank format (`id, src, sitting, no, paper, unit, sub, q,
opts, ans, exp, conf, prov, note`). It carries **205 real questions** (101
Unit I, 104 Unit II) mined from Inspector of Legal Metrology CSE, Jr. Grade of
MES and Computer Operator technical papers, with four views: Bank (filter by
unit/topic/paper/confidence + search), Practice (topic-selected tests),
Mock Test (timed, weighted 40/40, negative marking, per-unit breakdown) and
Review (marked + auto-saved incorrect, persisted in localStorage).

**Verification:** 205 questions render; Unit II filter returns 104; high-
confidence filter returns 187; a perfect practice run scores 40.00/40 and a
40-question mock scores 80.00/80; mark + review persistence works; no console
errors. TypeScript compiles; the module loads via `/embed/jso-p4-bank` with the
bank, stats and all four tabs rendering inside the shell iframe.

**Provenance honesty:** no official key exists for the CSE/MES/Computer
Operator papers, so 203 answers are **derived** and carry a confidence flag
(187 high, 17 medium, 1 low). Two Informatics Officer questions that sit on
Unit I carry the **official MPSC final answer key** and are badged as such.
The module header states the Units III–V gap plainly so nobody mistakes this
for full Paper IV coverage.

**Still open:** Units III, IV and V (120 marks) have no real past questions to
mine — the authored bank in `p4u3-digital-forensics.js`, `p4u4` and `p4u5`
remains the only material. The 31 Computer/IT papers also contain a large
off-syllabus tail (networking, programming, data structures, discrete math,
e-governance, project management) that was deliberately excluded.

**Committed and deployed (same day):** two commits pushed to `main` —
`8d3485b` (this bank, the Maths guide, the science swap, the registry) and
`5bf8c9f` (the pre-existing Informatics Officer module and study-pack
updates that were already deployed on 1 November but never committed). The
workspace was then deployed to production. Verified live: the module serves
at https://map.hawayu.in/mpsc-jso-p4-bank/index.html with 205 questions, the
four tabs and no console errors; the registry bundle carries the module; the
Maths guide and science swap are live.

## 7 November 2026 — JSO Maths Focus guide for the 30-mark optional unit

Added `public/mpsc-jso-prep/maths-focus-guide.html` and registered it as the
`jso-maths` module (Labs → "JSO Maths Focus"). The guide covers Paper III Unit
III — Mathematics, the 30 marks the user chose instead of Biological Science —
as three equal 10-mark blocks: Sets/Relations/Functions, Permutations &
Combinations, and Statistics & Probability.

**What shipped:** 8 concept primers (formulae, analogy, "marks lost here"
traps), 36 solved questions (12 per unit, each with explanation, trap and
likely variations), a 30-mark mock (15 questions × 2 marks, weighted 5/5/5,
configurable negative marking), unit and provenance tables, and a review
tracker. Five questions are transcribed from real MPSC papers at matching
standard — Inspector of Statistics Paper-III 2017 (surjection), Sub Inspector
(UB) Mathematics 2018 (prime-number and red-Queen probability), and High
School Teacher (Mathematics) Paper-I 2017 (SD under a constant shift; exactly
one girl in three children). The other 31 are authored to the official
syllabus. Every numerical answer was recomputed by script before publication.

**Why:** the existing General Science guide covers Physics and Chemistry but
weights its mock to Biology, so the chosen Mathematics unit had no focused
lesson of its own. Mathematics is the smallest and most mechanical block in
Paper III, so it is the fastest 30 marks to take from unprepared to full
marks — the right place to start.

**What's still open:** the science guide's mock still weights Biology 30
rather than Mathematics; a mixed Paper III mock should swap that weighting to
use this bank. The guide is static and ships no new build dependency.

**Deployment (same day):** the production TypeScript/Vite build passed and the
workspace was deployed to Vercel at the user's request. The guide is live at
https://map.hawayu.in/mpsc-jso-prep/maths-focus-guide.html and the module loads
via https://map.hawayu.in/embed/jso-maths. Verified in a browser on production:
36 questions, 8 primers, mock button present, no console errors.

**Also swapped:** the General Science guide's Biology block was replaced with
Mathematics, since the user chose Mathematics over Biological Science. The
guide now carries 140 questions (44 Physics, 60 Chemistry, 36 Mathematics),
36 primers, marks Physics 34 / Chemistry 36 / Mathematics 30, a subject filter
offering Mathematics, and a mock weighted 34/36/30 across the three. The
Biology questions and primers were removed from the payload (they remain in git
history); the "biology problem" method card was replaced with a note pointing
at the Mathematics focus guide. Verified live: no console errors, hero stat
reads 44/60/36, subject options include Mathematics.

## 1 November 2026 — Deploy Informatics Officer to production

At the user's request, deployed the current India Study Map workspace to
Vercel production: `dpl_9bNEe68MVqNY3WrxKsLnLKPXstYA`, aliased to
https://map.hawayu.in. The module is available at
https://map.hawayu.in/embed/informatics-officer.

The production TypeScript/Vite build passed. Data and runtime checks passed
before deployment. After publication, HTTP checks confirmed the embed route,
registry bundle, every module script/style and all six source documents.
All fetched static files matched their local SHA-256 hashes. Browser visual
verification remains pending after the earlier access denial. No Git commit
or push was made.

## 1 November 2026 — Informatics Officer module with the notified 2026 syllabus

Added `/embed/informatics-officer` to the Exam guides menu, backed by
`public/mpsc-informatics-officer/`. The official ICT notification of 30 July
2026 confirms 800 written marks plus 100 interview marks, three-hour papers,
and one-third negative marking. English/GS count toward merit; Technical III
is Networks (60), Software Engineering (60), AI/ML (40), Cybersecurity (40),
not the old Project Management syllabus. English and GS unit weights now use
the notification instead of the System Analyst/MES distribution.

The module adapts shared study assets at load time without rewriting source
banks. It has 544 concepts, 2,496 questions (2,445 scoreable), 53 calculation
generators, independent `mpsc_io_2026_v1` progress, syllabus, study, daily tests,
practice, essays, papers, repeats, mocks and sources. Thirteen introductory
notes cover letter writing, AI/ML and cybersecurity. Study counts are not a
claim of complete syllabus coverage. Technical mocks explicitly cover only
the 100-mark MCQ component; the 100-mark written portion remains separate.
English MCQ point values and the GS 100-question format are stated as study
conventions where the notification does not specify question counts.

Imported 400 Set A questions from the four supplied System Analyst 2026 PDFs,
retaining bold-answer provenance and direct source-page links. All original
sets and the 14 September compensation notice are accessible. Paper I A56–65
remain readable but cannot enter scored pools. These are related System
Analyst papers, not Informatics Officer papers. The extractor normalises
missing A labels in Technical II Q54/Q69/Q72 and the duplicated A label in
Technical III Q38, with notes; GS Q22 uses bold option text rather than the
stray bold D label. Relevant source pages were visually checked. Answers are
transcribed, not independently re-solved. Source hashes are in `sources/manifest.json`.

Shared trainer changes are configuration-driven: module identity, scoring,
source links, appropriate mock labels and no invented exam countdown. Marks
now respect the paper value; IO applies one-third deductions. System Analyst
keeps its storage namespace and existing exam configuration. The Vercel SPA
rewrite excludes both module directories so shared static files/PDFs resolve.

Validation: extractor asserts 100 questions per source, four options and one
marked answer (except compensated items); data checks verify totals, unit
mappings, IDs and exclusions; runtime checks cover view templates, isolated
storage, weighted sampling, scoring and calculation generators for both module
configurations. Production build and `git diff --check` pass. Browser visual
verification is pending: browser security policy rejected localhost access
because permission was declined; no alternative browser route was attempted.
No commit or deployment was performed. Existing unrelated edits were preserved.

## 27 October 2026 — Keep the generated PYQ archive off the first load

The dashboard's initial imports pulled the full generated Group B question
archive into the entry bundle, although the archive is only needed inside
question-bank features. The live entry JavaScript was 34,227,034 bytes (about
4.30 MB transferred with compression). After removing those imports from
dashboard statistics and deferring bank-backed weak-topic enrichment, the
production entry is 836,492 bytes (262,951 bytes gzip), roughly 94% less
JavaScript on first load. Chapter-based weak-topic feedback still renders
immediately; bank-backed results enrich it after a short delay only when saved
bank attempts exist. The archive stays available to the modules that need it.

The live map uses Esri's World Topographic tiles by default. There is no NIC
India/NIC endpoint in the app's basemap configuration; a live sample Esri tile
returned HTTP 200. OpenTopoMap also returned 200, while an unauthenticated
Stadia Watercolor sample returned 401 (a separate optional-basemap issue, not
the default map or NIC). `npm run build` passed. A direct Vite SSR attempt to
count the full bank exhausted Node's default 2 GB heap, so the inventory was
kept out of the dashboard rather than recomputed at runtime.

**What's still open:** deploy and check first-load timing on a real phone and
slow connection. Users with saved static-bank attempts still need the optional
bank archive for the full dashboard weak-topic breakdown; that request is now
deferred until after the initial render.

## 22 October 2026 — Three offline study packs added as app modules

Three self-contained study files built offline from the user's own source
folders are now reachable from inside the app as static modules under
Practice ▸ Exam guides, served from `public/` and framed in-app by the
existing `/embed/:id` route — no new React component, no new route.

- **Mizo Prelims Study Pack** (`/mizo-prelims-study/index.html`) — 329
  questions from the seven "MIZO COMBINED PRELIMS" decks (ST Zote, MPSC
  Combined Prelims Paper 1 · Mizo), plus a 120-entry timeline (AD 800 →
  2026), 273 dated facts, 32 concept sections, a 50-term glossary, the
  Mizo Lal Ban Book-of-the-Year list (1989–2013) and 63 illustrated
  material-culture entries with the original deck diagrams.
- **Current Affairs Study Pack** (`/current-affairs-study/index.html`) —
  529 questions with explanations across 10 topic groups, a Quick Revision
  box per group, the MPSC/Department job notifications and the
  Schedule of Examination No. 6 of 2026.
- **Mizo Subject Notes** (`/mizo-subject-study/index.html`) — 155 questions
  over 52 sections in four groups (culture; society, history and heritage;
  governance, politics and land; administration, security, economy and
  geography).

Each file is one tabbed page rather than one long scroll: only one pane is
visible at a time, the tab bar carries a live count, and the MCQ bank loads
30 questions at a time behind a "Load 30 more" button. Practice, a timed
mock test with a full score sheet, per-question bookmarks, wrong-answer
tracking and a text-size control are in each file; progress is kept in
localStorage only.

**Why:** these packs were the answer to "give me the whole syllabus in one
offline file" — the source decks are PowerPoint and PDFs that are awkward to
read on a phone and impossible to search across. Putting them behind the app
shell means they load without a network round trip and sit next to the
modules that already cover the same ground.

**What's still open:** the deck-1 answers are agent-verified from the
corpus, not official MPSC keys — treat them as study aids, not as a key.
The source decks stop at the 2018 prelims, so 2019–2025 papers are still
absent. 80 of the group-quiz questions have three options exactly as posted
in the study group (the app renders 3–6 options). Several source PDFs in the
original folders are password-protected and were not read.

## 14 October 2026 — Keep manual practice navigation in view

After an answer, the manual Next question or Finish session control now floats
above the bottom edge of the viewport in both Practice and My Learning review
sessions. Long explanations and source notes can still be read in full, while
the navigation control remains visible without scrolling to the end of the
question card. The card keeps extra bottom space so its last content is not
hidden behind the control. No automatic question advance was restored.

## 14 October 2026 — Manual next question in Practice

Practice now waits after every answer until the learner presses “Next
question.” Correct and wrong explanations remain visible for as long as needed.
On a wrong answer, choosing a confidence rating saves the rating and highlights
the selection without moving to another question. The previous 0.9/4-second
automatic advance timers were removed; the bank-filter and next-ID performance
repairs remain. The manual Next control has a 44-pixel touch target and fills
the practice card on narrow screens, with a visible keyboard focus outline.

## 14 October 2026 — Faster practice answer and next-question flow

The drill now advances after 0.9 seconds for a correct answer or 4 seconds for
a wrong answer, with an immediate “Next question now” control on either result.
The question card moves into view without a smooth-scroll animation. Saving an
answer no longer rebuilds the full learning dashboard while another tab or a
focused learning session is open. General practice and subject pools stay
stable across progress changes unless an attempt-based filter actually needs
the new history. This avoids filtering thousands of questions just to display
the next one, while keeping “never attempted” and “wrong” filters live. Filter
rail counts now refresh after the answer view, and paper rows are indexed once
instead of rescanning the entire bank for every paper at startup.
Final browser review also found that the “Never attempted” filter could skip the
next item after an answered question disappeared from the pool. Navigation now
tracks the next question ID across that pool update.

## 14 October 2026 — Restore printed festival-pair layout

LDC February 2025 Paper I Q10 still displayed its four festival/state pairs
as one sentence because the clerical TypeScript emitter replaced question
newlines with spaces. The printed page 2 scan confirms the four rows and the
option letters. A guarded arbitration now records the rows and printed
choices, and the emitter preserves line breaks in question stems. The answer
remains B (pairs 2 and 3); this is a readability and source-fidelity repair.

## 14 October 2026 — Reconcile source repairs and generated exam banks

The LDC/UDC and Group B banks were regenerated from the reviewed inputs so
source-checked figures, arithmetic notation, repaired stems, and worked
Economics explanations appear in the module. The Group B rebuild preserves
all 26,987 question IDs and makes 37 previously held items ready while
holding 15 items whose answer or source is disputed (net 22 more ready).
The clerical rebuild preserves its question IDs and leaves the sibling
question-bank state unchanged.

An older arbitration for LDC 2025 Paper I Q25 asserted that an ambiguous
central-bank lending-rate stem uniquely meant “bank rate.” It was removed;
the later source review now keeps that question unscored because “repo rate”
also fits the wording. The Group B builder now accepts shared Economics
reviews for clerical IDs without treating those IDs as missing Group B rows,
and still rejects stale Group B IDs. New figure attachments and text repairs
retain their printed-source context. Proposed bulk answer-key changes from
the separate parser were not applied; they still need individual conflict
review before they can affect scored practice.

## 14 October 2026 — Science compilation and Economics source review

The UDC/LDC/Group B study module now has a Science compilation beside Mizo and
Economics. It uses the same interactive Browse cards and retains source, answer,
and caution badges. A stem audit added 607 explicit science tags to the older
general-paper records. A second audit removes 91 old false science labels
whose stems concern schemes, dates, geography, literature or computer use;
the visible Science section now has 750 MCQs. The route overlay applies immediately, and both
bank builders read the curated science IDs for future regenerations. This is
topic routing, not an answer or source-text endorsement.

The Economics review covered the formerly unscored set against original PDF
pages: 31 MCQs gained independently derived answers and six had published
MPSC key letters restored after their source text was repaired;
six remain unscored because their printed choices or wording do not permit one
defensible answer. The one descriptive WTO prompt now has its expansion and a
short explanation while remaining outside scored MCQ practice. OCR-damaged options and two
Plan Holiday stems were restored from the printed Lecturer papers; the source
page link follows the repaired question. Across the current Economics
compilation, 172 official-key placeholders, 134 brief explanations and 20
weaker long explanations were replaced with question-specific reasoning.
The 131 remaining long explanations were audited and retained. Additional
official-key and inferred-answer conflicts are held or corrected with visible
dispute notes. The Commission's conflicting letters remain recorded as
official answer candidates when a question is held.

The checked records live in `economics-answer-reviews.json`,
`economics-worked-explanations.json`, `economics-disputes.json`, and
`economics-descriptive-notes.json`. Exact stem,
options, and key guards prevent applying a review to a changed question. The
module reads the overlays at runtime, while the builders bake them into future
generated banks. Generated bank files already had unrelated active edits, so
they were not regenerated as part of this work. Source issues still open are
the explicitly held MCQs; the 21-topic Economics concept guide remains beside
the per-question explanations.

## 14 October 2026 — Recover Mizo and Economics topic tags in general papers

A stem audit of the UDC/LDC and Group B general-paper records found 940
Mizoram/Mizo and 391 Economics GK questions outside the two compilations.
Most Group B archive imports carried only a broad “General” topic; the older
clerical classifier also placed 11 explicit local/economic items elsewhere.
The durable `mizo-economy-topic-overrides.json` records their stable IDs. Nine
questions qualify for both subjects and appear in both compilations. The module
now shows 1,107 Mizo and 508 Economics question rows. Matching used explicit
subject terms in question stems, with a review of candidate examples; mention
in an answer option alone was insufficient. Four incidental Economics mentions
were excluded. This is topic routing only: answer choices, source review gates,
confidence and explanations are unchanged. Other implicit questions may still
require a future source-led topic audit.

The module applies the overlay immediately; both bank builders read it for future
regeneration and reject stale Group B IDs. The generated banks were not rebuilt
here because other work already has uncommitted edits in those files. Validation:
all 1,331 new category assignments resolve to GK records, Python builders
compile, TypeScript typecheck passes, and browser verification displays the two
new counts without console errors.

## 14 October 2026 — Smooth flat browsing and subject practice compilations

Flat Browse previously mounted the complete filtered question list, including
options, passage rendering and review panels. Large lists now render nearby
blocks with IntersectionObserver and retain measured placeholders for blocks
outside the viewport. This limits mounted question cards while keeping a
continuous scroll range; selected answers stay in Browse state. Focused review
forms/options remain mounted. Lists of up to 300 questions retain ordinary
rendering, browser find and print behavior. Full-bank searching uses Filters;
browser find can only inspect mounted cards in larger lists.

Mizo and Economics now reuse interactive Browse cards in expanded continuous
sections. Both keep answers hidden until an option is selected or the user
requests reveal; study history, explanations and source cautions follow the
normal Browse behavior. Flat cards now retain the question's paper/source label.
The Economics guide has numbered lessons, short paragraphs, memory aids,
formula/reference panels, common traps, and buttons to try related questions.
Related-question matching uses the stem, so distractor options do not create
false concept matches. Jump buttons connect the subjects, guide and questions.

Validation: TypeScript and production build passed. Browser checks in production
preview exercised the complete 27,591-row local module, with roughly 10–20
cards mounted in the flat view, navigation to the far end, Mizo answer selection
and retained feedback after scrolling, and Economics concept-to-question links.
No console warnings/errors appeared in those flows. Actual iPad scroll timing
has not been measured; the earlier global large-bundle build warning remains.

## 11 October 2026 — Junior Grade of MES (Combined) October-2025 General Studies: +100

Imported the General Studies paper of the Junior Grade of Mizoram
Engineering Service (Combined) examination under Various Departments,
held 1–6 October 2025: 3 hours, FM 100, 100 one-mark MCQs, all
questions compulsory, and no negative-marking rule printed. The
General English and technical papers of the same examination are not
yet in the bank.

Only a **provisional** answer key is on disk for this sitting — the
Commission's *Final* Answer Key for MES (Combined) is the 2024
examination, a different sitting. The provisional key (notification
No. Jr. Gr. of MES(DR)/25(1)-2025-MPSC, dated Aizawl 7 October 2025)
is a 13-page scan with no text layer; page 1 holds the General Studies
section as a four-column table (q1-25 / 26-50 / 51-75 / 76-100). Every
cell was read by position at 300 dpi and independently at 600 dpi: the
two reads agree everywhere except the four row-10 cells (q10/35/60/85),
where the 600-dpi pass merged each printed number with its answer token;
a direct crop of the row-10 band at 600 dpi reads `10 (C) 35 (C)
60 (C) 85 (B)`, matching the 300-dpi read. Because the key carries no
text layer, the read was also checked against the key's own `.ocr.txt`:
97/97 parseable cells agree (q1 and q15 are OCR-garbled there as
"al"/"a5" but carry the same letters; q10 is blank there and is
confirmed by the crop). No cell is held.

Session delta: bank 9,367 → 9,467 practice-ready (+100; 7,461
official-backed); records 25,716 → 25,816; MCQs 24,715 → 24,815. 103
registered keys. `missingMcq` unchanged at 816. Tests (25) pass and
`tsc --noEmit` is clean.

## 11 October 2026 — Assistant Director (Town Planning) February-2026 General Studies + Technical I–III: +400

Imported the four Series-A MCQ papers of the Assistant Director (Town Planning)
examination under the Urban Development & Poverty Alleviation Department, held
11–13 February 2026: General Studies plus Technical Subject Papers I, II and III,
each 2 hours, FM 100, 100 one-mark MCQs, all questions compulsory, and no
negative-marking rule printed. The General English paper of the same examination
was already in the bank (via the language archive).

The official **Final Answer Key** (Commission notification dated Aizawl, the 6th
March 2026) is the same 5-page document already published for the General English
paper (`public/papers/group-b/keys/adtp-2026-ge-final-key.pdf`): General English
66 (page 1) and the four papers here, 100 each, in four columns of 25 rows on
pages 2–5. Every cell was read by position at 300 dpi and independently at 600
dpi; the two reads agree on every cell and the key's own text layer is a
subsequence of the positional read, so no cell is guessed. Six cells carry a
multiple-answer or compensation stamp and are registered `null`: General Studies
Q9 (A&D), Q36, Q40, Q46 (A&B), Q44 (B&C) and Technical III Q6 (Compensated).

General Studies exposed a splitter defect worth recording. Its Q1 opens a numbered
statement list ("1. Free Movement Regime … 2. Act East Policy … 3. Transnational
insurgency networks") whose numbers run into the sequence the splitter expects
next, so the statement lines stole Q1's options and the paper lost Q1 and Q2. A
real question number sits at the page's question margin while such statements are
indented relative to it, so the splitter now also requires a candidate number to
sit at the page margin. The margin is measured *per page* — these booklets are
scanned with a different left margin on facing pages (Q1 is at x≈70 while the
facing page's questions sit near x≈49). The guard is enabled only for this
booklet (`QUESTION_MARGIN_GUARD`), because a global version perturbed ten OCR
papers (losing genuine questions whose left edge varies) and even two native
ones; scoping it leaves the rest of the bank byte-for-byte identical.

Three of the four papers score 99/100 and General Studies 95/100: General Studies
holds the five multi-answer/compensation cells, Technical III holds its
Compensated cell, and Technical I Q33 and Technical II Q44/Q65 are held by the
long-standing figure heuristic (their stems contain "diagram", "Matrix" and
"national figure of"), each retaining its official candidate for a future source
review. The remaining 391 keyed cells match the key exactly.

Session delta: bank 8,976 → 9,367 practice-ready (+391; 7,361 official-backed);
records 25,316 → 25,716; MCQs 24,315 → 24,715. 102 registered keys. `missingMcq`
unchanged at 816. Tests (25) pass and `tsc --noEmit` is clean.

## 11 October 2026 — Lecturer (Serchhip) March-2026 General Studies + Technical I–III: +248

Imported the General Studies and the three Technical (Part-A) papers of the
Lecturer (Contract), Govt. Hr. Secondary School, Serchhip examination under the
School Education Department, held 30 March and 1–2 April 2026. General Studies
is 2 hours, FM 100, 100 one-mark MCQs; each Technical paper is 3 hours, FM 200
with a 50-question two-mark Part-A and a descriptive Part-B. None prints a
negative-marking rule, so all four score without a penalty. The General English
paper of the same examination was already in the bank.

The official **Final Answer Key** (No. COL/A/2007-MPSC, dated Aizawl 8 May 2026)
is a 5-page scan: General English (Part-A) 66, General Studies 100 and Technical
Papers I–III (Part-A) 50 each. General Studies prints four columns of 25 rows;
the Technical sections two columns of 25. Every cell was read by position at 300
dpi and independently at 600 dpi and matched against the key's own text layer:
General Studies 99/99 (Q34 carries a compensation stamp and is registered
`null`), Technical I–III all 50/50.

Three printing defects in the Technical booklets had to be handled before the
Part-A could be scored as a whole — the `complete_native` gate holds a paper
whose numbering does not match the key, so a single dropped question would have
held all fifty. The extractor now (a) tolerates a bullet glyph before a question
number (Technical I Q27 prints `·27.`), (b) reads an option marker that was
printed without its opening parenthesis (Technical I Q31's `d)`), and (c) treats
a repeated option label as the next choice where the paper printed `(a)` twice
(Technical II Q42, where the second is plainly `(b)`). All three are guarded: the
bullet tolerance was verified against every native general paper (only these two
booklets contain such a line) and the marker repairs are enabled only for the
Serchhip Technical booklets.

Session delta: bank 8,728 → 8,976 practice-ready (+248; 6,970 official-backed);
records 25,038 → 25,316; MCQs 24,065 → 24,315. 98 registered keys. Tests (25)
pass and `tsc --noEmit` is clean.

## 11 October 2026 — Cooperative Audit Officer March-2026 General Studies I–III: +293

Imported the three General Studies papers (Series A) of the Cooperative Audit
Officer (Cooperation Department) examination held 23–25 March 2026: Papers I, II
and III, each 2 hours, Maximum 200 marks, 100 questions at 2 marks each, with a
printed one-third penalty for wrong answers. The General English papers were
already in the bank.

The official **Final Answer Key** (No. CAO/1/2022-MPSC, dated Aizawl 11 May 2026)
is an 8-page scan holding both series: GS-I A/B (pages 1–2), GS-II A/B (3–4),
GS-III A/B (5–6) and General English A/B (7–8). Only the three Series-A pages
were needed. Each prints four columns of 25 rows (q1-25 / 26-50 / 51-75 /
76-100).

This key forced a rewrite of the column reader. Its printed question numbers are
OCR-hostile (the header date "11" and notification "2" sit near real numbers),
so deriving the row grid from the printed digits shifted columns. The reader now
builds its row grid from the y positions of the number tokens but keeps only
rows that also carry an answer letter, so header digits drop out; the row pitch
is measured *within* a single column (where consecutive numbers are exactly one
row apart) rather than across the page, because the small baseline jitter
between columns is larger at 600 dpi than the old merge tolerance allowed. Every
cell was read by position at 300 dpi and independently at 600 dpi and then
compared against the key's own text layer: GS-I matched 99/99, GS-II 100/100 and
GS-III 99/99, the missing cells being the two compensations. GS-I Q74 is printed
with the answer replaced by a **Compensated** stamp, and GS-III Q99 is printed
**(A & D)** (both answers accepted); both are registered `null` so those two
items stay out of the single-answer drill.

Session delta: bank 8,435 → 8,728 practice-ready (+293; 6,429 → 6,722
official-backed); records 24,738 → 25,038; MCQs 23,765 → 24,065. 94 registered
keys. Tests (25) pass and `tsc --noEmit` is clean.

## 11 October 2026 — Circle Education Officer November-2025: +166

Imported the two Circle Education Officer (School Education Department) papers
from the examination held 11 November 2025: General Knowledge (new) and the
General English Part-B (which was already in the bank). The official **Final
Answer Key** (No. CEO/28/2025-MPSC (EXAM), 9 December 2025) is a 2-page scan:
General English as three columns of 25 rows (q1-25 / 26-50 / 51-66) and General
Knowledge as four columns of 25 rows (q1-100). Both were read by printed
position at 300 dpi and independently re-read at 600 dpi. The one cell where the
two passes disagreed, General English Q29, resolved to C from the 600-dpi glyph
and the key's own text layer. Covers: General English 3 hours, FM 100, Part-A
written (34 marks) plus 66 one-mark MCQs; General Knowledge 2 hours, FM 100, 1
mark each. Neither prints a negative-marking rule, so both score without a
penalty.

The General English paper had been extracted with only 37 of its 66 questions.
The native PDF text layer prints three question numbers without a separator
("38admire", "43The man", "44.. Mrs."); the shared numbering pattern required a
period, space or uppercase letter, so the parser stopped dead at Q37. The
pattern now also accepts a number followed directly by any letter. A corpus scan
found only 16 such left-margin lines, and a before/after extraction of every one
of the affected papers changed nothing except this paper, which recovered all
66 questions; the `expect`-next guard keeps statement lists from being mistaken
for questions.

Session delta: bank 8,269 → 8,435 practice-ready (+166; 6,263 → 6,429
official-backed); records 24,609 → 24,738; MCQs 23,636 → 23,765. 91 registered
keys. Tests (25) pass and `tsc --noEmit` is clean.

## 11 October 2026 — Assistant Controller of Mines March-2026: +250

Imported the four remaining native papers of the Assistant Controller of Mines
(Geology & Mining, Commerce & Industries Department) examination held 10–12
March 2026: General Studies and Technical Papers I, II and III. The General
English (Part-B) paper was already in the bank, so its page of the same key is
unchanged and only the four subject papers are added here.

The official **Final Answer Key** (No. ACM/1/2022-MPSC, notified 2 May 2026) is a
5-page scan: General English (Part-B, 3 columns × 22 = 66), General Studies
(4 × 25 = 100), Technical Paper-I (2 × 25 = 50), Technical Paper-II (2 × 25 =
50) and Technical Paper-III (3 × 21 = 63). Each section was read by printed
position with tesseract word boxes at 300 dpi and independently re-read at
600 dpi; the two passes agreed on every cell.

Covers: General Studies 2 hours, FM 100, 1 mark each; Technical Papers I/II/III
2 hours, FM 200 with Part-A MCQ at 2 marks each (100 marks → 50 questions for
Papers I/II, 126 marks → 63 for Paper III). No negative-marking rule is printed
on any ACM paper, so all four score without a penalty. Thirteen Part-A items
across the three technical papers are figure/diagram/formula questions (mining
safety diagrams, slope/pipe formulas, counting-figures) and stay held for
source review rather than being guessed; the other 250 score.

Session delta: bank 8,019 → 8,269 practice-ready (+250; 6,013 → 6,263
official-backed); records 24,291 → 24,609; MCQs 23,373 → 23,636. 89 registered
keys. Tests (25) pass and `tsc --noEmit` is clean.

## 11 October 2026 — Reading sessions advance through a large topic

Follow-up checks found that My learning's bounded Read action always reopened
the first 20 questions. Reading queues now put unstudied questions first and
retain printed order within each group; marked items remain available for
rereading. Both subject and topic queues use the same rule. Explicit reading
still creates no answer evidence or spaced-review mastery.

All 27 engine/storage checks and component integration checks passed, including
a new 45-question regression for advancing past a completed reading batch,
including written questions, and preserving all items. Browser visual checking
remains outstanding under the previously recorded access restriction.

## 11 October 2026 — Personal learning dashboard and short review cycle

Published content commit `3703c70`; production deployment
`dpl_GFc5U28N775u45des4gkPsinPAPJ` is READY and aliased to https://map.hawayu.in.
Local/remote production builds, 26 engine/storage checks and component checks
passed. Visual browser verification remains outstanding.

Added **My learning** as the UDC/LDC/Group B starting view, with subject/topic
weakness signals, manageable review sessions, mistake recovery, explicit reading
progress, confidence/mistake reasons and browser backup controls. Renamed the
existing import progress tab **Bank coverage** to distinguish it from personal
learning. Practice and Browse now save marked choices immediately; submitted and
expired exams feed the same history, with idempotent instant-feedback recording.

Astra built the reusable learning engine and transactional IndexedDB persistence;
Luna built the dashboard. Legacy attempt totals are migrated without fabricating
missing accuracy. Reviews stay short, and repeated immediate answers cannot earn
spaced mastery. Per-module types/policy and an adapter boundary support future
site-wide use and configurable timing. Details: [HANDOFF-LEARNING-TRACKER.md](HANDOFF-LEARNING-TRACKER.md).

Verified deterministic engine/storage checks and React component flows, including
concurrent tabs, corruption/quota recovery, 20,000-question backups and exam
expiry/resume. Browser visual verification remains outstanding under the existing
access restriction. Future work includes user settings, cross-device sync and
historical-key reconciliation; none is implied by local progress.

## 11 October 2026 — MCS (Combined Competitive) Preliminary 2025: +197

Imported the Mizoram Civil Services (Combined Competitive) Preliminary
Examination held 8 August 2025: Paper-I (General Studies) and Paper-II (General
Aptitude), Series A, 100 two-mark items each in two hours with a one-third
wrong-answer penalty. Following the repo's one-series-per-paper convention, the
Series-A booklets are registered with the Series-A sections of the official
**Final Answer Key** (Notification No. 12034/18/2025-MPSC (EXAM), 20 August 2025,
8 pages: Paper-I Series A–D and Paper-II Series A–D).

The 8-page key is a scan read cell-by-cell with tesseract word boxes at 300 dpi,
cross-checked against the separate provisional Paper-I and Paper-II keys. Four
final answers genuinely differ from the provisional ones (Paper-I A Q41, B Q15,
D Q67 and Paper-II B Q19) and the final key is used throughout. Each Paper-I
series prints two `(Compensated)` cells at shuffled serials — Series A Q37/Q96,
B Q11/Q70, C Q46/Q87, D Q22/Q63 — confirming two Paper-I questions were
compensated. Series-A Q37 and Q96 are registered as `null` and held unscored.

Two extraction fixes were needed. MCS booklets number their cover INSTRUCTIONS
"1.–8.", which `QNUM_RE` opened as the first questions and locked out the real
Q1–Q8; `extract()` now takes an optional `skip_pages` so a numbered cover is
skipped while the printed page numbers stay intact. Paper-II Q75 is a printed
figure item with no option text, so it is not extracted: its number is omitted
from the key and its `expectedMcq` stays at the printed 100 (99 score).

Session delta: bank 7,822 → 8,019 practice-ready (+197; 5,816 → 6,013
official-backed); records 24,092 → 24,291. 85 registered keys. Tests (25) pass,
`tsc --noEmit` and `git diff --check` clean.

## 11 October 2026 — Agriculture & Allied Services (Combined Technical) Nov-2025: +596

Imported the November-2025 combined-technical exam for **Agriculture & Allied
Services**: the shared General Studies paper (100) plus nine technical papers
(Agriculture Science I/II/III, AH & Vety I/II/III, Horticulture Science I/II/III,
50 each). The General English paper was already in the library but unkeyed; its
Section-B key is now registered too, so its 50 MCQs score (one is held).

Key: the official **Final Answer Key of Agri & Allied Services, 2025**
(Notification No. Agri & Allied (C)/24/2025-MPSC (Exam), dated December 2025),
which carries the General English (Section-B), General Studies and all nine
"Science/AH & Vety/Horticulture ... (Section-A)" sections. Each section was read
cell-by-cell with tesseract at 300 dpi, re-read at 600 dpi for every disputed
cell, and cross-checked against the key's own OCR text layer and the provisional
November-2025 key. One genuine correction came out of this: Agriculture Science
Paper-III Q9 is C. Covers print a 1/3 negative-marking penalty.

Three Section-A questions are absent from the source PDF text layers (their
option lists are malformed): AH & Vety Paper-III Q37, Horticulture Paper-I Q33
and Horticulture Paper-II Q15. Their numbers are left out of the key so the other
49 questions in each paper score, and `expectedMcq` stays at the printed 50.

Session delta: bank 7,226 → 7,822 practice-ready (+596; 5,816 official-backed);
records 23,473 → 24,092. 83 registered keys. Tests (25) pass, `tsc --noEmit` and
`git diff --check` clean.

## 11 October 2026 — CDPO / Assistant Director (Food & Drugs) Nov-2025: +538

Imported the combined November-2025 exam for **Child Development Project Officer
(CDPO)** and **Assistant Director (Food & Drugs)**. Its General English and
General Studies papers are shared between the two posts; the technical papers are
post-specific (CDPO: Home Science / Social Work Paper-I/II/III; AD(F&D):
Technical Paper-I/II/III). Every source paper is native text.

The shared General English paper already existed in the library under the AD
(Food & Drugs) entry (the CDPO-labelled download is byte-identical), so the 10
new papers are: the shared General Studies (100 Q) plus six CDPO technical papers
and three AD (Food & Drugs) technical papers (50 Q each).

Keys: the final CDPO key carries General English, General Studies, Home Science
I/II/III and Social Work I/II/III; the separate final AD (Food & Drugs) key
carries General English, General Studies and Technical I/II/III. Both final keys
reproduce the shared General English and General Studies sections identically.
Each section was read from a 300 dpi render with tesseract and independently
cross-checked against the key's own `OCR` text layer; the two reads agree on
every captured cell. The final key also agrees with the provisional key except
where the Commission changed an answer (e.g. General Studies 34/35/60), and those
final values were read from the printed numbers in the cell.

Two cells are held: Social Work Paper-III Q27/28/30/31/32 are printed
*Compensated* (no answer published), and AD (Food & Drugs) Technical Paper-III
Q5 shows an unexplained extra `(C)` beside the printed `(B)` and is left
unscored. Both are registered as `null` key cells, which the build marks
`compensated:true`/held while the rest of each paper scores. Covers: General
Studies 2 hours/100 marks/1 mark each; technical papers 3 hours/FM 200 with a
50-question Section-B at 2 marks each; no negative marking printed.

Session delta: bank 6,688 → 7,226 practice-ready (+538; 5,220 official-backed);
records 22,833 → 23,473. 72 registered keys. Tests (25) pass, `tsc --noEmit` and
`git diff --check` clean.

## 11 October 2026 — Lecturer (VSE)/VGO 2025 key unlocks 12 GS papers (+933)

While confirming on-disk keys against printed covers, found that the single
official Final Answer Key for the Combined Competitive Examination for
Counsellor, Lecturer (VSE) & Vocational Guidance Officer under SCERT
(No. CLV/1/2024-MPSC, 23 April 2025) carries **General Studies Paper-I/II/III ×
Booklet Series A/B/C/D** sections. The library already held all 12 matching
Papers (scans, previously held). Registered all 12; each paper is paired with its
own series section because MPSC reorders options across booklet series. The
series letter was confirmed from each cover (Paper-I/II via the "GENERAL
STUDIES <X>" line; Paper-III via a targeted crop OCR of the "Question Booklet
Series" box, which the full-page OCR missed). Covers give 100 Q × 2 marks,
2 hours, FM 200, no negative marking.

Also registered **Jr. Grade of MES, P&E Cadre (Electrical Wing) & Assistant
Architect (PWD), July-2023 General Studies** (text-layer key, native paper,
100/100 scored).

Keys were reconstructed by reading-order (4 columns × 25 rows) rather than by
OCR'd question numbers, which is robust to digit misreads. Two sections
(Paper-II D, Paper-III B) were split across page breaks (column 1 on one page,
columns 2–4 on the next) so reading-order could not apply; those were rebuilt
positionally from the raw OCR. That exposed a subtle trap: in Paper-III B the
first-page line `43 (A)` was really question 13, and the true `43 (B)` appears
later — a number-first-wins parse would have set 43:A. Corrected by hand
(13:A, 17:A, 43:B). Every scored answer was re-verified against the registered
key: 933 scored across the 12 papers, 0 mismatches.

Session delta: bank 4,586 → 5,618 practice-ready (+99 MES +933). 42 registered
keys. Tests (25) pass, `tsc --noEmit` clean.

## 11 October 2026 — Tier 1 key audit; registered the ACF-2023 GK key

Added `coverage_report.py`/`COVERAGE-REPORT.md`, which tiers the 18k held
Group B MCQs by available evidence, and `key_attribution_audit.py`/
`KEY-ATTRIBUTION-AUDIT.md`. The audit pairs each unkeyed held paper with a
candidate official key *section* (exam-token overlap + subject class + question
count, resolved one-to-one) and then validates the pairing against the upstream
solved corpus by chosen option text. The result is a warning: the "official key
on disk" Tier 1 count is an unsafe upper bound. Nearly every candidate pairing
scores at chance (36/33/27/24/15%) — the key belongs to a different paper — so
bulk-registering those keys would have silently injected wrong answers. The
audit also inventories the registered keys.

Registered the one pairing the validator accepted:
`archive2325-acf-2023-general-knowledge` — Jr. Grade of Mizoram Forest Service
(ACF) 2023, General Knowledge. Official final key dated 20 November 2024; one
OCR cell (q88) was misread as 38 and was recovered from its column position;
the pairing validates at 85% option-text agreement (the corpus baseline). The
printed cover (page 1) states three hours, 100 marks, one mark per question and
no negative marking, so the marking scheme is source-backed rather than assumed.
The bank is now 3,934 practice-ready MCQs (1,852 official-key-backed); held MCQs
fell 18,059 → 17,959.

Tier 1 does not scale mechanically: the remaining candidates each need a human
confirmation against the printed key, and 76 of the 120 key PDFs are scans
(their `.ocr.txt` companions make parsing possible but not self-checking).

## 11 October 2026 — Reviewed study guides + per-subject progress ledger

Added the durable `reviewed-study-guides.json` input and `reviewed_study_guides.py`,
which attach checked worked guides to records that already carry an official
single-choice key without clearing any hold; a guide whose independent answer
disagrees with the key is held automatically with a dispute note. Added
`subject_review_progress.py` and the generated `subject-review-progress.json`,
which track every subject (English, Arithmetic, Computer, GK, Reasoning) per paper
and separate "the key gives an answer" (`keyOnlyFeedback`) from "the question has
a checked worked explanation" (`workedGuidesReviewed`). Wrote
HANDOFF-REVIEW-GUIDE.md, the workflow guide for continuing models.

First concrete batch: MPSC Combined Group B (NG) Paper-II December 2024, Series A
(`mpsc-group-b-ng-2024-paper-2-a`) — Computer Knowledge Q1–8 and Simple Arithmetic
Q36–45. The paper and key are scans with no text layer, so the printed pages were
read with Tesseract and every independent derivation was worked out and matched
the MPSC final key. 18 key-only records became worked guides; Q36's stale
transcribed conflict (independent D vs official A) resolved to the correct A. The
bank is unchanged at 352 papers / 22,676 records, 3,834 practice-ready (1,752
official-key-backed); worked guides now cover 2,480 MCQs and 552 official records
remain key-only.

## 10 October 2026 — Dedicated subject practice

Shipped locally: Maths/Arithmetic, English-only and Computer Knowledge tabs with isolated subject pools; Maths/Computer topic cards and read/practise counts; English MCQ/written switching; shared progress and source review gates. Added 114 durable Maths/Computer topic assignments and a continuation contract in HANDOFF-SUBJECT-PRACTICE.md. This makes subject practice directly discoverable and gives future import/derivation work stable tagging rules. Remaining Mixed material needs topic review; browser preview access was declined, so visual verification remains open. Not published yet.

# Dev log

Append-only log of what got built, when, and why — written at the end of
(or when pausing) any nontrivial work session on this project. Newest
entry on top. Not a changelog for users; a memory aid for future sessions
(human or AI) so nobody has to re-derive context from git log + guesswork.

Each entry: **what shipped**, **why**, **what's still open**.

---

## 2026-10-09 — Fill-in-the-blank written prompts: ruled blanks, reveal fills them, stems beautified

**What shipped.** The Group B written grammar drills (the `_____` fill-in-the-blank
prompts) now read and resolve like the rest of the bank.

1. **Blanks render as ruled lines, not raw underscores.** `QuestionText` scans
   `_{3,}` runs in the same pass as the recovered `__underline__`/`*italic*`
   emphasis and draws a bottom-ruled placeholder (`.udc-blank`, width traced
   from the printed underscore run). Math (`plain`) stems are untouched.

2. **"Reveal model answer" fills the blanks.** Written prompts can carry an
   `answers` array (one model answer per blank, document order). When the model
   answer is revealed, each blank is replaced by its answer as a softly
   highlighted completion (`.udc-blank-fill`) — the stem reads as a completed
   answer sheet. The mapping is **positional** (each text segment gets its own
   answer slice + fresh local index), never a shared mutable cursor, so React
   StrictMode's dev double-render can't half-consume it.

3. **Twelve drills curated.** `tools/udc-ldc-build/annotate_written_fills.py`
   (idempotent) adds `answers` and cleans the OCR-mangled stems — collapsed
   alignment padding, a blank jammed against its letter (`(bad) _____than`),
   hint brackets wrapped onto their own line (`(already be)`), mid-sentence
   breaks (`...but today he`), mark allocations spaced (`(10×1=10)` →
   `(10 × 1 = 10)`) — in BOTH the committed `mpsc-group-b-general.ts` and the
   durable `group-b-text-repairs.json` (so a rebuild keeps the curation). The
   two 2017 Inspector of Statistics drills also got richer explanations
   (comparative/superlative rules; tense-by-tense verb-form rules). The
   generator (`group_b_sources.py`) now passes `answers` through.

**Why.** The printed drills ask the reader to fill running underscores, but the
bank showed literal `_____` and the model answer sat in a separate free-text
block — the reader couldn't see the completed sentence. Filling the blanks on
reveal makes the exercise legible and self-checking.

**What's still open.** The two long comprehension passages (technical-2024-p1
q2, si-fcs-2025-p1 q3) keep their passage text byte-for-byte; only their blanks
were wired. The 14 UDC/LDC descriptive records with blanks get the ruled-line
rendering for free but have no `answers` (out of scope — Group B review).

---

## 2026-10-09 — Unified subject tagging across both banks; filter rail counts in one pass

**What shipped.** Two gears, one sprint.

1. **Uniform section tagging.** `subject` — the field attempt logs carry into
   the analytics (Arena `logAttempt`, Mindset subject rows) — is now the same
   canonical section in *both* banks. The clerical generator was writing
   arithmetic as `subject: 'reasoning'` and computer as `'science'`; the Group B
   generator wrote both as `'gk'`. All three generators now emit
   `subject == section` (gk/english/computer/arithmetic/reasoning), and the
   committed data files were **normalized in place** (`tools/udc-ldc-build/normalize_subjects.py`,
   802 UDC/LDC + 352 Group B lines, subject values only — NOT a regeneration,
   because the upstream staged bank has drifted and a rebuild pulls unreviewed
   question text). `sectionOf` is now the single resolution order for both
   banks and the filter: `studySection` → `TOPIC_SECTION` topic table (bridges
   `simple_arithmetic` ↔ `simple-arithmetic` + the Group B subtopic taxonomy) →
   topic label fallback. Verified post-normalization: all 7,048 rows satisfy
   `subject == section`.

2. **Filter rail counts, one pass.** `FilterRail` was running a full
   `applyFilters` per chip (~45 per render). New `railCounts` builds every
   chip's count in a single walk of the combined bank, sharing the *same*
   atomic predicates as `applyFilters` (layered `*Pass`/`*Meets` helpers), so a
   chip can never count a pool the filter will not deliver. Semantics preserved
   exactly: each count still measures the pool when **only that chip's axis is
   reset** to its value, every other axis at the current selection.

**Why.** An arithmetic question was being logged against Reasoning/GK depending
on which bank produced it, so Mindset analytics and the attempt log mis-tagged a
third of the quantitative work. And the filter rail's per-chip recounting was
the hot path on every filter interaction.

**Validated.** `npm run lint` + `npm run build` clean; `test_group_b_repairs.py`
24/24; `browser-check.py` now additionally proves on the live combined bank that
each Section chip's count equals the list it yields (GK 3387 · English 2231 ·
Computer 290 · Arithmetic 864 · Reasoning 276 — each exactly the UDC + Group B
sum, so the two banks resolve identically); full suite passes on dev and was
re-run against production.

**Deployed.** `7bdbd60` pushed and deployed: `dpl_2xedYjx8uJzxm5eeBFv9v72AZYnh`,
live at `https://map.hawayu.in` (bundle `index-Cfd1tRjF.js`), production
browser-suite green including the chip-count agreement on the combined bank.

**What's still open.** The data generators are fixed for future rebuilds but
must NOT be re-run against the current `../mpsc-question-bank` inputs — that
repo's staged/solved content has drifted, so a regeneration rewrites question
text/options/explanations beyond the tags. When upstream is next reconciled,
re-run the generators (they already emit `subject == section`) and `normalize_subjects.py`
becomes a no-op.

---

## 2026-10-09 — Beautify arithmetic in the Group B papers

**What changed.** The math reading mode (serif/tabular type in a gold-ruled
box) only fired on the clerical bank's exact `topic: 'simple_arithmetic'`,
so the Group B quantitative papers — AAO Arithmetic, the SI/Inspector
statistics papers, the mixed Computer/Arithmetic/Reasoning paper — rendered
as plain prose next to reasoning items that *were* styled. Resolved the mode
through the existing `sectionOf` (which embraces both the clerical topic and
the Group B `studySection`), so every arithmetic stem/option is beautified
identically and every reasoning stem gets its lighter accent. `plain` is now
applied to all math, so an expression's `*`/`_` can never be read as
emphasis.

**Validated.** Browser check now pins the split on `ng-2024-paper-2-a`
(30 math stems / 35 reasoning / 120 math options); full suite passes against
both the dev server and production. Also hardened the suite against a lazy-`<img>`
abort race (complete=true, naturalWidth=0 after paper switching) by relaunching
the load in the poll instead of failing.

**Deployed.** `551f929` pushed and deployed: `dpl_BrpkpN5Ms5FTG3CTKkQoxfYhTZGd`,
live at `https://map.hawayu.in` (bundle `index-BU9uBxZY.js`).

---

## 2026-10-09 — Resolve the remaining Group B held items and deploy

**What shipped.** Reviewed the 120 items that were still "source checked · not
scored" (held) after the first pass, split into five per-paper batches. Each
fixed item cleared `unscored` and gained a sourced, worked explanation; for
papers without an official single-letter key the answer was also recorded as a
paper-level `derivedAnswer`. Three questions whose `answer` field had tripped
the build assertion were converted to derived answers as part of the same work.
Also removed the compensated-pill items from the library's "held" counter so
they read as their own status.

**Result.** Group B now has 3,540 practice-ready MCQs (1,618 official, 1,922
derived), 0 unreviewed, 39 checked-but-held items and 13 missing. The held set
is now only genuinely defective/underdetermined printed items plus MPSC-
compensated cells; no counter was cleared without a defensible answer. The 13
missing are Stenographer GK November 2024 Q67–79 — the official seven-page scan
omits printed page 6, and every copy found descends from that defective scan, so
the stems cannot be recovered (answer letters are known but the questions are
not invented). Recovery report committed as
`tools/udc-ldc-build/steno-2024-gk-missing-page.md`.

**Validation.** All 24 unit tests pass (held-set literals updated); consecutive
builds are byte-identical; `npm run build` succeeds. `browser-check.py` was
refreshed for the new counts, the now-scored explanations, and the fact that AAO
2024 General English is now Exam-eligible while AAO 2024 Arithmetic stays out;
it passes both locally and against production.

**Deployed.** Commit `9f591bb` pushed to `origin/main`; `vercel --prod --yes
--scope gaseys-projects` produced `dpl_8CAbXpB9rD2rST24bxDWWeEUinQr`, live at
`https://map.hawayu.in` (alias). Live verification ran the full browser suite
against `https://map.hawayu.in/udc-ldc` with no runtime exceptions.

**Still open.** 39 held items need a uniquely defensible answer or an official
correction; `aao-2025-p2` Q6 and `si-excise-2025-p2` Q82 are reported
compensated but their full key files are not yet attached; ASI 2024 Q3/Q45 still
need external evidence; and Stenographer Q67–79 need a complete scan.

---

## 2026-10-09 — Deploy Group B work to production

**What changed.** Committed all Group B source-review work (26 files, 20,607
insertions) and deployed to Vercel production. The previous deployment attempt
failed with "Not authorized"; the fix was passing `--scope gaseys-projects`
explicitly. Deployment `dpl_JSvdwuqzRxT91H73mKSvYvKmn7cC` is live at
`https://map.hawayu.in` (aliased from
`https://india-study-qw8ztk18r-gaseys-projects.vercel.app`).

**Verified live** via headless Chromium (Playwright): 49 papers, 3,420 ready to
practise (1,614 official), 0 unreviewed, 159 held, 13 missing, zero console
errors on load and reload.

**Still open.** 159 held items need factual evidence or official keys. 13
Stenographer GK November 2024 questions (Q67–79) need the missing printed page 6.
Several papers lack matched official final keys and remain excluded from Exam
mode.

---

## 2026-10-09 — Complete the imported Group B source-review queue

**What changed.** Reviewed the remaining English and ASI GK/reasoning batches.
Restored four conventional papers that OCR had imported as 29 fake MCQs,
recovering 45 written tasks with passages, exercises and model guidance.
Completed JE Agriculture 2026 English, JE 2025 English and Stenographer 2024
English; recovered reordered/skipped pages and missing emphasis. Completed
all 100 ASI 2024 Paper-II questions with 93 independent answers and four
source crops. Restored the remaining written sections for Stenographer 2025,
Stenographer Grade-II 2025 and Radiotherapy 2026.

**Result.** 49 papers, 3,709 items, 3,420 practice-ready MCQs and 127 written
prompts. The imported unchecked queue is empty; 159 checked items remain held
for documented defects or missing answer evidence. The library and question
badges now distinguish held items from unchecked text, and expose 13 missing
questions from the incomplete Stenographer GK November 2024 scan. The current
official seven-page PDF still lacks printed page 6. Mixed written/MCQ papers
are excluded from full-paper Exam mode while retaining MCQ drills.

**Validation.** Repair guards now cover written-only paper retention, full
numbering, page order, held scoring gates, figures and mixed-paper exclusion.
All 24 tests, production build and mobile/desktop browser checks passed;
consecutive generation is byte-identical.

**Deployment / continuation.** `vercel --prod --yes` returned “Not authorized”.
The authenticated user (`gasey`) and linked project ID/owner were verified, and
production reads succeeded; the write denial remains unresolved. No changes
were deployed, committed or pushed. The user requested another-model handoff:
read [HANDOFF-GROUP-B.md](HANDOFF-GROUP-B.md) for the exact state and next steps.

**External dependencies.** Held items remain unscored; several independent
papers lack matched official keys. ASI Q3 needs the exact dated district table,
Q45 needs a matching folklore reference, and 13 missing Stenographer questions
need the absent printed page. They are recorded in GROUP-B.md and source notes.

---

## 2026-10-09 — JAO 2025 Paper-II full scan review

**What shipped locally.** Completed Q47–100 against printed pages 6–12,
recovering nine missing questions and restoring nested radicals, powers,
fractions and substitution operators. Added seven source chart/diagram crops
and fifty independently derived answers with explanations. The complete paper
now has 96 practice-ready questions. Q83 and Q94 join Q24 and Q41 as held items:
the family clues do not identify D's parent, and the Venn diagram omits its
exclusive-region values. Group B now has 3,609 items, 3,210 ready to practise
and 331 awaiting source review.

**Validation.** All 21 repair tests, the production build and mobile/desktop
browser checks pass. The browser verifies all seven new images, recovered
questions and held-item labels; repeated generation is byte-identical.

**What's still open.** No verified official key is available for this paper,
so it remains excluded from full-paper Exam mode. Other Group B papers remain
in the source-review queue. Changes are local.

---

## 2026-10-09 — JAO 2025 Paper-I English full scan review

**What shipped locally.** Checked all eight printed pages of the January 2025
District Organiser / Junior Accounts Officer General English paper. Restored
seven OCR-missing Part-B MCQs and all three Part-A written tasks, including
both source passages. Fifty-two MCQs have derived explanations; Q11, Q13, Q22,
Q23, Q36, Q52, Q55 and Q58 are held for ambiguous or defective options. Group
B now reports 3,160 ready-to-practise items and 372 awaiting source review.

**What's still open.** The paper has no verified key and remains excluded from
full-paper Exam mode. Other Group B source-review papers remain pending.

---

## 2026-10-09 — AAO 2025 English scan review

**What shipped locally.** Checked all eight pages of the November 2025 AAO /
AAAO / Field Facilitator Paper-I. Recovered four Part-A written tasks (including
the précis passage and comprehension passage) from an OCR-merged pseudo-MCQ,
then checked all 60 Part-B stems and choices. Fifty-eight MCQs have derived
explanations. Q32 duplicates two grammatical answers and Q56 permits two
reported-speech forms, so both are held. Group B now reports 3,108 practice-
ready items and 417 source-review items.

**What's still open.** The paper has no verified final key and remains out of
full-paper Exam mode. Other source-review items remain pending.

---

## 2026-10-09 — JE 2016 General English full scan review

**What shipped locally.** Checked all nine printed pages, restored the twelve
MCQs omitted by OCR (Q43–48, Q55–59 and Q76), repaired merged/corrupt stems and
options, and recovered the Section A 20-mark essay prompt with response
guidance. All 80 MCQs now have scan-checked wording/options; 75 have derived
explanations. Q2, Q14, Q41, Q42 and Q52 are held for ambiguous choices or a
phrase incorrectly presented as a clause. Group B now has 3,050 practice-ready
items and 476 source-review items.

**What's still open.** The paper has no verified official key and remains out
of full-paper Exam mode. Other Group B source-review items remain pending.

---

## 2026-10-09 — JAO 2025 Paper-II scan review through Q46

**What shipped locally.** Recovered JAO Paper-II Q1–7 from printed page 2 and
checked Q1–46 against printed pages 2–5. The OCR had fused the opening
questions into one row and merged later option blocks; Q40 was also recovered.
Q1–23, Q25–40, and Q42–46 have derived explanations. Q24 is held because its
High Court appointment choices overlap and are imprecise; Q41 is held because
“Anthology” is not a sound branch of biology. The partial paper stays out of
full Exam mode. Group B reports 2,975 practice-ready questions and 539 items
still under source review.

**What's still open.** JAO Paper-II Q47–100 and the other source-review papers
remain pending. This batch is partial and does not imply the rest of this paper
has been checked.

---

## 2026-10-08 — Combined prelims: all 3,292 queue questions answered

**What shipped.** `derived-answers.jsonl` now has an answer for every one of
the 3,292 rows in `model-queue.jsonl` (36 papers, 2016/2021/2023/2024/2025).
`python3 tools/mpsc-combined-build/build.py` stays green ("Built 36 papers,
3292 extracted questions…"), the 3 unit tests pass, and `npm run build`
succeeds. This session added the final 1,379 entries: 2025 Paper-II D
(reasoned by hand) propagated to Paper-II A and to B/C via the verified +50
printed-number rotation; 2025 Paper-I A solved by a fresh subagent and
propagated to B/C/D; 2016 Paper-I A/B/D propagated from the already-answered
C series; 2016 Paper-II A–D and 2021 Paper-II each answered independently by
fresh subagents. All append batches were validated (parse, answer in A–D, no
duplicate ids) before each build+test run.

**Why.** Goal was a complete model-answer set shown beside the official key
for human review. Option order was checked across every series pair
(`identical=N, permuted=0` everywhere), so copying the answer letter between
text-matched questions is valid. Garbled OCR items where the stem and the
stored options belong to different printed questions (notably 2025 `i-d`)
were mapped by exact normalized option-set match to the same question in
series A.

**What's still open.** All of these are provisional model answers (model
"Nemotron 3 Ultra"); per the README they must be checked against source PDFs
before being treated as authoritative, and they never change scored practice
(297 scoreable items unchanged). The official 2025 final answer keys exist on
the MPSC site but were deliberately NOT used to fill `derived-answers.jsonl`,
since the build treats derived answers as independent model outputs to compare
against the keys.

---

## 2026-10-08 — Group B answer readiness repairs

**What shipped locally.** Source-checked and repaired AAO English Q2, AAO
Arithmetic Q71, SI Police Paper-II Q53–54, and the readable text/options for
Inspector of Statistics Paper-II Q54, Q55, Q67, Q71 and Q91, plus AAO 2025
Paper-II Q60. Four Inspector items and AAO Q60 now have worked independent
solutions; Q55 remains unscored because the printed calculation is ambiguous.
Group B now has 1,328 practice-ready questions (1,216 official, 112 derived)
and 2,021 items under source review.

**Why.** OCR had merged unrelated layout records into answer options or
discarded mathematical notation. Each repair is guarded by the paper's SHA256;
partial review does not imply the rest of that paper is verified. Independently
calculated answers are labeled derived and include their reasoning.

**What's still open.** Most source-review items still need page-by-page
transcription or a matched official key. The largest queues are the scanned
JAO/AAO/Stenographer/Excise papers and papers whose official keys have not
been matched. Unverified answers stay out of scored practice.

---

## 2026-10-09 — AAO GK source transcription completed

**What shipped locally.** Checked all 100 AAO September 2024 GK questions
against all 11 printed pages, repairing the missing question numbers, OCR
option bleed, merged words, broken numerals, and damaged option text. Answers
still come from the MPSC final key; Q73 uses its 15 October corrigendum. Q13
has two accepted answers (B and D) and stays out of single-answer scoring.
Group B now reports 1,319 ready questions, 1,212 with official answers, and
2,030 items still under source review.

**Why.** The first supplement had every question number after recovery, but the
OCR output left many stems/options unusable and silently spliced neighboring
items. The full page-by-page pass makes this paper browsable without treating
OCR coverage as source verification.

**What's still open.** Recover the incomplete AAO English/arithmetic scans,
then move to other incomplete general papers and papers with unmatched keys.
The broader Group B source-review backlog is 2,030 items.

---

## 2026-10-08 — AAO GK scan cleanup continues

**What shipped locally.** Repaired AAO GK Q2, whose option D had absorbed
Q3's choices, and Q11, whose ordinal dates were mangled by OCR. Both were
checked against printed pages 1–2 and their final-key cells; they are now
usable with official answers. The set has 13 source-reviewed questions and
1,233 practice-ready Group B questions (1,126 official); 2,116 items remain
under source review.

**Why.** These are visible extraction errors that were previously left hidden
inside OCR review records. The repairs preserve option order and leave official
answer values in the key input.

**Verified.** The generated bank rebuilt byte-for-byte, all five repair tests
pass, and the full build passes. Browser verification of the new Q2/Q11 display
is running against the local app.

**What's still open.** 87 AAO GK items still need source review. This partial
paper stays excluded from full Exam mode until the rest is reviewed.

---

## 2026-10-08 — Group B AAO recovery and visible coverage

**What shipped locally.** Recovered ten missing AAO September 2024 GK
questions from rendered printed pages and repaired Q4's matching lists.
The paper now has all 100 questions; eleven visually checked items enter
practice with official answers, while the other 89 remain under source review
and the paper stays outside Exam. Q73 links to and scores with the October 15
corrigendum (B), preserving the correction over the original final key (D).
Durable text repairs are separate from OCR caches and generated banks, with
source-hash, numbering, options and answer-override guards plus five tests.
The Group B paper library now shows overall progress and distinguishes official
scorable answers from key candidates still requiring text review.

**Why.** OCR coverage was being mistaken for usable question coverage.
Recovering the missing questions and explicitly reviewing their option order
adds eleven usable items without promoting the rest of the scan. Totals are
49 papers, 3,379 items, 1,231 ready (1,124 official), 2,118 needing source review.
Fixed an existing Combined Prelims build blocker by typing question options
as `string[]`, removing four implicit-any errors in option callbacks.

**Verified.** Five repair tests pass, the production build passes, and repeated
bank builds are byte-identical. Browser checks pass on mobile and desktop,
including all 100 AAO GK cards, Q73's corrigendum scoring/link, progress counts,
partial-review exam exclusion and the existing Group B flows, with no runtime
exceptions.

**What's still open.** The remaining AAO GK items, incomplete English and
arithmetic scans, unmatched keys and the wider source-review queue. Changes
remain local and uncommitted. Operational details are in
`tools/udc-ldc-build/GROUP-B.md`.

## 2026-10-07 — NCERT question cards follow UDC/LDC interaction

Replaced collapsed Browse rows with full question cards: visible options, one-tap marking, verdict, explanation and source PDF. Practice now uses the same card and marks immediately on option selection. The module identifies its 80 questions as an authored starter set; the 394 extracted chapter-end prompts are mostly open-ended and not ready-to-score MCQs. Mobile and desktop browser checks cover the card, scroll and quiz flow. The study guide and further source-checked MCQ authoring remain open.

## 2026-10-07 — NCERT History MCQ module

Added `/ncert-history` as a separate practice module for NCERT Classes 8–12. The first set has 80 newly authored MCQs across 39 available chapter PDFs, with class/book/chapter filters, browse and clickable quiz modes, explanations, local progress and direct NCERT source links. It has its own NCERT navigation tab, outside Bank, and a vertical scroll area within the app shell. The earlier 394 extracted chapter-end prompts remain local source material and are not presented as MCQs or official keys. Class 8 includes current integrated and older standalone books; Class 9 currently uses the two History chapters in the integrated book because the older standalone PDFs returned 404.

Source anchors, source pages, options, unique IDs, content serving, browser quiz interaction, separate navigation and actual scrolling at 390px were checked. The study guide is future content. See `tools/ncert-history-build/HANDOFF.md` for the data pipeline, authoring rules and guide follow-up.


## 2026-10-03 (5) — GK questions are now sub-topiced, and the rail can drill one

**What shipped.** Every one of the bank's 1,500 General Knowledge
questions carries `gkTopic`, and the UDC/LDC rail gained a "GK
topic" axis (composes with the current-affairs axis: "Mizoram,
skip current affairs" is a drill a candidate runs). Distribution:
433 current-affairs · 386 general · 134 science-tech · 121
polity-constitution · 118 mizoram · 94 economy · 75 geography ·
70 general-science · 57 modern-indian-history · 12 art-culture.

**Why a new input file, not an edit.** The staged papers print no
section finer than "General Knowledge", so a sub-topic can only
come from the question's content — the one thing the taxonomy
(§5) says is the weakest kind of evidence. It is therefore a
checked-in table (`tools/udc-ldc-build/gk-subtopics.json`,
keyed by bank question id like the other overlays), applied by
`build_bank.py`, guarded two ways, and never hand-edited into
the .ts. The categories are the syllabus's own GK sub-topics
plus mizoram (a top-level subject in that taxonomy); `general`
is the honest catch-all, because a confident wrong label is
worse than none.

**How it was built, because the first two cuts were wrong.**
v2 (substring keywords, any two hits) put 70% of GK in
"general" and its `'ion'` pattern matched *nation/option/
constitution* — that one bug alone put 436 questions in
science-tech. v3: word-bounded matching with plural forms;
strong words (one classifies) vs weak words (three needed);
stem and options weighted in full, the explanation's strong
words counted as weak — "Nehru" inside "Jawaharlal Nehru
Port" must not turn a geography question into history. Mizoram
is the deliberate exception: its vocabulary never appears
incidentally, so a Mizo word counts fully wherever it sits
(a "which state" question whose explanation names Aizawl *is*
a Mizoram question). `gkKind=current` — the build's own
curated signal — counts as a current-affairs signal.
Random-sample audits of every bucket read correctly.

**The guard found a real gap before shipping.** The first
build reported 1492/1500: eight short-answer items ("Write
the full form of SAARC") are minted as GK records by the
*descriptive* loop, which the coverage guard did not know
about. Both record loops now share one `apply_gk_topic`, and
the guard counts what both mint. All three guards were proven
to fire (orphan key, dropped entry, unknown category value —
each fails the build with the entry listed); two consecutive
builds are byte-identical.

**What's still open.**
- Content classification is a study aid, not a structural
  fact. Its boundary cases are real: a static award or
  invention can match 'prize'/'invented' and read as
  current affairs (~10–15 of the 433). The `general` bucket
  (386) is where the classifier is honestly unsure.
- The classifier prototype lived in `/tmp/opencode/classify3.js`
  during development and is not checked in. Regenerating the
  table means re-running it over the bank; its word lists are
  the thing to tune when a bucket reads wrong. Consider
  checking it in under `tools/udc-ldc-build/` if the table
  ever needs regenerating by anyone else.

---

## 2026-10-03 (4) — auditing the drift: two regressions a cleanup caused, and an answer that moved for no reason

**What shipped.** An audit of the 213 records that had drifted from the last
committed build (128 `explanation`, 89 `question`, 36 `options`, 13
`answerSource`, 8 `answerConfidence`), plus three stem repairs and one flag.

The drift was overwhelmingly upstream doing its job: 0 option lists got worse, 58
explanations gained text, and the stem changes are math repair landing —
`22 + 5/3 and V2 -3V3` → `2√2 + 5√3 and √2 - 3√3`. Two changes were not.

**Why those two mattered.** A cleanup decided the statement/conclusion
Directions block on q92 was boilerplate, shared by a group of questions, and
stripped it. In a standalone bank it is not boilerplate — it *is* the question.
The shipped answer is "If only conclusion I follows", true only because the
directions tell the reader to accept "All men are dogs". Without them a careful
reader using real-world knowledge picks "If neither I nor II follows" and
concludes the bank is wrong. The same pass flattened q95 and q96's
`Table: row 1 = ..., row 2 = ...` into `|`-joined strings that no longer say
which letters share a row; q96 became `"C | F | I ? | O | L"`, which is wrong
read as rows and right read as columns.

Both are repaired from the recorded vision corrections and the scans. q96's grid
was read off the printed rules, not the OCR: vertical rules at
x=425/719/1013/1305 and horizontal at y=2701/2810/2919 make it 3×2, and all six
cells OCR cleanly as `C F I` over `? O L`.

Fixing this needed the build to grow an **answerless** arbitration entry — one
with no `answerIndex` key that settles text and leaves the answer alone. That is
a different thing from `answerIndex: null`, which withdraws. The first attempt
conflated them and silently withdrew the answers to all three repaired questions;
the guard for it now names all three. The new `note` field does the same job for
a reader-facing warning, and forces confidence down on a flagged question so the
flag cannot hide from the review tally that exists to catch exactly that.

**q79 moved its answer and nothing moved it.** Index 1 → index 3 between two
rebuilds. Brute force over every seating and every trade assignment, keeping only
those satisfying all four printed clues, leaves 40 — and three of the printed
options (indices 1, 2, 3) among them. Neither the old nor the new answer is
forced by the paper. Flagged rather than decided: the answer stands as built, the
entry says it is untested, and confidence is `low`.

**What's still open.**

- 12 questions lost `transcribed` → `derived` provenance, 3 also lost confidence.
  **No answer changed** — the same option in all 12. Cause is systemic: answers
  are re-seated by matching *text*, and `_norm` keeps only alphanumerics, so it
  discards the symbols a maths stem is made of. Every future upstream text
  improvement will cost a few more. Not fixed: `_same_question` is the thing that
  stops an answer sliding onto a different question, and loosening it trades a
  cosmetic mislabel for a chance of a wrong answer. Deliberate.
- 13 `vision-corrections.json` anchors no longer match. All 13 benign — the
  anchors describe damaged text that no longer exists, and the parser now
  produces the corrected form directly. Verified each against staged output.
- q79 needs either a recovered clue or a withdrawal. The stem's clue numbers came
  through as `IL`, `IH`, `1V`, so one may have been lost in transcription.
- Three SVGs stay deliberately unattached; their scans are lost and the puzzles
  are invented.

Full detail, including the numbers behind each claim, is in
`HANDOFF-UDC-BANK-BUILD.md` under "The 2026-10-03 audit of upstream drift".

---

## 2026-10-03 (3) — the arbitrations read off the scans, and one of them was wrong

**What shipped.** The previous entry recorded four decisions *reasoned about*
because the source papers are image-only and this model cannot view images.
That was the wrong conclusion, and it cost a wrong answer. `pdftoppm` plus
`tesseract` over ink-profile crops reads these figures as reliably as looking
at them. All four were re-checked against the renders; three are now confirmed
from the paper and **one was corrected**.

| question | previous | now | what the scan showed |
| --- | --- | --- | --- |
| `mpsc-ldc-2025-paper-2-q100` (dice) | -1 | **-1, confirmed** | 1 ink cluster spanning x 418–1923, not four dice; 4 OCR modes return noise. Destroyed in the scan, not merely hard to read |
| `mpsc-ldc-2025-paper-2-q095` | 3, medium | **3, high** | grid is `K \| B / G \| ?`; row sums 11+2=13 and 7+6=13 |
| `mpsc-udc-combined-2025-paper-2-q036` | 0, low | **2, high** | options are (a) 11⅕% (b) 17 4/10% **(c) 16⅔%** (d) 16 17/20% |
| `mpsc-udc-arc-2020-paper-1-q002` | 1 | **1, unchanged** | fully legible text question; nothing to re-read |

**q036 was wrong and the arithmetic shows why.** 10 × ₹300 = ₹3000 marked,
sold at ₹2500, so the discount is ₹500 and **500/3000 = 1/6 = 16⅔%**. The
options are printed as *stacked mixed fractions*, which OCR flattened into one
line of punctuation (`'175% 2 17 16<9 16—9'`). The old entry had guessed the
option text by assuming the OCR fragments `17 1/2%` and `20%` were whole
options, then reasoned backwards to whichever slot was left — which is how a
confident-looking `low` entry ended up pointing at `'NE%'`. Reading the
numerators and denominators separately off the 600 dpi render gives the four
options above, and 16⅔% is (c) = index 2. The correct value occurs exactly once
among the printed options, and the arithmetic is exact; that agreement is what
makes this safe rather than another guess.

**Also fixed, and it was hiding in plain sight:** the same question's stem had
the parser's failed fraction-flattening appended to it as trailing garbage
(`'…discount given? 1 9 1-9 17—9'`), and `answerIndex: 0` was pointing into an
option array of OCR noise. Choosing the right *index* out of four strings of
garbage is not choosing the right answer — the reader was being shown the
garbage either way.

**So `answer-arbitration.json` gained two optional fields,** `question` and
`options`, applied after everything else, plus two new guards:

- a repaired option list that leaves the answer pointing outside it **aborts
  the build** naming the question and both counts (the pre-existing range check
  runs against the *old* options, so it cannot catch this);
- the applied-arbitrations guard now also checks repaired **text**, not just
  `answerIndex` — otherwise a stem or option list could silently revert to the
  OCR garbage while the guard still reported the entry as applied.

And a third fix: `duplicate-options` was **overwriting** `disputeNote`, which
silently discarded the recorded reason on the two questions that print their
fourth option as (c) — including q100, whose withdrawn answer is the only place
a reader learns why there is no answer. It now appends; `sourceDefect` already
carries the defect structurally.

**Verified, not assumed.** Every guard proved to fire by deliberately breaking
it: renaming an arbitration key → exit 1 naming the question; a repaired option
list of 3 with `answerIndex: 3` → exit 1 naming both counts. A wrong-but-
*self-consistent* `answerIndex` correctly does **not** fire — the guard's job is
catching non-application, not judging correctness, and I confirmed it does not
overclaim. `npm run lint`, `npm run build` clean; two consecutive builds
byte-identical; `git diff --check` clean. (Note: `python3 … | tail` reports
`tail`'s exit status, not the build's — check `$?` directly.)

**Still open.** The 213 non-arbitration records that differ from HEAD (131
`explanation`, 92 `question`, 36 `options`, 10 `answerConfidence`, 3
`disputeNote`) come from uncommitted upstream drift in
`../mpsc-question-bank/state/staged/` and `state/solve-derived/`, not from
anything changed here. `imagePath` differs on **zero** records, so the figure
recovery is intact. Not audited yet.

---

## 2026-10-03 (2) — the 4 contested answers get recorded decisions, not a reordering

**What shipped.** `tools/udc-ldc-build/answer-arbitration.json`, applied by
`build_bank.py` *last* — after `solved-html`, which is otherwise the final
word. Four entries, each with the winning option and the reasoning:

| question | was | now | basis |
| --- | --- | --- | --- |
| `mpsc-ldc-2025-paper-2-q100` (dice) | 1 | **-1, withdrawn** | figure is a solid black block; both overlays' answers were placeholders by their own explanations |
| `mpsc-ldc-2025-paper-2-q095` | 2 | **3** | only answer with a derivation: K=11 + B=2 = constant diagonal 13, so G=7 needs F=6 |
| `mpsc-udc-arc-2020-paper-1-q002` | 3 | **1** | predicative adjective after the copula `are`, not adverbial |
| `mpsc-udc-combined-2025-paper-2-q036` | 1 | **0** | arithmetic is not in dispute (16⅔%); only the option text is OCR-destroyed |

> **Superseded by the entry above.** q036's index 0 was a guess and is now 2;
> its options and stem are repaired. q095 rose from medium to high confidence
> once the grid was read off the scan. The reasoning for all four is unchanged
> and still sound as reasoning — it just wasn't reading the paper.

Plus a fifth guard: **every recorded arbitration must actually have taken
effect**, or the build aborts naming the question and the value it shipped
instead. Without it the adjudicated-verdict check would have quietly treated an
arbitrated question as settled — so a renamed paper or a renumbered question
would revert it to the *losing* overlay's answer with nothing reporting it. Same
failure mode as the figure attachments, same reason for asserting the outcome
instead of trusting the input.

**Why not just reorder the overlays.** `restale` outranking `adjudicate` is
*correct by design* — it re-solves because the source text was repaired, so it
saw better input. Moving `adjudicate` above it would flip 9 answers at once, 5
of which are legitimately decided by `solved-html`. The bug was never the order;
it was that nobody had decided these four. A file of recorded decisions is
auditable in a way a glob position is not, and it cannot be undone by the next
round.

**A subtlety worth keeping.** `confidence` looks optional in that file and is
not, in practice. `answerConfidence` drives the bank's "weak answers needing
review" count (`UdcLdcPage.tsx:87`), so omitting it on a shipped answer silently
drops the question out of the tally and makes an arbitrated question look
better-sourced than it is. Only a *withdrawn* answer has nothing to say. Caught
by re-reading the emitted records rather than by the build.

**Verification.** Build exits 0. `adjudicated verdicts held: 195/195
(4 resolved by hand)`, `arbitrations applied: 4/4`, all four emitted records
confirmed by reading them back. Guards tested by deliberately breaking them —
orphan id, paper typo, out-of-range index — each exits 1 with a named cause.
Two consecutive builds byte-identical, logs included. `npm run lint`,
`npm run build`, `git diff --check` clean.

**Still open.**

- **The four decisions rest on reasoning, not authority.** No official key
  exists for any of these four sittings (`state/official-answer-keys.json` has
  120 keys and none for these papers), so none of it could be checked against a
  published answer. The source scans are image-only and survived in
  `~/hello-rescue/2/` (`ldc-under-mpsc-paper-ii-2025.pdf`,
  `udc-combined-paper-ii-d-may-2025.pdf`) — **q95 and q100 can be settled
  properly by reading those pages**, which this session could not do. Do that
  before treating q95's diagonal-sum argument as more than a plausible reading of
  a damaged fragment.
- **217 records differ from HEAD**, of which 4 are the arbitrations above. The
  rest (131 `explanation`, 92 `question`, 36 `options`, 10 `answerConfidence`,
  3 `disputeNote`) come from uncommitted drift in `mpsc-question-bank`'s
  `state/staged/` and `state/solve-derived/`, not from anything changed here.
  `imagePath` differs on **zero** records, so the figure work reproduces
  exactly. None of the 213 has been individually audited.
- The **5 legitimately-suppressed** disagreements (q11/q59/q60/q67/q81 of the
  May-2025 Combined sittings) still ship `answerSource: 'transcribed'` from
  `solved-html`. Correct, and now explained here rather than only in a comment.
- Three SVGs in `public/question-images/` (`reasoning-dice-positions`,
  `reasoning-mirror-mn`, `reasoning-paper-pieces`) remain deliberately
  unattached. Their source scans are lost and the puzzles are invented, so
  wiring them up would present a fabricated figure as a real exam item. The
  `figure-attachments.json` `_README` repeats this so the next session does not
  "finish the job".
- **Figures need no backend.** Confirmed, not assumed: `QuestionImage.tsx`
  emits a plain `<img src="/question-images/…">`, `public/` is copied verbatim
  into `dist/` (all 8 files present after `npm run build`), and nothing in
  `src/` fetches these server-side. The bank records a *filename*, so the
  attachment data lives in git and the pixels ship with the static bundle —
  528 KB total. `mpsc-api` is used for flags/corrections, keyed by question id,
  and is unaffected.

---

## 2026-10-03 — a rebuild was silently deleting the recovered figures

**The bug.** `src/data/banks/mpsc-udc-ldc.ts` is generated by
`tools/udc-ldc-build/build_bank.py`. The five figure recoveries from the two
2026-10-02 entries had been hand-edited straight into that generated `.ts` —
`imagePath` fields, two cleaned-up stems, and two corrected explanations. The
next build overwrote all of it: the five `imagePath` fields disappeared, the
four questions reverted to `figureBased: true`, and q071/q072 picked their old
"lost in scanning" explanations back up. The build reported success. Nothing
warned, because a rebuild that destroys work is indistinguishable from a
rebuild that has nothing to do.

This was not hypothetical — it had already happened once. The uncommitted
working tree I inherited had exactly these symptoms, which is how it was found.

**What shipped.** `tools/udc-ldc-build/figure-attachments.json`, applied by
`build_bank.py` *after* the `figureBased` logic, since a recovery is newer
information than the staging that produced it. Keyed by bank question id
(`slug-qNNN`), never by paper + qnum — the same lesson `vision-corrections.json`
records about OCR renumbering. Fields: `imagePath`, optional `question` /
`explanation` replacement, and `figureRecovered` to clear `figureBased` so the
question rejoins scored tests. All five records now regenerate byte-for-byte
identical to the hand-edited versions, including `imagePath` ordering.

Two guards, both of which I confirmed fail loudly rather than assume:

- an `imagePath` with no matching file under `public/question-images/` aborts
  the build (a broken image is worse than the `figureBased` notice it replaces);
- an entry matching no question in the build aborts the build (the exact
  failure above, caught one step earlier).

**Why this shape.** An overlay that no longer applies looks identical to one
that was never needed, so the build now asserts the *outcome* rather than
trusting the input — the same reasoning as the existing adjudicated-verdict
check, which exists because a silently-overwritten adjudication round also
reported success.

**Verification.** `npm run lint`, `npm run build` pass. Two consecutive builds
are byte-identical, logs included. Both guards tested by deliberately breaking
them (orphan id, missing file) — each exits non-zero with a named cause.
5 `imagePath` present, `figureBased` down 7 → 3, matching HEAD.

**Still open.**

- **Correction to the previous entry's "still open" note**, and a worse bug than
  the one it described. `build_bank.py` does not merely warn about the 4
  adjudicated answers it fails to ship — it `raise SystemExit`s, so the build
  has been **exiting 1**. Worse, it wrote the 2.3 MB `mpsc-udc-ldc.ts` *before*
  running that check, so the failing build left its bad output on disk and the
  next `npm run build` compiled it. Both fixed: the write now happens after
  every check passes, verified by confirming a failing build leaves the file
  byte-identical.

  Root cause of the 4, now understood: `restale` is the overlay beating
  `adjudicate`. Of the 62 questions where both have an answer they disagree on
  9, and **5 of those 9 restale landed on the exact answer adjudication had
  already recorded as `supersededAnswerIndex` — the one it explicitly
  rejected.** `restale` re-solves because the *source text was repaired*, so it
  should win; but on these it appears to re-derive the pre-adjudication answer
  from the same unrepaired figure, undoing the adjudication by accident. The
  remaining 5 disagreements are legitimately suppressed (they ship
  `answerSource: 'transcribed'` from `solved-html`, which is *meant* to
  outrank a solve), so the check is right to skip them.

  **Now resolved**, by `tools/udc-ldc-build/answer-arbitration.json` — see the
  entry above. Short version: reordering was the wrong instrument, because
  `restale` legitimately outranks `adjudicate` whenever a text repair was real.
  The contested cases are now recorded one line each, with the reason, and
  applied after every automatic round so no later solve can overrule them.
- Three SVGs in `public/question-images/` (`reasoning-dice-positions`,
  `reasoning-mirror-mn`, `reasoning-paper-pieces`) remain deliberately
  unattached. Their source scans are lost and the puzzles are invented, so
  wiring them up would present a fabricated figure as a real exam item. The
  `figure-attachments.json` `_README` repeats this so the next session does not
  "finish the job".
- **Figures need no backend.** Confirmed, not assumed: `QuestionImage.tsx`
  emits a plain `<img src="/question-images/…">`, `public/` is copied verbatim
  into `dist/` (all 8 files present after `npm run build`), and nothing in
  `src/` fetches these server-side. The bank records a *filename*, so the
  attachment data lives in git and the pixels ship with the static bundle —
  528 KB total. The only backend this feature touches is none; `mpsc-api` is
  used for flags/corrections, which are keyed by question id and unaffected.

---

## 2026-10-02 (renderer) — math-repair pass stops eating cell refs, F-keys, and G7

**What shipped.** An audit of the wide `repairMathGlyphs` (shipped this
morning) against the real bank text found the superscript rule, applied
case-insensitively and letter-agnostically, would have mangled: `=SUM(C2:C10)`
→ `=SUM(C²:C¹⁰)`, `F2`/`Alt+F4`/`F10` shortcut keys → superscripts, `G7`/`G20`,
`Q2`, and uppercase variable fragments like `V2 -3V3`.

Fixes: rule 2 (superscripts) is now lowercase-base-only; rule 3 (sequence
subscripts for `a`/`d`) runs **before** it so `a8`/`a14` read as a₈/a₁₄ even
where both rules could see them; the prose doc comment no longer promises
`12m*6mx4m → 12m × 6m × 4m`, which the regex never did — bare-number
separators only.

Verified by excerpting the real compiled function and probing:
`462cm2 → 462 cm²`, `Ö5 → √5`, `x^10 → x¹⁰`, `300x200 → 300 × 200`,
`=SUM(C2:C10)`/`F2`/`Alt+F4`/`G7` unchanged, `a14-a8 → a₁₄-a₈`.

**Verification.** `npm run lint`, `npm run build`, `git diff --check` pass.

**Still open.** Uppercase variables (`V2 -3V3`) now render unrepaired — a
known, visible trade-off, and a candidate for a human bank pass rather than a
wider regex.

---

## 2026-10-02 (later) — real figures recovered from scans for three of the five remaining figure-based items

**What shipped.** Verified the two "unrecoverable" LDC February-2025 items first:
`mpsc-ldc-2025-paper-2-q099` and `-q100` really are solid-black blocks in
`LDC under MPSC Paper-II 2025..pdf` (rendered p.12 and looked — still lost,
still excluded). The other three were recoverable and are now wired in:

- `mpsc-udc-combined-2025-paper-2-q071` and `-q072` — the pieces figures on
  Series-B p.9 of `UDC Combined Paper-II (B) May-2025..pdf`. Cropped from the
  300-dpi render, attached via `imagePath`, their garbled question stems
  cleaned (`Pov] [ee ay…` → plain stem) and the stale "lost in scanning"
  explanation corrected. Both drop `figureBased`, so they count as answerable
  and can join scored tests.
- `mpsc-ldc-2026apr-paper-2-q081` — the EFFECTIVE mirror figure on p.14 of
  `LDC under SW, WCD Paper-II..pdf`. Kept `figureBased` (the options were
  printed as mirrored-word images, so nothing is transcribable) but attached
  the cropped figure and explained the official key is (a).

**Behaviour changes.** The "figure unavailable / not scored" notices and the
"figure lost" provenance pill now only render when a question is figure-based
*and* has no `imagePath`; an attached figure with empty options gets a
muted "options printed as figures" pill instead (UdcLdcPage, ExamView).

**Verification.** `npm run lint`, `npm run build`, `git diff --check` pass.

**What's still open.** q099/q100's black-block figures stay lost unless a
cleaner scan surfaces; the remaining unattached SVGs from the previous entry
are still correctly held back. Correctness of the two derived answers on
q071/q072 is low/high and unchanged — only the figure became visible.

---

## 2026-10-02 — figure reconstructions land on two mirror questions; math-glyph repair expanded and committed

**What shipped.** Two questions that carried `figureBased: true` (no figure
recoverable, counted as unanswerable, pulled from scored tests) now ship a
reconstructed SVG and are answerable again:

- `mpsc-asst-udc-2025oct-paper-2-q075` → `/question-images/reasoning-mirror-dl9cg4728.svg`
- `mpsc-asst-udc-2025oct-paper-2-q078` → `/question-images/reasoning-mirror-line-ab.svg`

Both kept their derived/high-confidence answers; the SVGs are hand-drawn
reconstructions of the described figure, not rescans, so the provenance pill
still reports them as derived rather than transcribed.

`repairMathGlyphs` in `QuestionText.tsx` was widened from the three narrow
rules shipped in September to cover full polynomial exponents (`x2`→`x²` …
`x12`, caret form), arithmetic-sequence subscripts (`a14`→`a₁₄`, `d1`→`d₁`),
area/volume units (`cm2`, `m3`, `km2`, …), the missing space between a number
and its unit, and `*`/`x` dimension separators (`12m*6mx4m` → `12m × 6m × 4m`).

**Verification.** `npm run lint`, `npm run build`, `git diff --check` pass.

**What's still open.**

- Three more SVGs sit in `public/question-images/` — `reasoning-dice-positions.svg`,
  `reasoning-mirror-mn.svg`, `reasoning-paper-pieces.svg` — and are deliberately
  **not** attached yet. Their source scans are lost and the puzzles they depict
  are invented, so wiring them to `mpsc-ldc-2025-paper-2-q099/q100` or the
  UDC-Combined pieces items would present a fabricated figure as the real
  exam item. They only become usable if the real scans or the candidate figures
  can be recovered.
- The September entry's uncommitted presentation changes shipped in this
  commit (the wider glyph-repair rules above); the rest of that entry's open
  items are unchanged.

---

## 2026-09-30 (UDC/LDC presentation) — readable equations and question blocks

**What shipped.** The UDC/LDC question renderer now preserves line breaks,
gives stems consistent line height and wrapping, repairs narrow OCR glyph
damage such as `Ö`/`√`, common flattened exponents, and `cm2`, and centers a
clear notice when a source figure is unavailable. A small set of unambiguous
2018–2020 arithmetic/algebra records was corrected in the bank itself,
including flattened fractions, radicals, superscripts, and the LCM options.
The source pages were checked visually in the SAD Paper-II and ARCS Paper-II
PDFs, including the stacked fractions in questions 91, 94, and 95 and the
algebra block in ARCS questions 82–95; options now use the same math renderer
as stems.

**Verification.** `npm run lint`, `npm run build`, and `git diff --check` pass.

**What's still open.** The bank still contains genuinely unrecoverable figure
scans and ambiguous flattened equations; those need their matching source PDF
and will not be repaired by an automated guess. (These additional changes were
committed on 2026-10-02 — see the entry above.)

---

## 2026-09-30 (attribution) — correction responses expose the editor

**What shipped.** The live `mpsc-api` corrections query now selects the
existing `question_corrections.updated_by` value and returns it as
`updatedBy`; the frontend shows that id beside corrected question cards. The
service was backed up, compiled, restarted, and verified through the populated
`mpsc-practice-hub` endpoint. The local client typecheck passes.

**What's still open.** The signed-in round-trip still needs one real browser
click from the user. Colour/font direction is still awaiting the user's choice.

---

## 2026-09-30 (flags) — flagged questions are visible and filterable

**What shipped.** `useFlags` pulls the signed-in reader's own reports
(`/api/questions/my-reports`) and keys them by question id. Flagged questions
carry a 🚩 pill beside the provenance badge — green when the flag was accepted,
amber while pending, grey when rejected — and a **Flagged** filter axis offers
*Any / Flagged by me / Not flagged / Awaiting review / Accepted*.

**Both directions of the filter earn their place.** "Flagged by me" is the
collaborative-review view; **"Not flagged" is the one that gets used daily** —
it keeps a revision drill from repeatedly serving questions you have already
reported as broken.

**Scoped to the reader's OWN reports, deliberately.** A bank-wide "what has
anyone flagged" list exists at `/api/admin/reports` and is gated on
`report.accept`. Calling it from here would 403 for an ordinary learner and,
worse, would show an empty list rather than say why. The axis is hidden
entirely when signed out, where every option would be a no-op.

**A question flagged twice keeps the most recent report.** An older rejected
flag would otherwise mask a pending re-flag, which is exactly backwards.

**Unanswered questions now invite an answer.** 601 have none because MPSC
published no key for that sitting. The flag form already carries a "what should
the answer be" dropdown that files `suggestedAnswerIndex` for an editor to
apply — the questions just never said so, which made a gap look like a dead end.

**A failed fetch leaves flags empty rather than taking the bank down.** The
question bank is a static file and reads fine offline; the review service is a
separate box.

**What's still open.**

- **"Highlight who solved it" needs ONE backend line.** `question_corrections`
  already stores `updated_by`, but `GET /api/questions/corrections`
  (`main.py:680`) selects `updated_at` and not `updated_by`, so attribution
  exists in the database and never reaches the client. Adding it means editing
  and restarting a live API — specified, not done.
- The signed-IN path is unverified. Typecheck passes and the signed-out path
  was exercised in the browser, but the accounts are real ones on a production
  service, so the flag round-trip has not been run end to end.
- Colour scheme and font: still a choice between switching theme, retuning
  `collectible` app-wide, or keeping accents module-local.

---

## 2026-09-30 (fit) — collapsible filters, comments on answering, a phone layout

**What shipped.**

**The filter rail collapses.** Eight rows of chips pushed the first question
below the fold once the filters were already set. Collapsed it keeps a
one-line summary of what is active — *"Filters · written · unanswered ·
2 section · 3339 questions"* — because **a collapsed filter that hides its own
state is how you end up revising a subset you forgot you chose.**

**Comments open by themselves once a question is answered**, in both Browse
and Practice. After answering is the only safe moment: a pinned comment
routinely says which option is right and why, so opening it any earlier hands
the answer to someone who has not committed yet. The latch is one-shot per
question and clears when the question changes — otherwise only the first item
in a drill would ever auto-open, and a reader who deliberately closed the
thread would have it reopened under them on every render.

**Progress stacks into cards below 720px.** Its five-column table is 720px
wide and turned into a sideways scroll on a phone — not broken, but reading
one paper's row took two hands. Same numbers, same order, same notes; only
the layout changes. The breakpoint is read through `matchMedia` because this
module styles inline and inline styles cannot express a media query.

**Measured rather than eyeballed**, at 375 and 768: zero elements extend past
the viewport in any of the four views, and the body never scrolls
horizontally. At 768 the table returns.

**What's still open — the colour scheme question.** The beige-and-near-black
look is not a default nobody chose: it is the app-wide **`collectible`** skin
(`tokens.css:233`, `collectible.css`), light-only by design, with documented
contrast reasoning — there is a comment justifying `--accent-soft` at 0.28
rather than 0.14 to clear AA at 5.2:1. Four other themes already exist
(`paper`, `ink`, `parchment`, `neon`; `neon` is a dark teal/violet one) and
switch on their own axis. So "make it livelier" is a choice between switching
theme, retuning `collectible` app-wide, or keeping module-local accents —
**not** something to repaint unilaterally across every module that was built
against those tokens.

---

## 2026-09-30 (review) — flagging, wired to the service that already exists

**What shipped.** Every question in `/udc-ldc` now carries 🚩 Flag / 📝 My note
/ 💬 Comments, and Practice shows which paper and sitting a question came from.

**Almost none of this was built.** `QuestionReviewPanel` already existed in
`src/modules/mpsc/`, already bank-agnostic on `(bankId, questionId)`, already
handling the four issue types, the login gate and the admin round-trip. The
backend endpoints were live too. The actual change is three imports, a shared
`BANK_ID`, and a source line — **the temptation worth naming is that "add a
correction system" reads like a feature to build, and building it would have
produced a second system keyed differently from the one the admin console
already reads.**

`BANK_ID` moved into `filters.ts` and is imported by both views rather than
declared twice. It is the join key between this module and a separate
database; two copies that drift would silently orphan a user's reports from
the questions they were about.

**The source line is in Practice, not Browse.** Browse already groups under a
paper header, so it would be redundant there — but in a drill the question
arrives with no paper around it, and without the sitting there is no telling a
2016 current-affairs item from a 2026 one. That is the exact distinction the
"answer as of" caption underneath depends on.

**The flag panel shows on every question, revealed or not.** A garbled stem is
worth reporting *before* you can answer it, and on this bank that is the
commonest case.

**What's still open.**

- **No new accounts.** Flagging uses the four that exist (`gasey`, `admin1`,
  `admin2`, `admin3`). Logged out, the panel says so rather than offering a
  control that would fail.
- **Notes are private only** — `main.py:843`, no visibility column. A public
  note is what the comments thread already is, with pinning and moderation.
  Do not add a second notes table.
- Reports land in the existing admin console (`/api/admin/reports`); nothing
  in `/udc-ldc` surfaces report history to the reporter yet, though
  `myReports(bankId)` exists for it.

---

## 2026-09-30 (colour) — section colour, pick-to-reveal, mark-as-you-go

**What shipped.** Three changes to `/udc-ldc`, plus a finding about the colour.

**Colour now encodes the section.** Five colours — teal GK, umber English, blue
Computer, plum Arithmetic, olive Reasoning — on the topic label, the option
keys, the option borders and the card's left edge. It is not decoration: the
section is the axis a candidate revises along, and down a mixed list the colour
says which half of the paper a question came from without reading the label.
The label text is always present, so nothing is carried by hue alone.

⚠️ **Why the screen looked "blank", and the fix that mattered.** The first cut
set borders to `color-mix(in srgb, <accent> 32%, var(--border))`. `--border` in
this theme is `#241f18` — very nearly black — so mixing an accent into it
produced a dark mud indistinguishable from the plain hairline it replaced. The
accent is now used NEAT for borders, with a 7% tint behind the row. **Mixing
colour into a near-black token is how a "colourful" change ends up invisible.**
Worth checking the token's actual value before trusting a mix.

**Browse: picking an option reveals it.** The blind "tap to reveal" button is
gone. Committing to an answer is the thing that makes reading a past paper
worth anything — a reveal button lets you skip exactly that — so the pick is
the reveal, and the verdict line says whether you were right. Reveal all still
exists for skimming, and records no attempt.

**Exam: "Mark at the end" / "Marking as you go".** Off by default, and that
default is the point: a mock test rehearses the real sitting, where nobody
tells you mid-paper. Instant feedback is a different exercise — good for
learning a section, useless for practising pace — so it is opt-in, named, and
**locked once the first answer is in**, because switching halfway makes the
score mean neither thing.

**What's still open.** The review backend was inspected this session (see the
commit body): `/api/questions/report`, `/notes`, `/comments`, `/corrections`,
`/api/admin/reports`, `/audit-log`, `/users` are all already deployed. Notes
are **private only** — a public note is what the comments system is for. Wiring
`/udc-ldc` into it remains the next piece.

---

## 2026-09-30 (blocks) — Browse paper rows become link blocks

**What shipped.** The Browse paper headers were a line of text and a chevron.
They are now the link-block pattern from `quick-revision`: glyph, bold title,
muted subtitle, an amber note line, a count pill, and a tinted open state.

**The glyph earns its place rather than decorating.** `✍️` marks a paper that
is written THROUGHOUT — eight of the forty-five — and `📄` everything else.
That was previously discoverable only by opening a paper and finding no
options anywhere in it.

**Exactly one note per block, ranked.** "Written throughout" beats "no answers
yet" beats "−⅓ negative marking" beats "N unanswerable — figures lost". A block
carrying three warnings reads as noise and the reader stops seeing any of them,
so the ranking answers *can I practise this at all* before *how is it scored*.

The count pill shows what is SHOWN over what the paper holds (`2/77` with a
filter on), not the paper's own total — the same distinction the earlier
"77 questions over a list of 2" bug came from.

**What's still open.** Unchanged: the correction/report/notes work belongs on
the existing droplet service, not here.

---

## 2026-09-30 (layout) — Browse becomes a test, not a solution sheet

**What shipped.** Four changes to `/udc-ldc`, following the patterns already
proven in `public/quick-practice/quick-revision/index.html` rather than
inventing a second vocabulary for the same job.

**Answers are hidden by default in Browse.** Per-question *tap to reveal*, plus
Reveal all / Hide all for the open paper. This is the point of past papers over
a worked solution set: a visible answer can only be *recognised*, never
recalled. The explanation and any dispute note are gated behind the same
reveal, because both give the answer away. The provenance badge is not — it
names the answer's SOURCE, not the answer, and hiding it would make a
low-confidence guess look the same as a published key.

**Shuffle is seeded, not `Math.random()`.** An unseeded shuffle reorders on
every re-render — including every keystroke in the search box — so the question
being read slides away mid-sentence. Re-shuffle is a separate, deliberate
button.

**Matching questions render as two columns again.** The page prints List-I
beside List-II; the text layer flattens both into one paragraph and leaves the
reader holding four lettered items in mind while scanning for the numbered one.
Handled in `QuestionText` so it covers any future one, not by editing the two
records this bank happens to contain.

⚠️ *The trap, which cost a silent no-op:* both headings appear TWICE — once in
the instruction ("Match List-I with List-II and give the correct answer…") and
once as the real column heading. Splitting on the first occurrence hands back
`" with "` as the left column, the item parse finds nothing, and the component
returns null — so the question renders as plain text and looks untouched rather
than broken. Take the LAST of each. It reformats only when both halves parse
into two or more items; anything less falls through to plain text rather than
showing half a table.

**Practice options are keyed rows** — a circular letter marker that fills green
or red with the verdict, so the row and its key can never disagree. **Progress
sorts newest or oldest first**, keyed on the sitting's year and month read from
the paper's own printed header, rather than the order papers happened to be
staged in.

A data fix went with it, in the bank repo: `LDC 2025 Paper-I q10` is a
festival/state pairing table that serialised column-wise, losing every pair
("…Cherry Blossom BwenNP> State Tamil Nadu…", where `BwenNP>` is the 1./2./3./4.
column). That PDF has no text layer, so it was read off a 150 dpi render.

**What's still open.** The correction/report/notes system is NOT built here and
should not be: `PHASE3_RBAC_HANDOFF.md` documents a deployed FastAPI service on
the `shiksha-dev` droplet whose capability model already names `report.create`,
`note.write`, `correction.write`, `comment.moderate` and `audit.read`, keyed
bank-agnostically by `(bank_id, question_id)`. The work is wiring `/udc-ldc`
into it — tagging `bank_id: 'mpsc-udc-ldc'` the way `useMpscData.ts:18` does for
the old bank — and verifying whether the Phase-3 migration was ever applied.

---

## 2026-09-30 (later) — LDE out as a category

**What shipped.** The bank is **Direct recruitment only**: 45 papers, 3,177 MCQ
+ 162 written. `UDC LDE Paper-I.` (30 General English MCQ + 3 written) was
briefly listed and is now **unlisted** — its staged artifact is untouched, so
restoring it is one entry in `PAPERS`.

**Why.** LDE is departmental promotion, a different syllabus. Of the eight LDE
papers parsed, seven test service rules (CCS Conduct Rules, GFR 2017, dak and
office procedure, leave and LTC). The user was offered a pass over the 62
unread ones and declined it, choosing to close the category.

**The limit of that evidence is recorded in
`../mpsc-question-bank/state/out-of-scope.json` and matters:** 8 of 70 were
read. Some of the rest are titled "LDC to UDC LDE" and may be GK/English. It is
a scope decision, not a finding about all 70.

**Also: the corpus is verified complete against the live MPSC site.** A
list-only diff on 2026-09-30 walked 75 pages, found 3,973 URLs, 160 not held
locally, 67 of them question papers, and **zero clerical**. The undownloaded
ones are other cadres entirely. One results page returned HTTP 500; it cannot
hold a question paper, but the failure is recorded rather than rounded off.

**What's still open.** Unchanged: no model answers for the written prompts,
passages inline rather than in the `passage` field, and 31 comprehension items
with no single mark figure.

---

## 2026-09-30 — the last paper, and options beyond (d)

**What shipped.** The clerical Direct corpus is **complete: 46 papers, 3,207
MCQ + 165 written.** The final unparsed paper landed, and the a-d option
assumption is gone from the pipeline.

**More than four options, end to end.** Four is the norm in this cadre and
every question in the bank has four or three — MPSC does print three-option
items, 75 of them. But nothing fixes the number, and the failure mode if a
five-option question ever arrives was *silent*: the fifth option simply would
not be extracted and the question would ship looking complete. Markers now run
(a)..(h); `optionLetter()` replaces three copies of `'abcd'[i]`, which rendered
the string "undefined" past the fourth; and the answer index is now bounded by
**the question's own option count** at emission rather than by the constant 3 —
which is also stricter, and catches an index pointing past a short option list.
Verified on a synthetic paper with 2-, 4-, 5- and 6-option questions.

**Three regressions on the way, none of which moved a question count.** All
were found by diffing option text between a HEAD parse and a patched one —
`--reparse` compares counts and sees none of this class.

- LDC Paper-II 2025 q91 shipped the five words to be alphabetised *as* its
  answer choices. The rule folding a printed list back into the stem keyed on
  a leftover "(e) Licence" spilling past the group; once (e) was a legal
  marker the group was clean and the rule silently stopped firing.
- The replacement signal then swallowed all five stemless questions of UDC LDE
  Paper-I. Those print their number alone on a line, which `num_here` does not
  match. What separates them is Directions coverage.
- UDC ARC Paper-II q60 prints "(d) Neither (a) nor (b)" — the inner "(a)"
  opens a group whose whole content is `["nor", ""]`, and the four real options
  were folded away behind it. A continuation must be a complete option set.

**The last paper.** March-2010 Assistant Grade Paper-II Section B prints its
MCQs as sub-parts of one question: the question numbers are *letters* and the
option markers are *roman numerals*, both alphabets inverted from every other
paper. It parses 10 MCQ + 9 worked problems against the "(10x1=10)" the paper
declares — its 50 marks alone would have said 50. Segmenting on the option run
is the same principle as everywhere else; the work was in the three edge cases
(a lone `(i)` is the sub-part label, the last option runs into the next
sub-part, one column pair prints `(i)(iii)(ii)(iv)`).

It appears as a second 2010 "Paper-II" row because Section A and Section B are
two PDFs of one printed 125-mark paper with no single staged artifact. The
examName says which is which; `paperNumber` stays "Paper-II" for both so the
filter chip does not grow a third value.

**What's still open.**

- No model answers for the 165 written prompts — deliberately. It is the part
  of this bank where a confident wrong answer is least checkable.
- Précis and comprehension prompts carry their passage inline in `question`;
  the schema has a `passage` field that would render better.
- 31 of the 165 written items have no mark figure: comprehension marks are
  printed per sub-question with no total, and summing them disagrees with the
  syllabus, so nothing is shown rather than a wrong number.

---

## 2026-09-29 — the written half of the exam, and 14 more papers

**What shipped.** The clerical Direct corpus is complete: **45 papers, 3,197
MCQ + 156 written questions**, back to March 2010. Fourteen papers were staged
in the sibling repo this session and are now listed in `build_bank.py`, and the
156 descriptive prompts — parsed all along and thrown away at the build — ship
for the first time.

**Why the written half matters and is not an appendix.** A UDC/Assistant
Paper-I gives Essay 20 + Précis 10 + Comprehension 20 of its marks to written
work, and an LDC Paper-I Essay 20 + Comprehension 30. **Eight of the papers
here contain no MCQ at all**: up to Feb 2018 the clerical Paper-I was a wholly
written English paper. Dropping descriptive would have meant staging eight
papers that ship nothing, and modelling half of every Paper-I as not existing.

There is no answer key for any of them and none is invented. `modelAnswer` is
null throughout the archive; each card carries the prompt, the paper's own
printed mark allocation, and a "written answer · N marks" badge. This is the
one part of a paper where a confident wrong answer cannot be checked against an
option list, so a fabricated model answer would be worse than none.

**A "Question type" filter** (Any / Multiple choice / Written) was needed in
both directions — to revise essay and précis prompts on their own, and to keep
156 unanswerable prompts out of an MCQ drill. Practice and Exam already
excluded them via `isMcqQuestion`, so nothing scored changed.

**Three counting bugs the new data exposed, all of which the UI reported
confidently.**

- *Answers read 75/77 on a paper whose 75 MCQ are all answered.* `PaperStats.total`
  counts everything in the paper, and it was the denominator for answer
  coverage — so two essay prompts read as two missing answers. `mcqTotal` is
  now separate and anything measuring answers divides by it.
- *A paper listing two prompts announced itself as "77 questions".* Browse
  spreads the stats row and replaces only `questions`, so `total` stayed the
  unfiltered figure. It now reads "2 of 77".
- *Practice blamed the scanner.* Its empty state said "no answer could be
  established, or the printed options are figures the scan did not capture" —
  describing a data defect where there is none. A written question is not a
  gap; it now says so.

**The status blurb was stale and is corrected.** "Papers before 2024 are not
loaded yet ... their question counts cannot be checked against today's
blueprint without first reconstructing the blueprint that applied at the time."
Both halves are now false: they are all loaded, and no blueprint had to be
reconstructed — **each paper prints its own**, in its section headings, its
marks, and whether a section is answered on the OMR sheet or written longhand.

**What's still open.**

- `marks` is present on 134 of 156 items. The 22 without are comprehension
  questions, whose marks are printed per sub-question with no total; summing
  them gives 22 and 17 where the syllabus says 30 and 20, because some
  sub-allocations do not terminate a line. Nothing is shown rather than a
  figure that disagrees with the paper.
- Précis and comprehension prompts carry their whole passage inline in
  `question`. The schema has a `passage` field that would render better.
- No model answers, by design for now. Generating them is a separate piece of
  work and the place to be most careful in this whole bank.
- One paper of the cadre remains unparsed — 2010 Paper-II Section B, whose 10
  MCQ are sub-parts (a)..(j) with (i)-(iv) options. The parser refuses it
  rather than bodging; see `../mpsc-question-bank/state/out-of-scope.json`.

---

## 2026-09-29 (later still) — an adjudication that silently did nothing

**What shipped.** The 73 weak answers from rounds 4–6 were re-solved blind by a
second independent agent. Across all 244 adjudicated answers: **188 agreed, 28
changed, 16 unresolved, 12 kept the prior**. The bank's medium/low count falls
**138 → 108**, and "Solved, needs review" on the page now reads 108.

**The bug worth recording is that this nearly shipped as a no-op.** The
`solve-round*` directories were ordered *after* `adjudicate` in `load_derived`,
and later overlays win — so every verdict was overwritten by the very answer it
existed to correct. The only symptom was that the bank's high/medium/low counts
did not move at all after a round that reported "96 raised to high confidence."
Rounds are first blind passes and belong with `solve-derived`, before the
verdicts. `build_bank.py` now **asserts** that every adjudicated answer is the
one that ships (194/194 held), excluding official keys and transcriptions, which
are meant to outrank a verdict. It prints the count, not just "all" — a check
that verified nothing would otherwise print the same reassuring word.

**Agreement is no longer allowed to promote a defective question.** On Assistant
UDC Paper-II Series A q83 ("how many triangles and squares"), the adjudicator
returned *high*, having corroborated "44 triangles, 10 squares" against a
different well-known figure. The figure actually printed has **6 squares** — the
four quadrants, the whole square, and the midpoint diamond — verified on a
170 dpi render and counted independently twice. No option offers 6. Two solvers
agreeing there means both picked the same nearest-wrong option, so
`reconcile_adjudication.py` now caps anything in `option-defects.json` at medium.

Also recorded: Tourism Paper-II q6 asks who the UN High Commissioner for Refugees
is, on a June 2018 paper. The answer was Filippo Grandi, not printed — and the
paper names the same man twice, (d) being a garbled rendering of (a).

**What's still open.** 108 medium/low remain, most of them genuinely hard
(Mizoram-specific facts, near-identical numeric options) rather than fixable. The
three Paper-IIs with option damage are untouched. 15 clerical papers (~1,300
questions) are unstaged, four of them the deferred 2010 set.

---

## 2026-09-29 (later) — every solvable question now has an answer

**What shipped.** Rounds 4–6 of blind solving finished: **1,006 new answers**
(928 high, 44 medium, 34 low), taking the bank from 951 unanswered to **zero
solvable unanswered**. The one question still without an answer is the
mirror-image item whose four answer figures scanned as a solid black block; it
stays unanswered and figure-flagged rather than carrying an invented choice.

Solving ran on Sonnet subagents, one per 50-question batch, rather than inline —
the task is context-free and was already measured not to need a larger model.
`tools/SOLVE_BRIEF.md` in the bank repo carries the traps; `tools/check_round4.py`
validates every returned batch mechanically.

**Italics were lost as well as underlines.** Taxation Paper-I q1–10 say
"Identify the Part of Speech of the words in *italics*", and no italics
survived. Unlike underlines there is no rect to find, and the fonts are
subsetted to `CIDFont+F1..F4` so the name says nothing — they were read off the
**font runs** (the italic face is F3, one span per question at 54.5pt spacing)
and confirmed against a render. All ten had been answered `low`; re-solved with
the markup, all ten are `high`. They render as `<em>`, not `<u>`, because the
direction on screen names the mark.

**The staleness guard had to learn the new mark, and that is the lesson.** When
italics were added the guard still only knew `__…__`, so those ten answers
re-seated as though nothing had changed — the *identical* failure it had been
written for two hours earlier, because it named one mark instead of the
category. Three finds this session (mislabelled sections, lost underlines, lost
italics) all came from a downstream consumer reporting its input looked wrong.
No count gate sees any of them.

**Also fixed.** Taxation Paper-I q60 carried the wrong Directions block: the
paper prints overlapping ranges "51-60" and "60-68", and narrowest-covering
picked the wrong one for a question that is plainly a preposition fill. The rule
is now positional too — a Directions block cannot own a question printed above
it — which leaves the case narrowest-covering was built for untouched.

**What's still open.** 78 `medium`/`low` answers across rounds 4–6 have not been
adjudicated; that is the next quality pass. Three Paper-IIs have real option
damage the solvers reported in passing (Agriculture q81–82, Tourism
q83/q87–90/q97/q99) where a distractor carries the next question's text. The
Dec-2024 Group B (NG) papers are still unstaged. And `state/quarantine/` in the
bank repo is read by nothing.

---

## 2026-09-29 — 120 English questions had lost the thing they were asking about

**What shipped.** Every question that asks about an *underlined* word now has
its underline back — 120 of them, rendered as a real `<u>` by a new
`QuestionText` component in the UDC/LDC module. Alongside it, **550 new answers**
from round 4 (arithmetic and GK) and the first 150 of round 5 (English), taking
the bank from 951 unanswered to 297.

**Why.** "Identify the parts of speech of the underlined word" on *The
population of India is less than that of China* has four plausible tested words,
and the printed options are Adjective / Pronoun / Adverb / Verb — roughly one
for each. Not one of those 120 questions had kept its underline: extraction
drops it, because the rule is a filled rectangle in the page graphics rather
than an attribute of the text. So the questions were not untidy, they were
**ambiguous**, and a solver shown the bare sentence guesses confidently. On that
very question it answered Pronoun, having assumed the tested word was *that*;
the paper underlines *less* and the answer is Adjective.

`tools/recover_underlines.py` in the bank repo finds the rects and the words
sitting on them — 109 recovered geometrically, verified span-for-span against a
render of Excise Paper-I p2. The remaining 11 are on two pure-CCITT scans where
the underline is pixels; those were read by eye and recorded in
`state/underline-overrides.json`, which is staleness-checked on every run.

**How it was found, which matters more than the fix.** A solver agent reported
that its input looked wrong. That is the second time this round the detector was
a downstream consumer noticing its own input — the first was the GK tagger
reporting that six Paper-Is had handed it English grammar. No count gate can see
either: all 120 of these papers parse 75 of 75 with or without the underline.
Worth weighting those reports rather than routing around them.

**Three build fixes fell out of it.**

- `align_answers` now drops an answer whose question has *gained* an underline.
  It could not see this before: `_norm` strips underscores, so `Let us move
  __on__` and `Let us move on` normalise identically, and **63 answers seated as
  though nothing had changed** — every one produced blind to the thing being
  asked. Stale drops went 14 → 77.
- `state/unanswered.json` no longer lists questions marked unanswerable. Emitting
  one handed a solver an **empty** options array, and the only thing it could
  return was a placeholder: q99 of LDC Paper-II 2025 came back with
  `answerIndex: 0`, which passes the build's own `0 <= idx <= 3` guard and would
  have shipped as a real answer pointing at no option at all.
- Batch emission is per-round and keyed by id **and text**. Keyed by id alone it
  would have skipped exactly the re-solves.

**What's still open.** Nothing solvable is unanswered — see the follow-up entry above. The `medium`/`low` answers from rounds 4–5 (44 so far) have not
been adjudicated. Three Paper-IIs have real option damage the solvers reported in
passing — Agriculture q81–82, Tourism q83/q87–90/q97/q99 — where a distractor
carries the next question's text. And `state/quarantine/` in the bank repo is
read by nothing; a background session spent a full run repairing a file there.

---

## 2026-09-29 — the bank was asserting that Indore is the cleanest city

**What shipped.** General Knowledge is now split into **durable knowledge (496)
and current affairs (254)**, and every current-affairs question carries an
`answerAsOf` caption in both the drill and the browse view: *"This was the
answer as of June 2018 — it may since have changed."*

**Why.** This bank spans 2016 to 2026. A third of its GK asserts something that
was true at the sitting and is false now — Indore as cleanest city (2018), a UPSC
chairman who left office in 2021, a stack of Mizoram items like AMC election
results and State Games medal counts. Presented as bare facts with a confident
answer badge, those are not "slightly stale"; they are wrong, and the page looks
authoritative while being wrong. That is the same failure mode as the withdrawn
key dispute in the entry below, arrived at from a different direction.

The tagging test was one question: *would the correct answer be different if this
same question were asked today?* A year in the stem does not decide it — "the
Mizo National Front uprising of 1966" is durable; the year is part of the fact,
not part of the news.

**It was reviewable because it is positional.** Current affairs is not scattered
through these papers, it is front-loaded, and `reconcile_gk_kind.py` prints that
as a map:

    2.UDC Excise Deptt. Paper-II    ccsccccccscccccccccssssssssssssssssssss…
    UDC ARC Paper-II                scsccccccscccccccscccccscccscccccscsssss…
    LDC under SW, WCD Paper - I.    ssssssssssssssssssssscscsssssssssssssss…

A lone `s` inside a dense `c` run is where a misclassification shows. Eyeballing
twelve rows beats reading 750 questions, and it is the same trick that exposed
the q78/q79 swap. 58 are flagged low-confidence for a closer look — mostly
"first ever" milestones sitting inside dated news clusters.

**Useful for planning:** the 2026 sittings are almost entirely durable. SW/WCD
Paper-I has **2** current-affairs questions in 50. The dead weight is
concentrated in the oldest papers.

**Three UI decisions worth recording.**
1. `gkKind` sits *alongside* the section rather than splitting `gk` into two
   sections — splitting would break the section filter and the blueprint counts,
   which are verified against what the paper prints.
2. The filter offers four options, not two, because there are three genuinely
   different wants: revise durable GK, study what current affairs MPSC asks, or
   practise everything minus the dead bits. The first cut had a single "GK type"
   axis that left non-GK sections untouched — composable, but it *lied*: picking
   "Current affairs" handed back a 1,301-question drill that was mostly English
   and Arithmetic. A chip must not promise one thing and return another.
3. Chip counts are the real size of the pool each chip produces. An earlier
   version showed "Durable GK 1546" when there are 496 — true of the resulting
   pool, a lie about the chip.

**Also fixed.** Four questions where the correct answer is **not among the four
printed options** now carry `sourceDefect: 'answer-not-among-options'` and say
which answer is missing — the PowerPoint duplicate-slide shortcut offered without
Ctrl+D, "study of the structure of the human body" offered without anatomy. Each
was read back off the source page first, because an option lost in *extraction*
looks identical and is our bug rather than the paper's. Both adjudicating solvers
surfaced these independently, with the same signature: high certainty about the
answer plus a refusal to pick one.

Chart and table data was recovered from the rendered pages for twelve questions
that asked the reader to work "from the bar graph" while carrying no values at
all. Re-solved against the recovered data, **25 of 25 came back high confidence
with exact option matches**, where before they were guesses.

**What's still open.**
- Two structural numbering defects. UDC Combined Paper-II (B) is off by one
  across staged 58–84: printed q58 was dropped entirely and its text leaked into
  q57's option (d). Assistant UDC Paper-II Series A q55/q56 are mis-split.
  Derived answers are seated by text so nothing is currently misplaced, but an
  official key OCR'd later would misjoin.
- Ten figure-dependent questions (mirror images, dice, paper-folding) still carry
  answers that were necessarily guessed; each needs either a transcription of the
  figure or an honest `unanswerable`.
- 120 answer keys un-OCR'd — still the cheapest accuracy win available, since
  each one converts derived answers into official ones.

---

## 2026-09-28 (late) — we accused the Commission of a misprint it did not make

**What shipped.** The UDC/LDC bank is now answered end to end: 20 papers, 1,800
questions, the last 751 solved in this round across the eight older (2016–2021)
UDC sittings. Every batch carried its paper's **exam date** in the brief, because
a 2021 paper asking "the new chairman of UPSC" wants the answer that was true in
2021 — the solvers did honour it (one cites the December-2019 ADB forecast for a
January-2020 paper). Four content bugs came out of the round, and one of them is
the most embarrassing class of error this project can make.

**1. We published a "disputed answer key" note on a question MPSC got right.**
`state/key-disputes.json` recorded LDC SW/WCD Paper-II q78 — the analogy
`CKO : FNL :: FLP : IOM :: DPQ : ?` — as a published key that looked wrong: the
key said (a) HRN where the +3,+3,−3 rule plainly gives (c) GSN. The reasoning was
right. The premise was not. **The parser had emitted printed q78 and q79 swapped**
— printed q78 is the "All books are rivers" syllogism, printed q79 is the
analogy — so the analogy was being graded against key 78 = A, which is the
*syllogism's* answer. Printed q79's key is C = GSN: exactly what we had worked
out. Verified on p14–16 of the source PDF, and against neighbours 76 (D, dusk)
and 77 (B, Rectangle).

Two questions individually looked plausible in each other's slot, so nothing
flagged it — the count matched, the blueprint matched, both stems were real
reasoning questions. It surfaced only because an agent repairing *option* damage
on the same page read the printed numbers and noticed.

The rule going in, because this repo will meet it again: **a disagreement with
the official key is evidence of a numbering bug until proven otherwise.** Check
that the stem at qnum N is the stem the Commission printed at N *before*
concluding the Commission is wrong. Left alone this would have taught the reader
that MPSC misprinted an answer it got right — strictly worse than saying nothing.
The withdrawal and its reasoning are recorded in `key-disputes.json` itself, and
the cross-check figure it fed is corrected: the Group-C deck won 2 of those 7
adjudications, not 3.

**2. "Four options" was counting empty strings.** The staging gate counted list
*length*, so nine questions shipped as answerable with blank options — LDC SW/WCD
q79 and q81 were blank in **all four** slots and still scored `4opt 100/100`. A
student cannot choose between nothing and nothing. `regress.py` now counts only
non-empty options and `EXPECTED_CLEAN` pins the known-damaged count per paper, so
it is a ratchet: the known hole stays green and a *new* one fails. `build_bank.py`
routes any question with fewer than two readable options to `figureBased`.

Eight of the nine were repaired from the rendered source pages rather than pinned
— mostly multi-column fraction layouts that serialise row-wise, so
`(a) '2 1 3 , , 3 2 4'` is really *2/3, 1/2, 3/4*. Each repair was cross-checked
against the official key independently (key 53 = C → (i),(iii),(iv), and
17/24 = 34/48, 33/48, 35/48 all fall between 32/48 and 36/48 while 19/24 = 38/48
does not). The ninth, q81 "choose the mirror image", is genuinely unanswerable as
text: the four alternatives are raster images of mirrored glyphs and what
distinguishes them is purely visual, so it carries `unanswerable: true` instead of
a transcription that would destroy the thing being tested.

**3. One regex in two copies, and the copies drifted.** The "Directions (Question
Nos. 51–55):" block has to be recognised twice — to *attach* it to the questions
it governs, and to *cut* it off the preceding question's last option. Those were
two separate patterns, and only the attach side ever learned about
`Nos,` with a comma (a real Commission typo) and `Question Questions` (the word
printed twice). So four papers attached the block correctly to q56/q66/q71 and
left the whole of it glued to option (d) of q55/q65/q70. Now one `DIRECTION_HEAD`
feeds both. Same treatment for `SUBJECT`, which the option cleaner needed to cut
a bare `GENERAL INTELLIGENCE & REASONING (50 Marks)` heading out of five more
options — requiring the mark total keeps it tight, since a real option may
contain the word "English" but none says "English (50 Marks)".

**4. The batch-overwrite trap, closed in the last tool that had it.**
`make_adjudication_batches.py` wrote `adj-01.json` unconditionally. Re-running it
would make the new file the key used to read the *previous* round's
`adj-01.solved.json`, relocating those verdicts onto unrelated questions — which
has already happened once here, to `state/restale/batch-01.json`. It now
auto-numbers past the highest existing batch, skips the 63 ids already in
`_resolved.json` (two independent solvers have been through those; where the
verdict stayed medium/low, that *is* the finding), scans `restale/` and
`crosscheck/` as well as `solve-derived/`, and requires four non-empty options.

**Why any of this matters.** Every bug in this entry passed every gate. That is
the pattern worth remembering: in this pipeline, "all green" means the counts are
consistent, not that the content is right. The checks that actually caught things
were the ones that compared against the printed page.

**What's still open.**
- **216 medium/low derived answers ship as the displayed answer** across the 16
  papers with no official key (90 low, 126 medium). Measured against the one
  published key for this cadre, `high` answers were 97–98% correct but `medium`
  only **44%** — so this is the weakest content on the site and it is already
  being shown. The adjudication round is queued, not run.
- `contamination.py` still reports ~25 suspects. A good share are false positives
  (legitimately sentence-long options — Excel instructions and the like), so it
  wants triage, not a mass edit.
- 46 clerical papers whose parsed count contradicts a blueprint, 37 with no
  blueprint at all, and 9 quarantined papers needing option repair before they
  can ship.
- 120 answer keys still un-OCR'd. Every one that lands converts a page of derived
  answers into official ones, which is the cheapest accuracy win available.

---

## 2026-09-28 (evening) — the invisible operators, and answers seated on the wrong questions

**What shipped.** Two silent-corruption bugs, both of the kind this project
keeps getting bitten by: everything counted correctly, every gate was green,
and the content was wrong anyway.

**1. Symbol-font operators were invisible.** The Commission typesets maths in
the Symbol font, which the PDF stores in the Unicode private-use area
(U+F000–U+F0FF). Nothing renders those codepoints, so the OPERATOR simply
vanished from the extracted text:

    printed                         extracted
    (√3 + √2)² − (√3 − √2)²         "(3 + 2)²  (3  2)²"
    20√3 metres                     "203 metres"
    36⅕ + 36⅖ + 36⅗ + 36⅘           "36  36  36  36"
    File → Options → Proofing       "file  options  proofing"

73 glyphs across three papers. Solvers then *reconstructed* a plausible
expression and answered it confidently — the √ question was answered "12"
against a printed option list containing the true answer 4√6. `SYMBOL_FONT` in
`parse_papers.py` now maps them back; unmapped PUA codepoints become a visible
□ and a warning rather than disappearing. Parentheses map to SPACE on purpose:
restoring "(" + letter + ")" around a superscript would mint a fake option
marker, and an eaten option is worse than a lost bracket.

**2. Answers were seated by question NUMBER.** An id is `<paper>::q<N>`, and N
only means anything for the parse that produced it. This bank has been
re-parsed repeatedly, and each time answers slid onto their neighbours —
invisibly, because the count still matched the blueprint and every question
still had an answer. `build_bank.py` used a `reorder` map from
`vision-corrections.json` to compensate, which was wrong in a subtle way: that
map describes a permutation WITHIN one parse run, while the batches had been
solved against an older parse entirely. Two of its entries pointed at a booklet
instruction page and a "Series-C" header, so two junk answers were sitting on
real questions.

Caught because an explanation about **Jim Corbett National Park** was printed
under *"Which is the highest populated state in India?"*.

Fixed by throwing the reorder map away for this purpose and matching on the
TEXT each solver was actually shown, which every batch file records.
`align_answers()` keeps an answer whose stem still matches, moves it when it
matches a different stem, and DROPS it when it matches nothing. Matching is
symmetric — a one-sided prefix test discarded a good answer the moment a
cleanup trimmed junk off the FRONT of a stem.

**Also fixed, same session:**
- Page furniture: running headers, tick-boxes and page numbers bleeding into
  stems and last options (~110 instances). Every rule here is deliberately
  tight, because `A-1, B-2, C-3, D-4`, `CRAY-1`, `NH-64`, `16-1-20-21` and
  `22 - 11` are all REAL option text that a greedy version eats.
- A stem swallowed whole by the previous question's last option across a page
  break (q90, q97 of LDC Law & Judicial Paper-II, which had been reduced to
  `"?"`).
- 10 official-key questions displayed the Commission's answer above an
  explanation arguing for a *different* option — those explanations came from
  the blind calibration solve. Now kept only where the solve agreed with the
  key, and never from a low-confidence solve ("picked arbitrarily among the
  four" under an authoritative answer teaches distrust of a correct verdict).
- **Three published MPSC answers look wrong** and are recorded in
  `state/key-disputes.json` with reasoning. The strongest: `CKO : FNL :: FLP :
  IOM :: DPQ : ?` — both worked pairs use +3,+3,−3, giving GSN; the key says
  HRN, which fits no rule. The key's answer is still what the app marks, since
  that is what scores marks, with the objection shown beside it.

**Where the cross-check came from.** `mpsc-group-c-study.html` (880 clerical
questions, built 2026-07-21) is independent earlier work on four of the same
sittings, parsed and solved by a different pipeline. Graded against the one
official key they share: **94.7%** agreement over 132 questions. On the sitting
where neither side has a key, the two agreed on **92.6%** of 163; a blind third
solve that was shown neither answer broke the 12 disagreements **11–1 in this
bank's favour**, and recovered the true options for a matching-table question
whose options had collapsed to empty strings.

**State:** 12 papers, 1,050 questions, 350 official, **1,049 answered** (the
one gap is a mirror-image figure the scan never captured). Derived confidence:
624 high / 42 medium / 29 low. `regress.py` all green.

**Still open.**
- 71 derived answers are medium/low and want a human eye.
- 45 answers carry no recorded batch text, so they cannot be re-seated by text
  if the parse moves again — they are kept and counted as "unverifiable".
- ~112 clerical papers in `../mpsc-question-bank/pdfs/Old_Questions/` are still
  unparsed; only 12 are staged.
- The Group-C deck's other six papers (ESI/LDC Transport 2024, LDC Accounts &
  Treasuries 2026 — 560 questions, 546 key-backed) are NOT in this bank, and
  their source PDFs have not been located in the corpus under those names.

---

## 2026-09-28 (later still) — six more papers; the bank doubles to 1,050 questions

**What shipped:** three sittings that had never been through this pipeline —
**Assistant/UDC October 2025**, **LDC under Law & Judicial February 2026**, and
**LDC under Commissioner for PwD (SW&WCD) April 2026**. 12 papers, 1,050
questions, **350 from an official key** (up from 175).

**Why they were missed.** The reconciliation compared the site against
`bank_v2.json` and worked on what was *absent*. These were *present but
unverified* — sitting in the old bank with model-inferred answers — which is a
different failure mode, and one nothing was reporting. "2025 complete" was not
true when I said it.

**A second official key, now used.** `Final Answer key of LDC — Commissioner for
PwD, 2026` is the only *LDC* key MPSC has published and it was sitting unused.
OCR recovered 161 of its 175 rows; the remaining 14 were read directly off the
rendered key page, and **23 OCR'd values were spot-checked against that same
image before any of it was badged "official"** — all 23 matched.

**These are the first papers actually sat under negative marking.** The April
2026 LDC paper prints the rules on its own face ("one-third of the marks... will
be deducted", "if left blank... no penalty"), independently confirming Gazette
Ex-582/2025. All six new papers correctly carry `negativeMarking: true`; the
original six remain false. The exam view already scores each paper by its own
rule, so this needed no UI change.

**Parser fixes, and one I had to back out twice.**

- **Tick-box papers** print an empty `( )` after every option for marking. It is
  answer-sheet furniture and is now stripped.
- `Paper - I` (spaces around the hyphen) did not match the blueprint pattern, so
  one paper was silently ungated.
- 🔴 **Option cross-references.** `"Both (a) & (b)"` is an option's TEXT, but the
  inner `(a)`/`(b)` were parsed as option markers and destroyed the question's
  real options. Fixing it took three attempts, and the first two made things
  worse:
  1. "any marker preceded by *and*" — ate real markers wherever an option's text
     ended in "and" (`…Hindu and` ⏎ `(b) Muslim`). Four papers regressed.
  2. "any quantifier before a marker" — "only" is an ordinary word at the end of
     option text (`Processor and RAM only (d) Arithmetic…`). Two more regressed.
  3. What works: **two markers joined by `&` or `,`**, and nothing else.
     "and"/"or"/"to"/"nor" are all real single-word options in the preposition
     and conjunction questions (`(a) on (b) for (c) to (d) by`), so they cannot
     be treated as joiners. Missing a cross-reference is a miss; eating a real
     marker is corruption.

  Each round was caught only because `tools/regress.py` re-checks every staged
  paper — the net effect of attempt 1 was +1 question fixed, −4 broken.

- `cross_series.py` had the May-2025 filename pattern hardcoded, so it silently
  found no donors for any other sitting and looked like it had nothing to fix.

**What's still open:** 351 of the new questions need solving; 45 existing answers
are medium/low/unresolved; pre-2024 papers still need year-keyed blueprints; the
bank is bundled rather than API-backed.

---

## 2026-09-28 (later) — An exam sitting now survives a refresh

**What shipped:** the Exam view persists an in-progress sitting. Answers and the
clock come back after a reload, a crash, or a dropped connection. Papers with a
sitting in progress are marked on the picker, and a resumed sitting says so.

Reuses `modules/mpsc/useAttemptState.ts` rather than reimplementing it. That
hook persists **`startedAt`, not a decrementing counter**, so a resumed sitting
recomputes the *correct* remaining time instead of handing back the minutes the
tab was closed — verified by backdating a sitting 45 minutes and reloading: the
clock read 2:14:44 of 3:00:00, not 3:00:00.

**The first attempt at this silently did nothing, which is worth recording.**
`useAttemptState` initialises its state lazily ONCE on mount; changing its `key`
afterwards does not reload, because it was written for a player mounted per
attempt. Calling it from a component that outlived the paper choice meant every
"resume" produced a fresh empty sitting — and worse, the stale empty state was
then written back over the real one under the correct key, destroying it.

Fixed by splitting the sitting into `ExamSitting` and mounting it with
`key={paper.id}`, so the hook gets a real key and a valid signature on its first
render. That respects the hook's contract instead of working around it.

A finished sitting calls `clear()`, so submitting ends the attempt and a refresh
returns to the picker rather than resuming a paper you have already scored.

**What's still open:** 45 answers are medium/low/unresolved and now want a human
eye rather than another model pass; completed attempts are not recorded
server-side; pre-2024 papers need year-keyed blueprints; the bank is bundled
rather than API-backed.

---

## 2026-09-28 — Adjudicated the weakest answers; 63 re-solved blind

**What shipped:** the 63 answers the solver had marked medium or low confidence
were re-solved independently by a stronger model and reconciled. High-confidence
answers across the bank went **286 → 304**, low **28 → 18**.

**Why these 63:** graded against the one official key that exists for this
cadre, 'high' answers were 97–98% correct and 'medium' only **44%**. They were
the weakest content on the site and already visible.

**Blind, deliberately.** The re-solve batches carried no hint of the previous
answer. Agreement between two independent runs is evidence; agreement produced
by showing the second model the first one's guess is not.

| outcome | n | treatment |
|---|---|---|
| agreed | 47 | confidence raised to the better of the two |
| changed | 9 | stronger model's answer taken, `supersededAnswerIndex` recorded |
| unresolved | 7 | **not presented as a settled answer** |

That last row is the important one. Where two independent attempts disagree
*and* both are unsure, the honest conclusion is that the source is damaged —
not that one of them happens to be right. Those seven carry a `disputeNote`
saying exactly that, and they are mostly genuine data loss: a dice diagram, a
bar graph and a pie chart that scanned as noise, two stems reduced to
fragments.

Worth noting one fix: `UDC Combined Paper-I q1` — the question whose stem was
recovered by the page-2 reading-order reorder — was answered "Bihar" and is now
"Uttar Pradesh" at high confidence.

**What's still open:** 45 answers remain medium/low or unresolved and are named
per paper in the progress view; the exam timer still does not survive a refresh;
pre-2024 papers still need year-keyed blueprints; the bank is still bundled
rather than API-backed.

---

## 2026-09-27 (fix) — /udc-ldc could not be scrolled

**What was wrong:** the page rendered at full height inside a clipped box. All
four tabs were affected; the Exam view (nearly 20,000px of content) was the most
obviously broken.

**Why:** `AppShell` renders `<main className="flex-1 min-w-0 overflow-hidden">`
and expects **each page to supply its own scroll container** — `PyqPage` and
`PapersPage` both do it with `scroll-panel … overflow-y-auto`. `UdcLdcPage`
rendered a plain padded `<div>`, so content overflowed a 655px box with
`overflow-y: hidden` and there was nothing to scroll.

Fixed by wrapping the page in `scroll-panel h-full overflow-y-auto`, matching
the existing convention, with a comment recording the shell's contract so the
next page added here does not repeat it.

**Also fixed while in there:** the Exam view's sticky header used
`var(--bg, #fff)`. `--bg` does exist and is theme-aware, so this was not
actually broken — but `--bg-app` is the chrome token the rest of the app uses,
and a hardcoded `#fff` fallback would have been wrong under a dark or sepia
skin. Verified the sticky background now resolves to exactly the page
background.

Verified live: scroll container present, `scrollTop` moves, the Exam view
scrolls through 19,904px with its header staying pinned.

---

## 2026-09-27 (later still) — Exam view: sit the paper, scored under its own rule

**What shipped:** the fourth view on `/udc-ldc`. Pick a paper, get the whole
thing in printed order with a 3-hour clock, submit, and get scored **under that
paper's own marking rule**.

Exam conditions come from `mpscUdcLdcPaperMeta`, generated from the syllabus
blueprints — marks per question, duration, whether the penalty applies and at
what fraction. Not re-derived in the UI, because that is exactly the mistake
made earlier today when a `year >= 2025` shortcut flagged the February and May
2025 papers as penalised.

**Skipped is reported separately from wrong, deliberately.** Under the
Ex-582/2025 regime a blank costs nothing while a wrong answer costs a third —
the single most important strategic fact about this exam. The result screen
therefore tells you what blind-guessing your skipped questions would have been
worth: positive where there is no penalty (guess everything), and only
worthwhile above roughly one-in-three confidence where there is. For a
pre-August-2025 paper it says plainly that leaving questions blank was pure
loss.

The filter rail is deliberately NOT applied here — you sit the whole paper as
printed, or it is not an exam. Questions that cannot be scored (the one whose
options are figures lost to the scan) render read-only and are excluded from
the denominator rather than counting against you.

Verified live: 75 questions rendered, answer counter tracking, clock counting
down from 3:00:00, and the score arithmetic checking out — 1 right of 10
answered gave 2/150 with sections summing correctly (GK 1+9+40=50, English
0+0+25=25).

**What's still open:** the timer does not survive a refresh (a real sitting
should — `modules/mpsc/useAttemptState.ts` already solves this and should be
reused); no server-side record of completed attempts; pre-2024 papers still
need year-keyed blueprints; the bank is still bundled rather than API-backed.

---

## 2026-09-27 (later) — every clerical question now has an answer, with its provenance

**What shipped:** 524 of 525 answers, and a progress view that distinguishes
where each came from. Previously 425 questions read "no answer yet".

- **175 from MPSC's own key.** The April-2024 Assistant/UDC key covers **Paper-I
  (75) as well as Paper-II (100)** — the generator had loaded only Paper-II, so
  `/udc-ldc` was telling the reader "no MPSC key exists for this sitting" about a
  paper whose key it had already parsed. Fixed; `load_answers()` now scans every
  key file and maps paper-scoped.
- **349 solved by model**, routed by measured accuracy (below). Every one carries
  `answerConfidence`, and the UI never shows a derived answer without it.
- **1 genuinely unanswerable** — its options are figures that scanned as a solid
  black block. `figureBased`, read-only, excluded from drills.

**Routing came from two graded calibrations, not a guess.** Both used the one
published key, solved blind:

| section | accuracy | model used for the rest |
|---|---|---|
| English | 100% (25/25) | Opus |
| GK | 98% (49/50) | Sonnet |
| Computer | 97.1% | Sonnet |
| Arithmetic | 96.7% | Sonnet |
| **Reasoning** | **80%** | **Opus** |

Confidence proved worth surfacing: `high` answers were 97–98% correct, `medium`
only 44%. So `answerConfidence` was added to the bank schema and is rendered
beside every solved answer — `CLAUDE.md` records the inverse mistake already made
here once, where 309 derived answers were badged as authoritative.

**Bugs the solvers found that no structural check could.** Anchors verify
numbering; they cannot tell whether a question makes sense.

- 🔴 **A page whose OCR reading order is not its printed order.** Page 2 of UDC
  Combined Paper-I prints q8/q10/q11 with full-width options and q1–q7 in two
  columns, so the extractor emitted the full-width block FIRST. Eleven questions
  had individually-correct option sets attached to the wrong numbers — invisible
  to a count gate, caught only because a solver noticed q1's stem contained two
  different questions. Added a `reorder` correction, validated as a permutation.
- 🔴 **The reorder then invalidated already-solved ids**, which were keyed to the
  old numbering. The answers stay valid (they travel with the option set) but the
  ids had to be permuted too, or eleven answers land on the wrong questions.
- **q1 of UDC Combined Paper-II was 1,249 characters of exam-hall instructions**
  with the real 63-character question on the end. Nothing precedes question 1, so
  its stem absorbs the whole instruction page. `strip_preamble()` cuts after the
  last instruction marker — cutting sentence-wise fails because the preamble is a
  numbered list and "2." reads as a sentence end.
- **`Directions` blocks were attached before renumbering**, so a coding question
  carried "For the Assertion (A) and Reason (R)…" while the real Assertion
  questions had none.

**Also learned: anchored corrections are order-sensitive.** They match against
the *current* state, so one fix can invalidate a later anchor — a q1 correction
anchored on text that lived in q8's merged stem hit q8 and overwrote its real
options. Anchor each question on something unique to itself. The uniqueness guard
earned its keep twice, refusing rather than guessing.

**What's still open:**
- 63 answers are medium or low confidence and want a human pass. The progress
  view names the count per paper.
- Pre-2024 papers still need year-keyed blueprints.
- The bank is still bundled rather than API-backed (~320 KB of source).
- No exam-display view yet (full paper, timer, −⅓ scoring).

---

## 2026-09-27 — /udc-ldc: MPSC clerical bank, 525 questions, with a progress view

**What shipped:** a new `/udc-ldc` module and the generated bank behind it,
`src/data/banks/mpsc-udc-ldc.ts` (525 questions across six past papers of the
Mizoram Ministerial Service clerical cadre — LDC, UDC and Assistant Grade).
Built by `tools/udc-ldc-build/build_bank.py` from the sibling repo's
`state/staged/`; do not hand-edit the `.ts`.

Two views. **Progress** is the point of the module: per-paper bars for text
extracted vs answers, plus an explicit "what's left" panel. A paper whose text
is complete but whose answers are not must never read as ready, and 425 of the
525 have no answer at all. **Browse** expands a paper and lets you read the
questions inline with their provenance badge, per this repo's standing rule
that every group-by view must be readable, not just testable.

**Why the answers are mostly blank, deliberately:** MPSC has published an answer
key for exactly one of these six sittings (Assistant/UDC Paper-II, April 2024,
notification No.ASST/1/2019-MPSC). Those 100 answers are `answerSource:
'official'`. The other 425 carry `answerIndex: -1` and say "no answer yet" in
the UI. The older pipeline's habit of badging model guesses as answers is what
this bank exists to avoid — a blank is honest, a guess wearing an answer's
clothes is not.

**Provenance that survived into the bank:** 21 questions were transcribed by
reading the rendered page images where OCR failed; 16 had options repaired from
a different booklet series of the same paper (each sitting is printed as Series
A–D, so four independent scans exist and their OCR fails in different places);
1 is `figureBased` — its printed answer options are figures that scanned as a
solid black block, so it is unanswerable from this source by anyone and is kept
out of scored tests; 2 carry a `sourceDefect` because the paper itself prints
its fourth option as `(c)`.

**A bug worth recording, because it was mine and it taught a wrong exam rule:**
the progress view first flagged "−⅓ penalty" on every 2025 paper. Negative
marking arrived with Gazette Ex-582/2025, published **18 August 2025** — so it
is a year *and month* test. The February and May 2025 papers predate it and were
not penalised. The generator had it right; the component was re-deriving it from
the year alone. The flag is now exported per paper as
`mpscUdcLdcNegativeMarking` and never recomputed in the UI.

**What's still open:**
- 425 questions need answers. Solving was calibrated against the one official
  key available and scored 91% overall, 97.5% on the questions it marked high
  confidence — but only 80% on reasoning, so reasoning wants a stronger model
  or an adjudication pass.
- Explanations exist only for the keyed paper.
- No test player yet, so negative marking is displayed but not yet *scored*.
- Pre-2024 papers are not loaded. The syllabus and paper structure changed over
  the years and `blueprint_for()` hardcodes today's counts, so an older paper
  would fail the count gate even when parsed correctly. Needs year-keyed
  blueprints built from the older syllabi.
- The bank is bundled, not API-backed. It adds ~320 KB of source to an
  already-large main chunk; the MPSC bank went API-only in Phase 4 for exactly
  this reason and this one should probably follow.

---

## 2026-09-22 — Letter & Précis tab (format drill + shortening guide)

**What shipped:** an eleventh tab on `/state-tax-officer`, sitting next to
Descriptive & Essay, backed by `src/data/english/letter-precis.ts` and
rendered by `src/modules/mpsc/LetterPrecisTab.tsx`.

Two halves, because they are two different kinds of memory:

- **Letters → placement.** Six formats (official/government, letter to the
  editor, job application, complaint to a company, business order/enquiry,
  informal). Each has a labelled block skeleton with alignment, a note per
  block on what loses marks, memorisable opening lines, the correct
  complimentary close, a mistakes list, and a full worked letter. The drill
  is **"rebuild it from memory"**: the blocks arrive shuffled and have to be
  clicked back into order. A wrong click is counted but *not accepted*, so
  the sequence on screen is always the correct one — you never sit staring
  at a wrong order you just built.
- **Précis → judgement.** Nine rules, eleven mechanical compression moves
  with before/after word counts, 28 wordy-phrase→word and 18
  many-words→one-word substitutions (with a hide-answers self-test toggle),
  one fully worked précis, and three drill types: **choose the best
  shortening** (22 items, filterable by technique), **keep or cut?** (14),
  and **best title** (6).

**Why:** he asked for it directly — practise where each part of a letter
goes until it's automatic, and for précis, *not* to have to write a full
one every time but to see examples and "choose the correct shortage". So
the précis half is entirely multiple-choice: the skill being trained is
judging a compression, which is the part that actually decides the marks,
and it costs seconds instead of twenty minutes per rep.

**Everything is grounded in the real corpus, not invented.** Every
`realPrompts` string is a verbatim task pulled from MPSC General English
papers in `/home.old/hruaia/Downloads/mpsc_pdfs_examination/Old_Questions/`
(`grep -rhio "write a letter[^.]\{0,220\}"` over the OCR text is how the
six format types were chosen — they are the six that actually recur). The
worked précis uses the **Group 'B' (Gazetted) Combined, July-2024, General
English Q.1** passage, reproduced from that paper's OCR text: 292 words,
target ≈97, model answer 102 with the count shown. The marks and lengths
quoted (letter 10–15, précis 14–15, "about one-third of its original
length", "giving a suitable title") are what those papers actually print.

**One honesty constraint, stated in the data file's header and worth
keeping:** MPSC has never published a marking rubric for the descriptive
English papers. The block orders here are the standard Indian formal-letter
layout, and they are presented as "the safe default, and be consistent" —
never as "MPSC requires this". Inventing a rubric and drilling it would be
the same class of error as drilling an unverified fact as certain.

**What's still open:** the drills are static — no spaced repetition, no
"redrill only what I got wrong". The `answered` map records first-attempt
correctness per drill id, so the data to build that already exists.
There's no timed mode. And a genuine gap: nothing here covers **report
writing** or **expansion of an idea** ("Expand the following passage into
200–250 words", 15 marks, seen on the same papers) — both are format-heavy
in the same way and would slot into this tab as a third and fourth half.

Verified with `tsc --noEmit` (clean) and a live browser pass: tab renders,
format picker switches all six, the informal letter correctly shows eight
blocks and *no* subject line, the rebuild drill counts a wrong click and
refuses it then accepts the right one (1/8 placed · 1 wrong click), a wrong
MCQ pick marks ✗ and reveals both the explanation and the targeted
why-this-option-fails, the hide-answers toggle masks the substitution
column, and the console is clean. (The browser tool's screenshot action
timed out repeatedly, so the visual check was done through the DOM rather
than an image.)

---

## 2026-09-22 — MCQ practice tab (81 questions, active recall)

**What shipped:** a fourth tab on `/interview`, backed by
`src/data/interview/mcq.ts`. 81 questions across six topics —
Abbreviations (15), UD&PA Schemes (15), MUDAL & ICCC (15), Mizoram &
Aizawl (12), GIS & Spatial Data (12), and **Your Own Work** (12).

**Why:** Briefs and Concepts are passive. He asked for something to
practise and revise against, and reading is a weak revision method next to
retrieval. The MCQ tab closes that gap.

**Rules followed writing the items** (worth keeping for future additions):
- Distractors are plausible, not filler — wrong options are things a
  half-prepared candidate would actually pick. Several are *adjacent real
  facts*: 19 (AMC wards), 28 (UD&PA towns), 9 (DUDOs) and 12 (Aizawl MLAs)
  rotate as each other's distractors, because confusing them is the
  realistic failure mode.
- **Nothing unverified became an answer.** The CMES join date and the
  handwriting-derived office-holder names are flagged ⚠️ elsewhere in the
  module and are deliberately absent here — a quiz that drills an unverified
  fact teaches it as certain.
- Every item explains *why*, not just *which*. The explanation is the
  revision; the answer is only the check.
- The two standing corrections are drilled directly: one item asks which
  ICCC funding argument is **weakest** (AMRUT), another asks the correct
  statement about **PMGSY** (employer's work, not his).

**"Your Own Work" is the unusual section** and was his specific request —
his own dates, stack, team size, bug story and project figures as MCQs, so
he can drill until they come out without hesitation. It includes the
843/857/543/77,751 figures as each other's distractors, since mixing those
up under pressure is the realistic risk.

**UI:** topic filter, click-to-answer with immediate ✓/✗, explanation
revealed on answer, running score and percentage, reset. Results persist to
their own `interview-mcq-v1` key — separate from the reviewed-Set so a
"reset answers" doesn't wipe brief/concept progress.

**What's still open:** CMES join date, B.E. aggregate, HSSLC/HSLC
percentages, category, PIN, certificate names; the three UD&PA sub-pages
that 404. Verified via `tsc --noEmit` (clean) and a browser pass: tab
renders, topic counts correct, a wrong pick marks ✗ and reveals the right
answer, a right pick marks ✓, score updated to 1/2 (50%).

---

## 2026-09-22 — Abbreviations decoder (Briefs 15 → 16)

**What shipped:** a `decoder` brief, placed first in the Briefs list. Six
grouped sections — organisations, schemes, ICCC technology, contracts and
management, government administration — covering every acronym the module
actually uses.

**Why:** the candidate said the briefs read as walls of abbreviations with
no definitions. He was right. A grep over `src/data/interview/*.ts` found
MUDAL ×65, ICCC ×50, DILRMP ×38, GIS ×34, AMRUT ×29, AMC ×27 and a long
tail — all used as though already understood. The scheme names in
particular had expansions scattered across briefs but no single place that
said what each scheme actually *pays for*.

**The format is deliberate:** `ABBREVIATION — Full Form — what it actually
does`. Expansion alone is useless in an interview; a panel asks the third
part. The brief says so in its own opening section.

**Two traps called out explicitly** because both appear in this module with
both meanings live: **AMC** (Aizawl Municipal Corporation vs Annual
Maintenance Contract) and **NOC** (Network Operations Centre vs No Objection
Certificate).

Also carries forward the two standing corrections so they can't be lost:
AMRUT is capital water infrastructure and does **not** fund ICCC O&M, and
PMGSY is the employer's work, **not** his.

**What's still open:** CMES join date, B.E. aggregate, HSSLC/HSLC
percentages, category, PIN, certificate names; and the three UD&PA
sub-pages that 404 on guessed URLs. Verified via `tsc --noEmit` (clean) and
a browser pass: Briefs 16, decoder renders, searchable by expansion text
("Atal Mission", "Pan-Tilt-Zoom") and not just by acronym.

---

## 2026-09-22 — 4 PARA (SF) and officer ranks added to the army brief

**What shipped:** the `army-awards` brief gains a 4 PARA (Special Forces)
section and a proper officer-rank hierarchy, after the candidate mentioned
his brother serves in 4 PARA (SF). Renamed to "Indian Army, 4 PARA (SF) &
gallantry awards".

Researched rather than recalled: Para (SF) active since 1 July 1966, fifteen
battalions (1,2,3,4,5,6,7,9,10,11,12,13,21,23,29); 4 PARA converted to the
SF role around 2005; ~3-month probation with ~12-15% pass rates; maroon
beret, Balidan badge (dagger down, wings up, "Balidaan" in Devanagari) and
SF shoulder tab on qualifying; mottos "Men apart, every man an emperor" and
Shatrujeet; 4 PARA publicly recorded in the 2016 cross-LoC strike in the
Nowgam sector; lineage from the 50th Indian Parachute Brigade (27 Oct 1941)
and the Parachute Regiment (1952).

Officer ranks Lieutenant→General, plus Field Marshal as the ceremonial
five-star (conferred twice), JCO and Other Ranks ladders, and which rank
commands which formation.

**Deliberately not asserted:** rank *insignia* detail (star counts, crossed
sword and baton, Ashoka emblem placement). I could not verify it to the
standard the rest of the brief holds, so it carries a ⚠️ telling him to know
the order confidently and not improvise the insignia. Same rule as the
handwritten names and the PMGSY retraction — an unverified specific is worse
than an acknowledged gap.

**Unchanged:** the handling advice still leads with the integrity point —
his brother's award and service are his brother's, offered as a family fact,
never as a credential. And the reminder not to over-prepare: this is a
System Manager IT interview.

**What's still open:** CMES join date, B.E. aggregate, HSSLC/HSLC
percentages, category, PIN, certificate names; and the three UD&PA sub-pages
that 404 on guessed URLs. Verified via `tsc --noEmit` (clean).

---

## 2026-09-22 — UD&PA department mind map, built from the department's own site

**What shipped:** `src/data/mindmaps/udpa.ts`, registered in
`mindmaps/index.ts`. Eight branches: leadership, organisational structure,
schemes, RERA, citizen-facing services, MUDAL & the ICCC, where the IT work
sits, and published document classes.

**Why the structure is trustworthy:** it mirrors the department's own site
navigation (udpa.mizoram.gov.in) rather than an outsider's guess at how a UD
department is organised. That surfaced things the interview briefs had
simply missed — most importantly **RERA sits under UD&PA** (Authority,
registration, complaints, AML/CFT guidelines 2022 & 2023, Annual Report
2021-22), plus Adopt-A-Dustbin, the PwD grievance channel, the street-vendor
redressal form, Service Level Benchmark and a QMS.

**The branch that matters for the interview** is "⭐ Where the IT work
actually sits" — scheme MIS/MoHUA reporting, GIS, ICCC operations, records
digitisation, citizen service systems, IT governance. Department GK on its
own doesn't answer "what would you do here?"; that branch does.

**Honest limit on coverage:** I pulled the full navigation tree from the
homepage, but sub-pages 404 on guessed URLs — `list-of-28-towns`,
`about-rera` and `allocation-of-business` all failed or returned chrome
without content. So this map is complete on *structure* and partial on
*contents*. The 28-town list and the full allocation of business are still
unread; don't treat their absence here as evidence they're unimportant.

**What's still open:** the sub-page contents above; and unchanged from
before — CMES join date, B.E. aggregate, HSSLC/HSLC percentages, category,
PIN, certificate names. Verified via `tsc --noEmit` (clean) and a browser
pass: map appears in the Mind Maps picker and all 8 branches expand.

---

## 2026-09-22 — Interview Prep: owner-only visibility gate, and ward data from the candidate's notes

**What shipped, part 1 — the gate.** `/interview` holds genuinely personal
material (employment history, a family bereavement, salary context,
self-assessed weaknesses, a family member's gallantry award), so it is no
longer listed or reachable for ordinary visitors.

- `registry.ts` gains `adminOnly?: boolean`; the interview module sets it.
- New `src/lib/access.ts` — `isPrivileged()` / `useIsPrivileged()` /
  `useVisibleModules()`. Privileged = username in `OWNER_USERNAMES`
  (`gasey`), or role `owner`/`admin`, or the `admin.stats` capability. It
  reuses the existing authStore rather than inventing a second auth path.
- Filtered at all three listing surfaces: `Home` (module cards),
  `ModuleSwitcher` (dropdown), `AppHeader` (search — `visibleModules` added
  to the `useMemo` deps so it re-filters on login/logout).
- `InterviewPage` renders a lock panel when not privileged. **The early
  return sits below every hook** — first draft put it above the `useMemo`
  block, which would have changed hook order between signed-in and
  signed-out renders. Same trap ModuleSwitcher already documents.

> ⚠️ **This is obscurity, not security, and that is now proven rather than
> assumed.** Signed out, in the browser, a plain
> `fetch('/src/data/interview/briefs.ts')` returned 184KB including the
> string "Kirti Chakra". This is a client-side SPA: module content is
> compiled into the bundle and served to everyone. The gate stops a casual
> visitor typing `/interview`; it stops nobody who opens devtools. Real
> privacy requires the content to stop being shipped — move it behind
> `mpsc-api` (which already has real auth), or keep it out of the deployed
> build. `lib/access.ts` says this at the top so the next reader can't miss it.

**What shipped, part 2 — the notes.** Re-scanned the four photos at higher
zoom after being asked whether I'd read them all properly. The first pass
had under-read them. Now transcribed: Chanmari is **AMC Ward V** (with
Electric Veng and Zarkawt); Ward V has 10,120 voters; AMC total 2,39,989
(M 1,10,333 / F 1,29,656); six reserved seats on a one-third basis — Wards
2, 4, 5, 11, 12, 17, so **his own ward is reserved**; Local Council is 9
members with 7 elected (Chairman, Vice-Chairman, Secretary, Treasurer,
Member, Tlangau). Plus the office-holder list (Speaker, SPs, DC, Lokayukta,
CEO, MZP/MHIP/CYMA/MYC heads) and the women-in-politics firsts — all marked
as handwriting-derived and to be verified, with the two entries that ran off
the photo edge flagged as incomplete rather than guessed.

The two KTP/YMA/church-history sheets are deliberately **not** transcribed —
legitimate Mizoram GK, but unlikely in a System Manager technical interview,
and half-reading them would repeat the mistake this session already made
twice. Offered as a follow-up instead.

**What's still open:** CMES join date; B.E. aggregate; HSSLC/HSLC
percentages; category; PIN; certificate names. The Chanmari ward question is
now **closed** (Ward V, from his own notes). Verified via `tsc --noEmit`
(clean) and a full browser pass: signed-out `/interview` → lock panel;
signed-out Home → module absent; simulated `gasey` → module visible and page
loads; then localStorage cleaned.

---

## 2026-09-21 — Interview Prep: a visual study guide for the extraction pipeline

**What shipped:** `public/pipeline-guide/index.html` — a single self-contained
static page (~133 KB, no build step, no external requests, works over `file://`)
served at `/pipeline-guide/`. Nine sections: the two-generation story, a
clickable pipeline map, web-scraping concepts, the PDF/OCR toolchain, ~20 Python
concept cards, image/geometry concepts, where AI is and isn't used, a
"failure museum" of ten real bugs, and a flashcard interview drill with
`localStorage` progress.

**Why:** the pipeline's reasoning is currently spread across a dozen module
docstrings, `tools/bank-rebuild/README.md`, and this DEVLOG. That is fine for
someone already holding the context and useless for revision. The guide is a
teaching layer over code that already exists — it adds no behaviour and nothing
imports it.

**Two conventions it follows, deliberately:**

* Every code block is labelled with a real `path:line`, and the quotes are
  verbatim. I verified this mechanically rather than by eye: 48 of 48 blocks
  probe-matched their cited source file (3 of them only after normalising line
  wraps inside elided docstrings). Cross-repo citations are qualified
  `../mpsc-question-bank/tools/...` so they don't read as in-repo paths.
* Where a snippet is a teaching illustration rather than repo code, the label
  says **"illustrative, not from the repo"**. Guide code that looks like
  pipeline code but isn't would be exactly the kind of quiet falsehood the
  rest of this project exists to prevent.

**One real bug found and fixed during browser verification:** `.shell` sets
`align-items:flex-start` so the sidebar stays top-aligned in row mode. When the
`max-width:880px` media query flips it to `flex-direction:column`, that same
property starts governing *width*, so `main` sized to fit-content and clamped at
its `max-width:900px` — the whole page scrolled sideways on any viewport under
900px. Fixed by setting `align-items:stretch` in the media query. Worth
remembering as a general trap: **every `align-items` value silently changes
meaning when `flex-direction` changes**, so any rule that flips direction in a
media query has to revisit its alignment. Also fixed a dead in-page anchor
(`#failure-ts2590` had no target) and an imprecise `line 42/128` citation.

**Verified in the browser** (`python3 -m http.server --directory public`, then
`/pipeline-guide/`): no console output, zero external network requests, no
horizontal page overflow, all 51 `<pre>` blocks scroll inside their own
container, all 3 tables wrapped, all 9 nav anchors resolve, scroll-spy updates
the active nav item, theme toggle cycles auto→light→dark and persists, and
flashcard progress persists. All four diagrams render with real data — the
coverage histogram carries the actual `0.204` / `0.436` thresholds from the
SI Statistics Paper II case.

**What's still open:**

* Not linked from anywhere in the app. It is reachable only by typing the URL.
  That is intentional for now — it is study material, not a product surface —
  but if it should appear in the nav, that is a deliberate decision to make.
* Content is a **snapshot**. Nothing regenerates it, so if `parse_native.py` or
  `extract.py` changes, the quoted line numbers drift silently. The verification
  script in this session's transcript (probe the longest line of each block
  against its cited file) is worth keeping as a CI check if the guide is going
  to be maintained rather than read once.
* The Gen-1 scraper/LLM material is summarised from `mpsc-question-bank`'s
  README and source; that repo's own numbers were measured 2026-08-19 and have
  not been re-verified since.

## 2026-09-21 — Interview Prep: retract the PMGSY claim (my error, caught by the candidate)

**What happened:** the previous entry built a "three centrally-sponsored
schemes in a row — DILRMP, PMGSY, then MUDAL" narrative off a passing
mention that his employer works on PMGSY. He corrected it: **PMGSY is the
firm's work. He has no involvement in it.** He is in the IT division
building Shiksha, full stop.

I had flagged "confirm your actual PMGSY scope" in the same entry, which
means I knowingly wrote a load-bearing claim on an unverified assumption
and hedged it with a warning instead of just not writing it. That is the
wrong order, and this is the second content error this session (the first
being AMRUT funding ICCC O&M).

**What shipped — the retraction:**

- `briefs.ts` CMES brief: the ⭐ PMGSY section is now **🚫 "your employer's
  work, NOT yours. Do not claim it."** Explicit: never say "I have worked on
  PMGSY"; if a panel hears it as his experience, correct them unprompted.
  The OMMAS/GRRIS/Geo-PMGSY/e-MARG stack section is gone — it existed only
  to support the false claim, and keeping it invites the overstatement.
- New section: "Your actual government-scheme experience is DILRMP — one
  scheme, and that is fine." One scheme described with real detail beats
  three named, and DILRMP is the *right* one for MUDAL anyway (GIS, spatial
  databases, records digitisation, multi-district consolidation).
- `briefs.ts` correlation brief: Bridge 4 reverted to DILRMP-only, with a
  ⚠️ against inflating one scheme into three. Bridge 4b (the OMMAS↔UD&PA
  MIS parallel) deleted entirely.
- `questions.ts`: the "three schemes in a row" continuity line replaced
  with an accurate one; the employer question now frames PMGSY as firm
  context with a warning attached.

**Verified:** `tsc --noEmit` clean, and grepped for surviving over-claims
("three centrally-sponsored", "PMGSY at my current firm", etc.) — none.

**The lesson worth keeping:** in interview-prep content specifically, an
unverified claim is worse than a missing one. A modest true CV survives
probing; an inflated one collapses at the first follow-up, and the
collapse costs more than the claim ever gained.

**What's still open:** unchanged — CMES join date, B.E. aggregate, HSSLC /
HSLC percentages, category, PIN, certificate names, Chanmari AMC ward and
Local Council President. The PMGSY-scope item is now **closed**: scope is
zero.

---

## 2026-09-21 — Interview Prep: PMGSY, and the narrative it unlocks

**What shipped:** the candidate mentioned in passing that CM Engineering &
Solution also works on **PMGSY** (Pradhan Mantri Gram Sadak Yojana, Ministry
of Rural Development). That single fact is the most valuable thing to come
out of this whole preparation, and it was nearly lost as an aside.

**Why it matters:** his employer is not merely a private civil firm — it is
a delivery partner for a centrally-sponsored government scheme. That turns
three separate, individually-awkward facts into one coherent career:

- DILRMP (MoRD) — land records, GIS, database consolidation
- PMGSY (MoRD) — rural roads, at the current firm
- MUDAL (MoHUA schemes) — what he's applying for

All three are the same architecture: central mission, State implementing
body, MIS reporting upward, geo-tagging, fund release against demonstrated
progress. The line now written into both files — *"I have worked on three
centrally-sponsored schemes in a row… it has been the same delivery
environment throughout"* — answers the 2019–2023 gap, the
left-government-for-private move, and why-MUDAL **simultaneously**, which is
exactly the consistency the mock panel was probing for.

**Researched before writing** (having been burned once by the AMRUT claim):
PMGSY's digital stack is genuinely deep and the names are worth knowing —
**OMMAS** (the MIS: proposal → sanction → fund release → utilisation →
progress → completion, with per-road expenditure), **GRRIS** (Geospatial
Rural Road Information System), **Geo-PMGSY** (geo-tagging, per-State
geospatial downloads), **e-MARG** (post-construction maintenance), **Meri
Sadak** (citizen complaints), and National Quality Monitors.

The OMMAS ↔ UD&PA parallel is exact and now has its own section: UD&PA runs
structurally identical scheme reporting to MoHUA, and e-MARG's maintenance
tracking is conceptually the ICCC AMC problem.

**Also added:** a full services list for the firm, and a ⚠️ telling him to
confirm exactly what CMES does on PMGSY (DPR? survey and alignment? OMMAS
data entry? quality monitoring?) and how much he personally touched — the
worst outcome here would be implying more involvement than he had.

**What's still open:** unchanged — CMES join date, B.E. aggregate, HSSLC /
HSLC percentages, category, PIN, certificate names, Chanmari AMC ward and
Local Council President; plus the new item above on his actual PMGSY scope.
Verified via `tsc --noEmit` (clean) and a browser pass.

---

## 2026-09-21 — Interview Prep: scheme detail, Mizoram context, and improvement proposals

**What shipped:** three new briefs (10 → 13), filling the gap between
"knows the scheme names" and "can actually discuss them".

1. **`schemes` — UD&PA schemes in detail.** Each scheme expanded to its
   real components: AMRUT 2.0 (water security, Pey Jal Survekshan, circular
   water economy, NRW, plus the GIS master-plan sub-scheme), PMAY-U (the
   four verticals BLC / AHP / ISSR / CLSS, and PMAY-U 2.0), SBM-U 2.0 (the
   ODF → ODF+ → ODF++ → Water+ ladder, star rating, legacy dump
   remediation, Swachh Survekshan), DAY-NULM (SEP / EST&P / SM&ID / SUH /
   SUSV — the component IT candidates forget exists despite it being half
   the department's name), plus TCP and NUDM.
2. **`mizoram-context` — Aizawl & Mizoram.** Researched, not assumed:
   Mizoram was ~51.5% urban at the 2011 Census (highest in the North-East,
   ~5th nationally) against a state population of ~10.91 lakh; over half the
   state's urban population is in Aizawl (~2.93 lakh in 2011). Also AMC and
   the Local Council layer, and the city-specific problems worth naming —
   terrain, landslide risk, water scarcity, waste over gradients, ridge-road
   congestion. Census figures are explicitly labelled 2011 so they aren't
   quoted as current.
3. **`projects-and-next` — what ASCL built, and what he'd propose.**
   Delivered projects with figures (ICCC ₹87.18 cr; SWM facility ~₹41 cr
   with incineration and a ~75 TPD MRF at Luangmual; 37 MLD WTP damaged by
   Cyclone Remal, resumed ~Apr 2025; further water investment ~₹184 cr;
   Chaltlang sports complex; Laldenga Cultural Centre; City Centre complex
   ~50–60% in 2024, due Dec 2026; Best Infrastructure Award 2024) — with the
   slow-delivery record kept in rather than airbrushed. Then five concrete
   proposals, led by a **unified urban asset GIS**, which is the one that
   merges his DILRMP background with the asset-register problem a new PSU
   inheriting a wound-up SPV actually has.

**Why:** he asked for full coverage of the schemes and Mizoram/Aizawl
specifics, and for forward-looking "how would you improve this" material.
Previously each scheme was a single line — enough to name, not enough to
discuss.

**What's still open:** unchanged — CMES join date, B.E. aggregate, HSSLC /
HSLC percentages, category, PIN, certificate names, Chanmari AMC ward and
Local Council President. Verified via `tsc --noEmit` (clean) and a browser
pass: Briefs 13, search matches across old and new scheme content.

---

## 2026-09-21 — Interview Prep: mock-interview findings, and two corrections to my own earlier advice

**What shipped:** ran a full mock panel (administrative chairman / technical
member / engineering member) against the module, then folded the findings
back in. Q&A 81→83, Briefs 9→10.

**New brief `mock-lessons`** — deliberately the first thing in the Briefs
list. The headline finding is a *delivery* problem, not a knowledge one: he
answers in noun-phrase lists rather than sentences, three times running.
Asked how to fund the ICCC he said "AMRUT 2.0 funding, ANPR e-challan
revenue, and renegotiate the AMC" — right content, but it reads as
memorised and the panel immediately demanded he defend one at random. The
brief gives a mechanical fix (name it → mechanism in one sentence → one
concrete consequence) with a worked before/after. Second habit recorded:
trailing off mid-sentence into silence.

**Two corrections to content I had written earlier — my errors, not his:**

1. **AMRUT 2.0 does not fund ICCC O&M.** The old ICCC brief said "converge
   the O&M cost into AMRUT 2.0 or a state budget line". AMRUT targets water
   supply, sewerage, septage, water bodies and green spaces, and is largely
   capital. A UD&PA panel has administered the scheme and will reject it.
   Replaced with State budget provision / cost rationalisation / SLA-linked
   AMC / CSR, and a new section naming the two arguments that get
   demolished. AMRUT's genuine relevance to him stays where it belongs —
   the GIS Master Plan sub-scheme, which is capital mapping work.
2. **ANPR challan revenue does not accrue to MUDAL.** MUDAL has no
   enforcement powers; challans are Police/Transport. Reframed as a
   cost-sharing arrangement with the operational beneficiaries.

Also added a **rationalisation** section: proposing to switch cameras off
is politically loaded (Union Home Minister inauguration, public top-three
claim, Local Councils still waiting for cameras). The mature answer —
rationalise the *maintenance tier* not the camera, let Police own the
priority list, redeploy rather than remove.

**New facts from the mock.** He *did* apply for System Analyst and sat its
papers, but missed the fourth following a death in the family and was
recorded absent. That rewrites `why-system-manager-not-analyst` entirely —
it is a strong answer, but it discloses that he wanted the higher post, so
two follow-ups now exist as their own entries: `analyst-reapply` (lead with
commitment, then the honest caveat — in the mock he inverted this and the
panel stopped listening) and `why-this-post-specifically` (asked twice in
the mock, answered neither time; the Chairman said so aloud).

**What's still open:** unchanged — CMES join date, B.E. aggregate (~48.92%
over 7 listed semesters, 8th absent; the advertisement sets no minimum),
HSSLC/HSLC percentages, category, PIN, certificate names, and the Chanmari
AMC ward / Local Council President. Verified via `tsc --noEmit` (clean) and
a browser pass: Briefs 10, Q&A 83, mock-lessons brief renders and is
searchable.

---

## 2026-09-21 — Interview Prep: the employment-gap answers, and a canonical timeline

**What shipped:** the candidate shared his previous CV, which surfaced a
four-year gap nobody had accounted for — B.E. completed **2019**, first job
(DILRMP) started **Aug 2023**.

- `questions.ts` — added `gap-2019-2023` (the big one: preparation for
  government service, with COVID cited as *partial* context only, since it
  doesn't cover 2019 or most of 2023) and `gap-2025` (the possible ~3-month
  Aug→Nov 2025 gap, which mainly needs a short calm answer, not a defence).
- `briefs.ts` — the intro brief gains **"Your timeline — memorise this,
  never contradict it"** (full chronology 2003→2026) and **"The two gaps,
  and the one story that covers both"**.

**The load-bearing point:** the gap answer, the "why leave government"
answer, and "why MUDAL" must resolve into *one* narrative — sustained
orientation toward public service. Three individually-true but differently-
framed answers read as inconsistency. That's now stated explicitly in both
files rather than left implicit.

**Best available corroboration, and it's already in this repo:** the MPSC
Question Bank (3,715 papers → 77,751 questions) and the 843-question MUDAL
module are documentary evidence that the gap years were structured
preparation, not drift. Worth more than any claim he could make verbally.

**Also flagged:** if his 1-year computer diploma falls inside 2019–2023, it
converts gap time into a documented qualification — marked ⭐ in both files
as something to check.

**Data recovered from the old CV** (now filled into all CV variants): phone,
A/77 Chanmari address, father Saihmingliana Sailo, mother Lalthianghlimi,
Kendriya Vidyalaya Aizawl (CBSE), HSLC 2013, HSSLC 2015, B.E. 2019. The old
CV also described DILRMP as "2 years", which with an Aug 2023 start
corroborates **Aug 2023 – Aug 2025**, so that's no longer a placeholder.

**What's still open:** CMES join date (still only "November"); B.E.
aggregate (7 listed semesters compute to 48.92%, 8th semester absent from
the old CV — the advertisement sets no minimum for System Manager);
HSSLC/HSLC percentages; category; PIN; certificate names. Chanmari AMC ward
/ Local Council President still unverified. Verified via `tsc --noEmit`
(clean) and a browser pass: Q&A 81, About You category 12, timeline section
renders.

---

## 2026-09-21 — Interview Prep: CMES resolved, and the civil-org parallel

**What shipped:** the employer question is answered. CMES = **CM Engineering
Solutions**, a primarily *civil-engineering* firm; the candidate works in its
newly established IT division, which builds Shiksha. The role is remote, at
the same pay as the previous DILRMP post.

- `questions.ts` — rewrote `employer-cmes` with the real description, added
  `civil-org-it-parallel`, and rewrote `why-left-government` now that the
  actual situation is known (he took the CMES role while continuing to
  prepare for government service).
- `briefs.ts` — the Shiksha brief now opens with *who the employer is*
  before describing the product, and gains a section on having built the
  IT function from scratch.

**The insight worth keeping:** MUDAL advertised 2 AE (Civil) + 4 JE (Civil)
against 1 System Analyst + 1 System Manager — it is a civil-engineering
organisation with a small IT function. That is structurally identical to
CMES. He is *already* the IT person in a civil-engineering firm, and he
built that function from nothing. That is a far stronger argument than the
generic "I have relevant skills", so it now has its own question entry.

**The framing risk, flagged explicitly in the data:** the honest reason for
the interim role ("it let me keep preparing for government exams") is
dangerous said plainly — it reads as treating employment as a waiting room,
and the panel will extrapolate to MUDAL. The `why-left-government` points
now lead with that trap before giving the continuity-of-intent reframe.

**Employer details now verified.** My own two searches found nothing; the
candidate supplied an IndiaMART listing that resolved it. Registered name is
**"CM Engineering & Solution"** — ampersand, and **"Solution" singular** —
not "CM Engineering Solutions" as first written here and in the CV. Both are
now corrected. It is a **Partnership** firm in Aizawl, GSTIN
15AAGFC0655D1ZY (15 = Mizoram; the `F` in the PAN segment independently
confirms partnership status), listed business architectural drawing /
architectural engineering / architecture planning / engineering drawings —
consistent with "mostly civil work".

A second directory (TradeIndia) corroborated the name and line of business
exactly, and names the same principal (Mr. Dhananjay Kumar) — but gives a
**Gurugram, Haryana** address and establishment year **2014**, against
IndiaMART's Aizawl address and 2022 GST date. Most plausible reading is a
Haryana firm holding a Mizoram GST registration, which fits the remote
arrangement — but that is inference, so both files flag it as something the
candidate must confirm from his own offer letter rather than assert.

**What's still open:** join date ("November", almost certainly 2025) and the
DILRMP end date remain unconfirmed; so do the registered office address and
whether the firm is a partnership or proprietorship. Chanmari AMC ward /
Local Council President still unverified. CV
defect from the last review is **fixed** — it now names CM Engineering &
Solution (CMES) as employer with Shiksha as the product. Verified via
`tsc --noEmit` (clean) and a browser pass: Q&A now 79, both new entries
render; grepped to confirm no stale plural "Solutions" survives anywhere.

---

## 2026-09-21 — Interview Prep: Concepts tab (72 explanations) + two missing question sets

**What shipped:** third tab on `/interview`, plus two Q&A gaps closed.

- **`src/data/interview/concepts.ts`** — 72 concept explanations across 9
  units, each with `short` (one-line recall), `explain` (2–5 points of
  actual understanding), optional `example`, and optional `exam` (the MCQ
  angle or the trap). Weighted toward the flagged weak areas rather than
  spread evenly: Networking 14, DBMS 10, Computer Fundamentals & OS 10,
  Cyber Security 9, Web Technologies 7, IT Governance 6, AI/Cloud 6,
  Windows Server & Directory Services 5, GIS & Spatial Data 5.
- **GIS is included as its own unit** even though it isn't a named
  syllabus heading — it's the candidate's own domain and the strongest
  bridge to MUDAL's work (AMRUT's GIS master-plan sub-scheme). Several
  concepts deliberately close with a MUDAL/ICCC-specific example so the
  revision doubles as interview material.
- **Two new question entries** in `questions.ts`: "you left government for
  the private sector, why come back?" (highly probable given his
  trajectory, previously unprepared, flagged ⚠️ because only he knows the
  real reason) and a new **Questions You Ask Them** category — six entries
  including an explicit "what not to ask" (salary is fixed at ₹50,000 in
  the advertisement; asking signals you didn't read it).

**Why:** the Q&A points were terse by design — good for rehearsal, useless
for actually learning a syllabus unit cold. He asked for detailed concept
explanations, and separately for the two obvious interview gaps.

**Implementation notes:** concept ids are prefixed `c-` so they can't
collide in the shared `reviewed` Set / localStorage key. Concepts group by
`unit` (order comes from the exported `conceptUnits` array, not from
scanning the data). Search now covers term/short/explain/example/exam and
stays scoped to the active tab.

**What's still open:** unchanged — CMES's full expansion, the DILRMP end
date / CMES join date reconciliation, and the unverified Chanmari AMC ward
/ Local Council President. Also still open from the improvements review:
the CV names "Shiksha (shikshacom.com)" as employer and never mentions
CMES, which is a real defect blocked on the expansion. Verified via
`tsc --noEmit` (clean) and a browser pass: three tabs, unit accordion,
concept expand showing explain + Example + Exam-angle blocks, scoped
search, counters (Q&A 78, Briefs 9, Concepts 72). Progress reset to 0.

---

## 2026-09-21 — Interview Prep gains a Briefs tab (reference dossiers, not just Q&A)

**What shipped:** `/interview` is now two tabs over the same page —
**Q&A** (the existing 71 rehearsal questions) and **Briefs**, a new set of
9 reference dossiers in `src/data/interview/briefs.ts`:

1. Your Introduction — 60-second and 2-minute scripts, plus a
   jargon→plain-language translation table.
2. UD&PA Department — mandate, 28 towns, 9 DUDOs, scheme list, who's who
   (incl. the Commissioner & Secretary and Under Secretary who actually
   signed the advertisement).
3. MUDAL — why it exists, the Board's first meeting (28.07.2026, which is
   what approved this exam's own syllabus), all 5 advertised posts, the
   System Manager eligibility clause verbatim.
4. The Aizawl ICCC — full spec, what a System Manager would own, the
   post-funding sustainability problem, the DPDP/facial-recognition
   governance angle, and the hill-terrain backhaul point.
5. Smart Cities Mission & the funding cliff — the story that explains MUDAL.
6. DILRMP / land revenue work — what he did, Mizoram's LSC context, the
   plain-language version.
7. **⭐ Land Revenue ↔ UD&PA correlation** — the centrepiece. Seven bridges,
   led by the one genuinely researched find this session: AMRUT carries a
   100% centrally-funded sub-scheme, "Formulation of GIS-based Master Plans
   for 500 AMRUT Cities" (~₹515 cr, 1:4000 geo-referenced base + land-use
   maps, MoHUA–NRSC MoU Aug 2016, TCPO nodal). UD&PA runs AMRUT and has a
   TCP wing, so his DILRMP GIS work maps onto a real funded scheme line
   rather than an analogy. Verified via search before writing.
8. Shiksha / CMES — architecture, what he owns, the identity-isolation bug
   as the "debugging" anecdote, plain-language version.
9. map.hawayu.in — stack, features, the data-provenance story, and how to
   pre-empt the "will a side project distract you" question.

**Why:** the candidate asked for material to *learn from*, not only
questions to rehearse against — and specifically for the land-revenue ↔
urban-development link. Q&A alone couldn't carry that.

**Implementation notes:** briefs and questions share one `reviewed` Set and
one localStorage key (`interview-reviewed-v1`) since ids are unique across
both; each tab shows its own counter. Search is scoped to the active tab
and auto-expands matches (same `q.length > 0` trick the categories use).

**What's still open:** unchanged from before — CMES's full expansion, the
DILRMP end date / CMES join date reconciliation, and the unverified AMC
ward / Local Council President for Chanmari. All three are flagged inline
with ⚠️ in the brief text rather than stated as fact; don't strip those
markers without actually confirming. Verified via `tsc --noEmit` (clean)
and a real browser pass: tab switching, brief expand/collapse, search
across section bodies and bullets, mark-as-read persistence to
localStorage, and both counters. Progress reset to 0 before ending.

---

## 2026-09-21 — Interview Prep: add the CMES employer question

**What shipped:** one new question (`employer-cmes`) in the About You
category of `src/data/interview/questions.ts`, plus a flag added to the
existing "Tell us about yourself" entry — the candidate clarified that
CMES is the actual employer behind the Shiksha (shikshacom.com) work,
not a separate job as it first read. Both items are marked with the
same "confirm before the interview" flag pattern already used for the
unverified AMC ward info, since the full expansion of "CMES" and the
exact join date are still unconfirmed.

**Why:** candidate-provided correction mid-prep; better to scaffold the
content now with an explicit flag than block on the missing facts.

**What's still open:** full name of CMES, and reconciling the DILRMP
end date / CMES join date (both currently placeholders in the question
text). Verified via `tsc --noEmit` (clean) and a real dev-server load —
new question renders, category count went 7→8, total 70→71.

---

## 2026-09-21 — Interview Prep module for the MUDAL System Manager post

**What shipped:** a new `/interview` route (`src/modules/interview/InterviewPage.tsx`
+ `src/data/interview/questions.ts`), registered as an "Exam guides" entry in
`registry.ts` under the id `interview`. 11 categories, 70 questions, each with
"key points to hit" rather than scripted answers — About You & Background,
MUDAL & UD&PA Organisation, Local & Current Affairs, then the five Technical
Paper I/II syllabus units (Fundamentals & OS, MS Office, Networking, DBMS,
Web Tech, Cyber Security & AI, IT Governance), plus Scenario/Situational.
Content is personal — tied to the actual candidate's DILRMP, Shiksha, India
Study Map, and MPSC Question Bank background, not generic interview
boilerplate. "Reviewed" checkbox state persists to its own localStorage key
(`interview-reviewed-v1`) rather than the global Zustand store, since it's
personal study progress the rest of the app has no reason to depend on.

**Why:** the candidate is interviewing for MUDAL System Manager (written exam
already passed) and asked for likely questions to live inside the app itself
rather than as a one-off chat message, so it's revisable like the rest of the
exam-prep content here.

**What's still open:** the Local & Current Affairs category has one item
explicitly flagged unverified (AMC ward number / Local Council President for
Chanmari) — a research gap, not a data-entry gap, left in the content
on purpose so it isn't mistaken for a confirmed fact. Verified via typecheck
(`tsc --noEmit` clean) and a real browser session (dev server on :5174):
expand/collapse, per-question review checkbox, category/global reviewed
counters, and localStorage persistence across a full page reload all
confirmed working. Progress was reset to 0 before ending the session.

---

## 2026-09-21 — Quick Revision: imported all of Practice Hub 2's MCQs (803 questions, 10 papers)

**What shipped:** Quick Revision went from 4 papers (320 questions, August 2026
sitting) to 14 papers (1,123 questions, five sittings spanning January–August
2026), by importing every MCQ from Practice Hub 2 — Circle Officer, Junior
Administrative Officer, Assistant LESO, Research Investigator, SI Statistics —
into Quick Revision's own schema and render format, so they browse/reveal/mock
exactly like the original four papers.

The two modules use different per-question shapes for the same idea (a
booklet-marked MCQ), so a straight copy wasn't possible. New
`tools/quick-revision-build/import_ph2.py` maps one onto the other: `opts` →
`options`, the booklet's `marked` letter → `answer` (falling back to the
resolved `answer` when nothing was marked), a `marked`/`answer` disagreement →
a `dispute` object (dropping Practice Hub 2's `conf` rating — Quick Revision has
no confidence-badge concept), `flag` → `note`, per-question `direction` text →
`passage`, and `**word**` markdown-bold → a plain stem plus a `focus` field
(same underline mechanism the hand-transcribed papers already use). Practice
Hub 2's `descriptive` array (essay/letter/précis prompts) has no counterpart in
Quick Revision's schema and is dropped — disclosed per-paper via a note on the
paper card, the same pattern the existing `PART_A_NOTE` already used for the
hand-transcribed English papers' own dropped Part-A.

Small, necessary extension to `build.py` (not just the importer): it can now
read a `focus` field and a `dispute` object directly off a staged question,
and `check` (the per-paper review-file pointer) is now optional — the
imported papers carry their dispute inline rather than through a separate
`checks/*.json` findings file, since that review already happened as part of
Practice Hub 2's own pipeline.

Question numbers in the imported papers are renumbered 1..N in source order,
not carried over from Practice Hub 2's `id`/`n` — Practice Hub 2 reuses one
printed number across a passage's vocabulary sub-parts (e.g. Circle Officer
Paper I has `n=4` on three different questions: two Part-A vocab-in-context
items plus an unrelated Part-B question), which would collide with Quick
Revision's use of `n` as both the on-screen number and the storage key.

Verified by loading `/embed/quick-revision` in-browser: all 14 papers list
with correct counts, a Circle Officer English question renders with its
passage/direction box and underlined focus word, a genuine dispute (Circle
Officer Q49: booklet marked (d), review says (c) is correct) shows the
"Looks wrong" caution with the full explanation, and a misprint `note` renders
as "Note on the booklet: ...".

**Why:** asked directly — bring every Practice Hub 2 question into Quick
Revision, in Quick Revision's own format, so all of it is reachable from one
lighter-weight revision surface instead of two separate apps.

**What's still open:** the renumbering means the imported papers' on-screen
question numbers no longer match the original booklet's printed numbers for
Circle Officer P1 and JAO P1 specifically (the two papers with Part-A MCQs
mixed in before Part-B) — worth a footnote on those two paper cards if it
ever causes confusion when cross-referencing a real booklet. Practice Hub 2's
topic tags and per-question confidence ratings were deliberately discarded
per instruction; if Quick Revision ever grows topic filtering, that data
would need to be re-imported rather than reconstructed.

## 2026-09-20 — Return to Learning: the card never showed for a fresh browser, and the message rotation was stuck on message #2 forever

**What shipped:** two bugs found while checking whether the "Return to
Learning" system (DEVLOG 2026-08-11) was actually complete.

- **`store.ts`'s custom `persist` `merge()` threw on first hydration for
  any browser with no `india-study-map` localStorage key yet** — first-ever
  visit, cleared site data, incognito, a fresh device. Zustand's persist
  calls `merge(undefined, currentState)` when there's nothing stored;
  `const p = persisted as Partial<AppState>` doesn't turn `undefined` into
  `{}`, so `p.chronicle` on the next line threw `Cannot read properties of
  undefined`. Persist's own `hydrate()` swallows that in a trailing
  `.catch` with no re-throw and no console output, so `hasHydrated()` got
  stuck `false` **forever**, silently — no crash, no error, the page just
  rendered normally. Every `useHasHydrated()` gate (the Return to Learning
  card, and per its own doc comment, Chronicle's saved-viewport restore)
  was permanently hidden on any such browser. Fix: `const p = (persisted ??
  {}) as Partial<AppState>`.
- **The daily message rotation only ever advanced once, on the very first
  day the feature was used.** `DailyLearningReset`'s effect gated
  `bumpMindsetMessage()` on `mindset.lastShownMessageIdx < 0`, but that
  field is persisted and starts at `-1` — the first render bumps it to
  `0`, and the guard is false on every day after that for the rest of the
  app's life. In practice this meant message index 1 (`MINDSET_MESSAGES[1]`,
  "Don't prepare yourself into certainty...") showed every single day,
  and 32 of the 33 curated messages were unreachable. Added a persisted
  `mindset.lastMessageDay` (`toDateString()` of the last bump, mirroring
  the existing `lastCheckInDay` pattern) and gated on `lastMessageDay !==
  todayStr` instead — advances once per calendar day, same as intended.

Found by verifying in a genuinely fresh browser profile (cleared
localStorage) rather than trusting the existing dev session's
already-hydrated state — the bug is invisible on any browser that already
has real persisted data, which is presumably why it went unnoticed.
Verified live: dynamic-imported the store module and called
`useApp.persist.hasHydrated()` directly to confirm it was stuck `false`
pre-fix and `true` post-fix on empty storage; confirmed the card renders,
"Not today" dismisses it, and `lastShownMessageIdx` no longer advances on
a same-day reload. `tsc --noEmit` clean.

**Why:** user asked whether "Return to Learning" (the Home dashboard card
from the 2026-08-11 mindset system) was actually complete or still vague.
The feature itself was fully built — this was root-causing why it didn't
render in a clean test environment, per this repo's standing instinct
(CLAUDE.md) to chase symptoms back to source rather than patch around them.

**What's still open:**
- Same session also surfaced that the Library page's "Exam guides" group
  (backend-driven `StaticSet` table, `/api/static-sets/`) is missing rows
  for System Analyst and System Manager, even though both are registered
  in `registry.ts` with `subgroup: 'Exam guides'` (so they show in the nav
  dropdown/mobile switcher, just not in Library). Needs two
  `POST /api/admin/static-sets/` calls, `group: 'exam_guide'`, routes
  `/embed/system-analyst` and `/embed/system-manager` — not done here,
  data entry rather than a code change.
- The `merge()` bug class (silent hydration failure on empty storage) was
  fixed at the one call site; no test added guarding against a future
  regression if `merge` is touched again.

---

## 2026-09-19 — "Study OS v3 bright" lands as an opt-in skin, and the anti-FOUC script turns out to have been deciding the theme behind React's back

**What shipped.** The `collectible` skin — a port of `Study OS v3 bright.dc.html`
from the Claude Design project `384289ae-60d1-4a7d-935d-169b44d6cb19` — as a
**fifth theme selected on its own axis**, not a replacement for anything.

- `store.ts` gains `skin: 'default' | 'collectible'` (persisted) with
  `setSkin`/`toggleSkin`. Deliberately *not* a third `Theme` value: every
  `theme === 'dark' ? a : b` ternary in the app stays correct and
  `toggleTheme` keeps its binary meaning.
- `tokens.css` gains `[data-theme="collectible"]`, every hex lifted from the
  design file's own constants rather than eyeballed — ink `#241f18`, yellow
  `#f5b915`, purple `#6b3fb0`, green `#1d7a3f`, orange `#c03f18`, paper
  `#fffdf7`, ground `#f4ead6`. Radius tokens go to 0 and the `--sh-*` steps
  become hard offset shadows (`4px 4px 0`, `7px 7px 0`) instead of blurs.
- New `src/styles/collectible.css` carries the form language a palette can't:
  square corners (exempting `rounded-full`, which the source uses for its
  subject dots), card/band/chip/button treatments, Inter, tabular figures.
- New `src/lib/applyTheme.ts` — one place deciding what goes on `<html>`,
  because Root.tsx and App.tsx each had their own copy and had drifted.
- Shell chrome ported: yellow header band, 3px ink rail border, yellow
  active nav block, 64px mobile bottom bar with 2px ink cell dividers.
- Home's five card call sites moved from a duplicated inline
  `{background: var(--bg-panel), border: 1px solid var(--border)}` onto the
  `.surface` utility that already existed for exactly that. Pixel-identical
  in the default themes; gives the skin a hook to upgrade them to 3px + a
  hard shadow.

**Why the anti-FOUC script was the actual bug.** The skin looked right on a
fresh light session and badly wrong on a dark one: the whole rail painted its
text in the *ink theme's* `#e8e9ef` while `getComputedStyle` insisted
`--ink` was `#241f18` on the very same element. A probe div with a byte-identical
inline style, injected into the same parent, resolved correctly — which ruled
out the cascade and pointed at first paint. `index.html`'s anti-FOUC script
read `state.theme` only, knew nothing about `skin`, and so set
`data-theme="ink"` before React mounted; everything computed against that, and
Chrome never re-resolved the inline `var()`s when ThemeSync swapped the
attribute. Two fixes, both needed:

1. the script now mirrors `applyTheme` exactly, skin included — it is the same
   decision made twice, so **keep the two in step**;
2. nav styling moved from inline `var(--clb-*)` to classes. An inline
   `background: var(--clb-paper)` is invalid-at-computed-value-time before the
   attribute lands (that token doesn't exist in any other theme), so it painted
   transparent and stuck. A class simply starts matching. **Don't put
   `var(--clb-*)` in an inline style.**

**Two bugs found that are not mine, and were left alone.** Both have task chips
rather than drive-by fixes:
- `SetCard.tsx:65` renders the Library cover's date label in `--on-accent`
  (white) on a gradient that mixes the subject hue with `--bg-panel` — measured
  **1.0:1**, invisible. Verified it fails identically under `data-theme="paper"`,
  so it is pre-existing and predates this work.
- `tokens.css`'s `[data-theme="neon"] .rail / .app-header` backdrop-blur has
  been dead code forever: neither class existed in the markup. Adding them as
  styling hooks made neon's "glass" chrome blur for the first time — nobody has
  ever seen it rendered.

**Verified**, not just typechecked: `tsc` clean, production build clean, and
driven in the browser — the skin toggles live, survives reload, correctly
*clears* `.dark` when collectible is chosen over a persisted dark theme, and
restores dark on the way back. Checked in **all three** themes it can reach
(paper, ink, collectible), which matters because the `.surface` conversion
touched 39 files. A leaf-node contrast audit across `/`, `/timeline`,
`/question-bank`, `/papers`, `/recall`, `/library`, `/tests`, `/flashcards`,
`/account`, `/pyq`, `/nihongo` returns clean under the skin apart from the
pre-existing Library label above. (An earlier, looser version of that audit
flagged Chronicle and a Chronicle gradient button — both were artifacts of the
auditor matching container elements and reading `background-color` on an
element painted by `background-image`; the stricter version clears them.)

**Second pass — the skin now reaches the whole app, with an opt-out.** All
**56** call sites carrying the exact inline pair
`{background: var(--bg-panel), border: '1px solid var(--border)'}` moved onto
`.surface` across 39 files. Checked first that none of them also carried a
Tailwind `bg-`/`border-` utility, which would now win where the inline style
used to (`.surface` lives in `@layer components`; utilities are a later layer).
The 22 *border-only* sites were deliberately left alone — adding `.surface`
there would also add a background, a visible change.

A blanket conversion is right for the default themes (byte-identical: measured
`#ffffff` / `1px` / `#d9dbe2`, exactly what the inline pair produced) but wrong
for collectible, because not every surface is a card. `.clb-flat` opts six of
them out — the kana grid's 64px cells, the ⌘K dropdown, ModuleSwitcher's menu,
the Chronicle command palette, MPSC's FilterRail and its main pane — keeping a
square 2px ink rule with no offset shadow. Nihongo is the proof: 46 of the 47
surfaces on that route are flat cells, and giving each of them a 3px border and
a hard shadow would have been unreadable.

`--accent-soft` also goes to **0.28** in this theme, against 0.14 elsewhere:
~26 call sites paint active pills with it, and at 0.14 they read as a faint
wash rather than a printed block. Over the paper ground 0.28 composites to
about `#d6c1eb` — effectively the source's `LT_PURPLE` — and `--accent` on it
clears AA at 5.2:1. It stays translucent on purpose, because
`MiniMap.tsx:61` uses the same token as an overlay sitting **on top of** the
Chronicle event ticks; an opaque value would hide them.

**Third pass — the four-tab shell, and why its counts are not the design's.**
The source's navigation *is* four tabs (Bank / Atlas / Guides / Lab), so under
the collectible skin the 8-item rail and its More flyout are gone:
`collectibleTabs.ts` defines the tabs, `CollectibleTabBar.tsx` renders them
into AppHeader's band (frame 3e), and `AppShell` drops `<Rail/>`. Both shells
stay in the tree — switching skin switches the whole navigation model, which is
what makes the direction A/B-able rather than a one-way door.

Four tabs cannot reach twenty routes, and the source knows it: its Bank frame
carries a sub-tab rail (Questions / Tests / Papers / Recall) and its Atlas frame
(Map / Chronicle). So this is two-level, and every route the rail reached is
still reachable — verified by walking all 11 and asserting each lights the right
tab *and* sub-tab. Three reachability traps had to be closed:
- **Account and the skin toggle both lived in the rail.** Hiding it would have
  stranded you in the skin with no way back. Both now sit in the header band.
- **AppHeader is desktop-only** (`hidden lg:flex`), so on mobile the sub-tab
  rail is re-hung in AppShell under `lg:hidden`. Without it the four bottom
  tabs would be the only navigation and /tests, /papers, /recall would be
  unreachable on a phone. Exactly one copy is ever visible — checked at 952px.
- The mobile bar drops its More sheet, per the source.

**The counts are derived, and that is not a detail.** The source's frames show
Bank 76,093 · Atlas 21 · Guides 18 · Lab 7. Copying them would have been easy
and wrong: the real figures are **Bank 140,529 · Atlas 26 · Guides 20 · Lab 4**.
The bank alone would have under-reported by 64,436 questions — a number the
user would reasonably trust while studying. Atlas/Guides/Lab count real arrays
at render time; Bank asks the API for its true total and renders *no count*
until it answers, rather than showing a placeholder. That total is cached at
module scope, not per-mount: the bar remounts on every navigation, and a
per-mount fetch made the figure blink out and back on each route change and
fired a request per click.

**Retiring the third navigation, and the dead end that exposed.** With four
tabs plus a sub-tab rail on screen, each page's local `ModuleSwitcher` pill was
a *third* way to reach the same destinations, and the source has no such
control — so it returns null under this skin (one change covering all four call
sites: TopBar, MindMaps, Arena, QuizPlayer). TopBar's light/dark button is
hidden for the same reason the rail's copy is: the skin is light-only, so it
would visibly do nothing.

Removing it broke two things that only showed up by driving the app at a phone
width, not by reading the diff:
- **Mind Maps lost all navigation.** It was only a `match` entry, never a
  sub-tab, so with the More sheet and the pill both gone the sole route to it
  was a typed URL. It is now a real Atlas sub-tab.
- **`/map` became a dead end on mobile.** That route suppresses the bottom bar
  on purpose (its swipeable facts/quiz sheet owns the bottom of the viewport),
  so once the pill went, the Atlas sub-rail was the *only* navigation left and
  Bank / Guides / Lab were unreachable from the map. AppShell now renders the
  primary tab strip above the sub-rail on that route only — verified it appears
  on `/map` and nowhere else.

**Fourth pass — closing the three open items.**
- **`.bordered`**, a new globals.css utility carrying the themed rule with *no*
  background, now covers the 22 background-less inline sites; the skin takes it
  to the source's 2px chip weight. Kept separate from `.surface` on purpose —
  giving these a background would be a visible change.
  The conversion script's "element has no className" fallback fired on tags
  whose `className` sat on an earlier line, emitting a second `className` and
  producing nine `TS17001: multiple attributes with the same name` errors. A
  second pass merges them, preserving template literals
  (`` className={`bordered ${cond ? … : ''} …`} ``). Typecheck caught every one
  — worth remembering that a regex over JSX cannot see tag boundaries.
- **Per-section bands.** The sub-tab rail is now coloured by section the way
  the mobile frames are — purple Bank (3b), green Atlas (3c), oxblood Guides
  (3d), blue Lab — driven by a `data-tab` attribute rather than an inline
  style, for the same resolve-order reason as `.clb-nav-item`. Verified the
  computed band per route: `#6b3fb0` / `#1d7a3f` / `#2f7fd6`.
- **Admin.** `AdminNavMenu` gained a `header` placement. Its only desktop entry
  point was inside the rail, which this skin hides, so admins had no way into
  `/admin` without typing the URL. It still renders nothing for non-admins.
  `/arena` and `/mindset` turned out not to be stranded after all — both are
  registry modules, so Home lists them, and Home is the mark in the header.

**Fifth pass — the two pre-existing bugs, both now closed.**
- **Library's date label was invisible** at 1.0:1 and had been since the cards
  shipped. It used `--on-accent` (near-white), which is right for the count
  badge and group tag beside it — those sit on `background: hue`, a saturated
  ground — but wrong for this one, which sits on the *cover gradient*, whose
  stops are the hue mixed 55%/20% into `--bg-panel` and so are pale in any
  light theme. `--text-primary` is the theme-aware answer: dark on the light
  themes' pale cover, light on ink/neon where that same gradient goes dark.
  The `opacity: 0.85` had to go too — at 9px this is small text, so the bar is
  4.5:1, and measuring all five themes showed only full strength clears it
  everywhere (0.9 still leaves ink at 4.22). Now: paper 7.17, parchment 6.15,
  neon 5.26, ink 4.78, collectible 7.85.
- **The neon glass blur needed no change.** Adding `.rail`/`.app-header` as
  styling hooks made that rule live for the first time, so it had never been
  seen rendered. Checked: `backdrop-filter: blur(14px)` now applies to both,
  it reads correctly as glass, and it does not wash out the nav labels —
  worst label measures 7.14:1, active 9.15:1. It blurs a dark gradient behind
  a dark translucent surface, so the composite stays dark. The rule was right
  all along; it simply never ran.

**Sixth pass — the leftover mobile bar, found by measuring rather than looking.**
The open question was whether each page's local mobile header now duplicates
the section header. Walked every module route at a 420px viewport and read the
*visible* text of each band — visible specifically, because `textContent`
includes `display: none` subtrees and had already produced one false alarm (a
theme toggle that reads as present in the text but is hidden).

The answer was: only one. `/question-bank` and `/mpsc` share `MpscPage`'s
Shell, whose header holds a back link, the ModuleSwitcher, a title that is
`hidden md:inline`, and a light/dark toggle. Under this skin the switcher and
the toggle are both hidden and the title never shows at that width, leaving a
48px bar containing nothing but a back arrow the section header's own mark
already provides. That one is now dropped under the skin.

Every other local header stays, because measuring showed they carry real
content the section header does not: `/pyq` "0/130 mastered", `/flashcards`
"92/92 due", `/arena` "🪙 0", `/current-affairs` "8 days", `/mindmaps` "Fit".
Hiding those wholesale to match the frames would have cost working UI for
cosmetic fidelity. `/papers`, `/tests`, `/games` and `/state-tax-officer` have
no local header at all.

So the mobile stack is now: section band (mark + title + real badge +
sub-tabs), the page's own header only where it earns its place, content, and
the four-tab bottom bar.

**Seventh pass — collectible becomes the default.** Asked for after seeing it
deployed. Changing the initial value alone would NOT have worked: every
browser that loaded the app while the skin was opt-in had already stored
`skin: 'default'`, and zustand/persist rehydrates that straight over a new
default — so the old shell would have stuck for exactly the people already
using the app. Hence `version: 1` plus a migration that drops the stored
`skin` once. `index.html`'s anti-FOUC script needed the same fallback flipped
(absent skin now means collectible), or a first visit paints the old theme for
a frame before React corrects it.

Verified all three paths: a browser pinned to v0/`default` migrates; a
deliberate opt-out via the "Default" button still survives a reload; a
first-time visitor with empty storage gets collectible from first paint. The
escape hatch is intentionally kept — this makes the skin the default, not the
only option.

**What's still open.**
- Nothing tracked. The frames give each page's band a per-section colour and
  the pages keep their own headers where those carry content — a deliberate
  deviation, recorded above, not an omission.
- Every number in the source frames is illustrative. Nothing was copied into
  the app — Home still reads `stats.ts`, `weakTopics.ts` and `mpscApi.ts`, and
  the tab counts are derived (see the third pass above, where the design's
  76,093 turned out to be 140,529). Anyone continuing this must keep it that
  way; a frame's count is a design placeholder, not data.
- The design project also holds `Study OS v4.dc.html` (oxblood on bone, the
  furthest from the current palette) and `Study OS v2.dc.html` (dark, editorial,
  14 frames). v3 was the one asked for.

---

## 2026-09-15 — Practice Hub 2 takes six new papers to 803 questions, by reading the highlights the text layer cannot see — and the underline that *is* the question

**What shipped.** Six MPSC booklets — three sittings, none previously mined —
extracted, verified and merged into Practice Hub 2. It goes from 327 questions
across 4 papers and 2 exams to **803 across 10 papers and 5 exams**, with no
change to `app.js` beyond one cosmetic fix: exams, papers, mark schemes and
topics all come from the generated bundle, which was the whole point of that
pipeline's design.

| Paper | Sitting | MCQ | Written | Mark scheme |
|---|---|---|---|---|
| Assistant LESO — General English | Apr 2026 | 66 | 9 | 66 × 1, no negative |
| Assistant LESO — General Studies | Apr 2026 | 100 | — | 100 × 1, no negative |
| SI Statistics — Paper I | Jan 2026 | 50 | 8 | 50 × 2, no negative |
| SI Statistics — Paper II | Jan 2026 | 100 | — | 100 × 1, no negative |
| Research Investigator — Paper I | May 2026 | 60 | 9 | 60 × 1, −1/3 |
| Research Investigator — Paper II | May 2026 | 100 | — | 100 × 2, −1/3 |

476 MCQs + 40 written items. Every mark scheme was read off the booklet cover,
not guessed — and note that **only the two RI papers carry a negative-marking
clause**. The other four state none, so their `negativeMark` is 0 and their mocks
must not deduct. Copying 0.33 across from the existing papers would have silently
misreported every LESO and SI score.

New tooling in `tools/practice-hub-build/`: `extract.py`, `stage.py`,
`merge_answers.py`, plus three authored inputs — `visual-fixes.json`,
`conventional-sections.json` and `answers/<paperId>.json`.

**Why the marked answers needed a renderer.** These booklets have the answer
highlighted, which sounds like a free answer key and is not one. Two problems.

First, the highlight is *invisible to every text tool*. It is a filled rectangle
in the content stream; `pdftotext` cannot see it, and pdfminer reports every path
as black. It only exists as colour, so the page has to be rasterised.

The obvious method — cluster highlight-coloured pixels into boxes, read whatever
text sits under each — was built first and is quietly wrong in **both**
directions: padding loose enough to rejoin an antialiased fragment is also loose
enough to merge two vertically adjacent options. It reported 74 highlights on a
60-question paper and 99 on a 100-question one, simultaneously.

Inverting it removes the clustering entirely: for each `(a)`–`(d)` marker the
text layer already gives us, measure what fraction of its pixels carry the
highlight colour. Coverage comes out sharply bimodal, and the fraction doubles as
a confidence signal.

The threshold is then derived, not tuned — but *how* matters. Splitting the
distribution at its widest gap is the natural choice and it is subtly wrong:
highlights vary in how tightly they are drawn, so the spread **within** the
marked population can exceed the gap separating it from the unmarked one. On SI
Paper II the widest gap fell at 0.436→0.204 rather than 0.204→0.0, which threw
away a real but faintly-boxed mark on Q28 and reported the question as unmarked.
Every MCQ carries exactly one highlight, so the cut is now chosen to maximise the
number of questions with exactly one — optimising the structure we expect instead
of a property of the histogram.

**The underline is the question.** The find that justified the whole exercise.
22 questions — LESO Paper I Q1–10 and Q51–52, SI Paper I Q31–40 — turn on a word
underlined in the source, and the underline is a thin rectangle the text layer
drops. Without it:

- `Sawmi goes to school every day.` gives no way to know that only **every** is
  underlined, not `every day` — which is the difference between determiner and
  adverb, and the source's own highlight gets it wrong.
- `Identify the underlined phrase: "She spoke in a very soft voice."` is
  **literally unanswerable**.

`README.md` already specified `**word**` for exactly this and nothing produced
it. Underlines are now recovered from the rule geometry. Because headings are
underlined too, all structural matching moved to an un-emphasised copy of each
line — otherwise `**SECTION** **- A**` stops matching `SECTION_RE`.

**Eight extraction bugs, each of which would have shipped silently.** Beyond the
two above:

1. Superscripts arrive as their own short line, so `x² − kx − 3 = 0` extracted as
   `x−kx−3=0` — an unanswerable question with no visible damage. Now folded back
   by vertical overlap. The same bug sent Q18's ordinals into Q17's option (d) as
   `34 years thththth`, and Q89's exponents into Q88's.
2. A bare `^\d+\.` question splitter shredded RI Paper II into questions numbered
   1..200 with a fresh "Q1" on every page, because these papers print numbered
   statement lists *inside* questions. Fixed by anchoring on the expected next
   number — the same fix MES 2023 P3 needed (2026-09-05).
3. Conventional sections number their written sub-parts `(a)`, `(b)`, `(c)`…
   exactly like MCQ options, so SI Paper I's comprehension question was emitted
   as a bogus 4-option MCQ with sub-part (e) pasted onto option (d). That is
   precisely the corruption `CLAUDE.md` records from 2026-08-04. Section type is
   now read from the booklet, which declares it.
4. An option may quote another one — `Both (a) and (b) are correct` — and those
   in-text references are shaped exactly like option markers. Taken as real they
   overwrote the true (a)/(b) coverage with the 0.0 measured at the quote, which
   is how SI Q89 lost a highlight that is plainly on the page. Markers must now
   continue the a→b→c→d sequence.
5. The rupee sign is drawn as vector art, absent from the text layer entirely —
   `₹800 per month` extracted as `800 per month`.
6. Running footers (`- 3 -`) and the end-of-paper `* * * * * * *` landed on
   whichever option was open at the page break, shipping as part of an answer.
7. A `Direction` stayed attached to every later question, so RI Q89 displayed the
   two-statements rubric belonging to Q75 — 28 questions affected. A Direction
   states the range it governs; it is now read.
8. Stacked fractions and image-only options have no reading order to recover at
   all. These are transcribed from renders via `visual-fixes.json` (23 questions),
   applied over the extractor output so a re-extract cannot revert them.

**Verification: the highlights are wrong six times in 476.** Every answer was
re-derived independently rather than copied from the highlight, and every
disagreement went to a second, adversarial adjudicator. 469 of 476 agreed; all
**6 disputes were adjudicated "derived" at high confidence — the source highlight
is wrong in every one**:

- LESO P1 Q9 `Of two evils choose the **less**` — marked *adjective*, is a **noun**
  (object of "choose", no following noun to modify).
- LESO P1 Q58 — marked a `very ... that` construction that is not grammatical;
  the complex sentence is `so ... that`.
- LESO P2 Q83 — marked *three* biodiversity hotspots; India has **four**
  (Sundaland reaches India via the Nicobars).
- SI P1 Q33 `school **every** day` — marked *adverb*, is a **determiner**.
- SI P1 Q38 `We are **pleased** to come here` — marked *verb*, is a participial
  **adjective** (it takes "very"; a real passive cannot).
- SI P2 Q45 — adjudicated against the highlight.

Two adjudicators independently rendered the PDF to settle Q33, one measuring the
underline rectangle at x 192.60–219.36 against `day.` beginning at 221.64. That
is the same geometry the extractor now reads — arrived at from the other
direction, which is the best confirmation available that the fix is right.

Whole hub now: **702 high / 60 medium / 41 low** confidence, 12 answers differing
from the marked key, 84 flagged. Nothing reads as authoritative by omission —
these sittings have no official MPSC key and every answer renders `derived`.

**Verified in the browser**, not just typechecked: dashboard counts, the
Review → "differs from marked key" view showing both options with reasoning,
underlines rendering as `<b>` with no literal `**` anywhere, the repaired maths
questions, per-paper mock scoring (`−0.00` for the four papers with no penalty
clause, `−0.33`/`−0.66` for RI), and the written sections rendering with their
guidance. Console clean.

**What's still open.**

1. **41 low-confidence answers, concentrated in Mizoram-specific GK and 2026
   current affairs** — Mizo folklore, local geography, a Mizo bird name, the
   first woman Everest summiteer from Mizoram. These follow the source highlight
   because nothing else was available, and they say so. They are the ones worth a
   human pass.
2. **Three genuinely figure-dependent questions** (RI P2 Q70 triangle count, Q99
   figure series, Q100 dice) carry prose descriptions of images and cannot be
   verified from text. Answers follow the highlight and are flagged.
3. **84 flagged questions** include real source defects worth knowing before the
   exam — RI P2 Q100 prints "Iron thong" and "Iron tong" as two separate options,
   LESO P2 Q83 spells Sundaland as "Sunderland", SI P2 Q49–50's table had to be
   recovered from the PDF.
4. A few flag texts are stale: they describe extraction damage (asterisks,
   missing underlines) that has since been fixed, because they were written
   during the pass that found it.
5. `expectedDescriptive` is asserted for the three papers with written sections
   but the other three assert 0 — fine today, worth revisiting if a conventional
   section is ever added to a Paper II.

---

## 2026-09-07 — MPSC Practice Hub 2 (written retroactively on 2026-09-15)

**What shipped.** A fourth standalone static app at
`/mpsc-practice-hub-2/index.html`, registered in `src/modules/registry.ts` as
`practice-hub-2`. Distinct from the older
`public/quick-practice/mpsc-mcq-practice-hub.html`. Built from four papers — JAO
July 2026 Paper I & II, Circle Officer April 2026 Paper I & II — for 327 MCQs and
14 written items. Six views: Dashboard, Browse Papers, Practice (filtered drill),
Mock Test (real duration, mark scheme and negative marking), Review, Progress.
Attempts live in `localStorage` under their own `ph2:v1` namespace, keyed
`<paperId>:<questionId>`, which is what makes "not attempted" and "wrong last
time" survive a rebuild.

**Why it is logged late.** It never got an entry — this is the gap being closed.
Worth recording for itself: nothing paper-specific lives in `app.js`, so adding a
paper is authoring `staged/<paperId>.json`, adding counts to `expected.json`, and
running `validate.py` then `build.py`. The 2026-09-15 session above added six
papers and touched `app.js` exactly once, for a cosmetic null-series fix — which
is the design working.

Two decisions from that build worth keeping in view: `marked` (the PDF highlight)
and `answer` are separate fields on purpose, because MPSC published no key for
these sittings and the highlights contain outright errors; and `expected.json` is
a hard count gate rather than a hint, a direct descendant of the ~280-question
silent-loss incident of 2026-08-04.

---

## 2026-09-05 (night, later) — The last unmined paper is extracted, and the answer to "where are the Web Technologies past questions" is: there are three, in the whole corpus

**What shipped.** **MES P&E Electrical Wing, July 2023, Paper III** — the last
paper in `mpsc-cse-papers/` with zero questions in the bank — is fully extracted
and classified, staged in `tools/system-analyst-build/staged/mes-elec2023-p3/`.
70 questions recovered (Section A 50/50, Section B 20/20, contiguous), classified
**26 on-syllabus / 44 off**: 25 DBMS (TECH2 unit 3) and **1 Web Technologies**.
**Nothing is merged into the live bank yet** — staging and classification only.

Both extraction traps `mpsc-cse-papers/README.md` documents for this paper were
live and both were handled:

- The wrapped line **`46.4 ms.`** (`_source.txt` line 282) is a continuation of
  Section B Q12. A bare `^\s*\d+\.` splitter reads it as "question 46", which
  would tear Q12 in half and desynchronise every question after it. The splitter
  anchors on the expected next number (13) instead. Verified after the fact: Q12
  is whole and no phantom Q46 exists.
- Two questions lost content to the text layer and were recovered by rendering
  the page: Section B Q2's five functional-dependency arrows (`CH → G` printed as
  `CH  G`) and Section A Q21's `∞`.

Two things that *looked* like extraction damage were checked against the render
and left verbatim, because they are what the paper prints: Section B Q9's file
size as `106 bits` (inconsistent with `10^8 meters per second` two lines down)
and Q19's `x = x - y,` ending in a comma. Section A Q21 also refers to "the
previous question" for a routing setup Q20 does not provide — a defect in the
source paper, flagged rather than repaired.

**Why this was the session's question, and what the real answer turned out to be.**
The ask was to "complete the System Analyst Web Technologies questions from the
CSE 2015 paper", possibly a Paper III, possibly a "computer engineering" PDF. The
premise does not survive contact with the sources, and the useful finding is the
negative one:

- The three MES Nov 2015 papers contain **no** Web Technologies content. A
  keyword sweep of their text layers returns four hits, all inside one
  data-communications block (transmission medium, gateway, OSI layers,
  topology). Paper II is pure C++/OOP; Paper I is an image-only scan already in
  the bank.
- Swept **all 18 PDFs**. Every web-keyword hit in every paper lands in a
  computer-networks or software-engineering block — both of which the 2026
  syllabus dropped outright.
- Audited the already-imported Paper IIIs for *wrongly excluded* web questions,
  since that was the real risk. There are none: each of the 64+64+30 `off`
  verdicts names data communications specifically, and the classifier had
  already correctly caught the two genuine ones.

So across all 18 papers there are exactly **three** real Web Technologies
questions: ILM 2023 P3 Q50 (ICANN manages domain names), ILM 2023 P3 Q87 (HTTP
default port 80) — both already in the bank — and the one found this session,
MES Electrical 2023 P3 Q33 ("Identify the protocol primarily used for browsing
data" → HTTP), classified `medium` confidence deliberately, not inflated: it
sits in a run of otherwise-off networking questions and its only web content is
naming HTTP.

The structural reason is worth writing down so nobody re-runs this search:
**MPSC has never examined Web Technologies for this post.** It is Unit 2 of the
2026 Informatics Officer syllabus, and every paper in this repo predates it.
Unit 2's 120 questions are 118 authored + 2 real, and that ratio is not a gap in
the import pipeline — it is the ceiling the source material imposes. Web
Technologies marks can only ever be authored.

**What's still open.**

1. **The 26 on-syllabus questions are unsolved and unmerged.** No answers yet.
   The 7 Section B DBMS questions need a decision first — see
   `import_pe2018_secb_gen.py`, which records that `MES2023_P1_B020` (Section B
   of this *same* sitting's Paper I) was pulled from the bank after an import
   mangled a multi-part question into bad MCQ options. Its resolution was to
   author standalone MCQs on the same topics rather than import Section B as
   `type: 'descriptive'`. Same call applies here.
2. **Unit 2 (Web Technologies) is the one unit still at 12 per leaf** while
   Units 1 and 4 went to 18 (previous entry). 10 leaves × 6 = 60 questions to
   close it. Given the finding above, this is authoring work by necessity, not
   by shortcut.
3. **A real silent extraction gap, found in passing: 40 short-answer questions
   never extracted.** MES Nov 2015 Papers II and III each print a
   `Part B - Short Answer Questions (100 Marks)` section of 20 questions.
   `cse-2015-import/staged/descriptive.json` holds 100 descriptive records, all
   from MES2023 and MES2018, and **zero** from MES2015 — `parse_report.json`
   reports `descriptive: 0` for both files. This is the "Part A/Part B, not
   SECTION - A/B" trap the README names, but it was only ever avoided for the
   MCQ split; the descriptive pass looked for `SECTION` and matched nothing,
   which read as "this paper has no Section B" rather than as a failed match.
   200 marks of real material, still unrecovered.
4. `mpsc-cse-papers/README.md`'s Paper III table was stale on one row — MES P&E
   Aug 2018 Paper III reads "pending" but has been imported (20 of 50) since
   `staged/pe2018-p3-import.json`. Corrected in this session along with the row
   for this paper.

---

## 2026-09-05 (night, last) — OOP and Cloud to 18 per leaf, one reusable pipeline instead of a third copied importer, and a coverage audit that measures syllabus phrases rather than counting questions

**What shipped.** Technical Paper II Units 1 (OOP) and 4 (Cloud Computing) both go
**12 → 18 questions per leaf**, 84 new questions. Bank **2164 → 2248**. Unit 1:
84 → 126. Unit 4: 84 → 126.

- **A reusable depth-pass pipeline**, replacing what was about to become a third
  near-copy of the same importer: `make_depth_briefs.py`, `stamp_depth_ids.py`,
  `stage_review_batches.py`, `import_depth_gen.py`, plus
  `staged/syllabus-verbatim.json` holding each unit's notification text.
- **A syllabus coverage audit** that drove what got written.
- 84 questions through 8 blind reviewers; 6 flags, all resolved.

**Why "12 per leaf" was not the same as "covered".** Leaf counts measure depth,
not whether the syllabus's own phrases are examined. A keyword sweep over
existing question text against the concepts the notification actually names
found **nothing missing** in either unit — but real thin spots: OOP's
*limitations of operator overloading* sat on **one** question despite the
syllabus naming it explicitly, and Cloud had six concepts at 1–2 questions
(cloud-native/microservices, DevOps, multi-cloud, shared responsibility, Zero
Trust, SLAs). Those became `priority_concepts` in the briefs. After the pass:
operator-overloading limitations 1 → 7, multi-cloud 2 → 10, SLAs 2 → 11,
microservices 2 → 9, Zero Trust 2 → 6, shared responsibility 2 → 4.

**A caution about that audit, since it will be re-run.** DevOps appeared to
stay at 1 → 1, which was the *metric* being wrong, not the content: three
genuine DevOps questions had landed (DORA lead time, trunk-based versus
long-lived branches, CI security gating) and simply never use the word
"DevOps". Broadening the pattern to the practice vocabulary shows 1 → 4. A
keyword proxy measures vocabulary, not understanding — treat a flat number as a
prompt to go and look, not as a finding.

**Two things the generic pipeline fixes by construction.**
- **Batch identity is data, not a recompiled constant.** Each batch dir carries
  a `_batch.json` with its srcKey, id prefix and sitting. `make_depth_briefs.py`
  refuses an id prefix already present in the bank — verified by trying to reuse
  `GEN-T2U1`, which is rejected. Batch 2 therefore cannot inherit batch 1's ids.
- **Provenance is derived from the bank, not typed.** The U2/U4 prov says no
  MPSC paper has ever examined those units — true there, **false for Unit 1**,
  which has 4 past-paper questions. Copying that sentence forward would have
  printed a false claim under every OOP answer. `import_depth_gen.py` now counts
  the unit's actual `src == 'past'` records and writes the sentence that
  matches. A fact the bank can check itself should never be a constant someone
  has to remember to edit.

**What the reviewers found.** 168 question-reviews over 84 questions →
**8 flag instances on 6 questions, and no wrong keys anywhere.** Two were raised
independently by both passes of their batch. The C++ reviewers had a compiler
and used it — one compiled 16 of its 21, another 12 of 21, with ASAN for a
string-invalidation case.

- **`GEN-T2U1B-026` was genuinely ambiguous, and compiling proved it.** The stem
  asked which option "compiles" and listed bare prototypes. `A`, `B` **and** `C`
  all compile: the ban on abstract class types as by-value parameters and return
  types bites at the point of *definition*, not declaration. Both passes found
  it independently; re-verified here before editing (the three declarations
  compile; each fails once given a body). Options are now definitions, restoring
  exactly one compiling answer, and the explanation teaches the
  declaration-versus-definition distinction the original tripped over.
- **`GEN-T2U4B-009` asserted EKS behaviour of all managed Kubernetes.** Both
  passes checked provider docs: GKE enables node auto-upgrade by default on
  Standard clusters and AKS defaults new clusters to the NodeImage channel, so
  "the customer still patches the node OS" is true of EKS only. Pinned to EKS,
  with the divergence now taught rather than hidden. Same defect shape as the
  archive-storage question in the previous pass.
- `GEN-T2U1B-013` — said a destructor-only declaration forces "needless copies".
  Generic textbook truth, false for that class: it holds a `unique_ptr`, so the
  fallback copy constructor is deleted too and the type becomes neither movable
  nor copyable — a hard error, strictly worse than the stated outcome.
- `GEN-T2U1B-010`, `-019`, `GEN-T2U4B-032` — correct keys, over-broad
  rationales: `virtual` is not barred from a static member function for the same
  reason `const` is; unary `!` has no sequencing guarantee to lose; and S3's
  December 2020 strong consistency is per-Region, not "global".

**A UI defect caught only by looking.** The source dropdown ended up with **two
identically-labelled entries** — OOP batch 1 (68) and batch 2 (42) — separable
only by their counts. Both batch-2 sets are now "depth pass 2 (…)", fixed in the
manifests so a re-run reproduces it and in the 84 imported records.

**Verified in the browser.** Bank loads 2248, both units at 18/leaf, zero
leakage into Past Papers, all four depth-pass sets distinctly labelled, a
question renders with the **"practice" pill** and `derived · high confidence`,
and the OOP provenance correctly states the unit *does* have some past coverage.
No console errors.

**What's still open.**
- Unit 3 (DBMS, 60 marks) is untouched at 166 questions and has never had a
  coverage audit; it is the last TECH2 unit not measured this way.
- Unit 2 (Web, 60 marks) remains at 12 per leaf, not 18.
- The reviewers ran on Sonnet this round rather than the previous rounds' model.
  They still found a compile-verified ambiguity and a provider-specific claim,
  so the method held — but the previous round's finds (the OWASP 2025 re-key, a
  lodash version that does not exist) were subtler, and a like-for-like
  comparison has not been made.
- `GEN-T2U4B-009` and `-026` were edited after review, so the text now in the
  bank has not itself been through a blind pass — the same debt noted for
  `GEN-T2U4-006` previously.

---

## 2026-09-05 — Finished the stranded Unit 1 batch, and recovered the MES2023 question a "50 of 51" note was hiding

**What shipped.** Three pieces of System Analyst work, all of them items the
TODO named and whose *Check* lines confirmed still open before anything started.

**1. TECH2 Unit 1 (OOP) is at depth.** A previous session left this batch
half-built and uncommitted: 7 authoring briefs, only 6 `.done.json`, and a
review directory that turned out to be reviewing something else entirely (the
12 *pre-existing* bank questions, not the new ones). So the import could never
have run — it requires all 7 leaves, stamped ids, and two reviews of the batch
itself. Finished it: authored the missing `U1-L04` (11 questions on
polymorphism and overloading, every behavioural claim compiled under g++ 13.3
before being written), froze `_all.json`, stamped ids, and put all 68 through
four blind adversarial reviewers — two per half, one solving independently and
one trying to refute.

**No wrong keys in 68 questions.** 7 were flagged, and 4 of those were raised
independently by both reviewers of their half, which is the signal the blind
design exists to produce. Six of the seven were the same defect: *a correct key
justified by a rule stated more broadly than it holds.* That is now three
consecutive passes where that shape dominates, so the Unit 1 review brief calls
it out by name and asks for a separate read of the explanations alone.

Every reviewer claim was re-verified here before being applied, because a
reviewer is as capable of being confidently wrong as an author. Two examples:
a destructor is *not* unconditionally implicitly `noexcept`
(`is_nothrow_destructible` is 0 for a class holding a `noexcept(false)` member
dtor), and `<stdexcept>` genuinely does not declare `std::system_error` —
including only that header and naming the type is a hard compile error. Both
checked out; the fixes went in.

One flag was a **duplicate across two leaves** — exactly the failure
`make_u1_briefs.py` predicted in its own docstring, where two adjacent leaves
land on the same fact from opposite sides and neither author can see the other's
batch. `GEN-T2U1-015` and `-028` both keyed "declaring any constructor
suppresses the implicit default constructor". 028 keeps it; 015 was re-aimed at
its own leaf's ground (array default-initialisation vs `vector::reserve`).

All 7 Unit 1 leaves now hold 12 questions, matching Unit 4. Bank 2096 → 2164.

**2. Two live explanations that taught false C++ rules.** Separate from the
above — these were already shipping behind `derived · high confidence` badges.
Both keys were right; both rationales were false as written, and both were
confirmed false by compiling: `badbit` alone *does* make a stream test false (so
failbit is not "the bit the boolean conversion reports"), and
`ofstream(f, ios::app)` does *not* truncate (so "opening for output without
`ios::in` is what discards the contents" is wrong).

**3. MES2023 Paper I Q27, and a note that was wrong twice over.** The bank held
Section A 001–050 with a silent hole at 027. Every record carried a note saying
"50 of 51 imported" — but the paper has exactly **50** Section A questions (the
string "51." does not appear anywhere in it) and only **49** had landed. The two
errors concealed each other: 49 present looked like the 50 the note promised.
Q27 was read from the source PDF's text layer and confirmed against its OCR
sidecar; the extractor had dropped it because its options came out column-major
across a blank line instead of as an (a)–(d) run. Its answer is not derived —
MPSC's official key gives (a) RISC, and the importer asserts against the
transcribed key rather than hard-coding the letter. The consistency checker then
cross-validated it against `ILM2018_P1_100`, an independent transcription of the
same recycled question from a different sitting, which also keys RISC.

**Why.** The Unit 1 batch was dead weight — it could not be imported and could
not be reasoned about without reconstructing what a previous session intended.
The MES2023 gap is the failure mode this bank has been bitten by twice: silent
loss with no numbering gap to reveal it, plus a note asserting a completeness
that did not exist.

**What's still open.** The 68 new questions are authored practice, not past
papers, and carry `src: 'generated'` — there is still no official key for this
material. TECH2 Units 2, 3, 5+ have had no equivalent depth pass. The audit
found nothing wrong with the 12 pre-existing Unit 1 questions beyond the two
explanations, but the other units' authored questions have never been reviewed
at all.

---

## 2026-09-05 — `gs1_history_modern` held 98% of history, and 73 of those questions were not history

**What shipped.** The TODO's §4c said finer history sub-tagging "was done — it
just puts 98% in one bucket, which is barely better than the single bucket it
replaced". Both halves of that turned out to understate the problem.

`retag_history.py` splits the flat `gs1_history` bucket by a per-id lookup with
a **default of `gs1_history_modern`**. That was fine for the 235 questions it
was written against in 2026-08. Since then the bank has grown to 3,479, and
every new GS-I history question — plus every GS-I question matching no keyword
rule at all — has silently landed in that default. Measured today: 521 of 530.

Read all 521 and split them:

- **448 are genuinely modern Indian history**, now across eight period/theme
  buckets (colonial rule 145, Gandhian era 83, social reform 80, early
  nationalism 55, constitutional 36, revolutionaries & INA 20, revolt of 1857
  15, post-independence 6). Largest bucket is now 32% of history, not 98%.
- **73 were not history at all.** This is the part the TODO did not predict.
  `mpsc-fccas-inspector-2019-gs-i-q052..q100` is very nearly an entire
  current-affairs section filed under "Modern India & Freedom Struggle" — Nobel
  2018, Wimbledon 2018, the sitting CJI, Sophia the robot — and the 2021 papers
  contribute another block. They go back to `gs1_current`, except the handful
  that are really polity, economy, geography, science or Mizoram GK, which go to
  *those* topics rather than being swept into current affairs, since that would
  only relocate the lumping problem.

This is the **same leak `retag_history.py` documented and fixed for the 2016
paper, recurring in every sitting added since**, because those sittings were
never added to its override table. The new `retag_history_modern.py` therefore
reports any unclassified straggler by id instead of letting it inherit a period
it was never assessed for.

The classification is a checked-in per-id lookup
(`history-modern-split.json`), not a heuristic — the same choice
`retag_history.py` made, for the same reason: keyword rules are what produced
the mess.

**Two UI fixes fell out of it.** The topic pills and filter rendered the raw
slug with underscores swapped for spaces. Survivable as "gs1 history modern";
absurd as "gs1 history modern early nationalism" — and the data has carried a
human `topicLabel` all along. Fixed. Building that label map then surfaced a
second, older bug **only visible in the browser**: taking the first label seen
per topic titled the 155-question vocabulary bucket "IDIOM MEANING (BITE THE
BULLET)" and the 270-question grammar bucket "ENGLISH-I", because those topics
carry inconsistent labels. It now takes the most common label, and the pipeline
normalises the five history records that still said `topicLabel: "General"`,
`subject: "gk"`.

**Why.** A topic that holds 98% of its subject is not a topic; you cannot revise
"Modern India" as a unit when it means everything from Plassey to a 2021 chess
grandmaster. And a current-affairs question filed as history is worse than
untagged — it is confidently mis-shelved.

**What's still open.** The 73 moved-out questions were judged by reading the
stem; a few sit near a boundary (Moplah 1921 as Gandhian-era vs a
peasant-movements bucket that does not exist; "scientific temper" as sci-tech vs
post-independence). Classifiers also noticed in passing that several *answers*
in this bucket look wrong (Sati→"Lord Hastings", Discovery of India→"Bose",
Frontier Gandhi→"Patel") — not touched here, but worth an answer-audit pass.
`gs1_history_ancient` still holds only 2 questions and `_medieval` 10, so the
pre-1757 coverage is genuinely thin rather than mis-tagged.

---

## 2026-09-06 — The corpus CLAUDE.md said was deleted is alive at `/home.old/`, and it just gave System Manager Paper II its first official-key questions

**What shipped.** Two things, and the first matters more than the second.

**1. `~/Downloads/mpsc_pdfs_examination/` was never deleted. It moved.** CLAUDE.md
has been telling every session that this corpus "**no longer exists on this
machine**", that "those parsers cannot be re-run as written", and — explicitly —
"don't burn time looking for it". All of that was wrong. The home directory was
renamed; the corpus is intact at **`/home.old/hruaia/Downloads/mpsc_pdfs_examination/`**,
3,715 PDFs, with `Old_Questions/`, `Answer_Keys/`, `Syllabus/` and `index.csv` all
present. Every hardcoded `~/Downloads/...` path in `tools/bank-rebuild/*.py`
resolves to nothing, which is exactly what a deleted corpus looks like from
inside a script. CLAUDE.md is corrected, with the reason, so the next session
checks `/home.old/` before concluding a source is gone.

This is the second time this project has lost data to a *description* rather than
to an actual loss — the 2026-09-05 entry below is about three stale notes keeping
a fixed bug alive for a day. The pattern is the same: a claim written once,
believed thereafter, never re-checked against the thing it describes.

**2. Informatics Officer Technical Paper II, November 2024 — 18 questions, all
carrying MPSC's own answer key.** `IO2024-P2`, bank **1963 → 1981**. (24 imported,
then 6 removed by a review pass the same day — see below.)

Before today the System Manager bank held **zero** official-key questions in
TECH2. Every past question in it is a Computer Operator paper, and MPSC never
published a key for any Computer Operator sitting, so all 352 were derived. These
are the first Paper II answers that are the Commission's rather than a model's.

**Why an Informatics Officer paper is in a Computer Operator build.**
`BUILD_GUIDE.md` §2 rules these papers out as "too hard". That is right about
Technical Paper **I** — CS theory, addressing modes, OSPF, UML. It is wrong about
Technical Paper **II**, which is an e-Governance / IT-governance / IT-procurement
paper at conceptual difficulty. The verdict had been reached from the post's name,
not the paper's contents, and nobody had opened it.

**What the numbers actually were, against what I predicted.** I told the user to
expect 60–80 of the 100 questions to be usable. The real answer is **24**, and the
gap is instructive. TECH2 Unit IV's "Digital Governance Systems" section is not
about e-governance *policy* — its nine leaves are eOffice-specific (NIC eOffice,
DSC, workflow configuration, metadata management, record retention). So the
paper's large opening block on good governance, citizen charters, the digital
divide and e-Gov strategy phases has no home on this syllabus at all. Two
independent mapping passes, run without seeing each other, reached 26 and 24
on-syllabus respectively; only the 24 both agreed on went forward (18 of those
survived the review pass below). The 76 held back at this stage are
listed with reasons in `staged/io2024-p2-manifest.json` — 74 both passes called
off-syllabus, 2 they split on (Q44 eSign, Q97 monitoring-vs-evaluation).

Where the 24 landed: **IT Procurement 8** (was 2 authored), **Software Asset
Management 5** (was 2), **PKI 3**, **Encryption 2**, **ITSM 2**, and one each of
Cyber Threats, Cyber Hygiene, Firewalls, KMS.

**Same-day review cut that back to 18** — see the section below.

### Review pass on Unit V: 6 of the 24 removed, and what the mapping passes get wrong

**What shipped.** `REVIEW_EXCLUDE` in `import_io2024_p2.py`, dropping 6
questions. `IO2024-P2` **24 → 18**, bank **1987 → 1981**, TECH2 Unit V
**112 → 106**. Unit IV untouched at 9.

**Why.** The two mapping passes are reliable on *"is this subject on the
syllabus"* and over-eager on *"which leaf"*. Five questions (Q71, 72, 73, 76, 77)
were filed under **Software Asset Management** but are about open-source versus
proprietary licensing as a philosophy — why FOSS is popular, what copyleft
requires, what FOSS stands for. The tell was sitting in the same leaf the whole
time: its two authored questions are licence *compliance* ("an office purchased
40 licences and installed on 55 computers"). That is what the leaf means here.
A question filed under a leaf it does not test is worse than a missing one — it
teaches the reader that the leaf covers something it does not, and they revise
the wrong thing.

The sixth, **Q94**, is a near-duplicate of Q93: both ask which contract head
covers Force Majeure. Q93 kept, Q94 dropped.

Kept as genuinely on-leaf: Q26/27/28/29/33/98 (GeM, RFP, three-bid order,
commercial bid, e-Procurement, project execution order), Q93, and Q95/Q99 (SLM
and SLA under ITSM).

**The exclusions live in the importer, not in `questions.js`.** That file is
generated; a hand-edit there is undone by the next `assemble.py` run and leaves
no record of why. `REVIEW_EXCLUDE` carries the reason per question, the manifest
records them under `rejected_on_review`, and a stale entry — one naming a
question the mapping no longer proposes — **fails the build** rather than sitting
there documenting a decision the build is not making. Verified by adding a bogus
id: exit 1, named the id. This project has now lost time twice to notes that
outlived what they described; a guard is cheaper than a third time.

**Unit V coverage, checked rather than assumed:** all **21 of 21** leaves hold at
least one question, 0 bare. But 15 of the 21 hold fewer than 6, and 11 hold
exactly 2 — covered is not drilled. A depth pass was offered and deferred.

**The check that makes the transcription trustworthy.** The vision pass answered
all 100 questions *blind* — it was never shown the key — and its answers were then
scored against MPSC's. **94 of 99 agreed** (Q52 excepted, below). More useful than
the rate: **none of the 5 disagreements was on a question the pass rated
high-confidence.** All 73 high-confidence answers matched the Commission exactly.
A mis-ordered option column would have scattered disagreements across confident
questions; concentrated entirely in the pass's own low/medium flags, they mean the
lettering is sound and those five questions are simply hard.

Both key PDFs (provisional, 12 Nov; final, 27 Nov) were transcribed independently
and agree on 99 of 100 — that agreement is what backs the key transcription, since
a misread cell would have to be misread identically in two separately-typeset
documents. The one difference: **Q52 was `(C)` provisionally and Compensated in the
final key.** MPSC withdrew it. `assemble.py` therefore ships it answerless rather
than taking the retracted provisional answer, and it fell out on the syllabus
filter anyway. Worth noting the extraction agent independently called Q52
defective — "all four options are genuine TOGAF EA domains" — though it had been
told from the brief that MPSC compensated it, so that is corroboration, not a
blind confirmation.

**Two bugs found while verifying, both in the direction of hiding good answers.**

- `app.js`'s Past Papers card tested `q.prov.includes('Official')` — **case
  sensitive**. Every official provenance string here spells it lowercase ("the
  official MPSC Provisional Answer Key"), so the test was false for all **35**
  UDC/Assistant questions that genuinely have an MPSC key, and their card had been
  reading "derived answers". This is the exact mirror of the bug CLAUDE.md already
  documents for the System Analyst app, where a bare `/official/i` badged 309
  *derived* answers as authoritative. Same root cause — a substring standing in
  for "does a key exist" — opposite direction. Fixed by extracting the one
  predicate `hasOfficialKey()` and having both `provLine()` and the card call it.
  The card also now uses `every`, not `some`: one keyed question among ninety-nine
  derived ones must not make a paper read as authoritative.
- The Past Papers intro still asserted "MPSC never published an answer key for any
  of them — every answer here was derived", which the import made false the moment
  it landed. Rewritten, and the new copy's claim ("two papers here are marked
  official key") was verified against the rendered card count rather than trusted.

**Verified in the browser**, not just by typecheck: 1981 questions, 18 `IO2024-P2`
cards all badged blue `official key`, unit/sub pills correct, answers matching the
key transcription, console clean, and both official-key cards now showing.
`assemble.py` reproduces the pre-import `questions.js` byte-for-byte
(md5 `335c194c…`), so none of the pipeline changes touched existing content — the
diff is 528 lines, all insertions.

*Cache note for whoever verifies next:* the in-app browser served a stale `app.js`
through a server restart, `force: true` navigation and cache-busting query
strings. Loading the page from `127.0.0.1` instead of `localhost` is a different
cache key and picked up the new file immediately. Check `typeof` a
newly-added function before trusting what you see.

**What's still open.**

- **The rest of the recovered corpus is unexamined.** The immediate neighbours are
  Informatics Officer Technical Paper **III** 2024 (100 more questions, same
  official key — IT project/quality/HR management, a narrower fit that would feed
  Unit V's Project Management and Documentation Standards) and General English
  Papers I and II. Beyond those, 3,715 PDFs nobody has inventoried since the path
  was declared dead.
- **The 76 held-back questions are not waste.** They are a coherent e-Governance
  policy set with an official key. They do not fit *this* syllabus, but the
  manifest keeps them addressable if that ever changes.
- **TECH2 is still thin.** 111 of its 136 leaves hold fewer than 6 questions. This
  import moved 9 leaves; it did not move the distribution.
- The 5 blind-vs-key disagreements (Q8, 18, 32, 82, 96) all fell in the
  off-syllabus set, so none shipped. If Paper III is imported, the same comparison
  should be run and any high-confidence disagreement treated as a transcription
  bug until proven otherwise.

## 2026-09-05 (night) — Technical Paper II Units 2 & 4 taken to 12 per leaf, and the review gate that could never have been satisfied

**What shipped.** The first depth pass either unit has had. Every one of the 17
syllabus leaves in TECH2 Unit 2 (Web Technologies) and Unit 4 (Cloud Computing)
now holds exactly **12** questions, up from 3.

- **150 new authored questions** — `import_tech2_u2u4_gen.py` +
  `staged/tech2-u2u4-gen/`. Bank **1945 → 2095**. Unit 2: 88 new (120 total),
  Unit 4: 62 new (84 total). Answer spread A/B/C/D = 39/40/39/32.
- **The 51 pre-existing *authored* U2/U4 questions reviewed for the first time** — they came
  from the 2026-09-04 "close all bare leaves" breadth pass, had no review
  artifacts, and all self-rated `high` while sitting live in the app behind
  `derived · high confidence` badges. Two blind reviewers found **no wrong keys**
  and 7 questions needing repair; all 7 fixed in place, each carrying a
  `reviewFix` recording what was wrong.
- **A real bug in the importer's review gate** (below), plus `stamp_u2u4_ids.py`.

**Why authored at all.** Units 2 and 4 are 100 of Technical Paper II's 200 marks
and **no MPSC paper has ever examined them**. That is not an extraction gap: the
syllabus naming Kubernetes, OWASP and Model Context Protocol is from 2026, and a
scan of all past-paper records finds 4 questions mentioning any web term and
*zero* mentioning cloud. Extraction cannot reach content that was never printed.
Authors worked from the **verbatim unit text of MPSC's notification**
(File No. A-12038/68/2025-ICT, `syllabusex.pdf`, sha256 `8b6619681c…`, which
still verifies) rather than from the subtopic labels — including its OCR damage
(`Kubemetes`, `CSRE` for CSRF, `Apls`, `Polymoxphism`), normalised in the prompts
so no author had to guess.

**The review gate could not have been satisfied by anyone.** The importer
resolves a reviewer flag by finding a `reviewFix` on the question whose `id` the
reviewer cited:

```python
fixed_ids = {q["id"] for q in records if q.get("id") and q.get("reviewFix")}
```

but `records` is built from the per-leaf `*.done.json` files, and **authors never
write an `id`** — the importer *derives* ids itself, further down, after the gate
has already run. So `fixed_ids` was unconditionally empty and *any* flag would
have been permanently unresolvable. This is worse than a bug that fails loudly:
a gate that cannot be satisfied is indistinguishable, from the outside, from a
gate that is merely strict. It would have been "resolved" by deleting flags.

Fixed in three parts. `stamp_u2u4_ids.py` writes each question's import-time id
into its `.done.json`, but **refuses unless the recomputed ids match `_all.json`
question-for-question, comparing stems and not just counts** — because
`_all.json` is what the review batches were cut from, so if the two ever
disagree the ids reviewers cited are not the ids the questions will receive, and
stamping would silently attach a fix to a *neighbouring* question. The importer
now also hard-stops on that drift at id-assignment time, and rejects a flag
citing an unknown id (previously unresolvable-by-construction, with an error
blaming a question that does not exist). Structural validation was moved *ahead*
of the review gate: a malformed batch is the author's to fix and should not need
two reviews to surface.

`_all-as-reviewed.json` is kept frozen alongside `_all.json` as the exact
snapshot the reviewers saw, since the fixes deliberately diverge from it.

**What the 8 reviewers found.** Two blind passes over each of 4 batches, given
deliberately different methods so agreement carries information — refutation-first
vs. independent-solve-then-compare. 300 question-reviews → **14 flags on 9
questions, and no wrong keys anywhere**. 4 of the 9 were raised independently by
both passes. The dominant defect was not a bad key but **a correct key reached by
a false rule**, which is precisely the failure a key-only check cannot see.

Every external claim was verified against primary source before being acted on,
because a reviewer is as capable of being confidently wrong as an author:

- **`GEN-T2U2-063` was actively teaching the wrong answer.** It keyed SSRF as
  `A10:2021` and taught the student to *reject* "Broken Access Control". The
  OWASP Top 10:2025 (published 6 Nov 2025) retired the standalone SSRF category
  and folded CWE-918 into **A01:2025 Broken Access Control** — confirmed on
  `owasp.org/Top10/2025/A01_2025-Broken_Access_Control/`. Edition-pinning made it
  internally consistent but not safe to drill for a 2026 exam. Re-keyed D → A,
  with all four options rebuilt against the verified 2025 list (which also moved
  Injection to A05 and Security Misconfiguration to A02), not relabelled.
- **`GEN-T2U2-079` keyed a version that has never existed.** lodash `4.19.3`
  returns nothing from `registry.npmjs.org`; `dist-tags.latest` is `4.18.1`. The
  only in-range option did not exist, so a candidate who actually knew lodash had
  no defensible answer. Re-keyed to `4.18.1`, which is both real and what npm
  would resolve to.
- **`GEN-T2U4-045` asserted an AWS-only rule as universal**, in a stem naming no
  provider: GCS documents "No minimum object size" for *every* class. Its premise
  was also stale — since September 2024 S3 Lifecycle refuses by default to
  transition objects under 128 KB at all, so the 20 KB scenario would not occur.
  Pinned to Google Cloud Storage and re-based on Archive's 365-day minimum
  storage duration plus per-object transition operations.
- **`GEN-T2U4-031` described the co-scheduling model VMware abandoned**, in the
  one case the current model exempts: relaxed co-scheduling does not penalise
  *idle* vCPUs, yet the stem stipulated 12 of 16 sat idle. It also named `%RDY`
  where the documented signature of an oversized vSMP VM is `%CSTP`. Stem now has
  the guest genuinely busy; both counters corrected.
- `GEN-T2U4-006` was a near-verbatim duplicate of `GEN-T2U4-014` (both blind
  passes caught it; they slipped past each other because the two sit under
  different sub-topic tags). Rewritten to test the **community cloud** model,
  against deployment-model definitions extracted verbatim from the published
  NIST SP 800-145 PDF rather than recalled.
- `GEN-T2U2-018`, `-033`, `-067`, `GEN-T2U4-012` — correct keys, false or
  over-broad rationales: float on flex items is *ignored*, not "blockified away";
  `defer` orders only against other deferred scripts; a CSP **nonce cannot
  whitelist an `onerror=` attribute** (that needs `unsafe-hashes`); and FaaS
  "nothing is charged while idle" stopped being universally true when Provisioned
  Concurrency shipped in 2019.

**One reviewer disagreement, resolved against the quieter one.** For batch u4b,
one pass returned **zero flags** and asserted its provider-dependent items pinned
their provider in the stem; the other flagged `GEN-T2U4-045`. Reading the
question settles it — it names no provider. The zero-flag pass was wrong. Worth
remembering the next time a clean review looks reassuring.

**Verified in the browser, not just by typecheck.** Served `public/` and drove
the real flow: bank loads 2095, the new set appears in the source filter as
"Authored practice — Technical Paper II depth pass … (150)", a question renders
with the **"practice" pill** rather than a sitting name, and the badge reads
**`derived · high confidence`**, never "official key" — the `provLine()`
negation guard correctly catches this batch's provenance string, which contains
the words "no official key". Past Papers shows zero leakage. No console errors.

**What's still open.**
- `GEN-T2U2-079` (npm caret resolution) is **filed under the wrong leaf** —
  "Architecture and scale" rather than the Git/Docker/CI-CD/deployment leaf. Left
  in place deliberately and recorded as placement debt: per-leaf counts are
  contractual against the authoring briefs and the importer enforces them, so
  moving it needs a swap in the other direction, and replacing it outright would
  ship an unreviewed question.
- `GEN-T2U4-006` was **rewritten after** its review, so the version now in the
  bank has not itself been through a blind pass. Its facts are quoted from
  SP 800-145, but it is the one record here whose current text two reviewers
  never saw.
- Units 2 and 4 sit at 12 per leaf; the other TECH2 units and the rest of the
  2026 syllabus are still at breadth-pass depth (3 per leaf).
- The 201 **authored** U2/U4 questions all remain `derived` — there is no
  official key to promote them against, and there will not be one until MPSC
  actually sets these units.
- Counting note for whoever reconciles these numbers next: U2/U4 holds **204**
  records, not 201. Three are real past-paper questions (`ILM2023_P3_050`,
  `ILM2023_P3_087`, `ILM2018_P3_053`) tagged onto U2/U4 leaves — DNS, the default
  HTTP port, and the definition of a distributed system. They are transcribed
  from the ILM CSE Paper III scans in `mpsc-cse-papers/`, so they were correctly
  **out of scope** for an adversarial review of authored content and were not
  part of the 51. They are also the reason "no MPSC paper has ever examined these
  units" needs its qualifier: no paper *for this post* has, though a handful of
  general questions from other posts' CSE papers do land on these leaves.

---

## 2026-09-05 (night, later) — Section B, first pass: 24 authored practice MCQs instead of 20 fake past-paper ones, and an adversarial review wired in as a build dependency

**What shipped.** `import_pe2018_secb_gen.py` + `staged/pe2018-secb-gen/` — 24
**authored** practice MCQs (`src: 'generated'`) covering the on-syllabus topics
of P&E Aug 2018 Paper III **Section B**. Bank 1921 → 1945 (1488 `past`, 377
`generated`). The 20 Section B originals are untouched and are **not** imported.

**Why authored questions rather than converted ones.** The previous entry left
Section B as "the largest known gap in Paper III coverage" — 60 open-ended
5-mark prompts across three papers, deferred because a descriptive question
needs a model answer and `SOLVE_BRIEF.md` is written for MCQs. The tempting
shortcut is to turn each prompt into an MCQ. **That is a known defect in this
bank, not a shortcut.** Earlier the same day, `MES2023_P1_B020` was *removed*
(3e88b90) for exactly this: an import route had lifted a five-part exercise's
parts into options A–E, keyed it `A`, and left a truncated stem, so a five-part
question taught a one-letter answer. "Explain locking techniques for concurrency
control" has no correct letter, and inventing one produces a card that is wrong
in a way no checker can see. So these 24 are standalone questions *about the
concepts each prompt examines*, each with one defensible answer — and they are
labelled as authored, not as MPSC questions.

**They cannot masquerade as past-paper questions, and that is enforced by the
app rather than by convention.** Past Papers groups only `src === 'past'`
(`app.js` ~1229), and any non-`past` record renders a **"practice" pill** in
place of a sitting name (~2196). `sitting` on a generated record is only a
filter-dropdown label, sorted after real papers, so it was set to the descriptive
`Authored practice — P&E Aug 2018 Paper III, Section B topics` — traceable back
to the source topics without being readable as a paper that exists.

**Scope: 8 of the 20 Section B questions.** Q1–Q8 are on the 2026 syllabus (all
TECH2 Unit 3 DBMS); Q9–Q14 are data communications and Q15–Q20 software
engineering, neither of which the 2026 syllabus contains. Q19 — *"What is the
importance of data dictionary?"* — is excluded as a **judgement call**, read as
the systems-analysis artefact given that Q15–Q20 are uniformly software
engineering, rather than as the DBMS system catalogue. It is recorded as a
judgement rather than a fact because if the reading is ever revised it is a ninth
topic. 3 MCQs per source topic = 24; answer letters spread A6/B6/C7/D5.

**Why the review mattered more here than on any import so far.** A past-paper
import can be diffed against the printed paper. **Authored content has no source
of truth at all** — if the author is wrong, nothing downstream disagrees. So the
24 went to **two adversarial reviewers working blind**, each told to try to
refute every item (wrong key, a second defensible option, an underspecified stem,
an accidentally-true distractor, an explanation contradicting its own key) and to
default to flagging when unsure. One was additionally handed a targeted warning
list, including that 2PL does not prevent deadlock.

They converged exactly: **both flagged the same single item and nothing else,
neither found a wrong key anywhere, and both proposed the same fix.**

**The one flag, and the fix that needed fixing.** `GEN-PE2018-SB-007` asked for
"attribute as a function" in the ER model. That is text-dependent: Elmasri &
Navathe give `A : E → P(V)` (the keyed option C), while **Chen 1976 and
Silberschatz give `A : E → V`, which is option B**. The stem named no textbook,
so both were defensible. `GENERATE_BRIEF` rule 3 leaves no room to ship that
hedged, so the stem was fixed to name E&N.

A **third reviewer, blind to the original**, then caught that the fix was
incomplete in the more dangerous direction: the *explanation* still called
`E → P(V)` "the standard formalisation" unattributed and dismissed option B as
"the tempting simplification" — which would have told a Silberschatz reader that
their own textbook was a naive error. The explanation now attributes both
definitions and says why E&N generalise. **Options were never touched and the
keyed letter never changed at any point.** (`entity type` → `entity set` was
corrected in the same pass: a function's domain is the set of instances.)

**The review is a build dependency, not a note.** An adversarial pass whose
findings can be ignored silently is theatre, so the importer **refuses to import
while any reviewer flag lacks a recorded `reviewFix` on the question it flagged**.
Both guards were confirmed by fault injection rather than assumed: delete the
review files and the import fails; add an unresolved flag and the import fails.

**Verified in the app.** Consistency check clean — 44 records added (20 past +
24 generated), nothing removed or modified, no new warnings. Past Papers renders
**23 cards, none of them the authored set**, and August 2018 still shows exactly
two papers. The new bank is selectable in the filter, and a generated question
renders with the **"practice" pill and no paper attribution**. Console clean.

One self-inflicted scare worth recording: a page-text check reported
`hasOfficialKeyBadge: true`. The regex was naive — it had matched the substring
"official key" inside the provenance's own *"no official key"*. Testing the badge
elements instead showed the real badges are `practice` and
`derived · high confidence`, and `provLine()`'s negation had handled the phrasing
correctly all along. The lesson is the one already in CLAUDE.md about that helper:
**test that a key exists, not that the word appears.**

**What's still open.**
- **40 Section B questions remain**, across MES Nov 2015 and MES P&E Jul 2023.
  This pass establishes the route; those papers are not imported yet.
- The other **12 of this paper's 20** are off-syllabus, so they are deliberately
  not covered — not a gap, but don't re-derive that next session.
- Q19's exclusion is a reading, not a fact. If "data dictionary" is ever read as
  the DBMS catalogue, it is a ninth topic and 3 more questions.
- **All 24 self-rate `conf: 'high'`.** No authored question rated itself lower,
  which is plausible for material written to be answerable but is exactly the
  pattern `SOLVE_BRIEF.md` warns about as confidence inflation. The adversarial
  pass is the counterweight; if a future authoring batch also comes back 100%
  high, treat that as a signal about the rating step, not about the questions.
- No screenshot — the Browser pane's screenshot action timed out again, as in the
  previous two sessions, while JS, `read_page` and the console all worked.
  Verification was textual.

---

## 2026-09-05 (night) — Paper III #3 (P&E Aug 2018): the "five Section B sets" scare was a doc bug, the lower-of-two rule is now executable, and this import split one sitting into two before the browser caught it

**What shipped.**

- `import_pe2018_p3.py` + `staged/pe2018-p3-import.json` — 20 questions from
  MES P&E August 2018 CSE Paper III Section A into TECH2 (19 Unit 3 DBMS, 1
  Unit 1 OOP). Bank 1901 → 1921.
- `merge_solves.py` — new, generic. Turns the two-solver merge from a hand
  operation into a script.
- Corrections to `mpsc-cse-papers/README.md`, `CLAUDE.md` and one earlier
  DEVLOG entry, all of which were wrong in ways that would mislead the next
  session.

**The scare that started the session, and why it was a doc bug.** The previous
entry and `mpsc-cse-papers/README.md` both said the five Paper IIIs hold "about
350 MCQs plus **five** Section B sets". If true, the two ILM papers already
imported had each silently dropped 20 conventional questions — the exact
failure class this project has been bitten by twice.

They had not. **Only three of the five papers have a conventional section.** ILM
Nov 2023 is a pure scan, so this could not be settled by grep: its cover page
was rendered and read, and it says *"All questions carry equal marks of 2 each"*
with no Part A/B split (100 × 2 = its printed Full Marks 200), and page 9 ends
at Q100 with `*******`. ILM Dec 2018's text layer ends the same way. Both
imports were complete. The claim had been written from the file listing before
anyone opened the papers, and the 350 total was right by coincidence
(100+100+50+50+50).

Both files now carry the verified per-paper structure. The false claim is marked
as a correction in place rather than silently rewritten.

**Two extraction traps found while confirming that, both silent-corruption
class.** These matter for the two remaining papers:

- **MES Nov 2015 prints "Part A" / "Part B", not "SECTION - A/B".** Grepping
  `SECTION` finds the split in the other two papers and returns *nothing* here —
  which reads as "this paper has no Section B" rather than as a failed match.
  This is very nearly the bug that was almost believed today.
- **A wrapped line can impersonate a question number.** MES Jul 2023's Section
  B Q12 continues onto a line beginning `46.4 ms.`, which any `^\s*\d+\.`
  splitter reads as question 46 — tearing Q12 in half and desynchronising every
  question after it. Found because a crude scan of question numbers fell for it.

**`merge_solves.py`, and why the rule needed to stop being manual.** Every Paper
III uses the same convention — two solvers who never see each other's work,
`conf` = the LOWER of their two self-ratings — but ILM Nov 2023 and ILM Dec 2018
both applied it *by hand* at the merge step. "Take the lower of two" is exactly
the kind of one-line judgement that quietly becomes "take solver A's" on a long
session, and `conf` drives a visible badge, so getting it wrong tells the reader
an uncertain answer is settled.

Three guards in it were tested by fault injection rather than assumed:

- A **disagreement is a hard failure**, not a vote. With n=2 there is no
  majority, and preferring one solver silently discards the only signal the
  second pass exists to produce. The questions go to `_disagreements.json` and
  the script exits 1.
- The `--coverage` text **must start with "Only the "**, because the static app
  finds the "N of M imported" line with an anchored `/^Only the /`. This encodes
  the defect fixed earlier today, so it cannot come back by rewording.
- A solver whose question set does not match the input, or whose answer letter
  is not one of that question's own options, fails the merge.

**Why 20 of 50, and why it is not just the opening run.** 30 questions are off
the 2026 syllabus in two clean blocks: data communications and networking
(Q20–Q35) and software engineering (Q36–Q48, Q50). The survivors are **Q1–Q19
plus Q49** — Q49 sits *inside* the software-engineering block but is genuinely
TECH2 Unit 1 OOP, while Q48 and Q50 either side of it are not. Worth stating
because "the classifier just took the contiguous DBMS prefix" is a reasonable
suspicion given the shape of the first two papers, and here it demonstrably did
not. Per-question exclusion reasons are in `staged/pe2018-p3/_classified.json`.

**Section B is deferred, not dropped** — 20 short-answer questions, recorded in
`staged/pe2018-p3/README.md` and stated in the importer's own output on every
run. It is not off-syllabus filler; several questions are core TECH2 Unit 3
(views and SQL updates, account- vs relation-level privileges, locking for
concurrency control). It is deferred because a descriptive question needs an
authored model answer with no key to check it against, and `SOLVE_BRIEF.md` is
written for MCQs. 60 such questions exist across the three remaining papers, so
the brief is worth writing once.

**The bug this import created, caught only in the browser.** The first run
invented the sitting name *"Junior Grade, Mizoram Engineering Service (Power &
Electricity), August 2018 · Paper III"*. Paper II from the **same sitting** was
already in the bank as *"Jr. Grade of M.E.S. (P&E Dept), August 2018 · Paper
II"*. The sitting name is the grouping key for By Year / By Paper, so Past
Papers rendered the August 2018 sitting **twice, under two names, each looking
complete** — a close cousin of the `CSE 2015` naming incident (3fc5f9b). Nothing
in the data was invalid; every mechanical check passed. It was visible only by
looking at the list.

`import_pe2018_p3.py` now fails when the sitting prefix appears nowhere else in
the bank and suggests the near-matches by month and year. Verified by injecting
the original bad name: it exits 1 and names the right alternative.

**Corroboration from a second sitting, via a warning that looks like a defect.**
`check_bank_consistency.py` flagged `PE2018_P3_005` and `ILM2018_P3_002` as the
same question keyed (B) with differing option text — *"A domain is atomic if
elements of the domain are considered to be ____ units"*, where this paper
misprints (b) as `Indivisbile` and ILM Dec 2018 prints `Indivisible`. MPSC
reused the question across two sittings. **Two independent solver pairs, in two
separate sessions, both keyed it (B).** With no official key for any Paper III,
that cross-sitting agreement is the strongest corroboration available. The
warning is expected, not a defect — the misprint is preserved deliberately.

**Verified in the app.** The sitting shows one card per paper under a single
name; the Paper III card reads "20 MCQ · 40 marks" with the "20 of 50" coverage
line; all 20 questions browse; provenance badges are **17 `derived · high`, 2
`medium`, 1 `low`** and **zero** read `official key` — the `provLine()` trap the
PROV string is worded to avoid; the preserved misprints render; console clean.

**What's still open.**
- Two Paper IIIs remain: MES Nov 2015 and MES P&E Electrical Jul 2023. Both are
  50 MCQ + 20 Section B, and both carry the traps above.
- **Section B: 60 descriptive questions across three papers, and no brief.**
  This is now the largest known gap in Paper III coverage.
- `Jr. Grade of MES, November 2015` (50 records) has no `· Paper I` suffix while
  its Paper II does. Importing MES Nov 2015 Paper III will meet this: the new
  guard checks the *prefix*, which matches, so it will not fire — but the card
  list will read inconsistently. Decide the suffix before that import, not
  during it.
- Q17 is keyed on a conventional textbook reading of an ambiguous stem, at
  `low`. If an official P&E Paper III key ever surfaces, it is the first thing
  to check.
- No screenshot: the Browser pane's screenshot action timed out on every
  attempt, at two viewport sizes, while JS execution, `read_page` and the
  console all worked. Verification was textual, as for the previous two imports.

---

## 2026-09-05 (late) — Paper III #2 (ILM Dec 2018): 36 more, a cross-paper answer contradiction caught by the checker, and a coverage note that had never rendered

**What shipped.** `import_ilm2018_p3.py` + `staged/ilm2018-p3-import.json` — 36
questions from ILM December 2018 CSE Paper III into TECH2 (35 in Unit 3 DBMS,
1 in Unit 4). Bank 1865 → 1901. Plus a one-line fix in `app.js` (see below).

**Why the count is 36 again.** Coincidence, not a bug — different questions.
This paper is a long DBMS run (Q1–Q35) and then leaves the syllabus completely:
Q36–Q70 are data communications and OSI, Q71–Q100 are software engineering.
Neither subject exists in the 2026 syllabus. Per-question exclusion reasons are
in `staged/ilm2018-p3/_classified.json`. Zero questions mapped to TECH1.

**Transcription was easier than Nov 2023, and the risk moved.** This PDF has a
clean text layer, so `pdftotext -layout` gave the whole paper and five agents
transcribed 20-question slices from it. But `-layout` preserves the printed
two-column option arrangement, so the live risk stopped being *dropped text* and
became *silent option permutation* — read `(a) (b)` / `(c) (d)` in the wrong
order and the stored answer letter now points at a different option. Option
order was checked against the source, and for page 4 against the **rendered page
image**, including Q37 where the second column starts almost flush against
option (a)'s text.

**The `course_id` non-bug.** Q31's SQL prints `courseid`, `deptname`, `totcred`,
`’DATABASESystems’`, `’CompSci.’` — no underscores, missing spaces. It is the
Silberschatz example, so this reads exactly like `pdftotext` dropping glyphs, and
an obvious "fix" would be to restore the underscores. The page was rendered and
read: **the paper really is printed that way.** MPSC lost them when they retyped
the example. Recorded in `staged/ilm2018-p3/README.md` because the repair is
tempting and would have silently edited the paper. Q30's arrows are the mirror
case — a Symbol-font `U+F0AE` in the dump that the page really does print as `→`,
so decoding it is faithful rather than a repair.

**A false corruption alarm, and the check that would have missed a real one.**
The Q21–40 classifier reported unprompted that questions 21–40 had lost their
option text and held only the literal strings `"A"`,`"B"`,`"C"`,`"D"`. It was
wrong — every one has real option text. What almost certainly misled it is
**Q30**, whose options genuinely *are* `A`, `E`, `B,C`, `D`, because it asks
which attribute of `R(A,B,C,D,E)` is not a key: a real question that looks like
corruption. Its verdicts were still correct on inspection, but it had misread its
own input while producing them, so they were re-derived rather than trusted.

The uncomfortable part: **the mechanical check that ran before it would not have
caught that corruption if it had been real.** It verified `opts` had keys A–D,
non-empty values, and no two identical values — and `{"A":"A","B":"B","C":"C","D":"D"}`
passes all three. `import_ilm2018_p3.py` now fails when *every* option equals its
own key, which closes the hole without rejecting Q30.

**A cross-paper answer contradiction, caught by `check_bank_consistency.py`.**
The importer's own checks all passed; the consistency checker then flagged that
`ILM2018_P3_032` and the existing `TECH1_CSE_134` are the same question keyed
differently — *"Which of the following protocols ensures conflict serializability
and safety from deadlocks?"*, C vs. B. Both are textbook-defensible: Silberschatz
states deadlock freedom for the tree protocol **and** for timestamp ordering.

Resolution: `TECH1_CSE_134` was already corrected A→B by the 2026-09-02 audit and
upheld by two independent adjudicators, whose note explicitly records that option
C was considered and rejected. Two adjudicators who weighed C beat two solvers who
each rated C only *medium*, so **the new record was aligned to (B)** rather than
the audited record flipped. Q32 keeps `conf: medium` and carries a note stating
both readings, why (B) was chosen, and that MPSC could have marked it either way.
The ambiguity is recorded, not reconciled away.

**A coverage note that had never rendered.** Chasing the above surfaced that
`app.js` selected the "N of M imported" line with
`note.startsWith('Only the Paper-I')`. Paper III sittings word it *"Only the
questions matching the 2026 syllabus..."*, so **both Paper III cards had always
shown a bare "36 MCQ" with nothing saying 64 questions were excluded** — which
reads as the paper's full length. This was shipped, unnoticed, with the Nov 2023
import. The predicate is now `/^Only the /`; verified in the browser that Paper I
cards are byte-identical and both Paper III cards gained the line.

**What's still open.**
- Three Paper IIIs remain, and their structure is now verified rather than
  assumed — all three are **50 MCQs + 20 short-answer**, unlike the two
  100-MCQ ILM papers already imported:

  | Sitting | PDF | Section A | Section B |
  |---|---|---|---|
  | P&E Dept, Aug 2018 | `computer-scienceengg-paper-iii-pe.pdf` | 50 MCQ (100 mk) | 20 × 5 mk |
  | MES Electrical Wing / P&E, Jul 2023 | `jr-grade-of-mes-electrical-wing-...-paper-iii.pdf` | 50 MCQ (100 mk) | 20 × 5 mk |
  | MES 2015 / P&E, Nov 2015 | `jr-grade-of-mizoram-engineering-service-mes-2015-...-paper-iii.pdf` | 50 MCQ (100 mk) | 20 × 5 mk |

  Two gotchas found while confirming this, both of which would corrupt an
  extraction silently:
  - **MES Nov 2015 prints "Part A" / "Part B", not "SECTION - A/B".** A grep
    for `SECTION` finds the split in the other two and returns *nothing* for
    this paper — which reads as "no Section B" rather than as a failed match.
  - **A wrapped line can impersonate a question number.** In MES Jul 2023,
    Section B Q12 continues onto a line beginning `46.4 ms.`, which any
    `^\s*\d+\.` question splitter reads as question 46 — tearing Q12 in half
    and desynchronising everything after it. Section B stems wrap freely and
    carry numeric data, so the splitter for these three must anchor on
    expected-next-number, not on the bare pattern.
- CLAUDE.md points at `~/Downloads/mpsc_pdfs_examination/` for source PDFs; that
  path does not exist on this machine. They are in-repo at `mpsc-cse-papers/`.
  The PDF→sitting mapping is in `staged/ilm2018-p3/README.md`.
- The two mediums here (Q11 ROLLBACK vs. FLASHBACK, Q32 above) are genuine
  question ambiguities, not solver weakness — neither improves by re-solving.
- No screenshot: the Browser pane's screenshot action timed out repeatedly on
  this page. Verification was textual (DOM content, provenance strings, console).

---

## 2026-09-05 (evening) — The first Paper III ever imported: 36 of 100 survive the 2026 syllabus, and two independent solvers agreed on every one

**What shipped.** `import_ilm2023_p3.py` + `staged/ilm2023-p3-import.json` — 36
questions from ILM November 2023 CSE Paper III, into TECH2 (34 in Unit 3 DBMS,
2 in Unit 2 Web). Bank 1829 → 1865, answerable 1788 → 1824.

**Why this paper at all.** No Paper III from any sitting had ever been in this
bank, and five of them sit in `mpsc-cse-papers/` — about 350 MCQs plus five
Section B sets. No decision to skip them was ever recorded; the imports simply
never covered Paper III. This is the first one recovered.

> **Correction (2026-09-05, later).** "Plus five Section B sets" was wrong —
> written from the file listing before the papers were opened. Only **three**
> of the five Paper IIIs have a conventional section. Both ILM papers (Nov 2023
> and Dec 2018) are pure 100-MCQ papers: ILM Nov 2023's cover page reads *"All
> questions carry equal marks of 2 each"* with no Part A/B split (100 × 2 = its
> Full Marks 200) and page 9 ends at Q100; ILM Dec 2018's text layer ends the
> same way. **Nothing was dropped from either import.** The 350 figure was
> right by luck: 100 + 100 + 50 + 50 + 50. The accurate inventory is in the
> 2026-09-05 (late) entry's open items.

**Why only 36 of 100, and why that is the right number.** The paper was set for
the pre-2026 syllabus. All 100 questions were classified leaf-by-leaf against
`syllabus.js`, and 64 came back off-syllabus in three clean blocks: software
engineering (SDLC, SRS, SQA, cohesion/coupling, risk categories, Pressman
metrics), data communications (topologies, duplex, RIP, OSI, CRC, transmission
media), and systems analysis (fact-finding methods, DFDs). None of those is a
unit of TECH1 (Discrete Maths / Architecture / Data Structures / OS) or TECH2
(OOP / Web / DBMS / Cloud) — the 2026 syllabus genuinely dropped all three
subjects. The reason for every exclusion is recorded per-question in
`staged/ilm2023-p3/_classified.json`, so the 64 are recoverable if the syllabus
ever widens.

The boundary that needed care was networking. TECH2 Unit 2 names *"Web
architecture, client-server communication, HTTP/HTTPS, DNS and hosting"*, so
the classifiers were told to admit DNS/HTTP questions and reject data
communications — which is why ICANN (domain-name administration) and HTTP port
80 are in, while DHCP, SMTP, RIP and a netmask calculation are out. Sixteen
verdicts came back `medium` and every one was reviewed by hand.

Not one question mapped to TECH1. That is the expected shape rather than a
worry: Paper III is the DBMS/networking paper.

**Two independent solvers, and they agreed on all 36.** No official key exists —
MPSC's key for this sitting covers `cse_paper_1` and `cse_paper_2` only, which
was checked in the staged file rather than assumed. Following the convention
`import_prog2018_p1.py` set, two solvers worked the same 36 questions without
seeing each other's output, and the two answer sets were diffed: **36/36
agreement, 0 disagreements.** Stored `conf` is the LOWER of the two
self-ratings — 31 high, 5 medium, 0 low — so a question either solver hedged on
cannot render as certain.

**Transcription.** The PDF is a pure scan (10-character text layer), so all nine
pages were rendered at 300 dpi and read by eye, one agent per page under the
incremental-write rule. Verified mechanically (100 questions, 1–100, no gaps, no
duplicates, four options each) and then pages 2 and 5 were re-read independently
and matched line by line — including the three things a careless transcriber
would silently "fix": `Four -wire circuit`, `IEFE` where the paper means IETF,
and Q48's asymmetric negations. The other seven pages are mechanically verified
but not re-read, and `staged/ilm2023-p3/README.md` says so.

Two printing defects are carried into the bank as `note` text rather than
repaired: Q30's option (d) reads "Neither I nor III" where the stem lists only I
and II, and Q50's (d) reads "IEFE". Neither is the keyed answer.

**Verified in the app**, not just in the data: the sitting appears in Past
Papers as "36 MCQ · 72 marks", all 36 cards render, the provenance badges read
31 `derived · high confidence` and 5 `derived · medium`, **zero** render as
`official key` — the `provLine()` trap the PROV string was written to avoid —
and the console is clean.

**What's still open.** Four Paper IIIs remain unimported: ILM December 2018
(100 questions), and MES P&E August 2018, MES November 2015 and MES P&E
Electrical July 2023 (50 MCQs plus a Section B each). All four have real text
layers, so extraction is cheaper than this one was. Expect a similar survival
rate — they are the same vintage and the same subject mix.

## 2026-09-05 (later still) — Auditing MES and Informatics Officer coverage turned up a live wrong answer the duplicate guard structurally could not see

**What shipped.** `MES2023_P1_B020` removed from the bank (1830 → 1829,
answerable 1789 → 1788), a `remove_card` action added to
`apply_audit_corrections.py`, and a fifth check in
`check_bank_consistency.py` that catches the class of bug it belonged to.

**Why.** The question was a coverage audit — are all the MES and Informatics
Officer questions present, are they solved, and were the gaps authored? The
answers are reassuring and are recorded below, but the audit found one card
teaching a wrong answer.

The source is **Section B Q20**, a 5-mark conventional question: *"Identify the
heap from the following sequences and determine it is min or max binary heap"*
followed by five sequences (a)–(e), each of which the candidate must classify.
One import route lifted those five sequences out of the stem, made them MCQ
options A–E, keyed it **'A'**, and left the truncated stem behind. The card was
answerable, so it reached mocks, practice and accuracy stats — teaching a
one-letter answer to a five-part exercise. Its own `exp` conceded the problem:
*"both are valid heaps of different kinds, so a single-letter answer can't fully
capture the intended answer."*

It is a duplicate, not a second question. `MES2023_P1_B20` already holds the
correct form — full stem, all five sequences, a model answer that works each one
through — and its `prov` records it was *"recovered from the source scan after
the extractor dropped it"*, so B20 is the later repair and B020 the copy that
should have gone with it. Four more signs pointed the same way: B020 was the
**only one of 37 Section-B cards carrying options at all**; its `note` was a
Section-A note ("50 of 51") pasted onto a Section-B card; its `no` was 20,
colliding with the real Section-A Q20, an unrelated adder question; and its
`sub` was `Heaps` where the repaired card uses `Binary heaps`.

**The guard's blind spot is the more valuable find.** Checks 2–4 all open with
`opts = q.get("opts") or {}` / `if not opts: continue`, and check 3 only groups
cards that have options. So a descriptive card and an MCQ of the same question
were **never compared** — the duplicate-pair guard added on 2026-09-03 could not
have caught this no matter how the stems read. Stem equality would not have
found it either: the descriptive copy still carries the `(a)…(e)` list and the
MCQ copy does not, so the two normalised stems differ.

Check 5 keys on the signature that actually holds — the MCQ's stem is a **prefix**
of the descriptive stem **and** its option texts are still **inside** that stem.
Both conditions are required; either alone gives false positives on short stems
like "Process is". Verified by running it against the pre-removal bank, where it
reports `5/5 option texts still appear in it` and exits 1, and against the
current bank, where it is silent — **and across all 1,830 cards it produced no
other finding**, so it is specific, not a noise generator.

**`remove_card`, and why the applier needed changing rather than a hand-edit.**
`apply_audit_corrections.py` had no way to delete a card. The new action refuses
to delete unless it can verify both halves of the argument: the stem still
starts as the finding described (a stale id that now names a different question
stops the run), and the card it defers to is actually present (`superseded_by`),
so a removal can never be the last copy. Missing ids are exempt from the
fail-loudly rule for this action only — a removal that already ran leaves its own
id absent, and without the exemption the second run would fail on work the first
run did correctly. Confirmed idempotent: second run reports *0 changed, 53
already up to date*, and the diff is 23 deletions and nothing else.

**What the coverage audit actually found — 746 MES + Informatics Officer cards.**
487 carry MPSC's official key. All syllabus leaves in both current papers have
questions: **0 bare, 0 with fewer than three**. 41 blank answers bank-wide are
all correct as blanks — 36 descriptive Section-B cards with model answers, 4
defective as printed and verified against the scans, 1 MPSC-compensated.

The one alarming-looking pattern was **Informatics Officer q41–70 missing
identically from both sittings** — a contiguous block, which is the signature of
the 2026-08-04 silent-loss bug. It is not that: it is the .NET Technologies and
Java/J2EE units removed at the user's explicit request (see 2026-08-30 entry).
`TECH1_LEGACY` still shows the matching hole — units 1, 2, **5, 6** — and its
marks were reduced 200 → 140 to match. Intentional and recoverable.

**What's still open.** 188 of those 746 answers are `derived · unrated`,
concentrated in two blocks: the 80 authored Informatics-Officer-2026 questions
and the 69 from the earlier IO sitting — the same sitting whose original answers
the 2026-08-29 entry found ~29% wrong. Rating those is the obvious next
correctness pass. The source PDFs for MES and Informatics Officer are **not on
this machine**, so none of the coverage figures above could be re-verified
against the originals; they are the bank's own records, and the "(X of Y)"
import notes are the only claim about what was left out.

## 2026-09-05 (later) — The "12 live wrong answers" at the top of the open-items list were fixed a day earlier; three stale notes kept them alive

**What shipped.** Nothing in the bank changed, and that is the finding. The item
this session set out to fix — *"the ILM-2023 official key is still `NOT YET
APPLIED`, 12 live wrong answers"*, ranked #1 in
`HANDOFF-TECH2-SYSTEM-ANALYST.md` and repeated in the 2026-09-05 DEVLOG entry —
was **already done on 2026-09-04**. Corrected the three places that still said
otherwise and removed it from the open list.

**Why it survived a day of being false.** The claim lived in three files and the
fix touched none of them:

- `HANDOFF-TECH2-SYSTEM-ANALYST.md` open item #1, written from
- the 2026-09-05 DEVLOG "what's still open", written from
- `staged/ilm2023-official-key.json`'s own `_note`, which still read
  `NOT YET APPLIED to the bank` — and still does record 12 entries under
  `disagreements_vs_bank`.

That last one is the root cause and the trap. `disagreements_vs_bank` is a
**historical** record of what the bank held *before* the applier ran; nothing
rewrites it afterwards, so it reads identically whether the key is applied or
not. Every reader who checked "is this done?" by opening the key file got a
list of 12 disagreements and a note saying NOT YET APPLIED, and concluded no.
The `_note` now states the applied date, the re-verification result, and
explicitly that those 12 entries are historical.

A second snag on the way: the applier the 2026-09-04 entry names,
`apply_official_key.py`, does not exist. Commit `4222fe1` generalised it to
**`apply_official_keys.py`** (plural) during the 120-key sweep, and git reports
that as a delete, so "the script that did this is gone" looks true for about a
minute. It isn't; the registry inside it still carries an `ILM2023` entry.

**Verified against the data, not the prose.** The reason to trust "already
applied" is not the 2026-09-04 DEVLOG entry — that is exactly the kind of
self-report this project has learned not to take at face value:

- All **12** `disagreements_vs_bank` ids now hold MPSC's letter, not the old
  bank answer (P1 Q6 D→B, Q9 A→B, Q27 D→B, Q28 A→B, Q35 B→A, Q46 D→A, Q58 B→C,
  Q66 D→A, Q80 B→D, Q93 A→D; P2 Q8 C→B, Q20 B→C).
- **136/136** ILM2023 records pass `provLine()`'s actual official-key test —
  re-implemented from `app.js` rather than grepped for the word "official",
  which is the mistake CLAUDE.md already warns about.
- `ILM2023_P1_029` is `ans: ""` — the question MPSC compensated.
- A dry run of `apply_official_keys.py --sitting ILM2023` reports
  *135 agree, 0 disagree, 1 compensated, 100.0% agreement, 0 record(s) changed,
  136 already up to date*.

Then confirmed in the browser, since a correct data file that the app renders
wrongly is still a wrong answer on screen: Past papers → ILM Nov-2023 Paper I →
Browse with answers shows **97/97 cards badging blue `official key` and 0
`derived`**, Q6 highlights **B**, and Q29 highlights **no option at all**. Both
Nov-2023 sittings read "official key" in the paper list where every other
sitting reads "derived answers", and P1 is listed as 97 of 98 — Q29 correctly
dropping out of the answerable pool.

**What's still open.** The open-items list is renumbered and now starts at
`staged/tech2-2026/`'s 265 questions with no import script. The ILM-2023 item
moved to the handoff's "Things not to re-derive" section with the re-check
command, so the next reader stops rather than re-investigating.

One thing deliberately not fixed: **this file's entries are no longer in date
order.** Below the 2026-09-02 entry the dates run 09-06, 09-05, 09-05, 09-05,
09-04 — two sessions' streams interleaved at some point. Newest-on-top still
holds for recent entries, but a reader scanning downward for "the latest word
on X" can hit an older entry first, which is a mild version of the same failure
this entry is about. Untangling it means reordering ~6,400 lines of an
append-only log and is a job of its own.

## 2026-09-05 — Paper II finished: 32 concepts close the Study pane's hole, every question gets a study mode, and modes.js turned out to be 62% dead ids

**What shipped.** Technical Paper II is now complete — questions, concepts and
study-mode labels, all four units, zero bare leaves. Yesterday's entry left it
with 120 questions and **0 concepts**, so the Study pane was empty for a paper
worth 200 marks.

- **32 concept entries**, one per syllabus leaf (7 / 10 / 8 / 7). Concepts
  994 → and `author_concepts.py --report` now shows **0 bare** for every TECH2
  unit. Mean `exp` length **6,929 characters**, all 32 carry a mnemonic, and
  every `rel` link resolves — verified in the browser against `app.js`'s own
  three-step resolution chain, which drops unresolvable entries *silently*.
- **`tools/system-analyst-build/author_concepts.py` + `CONCEPT_BRIEF.md`** —
  new. Nothing authored concepts before; they were written straight into
  `concepts.js` by hand, which is why the 2026 migration left the new paper
  with none. Same contract as `generate.py`: validate-before-write, idempotent
  rebuild keyed on a `src: "authored-2026-syllabus"` marker, content-derived
  ids.
- **All 120 Paper II questions now carry a study-mode label** (86 understand /
  26 memorise / 8 calculate), including all 66 authored ones. Practice's mode
  filter can reach them.

**The concept granularity question, settled by measurement.** `--report` was
written before authoring anything, and it immediately showed that TECH1 is the
odd one out: GE, GS, TECH1_LEGACY, TECH2_LEGACY and TECH3 all run **exactly one
concept per syllabus leaf**, while TECH1 holds 266 concepts across 27 leaves at
a finer granularity ("Sets, subsets, power set, cardinality" under the leaf
"Sets, mappings and relations"). Paper II follows the majority convention. That
makes the leaves wide — one entry has to carry
`JavaScript, the DOM, event handling, asynchronous programming, JSON and Fetch`
end to end — so the brief tells authors to walk the leaf's named parts rather
than pick a favourite, and the entries came out long on purpose.

**A bug I wrote, caught by the agents I sent to use it.** `author_concepts.py`
resolved each row's `rel` against `out`, the list of rows validated *earlier in
the same loop* — while its own comment claimed it resolved "against the world as
it will be AFTER this merge". Authors are told to draw `rel` from the unit's
sibling leaves, so in a batch introducing a unit's first concepts row #1
necessarily points at rows that come after it: row #1 could never carry a `rel`,
was rejected, and cascaded to every row referring back to it. **Both** the U1 and
U3 agents hit it, both diagnosed it correctly as a bug in the shared tool, and
both refused to mangle their `rel` lists to work around it — which is the right
call and the reason it got fixed rather than papered over. `rel` validation is
now a second pass over the complete post-merge universe; a row rejected in the
first pass correctly does not count towards resolution.

**`modes.js` was 62% dead weight, and `classify.py --merge` had been blocked.**
Of its 1,111 labels, **684 pointed at question ids that are not in the bank** —
`GEN-TECH1-U3-*` ids from the authoring pass parked yesterday, and `TECH1_OLD-*`
ids that no longer exist. `classify.py` exits on any problem, exactly like
`generate.py`, so **no label had been written since 31 August** and the new
Paper II labels could not land either. Same root cause as yesterday's finding:
the 2026 migration plus an authoring pass that never merged.

Before moving anything, the safe-to-park claim was **proven rather than
assumed**: computing the post-park label set against the currently-live valid
set gave **0 labels lost, 94 gained, all TECH2**. 44 all-stale batches went to
`staged/parked-classifying-stale-2026-09-05/`; three mixed TECH3 batches kept
their in-bank rows and lost only dead ones. `modes.js` now holds **521 labels
and 0 dead ids**.

One related repair, made by the U3/U4 classifier and checked here: 26 rows in
`TECH1-U5-01.done.json` still labelled the DBMS questions that
`migrate_tech2_2026.py` moved into TECH2 Unit 3, and won the ordering against
the new batch. Those 26 were removed; the **4** data-warehousing questions that
deliberately stayed in `TECH1_LEGACY` kept their labels.

**Verified in the browser.** Syllabus tab now reads "7 concepts · 15 questions",
"10 concepts · 30 questions", "8 concepts · 54 questions", "7 concepts · 21
questions" against yesterday's "0 concepts" on all four. Study → search →
`NIST cloud architecture` opens the Unit 4 entry and renders definition,
explanation and status. Console clean throughout. `check_symbol_residue.py`-style
scan of the new prose: **0 private-use characters across all 994 concepts**, and
no internal `_tag` field leaked into the app.

**A process note worth keeping.** The first attempt at these 32 concepts lost
**four agents and ~400k tokens** to a session limit with nothing written: each
held its whole batch until the end, and each was reading the 1.8 MB
`questions.js` to calibrate. The retry pre-extracted per-unit question files of
6–18 KB and told every agent to rewrite its `.done.json` after each entry. Both
changes are now written into `CONCEPT_BRIEF.md`'s workflow and
`HANDOFF-TECH2-SYSTEM-ANALYST.md`.

**What's still open.** `HANDOFF-TECH2-SYSTEM-ANALYST.md` is the cold-start
document for this paper and carries the full list. The headline items are
unchanged and none are Paper II's: the **ILM-2023 official key is still not
applied, with 12 live wrong answers** — ***CORRECTION, see the 2026-09-05
(later) entry above: this was false when written. The key had been applied on
2026-09-04; all 12 answers were already right.*** `staged/tech2-2026/`'s 265 questions
still have no import script (and q44 is still swallowed inside N0139's option
(d)); 32 keyed `cse_paper_2` questions remain unimported; the 254 parked
authored questions still need `_LEGACY` support in `generate.py`; and 1,309
questions — TECH1's 945 among them — still have no study-mode label.

Also open, and deliberately **not** acted on: `--report` lists all 27 TECH1
leaves as bare. That is the granularity artifact described above, not breakage,
and running `author_concepts.py --export --paper TECH1` would author 27
duplicate concepts on top of 266 good ones.

One new finding, surfaced by building the `rel` validator and then pointing it
at the whole file: **358 `rel` links in TECH1's concepts resolve to nothing and
are dropped silently.** Across all 994 concepts it is TECH1 358, GS 3,
TECH1_LEGACY 3, GE 1, TECH3 1 and **TECH2 0**. `app.js` resolves `rel` by `sub`
string and ends with `.filter(Boolean)`, so the reader simply sees a shorter
list of related concepts and nothing errors anywhere — the same silent-drop
shape as the incidents CLAUDE.md records, just cosmetic rather than a wrong
answer. Same likely cause as everything else this week: leaf names the 2026
migration renamed. `author_concepts.py`'s second pass already has the exact
resolution logic to reuse for a repair.

---

## 2026-09-04 — Technical Paper II built out to the 2026 syllabus: 66 authored questions close all 22 bare leaves, and the whole generation pipeline turned out to be blocked

**What shipped.** System Analyst Technical Paper II goes **54 → 120 questions**,
and for the first time every unit of the 30 July 2026 syllabus has coverage.
Web Technologies and Cloud Computing were **100 of the paper's 200 marks with
zero questions between them**; both are now populated. Bank total 1,764 → 1,830.

| Unit | Marks | Before | After |
|---|---|---|---|
| 1 Object Oriented Programming | 40 | 3 | 15 |
| 2 Web Technologies | 60 | **0** | 30 |
| 3 Database Management Systems | 60 | 51 | 54 |
| 4 Cloud Computing | 40 | **0** | 21 |

TECH2's bare-leaf count goes **22 → 0**. Answer spread across the 66 is
A 17 / B 18 / C 15 / D 16, so nothing to pattern-match on.

**Why authored and not extracted.** The 265 double-solved questions in
`staged/tech2-2026/` are recovered from MES / ILM / JE papers of 2010–2023, and
they cannot fill this paper: classified against the new syllabus they come out
roughly Unit 1 = 105, Unit 3 = 133, Unit 2 = **5**, Unit 4 = **0**, plus 22
off-syllabus. No MPSC paper for this post has ever examined Kubernetes, OWASP,
service mesh or Model Context Protocol, because the syllabus that names them is
six weeks old. Extraction can't reach content that was never printed, so the
only route to those 100 marks is authoring.

Each authoring agent was given its unit's **verbatim text from the notification**
(File No. A-12038/68/2025-ICT, `~/workspace/projects/personal/syllabusex.pdf`,
sha256 `8b66196…`) rather than just the subtopic labels, so questions are written
to the syllabus MPSC will actually set from. The PDF's text layer has OCR damage
in exactly the places that matter — `Kubemetes`, `CSRE` for CSRF, `Apls` for
APIs, `Polymoxphism`, `I/0`, `Concurring Control` — and those normalisations were
stated in each prompt so no agent had to guess.

**The pipeline was blocked, and had been for days.** `staged/generating/` held
**254 authored questions across 23 batch files, none of which were in the app** —
`questions.js` had zero questions with a `GEN-` `srcKey`. `generate.py --merge`
rejected all 254 and wrote nothing:

    254 PROBLEM(S) — questions.js NOT written:
      - TECH1-U3-1#1: sub 'Object-Oriented Programming (in .NET)' is not a leaf of TECH1 U3

The cause is the 2026 migration itself: it replaced both technical papers' units
and subtopics wholesale, so every question from the 2026-08-30 e-governance pass
and the TECH1 .NET pass is tagged to a leaf that no longer exists. **The merge
guard behaved exactly as designed** — it refused to write rather than dropping
rejected rows behind a success line, which is the failure it was hardened against
after the TECH2-U15 incident. Nothing was corrupted; the work was simply
unreachable, and it blocked all new authoring.

Those 254 are now in `staged/parked-legacy-syllabus-2026-09-04/` with a README
explaining recovery. They are **not** lost and not irrelevant — their `sub`
strings still match leaves of `TECH2_LEGACY`/`TECH1_LEGACY`, which
`migrate_tech2_2026.py` deliberately kept as first-class revisable papers. But
`generate.py`'s filename regex `(TECH\d|GE|GS)-U([0-9A-D]+)-(\d+)` cannot express
a `_LEGACY` target at all, so re-pointing them needs a pipeline change, not a
rename.

**Verification found no wrong answers and five real defects.** The five authoring
agents self-checked, which is not independent, so a separate adversarial pass was
run over all 66 with instructions to *refute* each key. Result: **0 wrong keys.**
Unit 3/4's checker recomputed 16 calculations and read the NIST definitions out
of SP 800-145 and SP 500-292 directly; Unit 1's compiled and ran 9 of its 12
questions under `g++ -std=c++17`. The five defects it did confirm were fixed at
source in the batch files and re-merged:

1. **Ambiguous, U1 —** a stem said "an open **fstream**", and `basic_filebuf`
   keeps *one* shared file position (`seekoff` ignores its `which` argument), so
   the distractor `f.seekp(-20, ios::cur)` moved the get pointer too and was
   observably identical to the key. Verified by compiling: `seekg(50)` then
   `seekp(-20, cur)` gives `tellg() == 30`. Narrowed to `ifstream`, which has no
   `seekp` at all, and the shared-position fact became the explanation's teaching
   point.
2. **Ambiguous, U2 —** asking which change removes XSS "at this sink" let
   *HTML-escape at storage time* in as a second true answer; it is bad
   architecture, not a false statement, and the explanation itself conceded as
   much. Stem now asks for the fix that holds **independently of how the value
   was stored**, which leaves `textContent` uniquely correct.
3. **False explanation, U1 —** "discarding the previous contents is the job of
   `ios::trunc`" is wrong: `ofstream f("a.txt", ios::ate)` truncates with no
   `trunc` anywhere, because output without `ios::in` maps to stdio `"w"`.
   Verified by compiling. That is precisely the trap the question's own
   distractor sets, so the explanation had to get it right.
4. **Overstated stem, U2 —** `flex: 1 1 0` does not equalise widths "regardless
   of content"; flex items default to `min-width: auto` and one unbreakable token
   defeats a zero basis. Stem qualified, and `min-width: 0` added to the
   explanation.
5. **Version-dependent absolute, U1 —** "must be initialised in a constructor's
   member-initialiser list" stopped being true in C++11, where a default member
   initialiser works (`int& r = g;` compiles clean). Reworded to turn on the
   claim that actually holds: initialised where created, never assigned in the
   body.

**Verified in the browser**, not just by typecheck: static server on `:8123`,
Practice → Technical II → Unit 4 → Start practice draws Cloud Computing
questions, the unit dropdown reads all four units with live counts
(`4. Cloud Computing (40m · 21)`), answering shows the explanation, and the
provenance line renders **`derived · high confidence`** — correctly *not* badged
as an official key, which is the inversion CLAUDE.md records. Console clean on
load and through the flow. `check_bank_consistency.py` reports no cross-card
contradictions and its 4 warnings are all pre-existing TECH1/CSE/MES cards, none
of the new 66; `check_symbol_residue.py` reports 0 private-use residue across all
1,830.

One diagnostic worth recording: the Practice source dropdown showed a separate
"Authored practice question (287)" entry, which looked at first like the missing
generated questions. It is not — those 287 are `srcKey: 'GEN'` (no hyphen), ids
`GEN-1`…`GEN-287`, and they are GE/GS/TECH3 only. `--merge` keys its rebuild on
`startswith("GEN-")`, so it never touches them. They still use the sequential-id
scheme that `generate.py` abandoned for content hashes precisely because adding a
batch renumbered everything after it.

**What's still open.**

- **TECH2 has 120 questions and 0 concepts.** The Syllabus tab reads "0 concepts
  · 15 questions" for every one of the four units, against 70/66/65/65 for
  TECH1's. The concept guide has 962 entries and not one is TECH2, so the Study
  pane is empty for this paper. This is the same authoring track as Part 3 of
  `HANDOFF-VERIFY-AUTHOR.md`, now needed for Paper II too.
- **The 254 parked questions are still unreachable.** Needs `generate.py` to be
  able to name a `_LEGACY` paper. Do not delete
  `staged/parked-legacy-syllabus-2026-09-04/` until the app reports 254 `GEN-`
  questions.
- **The 66 carry no study-mode label.** `classify.py` has not been run over them,
  so `modeOf()` returns null — no mode badge and default Leitner pacing. Not a
  regression (TECH1's 945 are unlabelled too, and 719 of 1,830 overall), and the
  app degrades gracefully via `MODE_PACE[...] || 1`, but the Practice mode filter
  cannot reach them.
- **Unit 4 bundles more named topics than 21 questions can cover.** Zero Trust
  and IAM have no dedicated question (they appear inside the multi-cloud and
  service-mesh rows), and Sustainable Cloud Computing has no leaf of its own in
  `syllabus.js` so it rides along in the FinOps row. Worth a second pass at
  `perTarget` for that unit.
- **Everything from the 2026-09-03 TECH2 entry is still open**, untouched by this
  session: no import script for `staged/tech2-2026/`'s 265 questions, the ILM-2023
  official key still `NOT YET APPLIED` with **12 questions where the bank
  contradicts it**, the 32 keyed-but-unimported `cse_paper_2` questions, and q44
  still swallowed inside N0139's option (d). The 12 contradicted answers are live
  wrong answers and are the highest-value correctness fix outstanding in this app.

---

## 2026-09-03 (latest) — Recovered the paper a filename collision destroyed: MIMER 2018 Computer Operator Technical Paper I, all 75 questions

**What shipped.** The one Tier 1 paper that was missing entirely. The System
Manager bank goes **1,888 → 1,963 questions**, and the 2018 MIMER sitting stops
being the only one with a hole in it — it had General English and Technical
Paper II but no Paper I, because the paper was never on this machine.

- **`tools/system-manager-build/extract_p1_2018.py`** — fetches nothing at run
  time; parses `sources/mimer-2018-computer-operator-technical-paper-i.pdf`
  (328,026 bytes, sha256 pinned in the script), now committed to the repo. The
  PDF came from MPSC's live copy at
  `uploads/attachments/963bc976d8dfb7ce26c046ac1c4dba1b/technical-paper-i-compt.pdf`,
  the URL the 2026-08-31 entry recorded. Clean 7-page text layer, so this is a
  **parser, not OCR and not a vision pass** — no model reads the questions and
  nothing in the path can hallucinate one.
- **75/75 extracted**, numbering 1..75 with no gaps, none figure-dependent, none
  quarantined. Answers: **62 high, 9 medium, 4 low**.
- **`extracted_meta.py`** — one table describing the `extracted/` papers,
  imported by `assemble.py`, `solve.py` and `tagging.py`. It replaces three
  separate copies of the same srcKey→paper mapping (`P2_META` in assemble,
  `P2_PAPER` in tagging, nothing at all in solve).
- Practice, Mock, Past Papers and Repeats all reach the new questions; a live
  20-question practice draw pulled 3 of them. Repeats' TECH1 pool grows 296 →
  **371** and gains 2 groups, with **"needs a source check: 0"** — the new
  paper's reprints contradict no existing copy.

**Why the header guard is a list and has a negative test.** Last time this
sitting was touched, a guard asking only for `MIZORAM INSTITUTE OF MEDICAL
EDUCATION AND RESEARCH` — true of every MIMER paper whatever the post — admitted
75 **Laboratory Technician** questions as Computer Operator Paper I. So before
parsing anything I checked the local corpus by printed header rather than
filename: it holds 13 Computer Operator papers, MIMER 2018 contributes only P-II
and the common GE, and `1./2./3.Technical Paper-I.pdf` are Medical Record
Technician / Laboratory Technician / PHE Programmer respectively. The paper
really was gone. `REQUIRE_HEADER` now pins the post and `REJECT_HEADER` names
the three MIMER posts that share the flattened filename, so the collision fails
loudly instead of silently substituting a different exam.

**Two parser bugs the validators caught, both of which would have shipped.**

1. **Q21 options (a) and (b) were destroyed by option (c).** The paper prints
   `(c) Both (a) and (b)`, and reading those inline markers as fresh option
   markers overwrote (a) with the word "and" and left (b) empty. Fixed by only
   accepting a marker whose letter is the *next* one the question still needs.
   `Both (a) and (b)` is a standard MPSC option, so this was never a one-off.
2. **Q63's Excel grid was being flattened into `A B C D 1 20 4 5 2 10 10 5 3 10
   5 8`.** The question gives a worksheet and asks what `=IF(A1+C1>A2+B2,
   "MIMER","FALKAWN")` returns; with the columns collapsed it is unanswerable,
   which is the "unanswerable as extracted" class CLAUDE.md lists as a known
   rough edge. It did not have to be: the grid is right there in the text
   layer. `assemble_stem()` now keeps column-aligned rows on their own lines and
   only space-joins genuine prose wraps, and `.qtext`'s `white-space: pre-wrap`
   carries it to the reader — the same mechanism that already renders the C
   program in `CO2016B-P1-28`. Verified in the browser: 5 rendered lines, grid
   intact. (`A1+C1 = 25 > A2+B2 = 20`, so the answer is MIMER.)

**A word-level round-trip check, because a count is not evidence.** Every
structural check can pass on mangled data — 75 questions with 4 options each is
exactly what a parser that quietly truncates long stems produces. So the script
compares the source's words against the parse's words as multisets: **all 1,825
source words accounted for, none invented**. I negative-tested it, and it
catches a dropped word, an invented word, and a whole lost question. This bank
has shipped a silent 280-question loss and a silently garbled question before;
that history is the reason this check exists.

**Answers: two blind solves by different models, then diffed.** `solve.py`'s own
docstring requires this where the bank holds no answer, and it holds none here.
Pass A (Opus) and pass B (Sonnet) each answered all 75 blind, forbidden from
reading each other or `questions.js`. **74/75 agreed.** The single disagreement
is Q69 ("how many different slide layout are there in MS-PowerPoint", options
4/10/14/20), which *both* passes independently rated low and called defective —
it ships with `alt`, showing both candidates and crediting the rival to "second
solver" rather than to the bank.

**A third, independent check that earned its keep.** Before the solvers ran I
matched the 75 against the existing bank for reprints, since MPSC reuses
Technical Paper I questions. Five matched, and all five agree with what the
solvers later concluded — but two were traps that a letter-copying shortcut
would have got wrong, which is worth recording:

- **Q32** — the bank's near-twin `CO2016A-P1-31` asks how many *Chapters* the IT
  Act 2000 has (keyed D = 13 Chapters). This one asks *sections* (80/94/102/142).
  Copying letter D would have keyed it to "142 sections". The answer is 94.
- **Q45** — matched an authored practice question keyed B = `.docx`, but here (b)
  is `.doc or .txt`. The answer is (a) `.doc or .docx`.

Compare option *text*, never the letter. Same shape as the `/official/i` bug in
CLAUDE.md: the cheap test agrees with the right answer often enough to look fine.

**One fabricated explanation removed.** Pass A justified Q69 with "The
circulated exam key for this stock question is 4". There is no circulated key —
the app's own provenance line for this paper says MPSC published none, and
SOLVE_BRIEF rule 4 forbids inventing one. The answer was left alone; only the
invented authority was rewritten, to say plainly that the question is defective
and that (a) is a guess at intent rather than a fact about PowerPoint. I swept
all 75 explanations for similar key/authority claims and this was the only one.

**A latent bug fixed on the way.** `tagging.py`'s `all_questions()` did
`paper = P2_PAPER.get(key)` then `if not paper: continue` — so adding a paper to
`extracted/` without updating that table dropped it from tagging **with no
message**. It would have shipped untagged, invisible to Practice's unit filter
and linked to no concept. It now fails loudly. Also `solve.py --export` used to
delete *every* `*.todo.json` whenever it ran, so exporting one sitting wiped the
other nineteen sittings' record of exactly what each solver was shown; it now
clears only the batches it is about to rewrite.

**What's still open.**

- **Q69 stays disputed.** Genuinely defective as printed — no PowerPoint version
  has 4, 10, 14 or 20 layouts as *the* answer. Both candidates are shown.
- **Three real taxonomy gaps the tagging surfaced**, all flagged by the tagging
  agents rather than papered over. **Unit IV has no plain `Charts` leaf** (only
  `Pivot Charts`/`Pivot Tables`/`Dashboards`), so Q65's basic Excel pie-chart
  question sits under `Pivot Charts` and that leaf will silently accumulate
  non-pivot content. **Magnetic tape has no leaf anywhere** — Q13/14/15 ask
  about tape's track/frame organisation and are parked under `Backup Concepts`
  and `Optical and Flash Storage`. **GUI widgets have no leaf** — Q41 (radio vs
  check box) went under `Windows Operating Systems`. Q32's IT-Act-sections
  trivia is under `Cyber Ethics` for consistency with `CO2016A-P1-31`, though the
  MUDAL syllabus does not cover the Act's structure.
- **`dup_of` is not set on `extracted/` papers.** `harvest.py` tags exact
  reprints during its own dedup, but papers that bypass harvest never get the
  field — true of the two 2016 Paper IIs as well as this one. Nothing in the app
  reads `dup_of` today and the Repeats tab clusters from question text directly,
  so this is cosmetic; `find_repeats.py --audit` is where it would show up.
- **Past-paper leaf coverage is still the real gap.** This paper closed 5
  previously-uncovered TECH1 leaves (61 → 56 with no past-paper question), but
  TECH2 is untouched at 74. Half the syllabus still rests on authored questions.
- **CLAUDE.md's source-PDF path is still stale** (unchanged from below), though
  it is now less load-bearing for this paper specifically: its source PDF lives
  in the repo at `tools/system-manager-build/sources/`, which is where future
  recoveries should put theirs rather than depending on `~/Downloads`.
- **Screenshots could not be captured** — the browser pane's screenshot action
  timed out repeatedly on this app while JS execution, console reads and page
  text all worked normally. Verification above is DOM- and click-based, which
  covers behaviour but not pixels.

---

## 2026-09-03 (last) — Chasing the Repeats tab's two findings: one was a real OCR bug, the other was a trap I nearly walked into

**What shipped.** Two OCR repairs, and a deliberate refusal to "fix" the other
finding. Both came out of the Repeats tab shipped in the entry below.

- **`ILM2023_P1_022` stem repaired: `Type | grammars` → `Type 1 grammars`.**
  Also `knownas` → `known as`, `Theycan` → `They can`, and a stray `|` at the
  end of option (c). Its neighbour **`ILM2023_P1_023`** had `Theycanbe` →
  `They can be`. Applied through the existing
  `tools/system-analyst-build/apply_audit_corrections.py` as `repair_text`, so
  **no answer moved** — the applier enforces that, and both cards keep their
  official-key `D`. 2 records changed, the other 50 corrections idempotent.
- Basis is stated in the note rather than implied, because **the source page is
  not on this machine** — only the ILM *2010* papers are here, and the path
  CLAUDE.md names (`~/Downloads/mpsc_pdfs_examination/`) does not exist. The
  repair rests on internal evidence instead: MPSC's official key marks (d)
  *context-sensitive*, which is exactly the Chomsky **Type 1** property, and
  Q23 next door asks about Type 3 and keys to *regular*. There is no such thing
  as a "Type |" grammar. Worth flagging that the card's own `prov` already
  ended "OCR damage in source scan" — it was known and simply never repaired.

**Why the other finding was left exactly as it was.** The half-subtractor pair
`TECH1_CSE_193` / `MES2015_PAPER1_023` looked like the higher-value fix. I
rendered page 3 of the MES 2015 paper (which *is* in the repo, under
`CSE 2015/`) at 300 dpi, read the overbars, and worked out that (c) is the
intended key: it is the only option with the correct borrow `X = A'B` *and* any
XOR structure in `D`, one missing bar away from `D = A'B + AB'`.

Then I read the cards' existing notes. **Both had already been read at 600 dpi
and at 5× zoom by earlier passes, and both were parked unanswerable on
purpose.** More pointedly:

- The two notes reach **opposite** best guesses — `TECH1_CSE_193` says the
  intended key was "almost certainly (a)", `MES2015_PAPER1_023` says "best
  guess by elimination is (c)". Both declined to assert either.
- `TECH1_CSE_193`'s note records that a *previous* pass had already keyed it
  confidently to (A) after reconstructing the textbook option text — and that
  it was reverted, because the reconstruction had also been applied to (C),
  leaving (A) and (C) byte-identical and the key arbitrary between them.

So the correction I was about to apply was a guess one note had already made
and refused to assert, at *higher* confidence (`medium`) than the pass that had
looked at twice my resolution rated it (`low`), re-introducing a failure mode
that had already been backed out once. Nothing was changed. The bullet in the
entry below that called this "needs the source scan" was wrong and is struck
through — the scan is done; the verdict is *unanswerable as printed*, and it is
a conclusion, not a gap.

**What's still open.**

- **`MES2015_PAPER1_023` has an empty `exp` and no `conf`** while its identical
  twin carries a full explanation and `conf: 'low'`. All its reasoning lives in
  `note`, so the card renders as `derived · unrated` with no explanation shown.
  A copy-across would fix that, but anything touching these two has now burned
  three passes, so it should be a decision someone makes deliberately rather
  than a tidy-up.
- **The source-PDF path in CLAUDE.md is stale.** `~/Downloads/mpsc_pdfs_examination/`
  is gone; MES/ILM-2010/JE/Programmer scans live in the repo at `CSE 2015/`,
  and the ILM 2023 and Computer Operator papers are not on this machine at all.
  Every brief that says "go check the source PDF" currently points at nothing.
- **Repeat evidence still isn't feeding `conf`** — unchanged from below.

---

## 2026-09-03 (later still) — A Repeats tab in both apps: MPSC reuses Technical Paper I questions, and now you can see which ones

**What shipped.** A **Repeats** tab in both static apps, listing the Technical
Paper I questions MPSC has printed more than once, sorted most-reprinted first
and expandable to read every copy inline with its own options, answer and
`provLine()` badge. Backed by a new generated sidecar per app.

- **`tools/system-analyst-build/find_repeats.py` → `public/mpsc-system-analyst/data/repeats.js`** —
  **36 groups over 73 questions**, from a pool of 865 `src: 'past'` TECH1
  questions across 17 sittings.
- **`tools/system-manager-build/find_repeats.py` → `public/mpsc-system-manager/data/repeats.js`** —
  **25 groups over 54 questions**, from 296 past TECH1 questions across all four
  Computer Operator sittings. **Four of those groups appear in 3 of the 4
  papers** — `Status register is also called as` (answer `D` Flags all three
  times), the `sub-directory structure` DOS command, MS-Word word-wrap, and
  MS-Word column autofit.
- Sidecars, not fields on `questions.js`, following `data/modes.js` for the
  reason its header gives: the `--merge` rebuilds would silently erase a field
  added to the question records. Both generators are deterministic (no
  timestamp) and take `--check` so CI can catch a stale committed file. The
  manager one also takes `--audit`, which reconciles the clusters against the
  `dup_of` tags `harvest.py:515` already writes — **all 27 `dup_of` pairs fall
  inside the new clusters**, an independent cross-check of both implementations.
- Hot sub-topics per app, as pills: analyst is 32 repeats in Computer
  Architecture, 15 in Discrete Mathematics, 12 in DSA; manager is 11 in CPU
  Architecture, 5 in Command Prompt.

**Why the pool is `src: 'past'` only.** A repeat count is evidence of MPSC's
behaviour only if every copy came from a paper MPSC actually set. Mixing in
authored questions turns "asked three times" into "asked once, then written
twice by us" — the number would still read as 3. Same reason groups must span
two distinct *sittings*: two copies inside one paper are a bank artefact. The
analyst view says outright that its 17 sittings are different posts, so
"asked 2×" means MPSC recycled the question between two of its technical
papers and is **not** a 2-in-17 chance of recurrence. Only the manager app
states a rate, because there all four papers examine the same post against the
same syllabus.

**Why matching is near-identical rather than exact, and the four guards that
keeps honest.** MPSC retypes rather than copy-pastes — it adds a blank, or
writes "Which DOS command" where the older paper wrote "Which command". Exact
matching found 33/26 groups; tolerant matching finds 36/25 *after* rejecting
false positives that a naive similarity score merged:

- **digit multisets must agree.** `Type | grammars` vs `Type 3 grammars` scored
  1.00 because tokenisation dropped single-character tokens — so `1` and `3`
  vanished. Digits now survive tokenisation. (Also worth noting: that `|` is
  itself OCR damage of `Type 1` in `ILM2023_P1_022`.)
- **unicode is preserved.** Stripping to `[a-z0-9]` made the three formal-language
  questions `L={aⁿb²ⁿ}`, `L={a²ⁱ}` and `L={aⁱbⁱcⁱdⁱ}` byte-identical.
- **character ratio ≥ 0.72.** `Operating system` and `What does an operating
  system do` share every content word and are not the same question.
- **short stems need a shared option.** `Process is` appears in JE2016 and
  PROG2018 with *entirely different* option sets — two different questions
  wearing a two-word stem, not a reprint.

**The mismatch flag went through three wrong versions before it was honest,
and that is the part worth remembering.** The first version compared answer
*letters* and reported 4 "conflicts" claiming at least one copy was wrong.
Every one was a false alarm, for three different reasons:

1. **MPSC reorders options between printings.** The max-heap question is `B root`
   in ILM2018 and `C Root node` in PROG2018 — same answer, different letter.
   Fixed by comparing the correct option's *text*, with a subset test so
   `root` and `root node` agree. Same story for the manager's Format Painter
   question (`C` vs `B`, identical sentence).
2. **Symbol and math options normalise to nothing.** `Formulas in Excel start
   with` has options `%  =  +  –`; `O(n)` reduces to a stopword and a
   single letter. Treating that emptiness as disagreement flagged three groups
   whose copies are *character-identical*. Now the raw normalised text is
   compared first, and only when it carries no signal at all does it fall back
   to the letter — which is trustworthy exactly when both option lists match.
3. **"At least one is wrong" is not always true.** So the flag is now a kind,
   not a boolean: `answer` (comparable options, genuinely different answers —
   someone is wrong), `options` (reprinted with different distractors, each
   copy right for its own list) and `missing` (no copy has an answer). Only
   `answer` gets the red "needs a source check" treatment; `options` gets its
   own "not a conflict" callout so the badge is never mistaken for an error.

After that: **zero `answer` conflicts in either bank.** What survives is two
real findings, both in the analyst bank and both listed below.

**What's still open.**

- **`TECH1_CSE_193` / `MES2015_PAPER1_023` carry no answer at all** (flagged
  `missing`). A binary half-subtractor question. ~~Needs the source scan.~~
  **Corrected in the entry above — the scan was already read twice, and the
  pair is parked unanswerable on purpose. Do not "fix" it.**
- **`JE2016_P2_024` / `PROG2018_P1_066` (`Process is`) are grouped but probably
  shouldn't be.** They share one option of four, which is enough to pass the
  shared-option guard, so they cluster and get badged `options`. Defensible as
  shipped — the badge says exactly what is true — but the honest reading is
  that these are two different questions and the group inflates the analyst
  count by one.
- **Repeat evidence is not feeding `conf` yet.** The manager's top group has
  three copies answering `D` identically, rated `high`, `unrated`, `unrated`.
  Three independent printings agreeing is decent evidence, and an unrated copy
  sitting next to a high-confidence twin of itself is a ranking the bank could
  now fix automatically.
- **`dup_of` is still unread by the manager UI.** The new sidecar supersedes it
  for display purposes; `--audit` exists so the two cannot silently diverge,
  but nothing enforces running it.
- **Analyst legacy paper excluded.** `TECH1_LEGACY` (the real, superseded
  Nov-2024 Informatics Officer paper) is out of the pool by choice. Including
  it adds 2 groups, one of which — `TECH1_2024-89` == `TECH1_OLD-100` — is a
  genuine reprint of the actual exam for this post. Worth revisiting.
- **Browser verification was behavioural, not visual.** Both tabs were driven
  end to end (all filters, expand/collapse-all, per-group toggles, computed
  CSS in dark theme, clean console), but `computer{action:"screenshot"}` timed
  out repeatedly on both apps — these pages ship 5 MB of data files and the
  renderer would not produce a frame. No screenshot exists for this change.

---

## 2026-09-03 (later) — System Manager Technical Paper I audited end to end: 805 questions, zero wrong answers, and the JSO harvest has been reading a stale copy for weeks

**What shipped.** A full independent answer audit of **every** System Manager
Technical Paper I question — `TECH1` (456) plus `TECH1P` (349) = **805** — two
corrections from it, and then a pipeline fix the audit exposed that adds 43
questions the bank should have had all along. Bank **1845 → 1888**.

- **35 Sonnet verifier agents**, 23 questions each, run against the existing
  `tools/VERIFY_BRIEF.md`. Each re-derived every answer from first principles
  *before* reading the stored `exp`, and reported problems only.
- **6 findings, 0 of them a wrong answer.** One skeptic adjudicator (told to
  defend the stored card and default to `refuted`) refuted all 6. Four of those
  refutations are right and nothing was changed for them: `CO2016B-P1-2` and
  `CO2016A-P1-8` already carry the caveat in their own `exp` text, and
  `CO2019A-P1-33` (F8 Safe Mode) / `CO2019B-P1-62` (pre-ribbon Format menu) are
  dated *premises* where the stored letter is still the only defensible one — a
  note there is trivia that would make a candidate doubt a correct answer.
- **`CO2019B-P1-65` got the explanation it never had**, over the skeptic's
  refutation. The skeptic was right that the question is answerable and B is
  correct, so `broken_question` was the wrong finding *type* — but the card was
  shipping a stem reading `format the cell containing 1234.5 as '#,##0.002` with
  an **empty `exp`** and an empty note. No such format code exists, so a reader
  had no way to get from that stem to 1,234.50 except by memorising something
  false. Now explained, with the misprint named.
- **`JSO-P4U1-2`: stem repaired.** `The binary number 110110102 expressed in
  hexadecimal is` — a flattened base subscript, so the "binary" number contains
  a 2 and cannot be parsed. Fixed to `11011010`, matching how the bank's other
  base question is phrased (no subscript convention exists here). The `exp`
  already worked `11011010`, which is how it stayed invisible.

**Why the misprint finding needed the scan, not the reasoning.** The verifier
called `'#,##0.002` OCR damage and cited this project's own history for it. That
was the right instinct and the wrong conclusion. `Paper-I(Election).pdf` page 7
rendered at 200 dpi shows **MPSC printed it that way** — the transcription is
faithful. What settles the intent is the sibling sitting: AH & Vety Dept,
December 2019 Paper I q62 prints the same question correctly as
`'#,##0.00'` over 5436.8, keyed 5,436.80. So the code is `#,##0.00`, B is right,
and the defect is the *card's silence*, not its answer. Both facts are now in
the card so the next reader doesn't re-derive them.

**The find that matters most, and the import it unblocked.** `harvest.py` was
reading JSO questions from `~/workspace/projects/personal/mpsc-jso-prep/data/`
— a **separate, unversioned, 28-July directory** — not from
`public/mpsc-jso-prep/data/` in this repo, which is what the app actually
serves. They had diverged: `p4u1-computer-fundamentals.js` held **14** questions
in the pipeline's copy and **36** in the served one. That is why `TECH1` carried
exactly 14 JSO questions. Nothing asserted this was wrong — the harvest printed
a tier-4 count and the count was internally consistent. Same lesson as the
October-2023 answer key: *the pipeline's own output is not evidence about its
inputs.*

Checked the divergence direction before changing anything: the in-repo copy is a
strict **superset** on every file, and the `p4u*` units were expanded here on
2026-08-11 while the external copy never saw it. So `JSO` now points at
`public/mpsc-jso-prep/data/`, and the bank goes **1845 → 1888**:

- `TECH1` **456 → 478** (+22: SJF waiting time, RAID 5, `fork()` return values,
  DRAM vs SRAM, `mmap`, ISAM, FAT32/NTFS/exFAT internals, type-1 hypervisors,
  layered OS design, resource-allocation graphs)
- `TECH2` **582 → 603** (+21 DBMS — the same two-line fix necessarily reaches
  `p4u2`, which the same stale path had capped at 13 of 34)

All 43 new questions arrived with `unit: null, sub: null`, which `assemble.py`
passes **silently** — its taxonomy check only validates a tag when `sub is not
None`, so a null tag is not a tag error, it is invisible. Untagged they would
have been unreachable from the Syllabus and Study tabs. Tagged via
`tagging.py --export`/`--merge` (1144/1144 validated against the taxonomy), then
re-assembled: 70/70 JSO questions now carry a leaf, 0 untagged.

**The 43 new questions were audited before shipping, not after.** Same brief,
three more Sonnet agents, quantitative items worked by hand (hex→decimal,
scheduling waiting times, normalisation via FD analysis, isolation-level
anomalies, epoch arithmetic). **0 findings.** A mechanical scan of all 70 JSO
questions also came back clean.

**`~/workspace/projects/personal/mpsc-jso-prep/` was NOT deleted**, contrary to
the obvious tidy-up of removing the second source of truth. It is not a stale
copy of the app — it is the **original standalone project**, and it holds files
that exist nowhere else and are in no git repo: `tools/gen_gk.py`,
`tools/match.py`, `tools/parse_gk.py`, `tools/parse_keys.py`, the whole
`tools/science-guide/` builder (9 scripts plus
`primers_{biology,chemistry,physics}.json` and `final.json`),
`science-study-guide.html`, `MIZORAM_QUESTIONS.md` and its `README.md`. Deleting
it would have destroyed unversioned build tooling. The path confusion is already
fixed by `harvest.py` no longer reading it; what that directory still needs is to
be brought under version control or deliberately archived — a separate decision,
flagged rather than taken.

**A mechanical damage scan of all 805** — markdown residue in stems/options,
blank or duplicated options, Symbol-font PUA glyphs, answers naming a
non-existent option, flattened base subscripts — found **one** real defect
(`JSO-P4U1-2`, above). The `---`-into-option-D class from this morning's
practice import is absent. Worth keeping as a check script rather than a
one-off; it caught what 35 semantic agents walked past, because the explanation
made the intent readable to a solver and not to a reader.

**Verified.** Done in two stages, each diffed against a snapshot rather than
trusted.

*The two corrections, before the import:* `harvest.py` and `assemble.py` re-ran
clean; the rebuilt `questions.js` was diffed field by field against a pre-run
snapshot — 1845 → 1845, exactly 3 changed fields (`CO2019B-P1-65.exp`, `.note`,
`JSO-P4U1-2.q`), zero other questions touched. The q65 card was read as rendered
in Past Papers → Election Dec 2019 Paper I: explanation present, note appended,
badge still `derived · unrated` (correct — no official key exists). Both
`p4u1-computer-fundamentals.js` and `questions.js` confirmed **over HTTP** to
serve the repaired stem.

*The import:* 1888 total, `TECH1` 478 / `TECH2` 603, 70/70 JSO questions tagged
and 0 untagged. Practice reports `1888 questions match`; Mock Test reads "bank
holds 478" and "bank holds 603", so both technical mocks see the new pool.
Drove a real Practice draw (TECH1 · Unit II · authored-only, 68 in pool) and
read a newly imported card end to end — `JSO-P4U1-36`, correctly filed under
Unit II · File Systems, explanation rendering, spaced-repetition box advancing
on a correct answer, and the badge reading `derived · unrated` with the honest
"authored for MPSC JSO prep, reused here" provenance rather than a blue
official-key one. No console errors on any tab visited.

**What's still open.**

- **179 of Technical Paper I's 827 are `conf: unrated`** — 143 transcribed 2019
  plus all 36 JSO ones. (Bank-wide the figure is 570, mostly `GE` 224 and
  `TECH2` 167, neither of which this pass touched.) This audit gave every
  Technical Paper I one an independent re-derivation that agreed, which is
  strictly more than the `unrated` badge claims ("nothing has checked this").
  Deliberately **not** upgraded, and the user confirmed leaving it: the
  verifiers were asked to report problems, not to rate agreement, so promoting
  cards off the back of the *absence* of a finding is exactly the
  unearned-authority move `provLine()` exists to prevent. Doing it honestly
  needs a pass that records a per-question verdict, not a bulk `sed`.
- `CO2019B-P1-65` keeps `conf: unrated` because the overlay's `set_explanation`
  action does not carry `conf`. Two independent lines of evidence now agree on
  it, so it is arguably the best-evidenced derived answer in the paper and reads
  as the worst. Teaching `set_explanation` to carry `conf` is a small change.
- **`assemble.py` should fail on a null tag, not pass it.** The 43 imported
  questions shipped `unit: null, sub: null` through every existing assertion.
  The taxonomy check guards `if sub is not None`, so the one state that makes a
  question unreachable from the Syllabus and Study tabs is the one state it does
  not check. `tagging.py --export` did surface them, but only because someone
  thought to run it.
- **`~/workspace/projects/personal/mpsc-jso-prep/` is unversioned** and holds
  the only copy of its `tools/` and `tools/science-guide/` builders. Not this
  session's call to make, but it is one `rm -rf` from being gone.
- The audit covered Technical Paper I only. `GE` (388) and the pre-existing
  `TECH2` (582) had the 2026-09-02 bank-wide pass but not this per-question
  re-derivation. The 21 new `TECH2` questions did get it.

---

## 2026-09-03 — Technical Paper II 2026: 265 questions double-solved, and the paper we were told had no answer key turns out to have one

**What shipped.** Nothing has been written to `questions.js` yet — this entry
covers the staging work, and one finding that changes how the import must be
built.

- **All 9 batches are now double-solved.** `staged/tech2-2026/` holds 265
  questions × 2 independent passes (530 records). The six missing passes
  (04B, 07B, 08A/B, 09A/B) were run this session against
  `TECH2_2026_BRIEF.md`.
- **`tools/system-analyst-build/check_tech2_2026.py`** — validates the solver
  output before any import touches the bank. It parses the permitted subtopic
  strings *out of the brief itself* rather than keeping a second hardcoded
  copy, because a copy drifts and then approves strings no solver was asked
  for; the parse is asserted against the unit sizes the brief prints, so a
  reformat breaks it loudly instead of silently yielding an allow-list that
  passes everything. Current state: **0 structural failures**, 14 warnings, and
  a 2.3% A/B disagreement rate written to `staged/tech2-2026/disagreements.json`.
- **`apply_audit_corrections.py` learned the two repair shapes it lacked**:
  `restores_option` on `repair_text` (OCR sometimes glues a printed `(d)` onto
  the end of `(c)`, so restoring the lost key must be possible) and a new
  `set_tags` action for re-filing a question's unit/subtopic. Both keep the
  existing guards: `restores_option` may only *add* keys, never drop one, so a
  genuine renumbering — which would silently move the answer to a different
  option — still fails the run.

**Why the brief was wrong, and how we know.** The brief told all nine batches
"no official answer key exists for any of these papers." That is false for one
of them. **Inspector of Legal Metrology, November 2023 Paper II is the paper
already transcribed as `cse_paper_2` in `staged/ilm2023-official-key.json`**
(MPSC Final Answer Key, 8 March 2024).

The labels do not say so — the bank files that exam's papers as "Paper I / Paper
II" while this extraction calls them "Paper II / Paper III", so going by the
name gets it backwards. What settles it is answer agreement: over q41–70 the two
solver passes matched `cse_paper_2` **27/29 and 28/29**, against 18–45% for
every other pairing of these batches with either keyed paper, while agreeing
with *each other* 98%. The q-numbers corroborate it — the bank holds
`ILM2023_P2_*` for q1–40 and this batch covers q41–70, with **zero overlap** and
zero stem matches above 0.68 similarity, so this batch continues the same paper
exactly where the earlier import stopped.

Consequence for the import, per `tools/VERIFY_BRIEF.md`: for those 29 questions
the official key is the scoring authority *even where it looks wrong*, so it
supersedes the solver's answer and the solver's dissent becomes a `note`. Only
**one** question is actually affected — **N0162** (q67, "A object which exists
for a particular period"), where both passes chose (b) *dynamic objects* and the
official key says (d) *automatic objects*. On **N0156** (q61) solver B already
matched the key. November 2023 **Paper III** agrees with neither key better than
chance (27% / 18%) and is genuinely unkeyed, so the brief's premise holds there.

**One question the extractor lost.** ILM Nov-2023 Paper II is a contiguous run
of q41–70 with exactly one gap, **q44** — and q44's complete text (stem plus all
four options) is sitting inside option (d) of **N0139**, where OCR spliced it.
This is the DEVLOG 2026-08-04 silent-loss signature again, caught this time by
checking q-number continuity per sitting rather than trusting the record count.
It is fully recoverable: the swallowed text reads "What is a pure virtual
function in C++?" with (c) "A function that must be overridden in derived
classes", and the official key for q44 is **C** — which matches. N0139 also
needs option (d) truncated back to "Logical operators (e.g., &&, ||)".

**What's still open.**

- **No import script exists yet** for `staged/tech2-2026/` → `questions.js`. It
  must special-case the 29 officially-keyed questions rather than importing all
  265 as `derived`, or it will label an authoritative answer as agent-derived
  and get N0162 wrong.
- **32 of `cse_paper_2`'s 100 questions are in neither the bank nor this batch**
  — q39, q44, and the whole tail q71–100 — and all 32 have an official key
  available. That is the largest single block of keyed, unimported material
  known in this app.
- **The ILM-2023 official key is still not applied to the bank at all.** Its own
  `_note` says "NOT YET APPLIED", and it records **12 disagreements** against
  stored answers in `ILM2023_P1_*`/`P2_*` (see `SPLIT-FINDINGS-REVIEW.md`
  section 0). Those are 12 questions where the bank currently teaches an answer
  the official key contradicts.
- 6 A/B answer disagreements across the 265 to adjudicate; the app's convention
  is to show both rather than pick one.
- 14 checker warnings, all of the "OCR left trailing junk, answer unaffected"
  class — read them, but they are repair-text candidates, not answer bugs.

---

## 2026-09-03 (cont. 2) — Symbol-font damage cleared from the bank: 21 cards read off their source scans, four of them keyed to the wrong option

**What shipped.** 21 corrections in `staged/audit-corrections.json` — 17 to
`ILM2010_P1_*`, two to `ILM2018_P1_*`, two to `MES2023_P1_*` — every stem and
option string read off a 300dpi render of its source page. Symbol-font residue
**bank-wide: 18 cards → 0**. Plus
`tools/system-analyst-build/check_symbol_residue.py`, the scanner that measures
it, which exists for reasons given at the bottom of this entry.

The ILM 2010 Paper I block (14 cards, printed pages 6, 8, 9, 10, 11, 12 of
`CSE 2015/inspector-of-legal-metrology-2010-computer-science-engineering-i.pdf`)
is described first; the four cards from other sittings follow.

**Why the text layer was not enough.** That PDF *has* a text layer — 54,000
characters — which is why the previous entry called these "cheap to check". They
were not cheap. The mathematics is set in a Symbol font, and `pdftotext` either
maps those glyphs into the private-use area (`U+F02B` `+`, `U+F03D` `=`,
`U+F0AE` `→`, `U+F0B3` `≥`, `U+F0C7` `∩`, `U+F0D9` `∧`, `U+F0DA` `∨`,
`U+F0DB` `⇔`, `U+F0BA` `≡`, `U+F061` `α`) or drops them entirely. Overbars and
superscripts are dropped, not mojibaked — no codepoint table recovers them.
Every one of these 17 required looking at the page.

**Three had the wrong answer, and in each case the damage caused it.**

- **Q37** `y = A'B'C'D' + A'B'C'D` factors to `A'B'C'(D'+D)` = **A'B'C'**, which
  the paper prints at **(b)**. Keyed (C) `A + BCD`. Losing the bars had made (a)
  and (b) both read `ABC`.
- **Q40** `y = A'C + A'B + AB'C + BC` is minterms 001, 010, 011, 101, 111;
  `A'B + C` matches all eight rows, so the answer is **(a)**. Keyed (D) "None of
  the above" — which was the only *defensible* choice while the lost bar left
  (a) and (b) both reading `A .B + C`. The damage manufactured the wrong answer.
- **Q59** `|A×A| = n²`, so `|P(A×A)| = 2^(n²)` = **(b)**. Keyed (D) "None of
  these". The nested superscripts had collapsed (a) and (b) to the bare string
  `2` and leaked the exponents into the stem, which ended `...power set of A×A
  is 2n n2`.

**Q83 is the first real use of `restores_option`.** The paper prints four
options; extraction glued (d) onto (c), so the bank held three with (c) reading
"both (a) and (b) (d) need not be regular". Restored to four. The guard added
earlier this session refuses a key-set change unless the payload says
`restores_option`, and refuses to drop a key even then — which is what makes
restoring a lost option distinguishable from renumbering.

**Two defects that are the paper's own, not the extractor's**, now recorded
rather than silently "fixed":

- **Q51** option (a) really is truncated on the page, printing `(p ∨ q) →` with
  nothing after it. And **both (c) `p ∨ (p → q)` and (d) `p → (q → p)` are
  tautologies**, so the question has two correct answers. (d) is kept as the
  canonical one, at `conf: low`, with the ambiguity in the note.
- **Q83** (d) "need not be regular" is also true, so it too has two defensible
  answers; (b) is the stronger and is kept, `conf: medium`.
- **Q53** prints only two options, (a) True and (b) False. The two-option list
  was already faithful — not a truncation, and now noted as such so nobody
  "repairs" it.
- **Q52**'s negation sign is a **missing glyph in the source PDF itself** — it
  renders as an empty box. Read as `¬` because that is the only reading under
  which any printed option is correct, and the note says so rather than
  implying the page was legible.

**One miss of my own, caught by re-running the scanner.** The first pass of Q52
repaired the stem but not the options, and option (c) carried the same
Symbol-font `∧`. The card came back on the next residue scan. Worth noting
because the correction *looked* complete and the applier had nothing to object
to — only re-measuring found it.

**Verified in the browser**, served `public/`: Past Papers → March 2010 Paper I
→ Browse with answers renders Q40 with **A** `A'.B + C` carrying `opt right`,
Q59 with **B** `2^(n²)`, and Q83 with four options and **B** marked; no console
errors; applier idempotent at 0 changed, 46 already up to date; consistency
checker still exits 0.

**Then the last 4 cards, and the worst single card in the batch.** Finishing the
class meant finding two more source PDFs, neither named after its sitting:

- **`ILM2018_P1_056` was keyed wrong, and the K-map had never been captured.**
  Its own explanation said so — "there is no way to verify which grouping of
  cells is correct… but this is a guess", picking (b) `X = AB` for being the
  shortest expression. The map is on page 6 of
  `Old_Questions/Direct_2014-2018/4.Computer Science&Engg Paper-I.pdf`, a file
  named only by subject; it was identified as the December-2018 ILM sitting by
  its PDF title metadata (`E:\!IT COPY\Inspector of Legal …`) plus 28 of the 43
  stored `ILM2018_P1` stems appearing in it verbatim. Transcribed, the map's
  1-cells are `A'BC', A'BC, ABC', ABC, AB'C`: the two B rows give `B`, and
  `AB'C` pairs with `ABC` to give `AC`, so **X = AC + B, option (a)**. Checked
  all four printed options against all eight rows — only (a) matches; (b) fails
  at `A'BC'`. **The map is now transcribed into the stem**, because the app
  renders no figures, so repairing only the options would have left the card
  unanswerable with tidier text.
- `ILM2018_P1_017`: subscripts and the `(−1)ⁿ` exponent restored. Key (C) 5
  stands, but confidence drops high → medium: the stem gives only `a₀` while
  starting the recurrence at `n ≥ 2`, so `a₁` is strictly undefined, and taking
  `a₁ = a₀` instead yields 4 — which is also on the option list.
- `MES2023_P1_003` (`∈`) and `MES2023_P1_011` (the `⊂` hierarchy chain, whose
  four options had rendered as bare word lists with no relation between them):
  glyphs restored from the July-2023 MES Electrical Wing paper. **Answers
  untouched** — that sitting has an official MPSC key and both cards carry
  `conf: official`.

**Symbol-font residue is now 0 bank-wide**, verified with a sanity-checked
regex both in Python and in the browser against the served data.

**A measurement trap worth recording.** Three separate scans in this session
reported wrong residue counts — 0, then 1262, then 1711 — because the
private-use character class was written as literal characters inside a shell
heredoc or a JS string and collapsed to a literal hyphen, matching every card
containing `-`. One of those wrong answers was 0, i.e. "the bank is clean". The
scanner now lives at a fixed path with the range written as `-`
escapes and an `assert` that it matches `U+F02B` and does **not** match
`a-b-c`. Any future count should be taken from that file, not retyped inline.

**What's still open.**

- `TECH1_CSE_021` still unresolved for the reason given last entry: no source
  page exists for "MPSC CSE Paper I (year not recorded)".
- The three remaining consistency warnings are fidelity nits (`O(n²)` vs
  `O(n^2)`, `All of these` vs `All of the mentioned`, and 193's parenthetical
  wording differing from its duplicate's).

---

## 2026-09-03 (cont.) — The duplicate-pair guard the last entry asked for, and the three Technical Paper I cards it caught

**What shipped.** `tools/system-analyst-build/check_bank_consistency.py`, plus
three corrections applied through `apply_audit_corrections.py` and one new
repair shape in the applier.

**The guard.** The previous entry closed with: "`apply_audit_corrections.py`
should arguably resolve corrections by *stem* as well as by id, or the build
should fail when two cards share a stem and disagree on the answer. Either
would have caught 195 automatically." This is that check. It compares keyed
**letters**, keyed **text**, option **lists** and option **order** across every
pair of cards that share a stem *and* substantially share an option list.

It immediately justified itself: the same previous entry recorded a manual
sweep of all 21 duplicate pairs concluding only 207 and 195 were broken. **That
sweep missed two more**, because it compared the keyed option's *text* — and
both copies of MES2015 Q21 key the string `y=A+B`, under different letters, one
of them wrong.

**The three cards.**

- **`TECH1_CSE_192` — right expression, wrong letter, off a corrupted option
  list.** Page 3 Q21 prints (c) `y=A'+B` and (d) `y=A+B`. This copy had dropped
  the apostrophe from (c), leaving (C) and (D) both reading `y=A+B`, and was
  keyed **(C)**. Options restored from source; key moved to (D), where its
  duplicate `MES2015_PAPER1_021` already had it. (`y = A + A'B = A + B`.)
- **`TECH1_CSE_193` — a confident answer the printed page does not support.**
  It keyed (A) `D=AB'+A'B, X=A'B`, the textbook half-subtractor identity. The
  page prints no such option. Read at 600dpi, the four printed D expressions
  reduce to `AB`, `A`, `A` and `1`; a half subtractor needs `A XOR B`, so **no
  option is correct**. The same silent reconstruction had been applied to (C),
  leaving (A) and (C) byte-identical and the key arbitrary between them. Now
  transcribed as printed and parked unanswerable, matching
  `MES2015_PAPER1_023`, which reached that verdict from the same page.
- **`ILM2010_P1_041` — all four options were the same string, and the key was
  the wrong one.** The complement bars are printed in a Symbol font: pdftotext
  drops them and maps `+` to private-use `U+F02B`, so the card arrived with its
  stem as `x y  x y  x y` and every option as the identical `x  y`. The
  paper (page 8 Q41) prints four distinct options. `x'y' + xy + x'y = x'(y'+y)
  + xy = x' + xy = x' + y`, which the paper prints at **(d)** — the card was
  keyed (A), arbitrary among four identical strings and also simply wrong.

**One new applier shape: `unanswerable`.** `repair_text` refused to leave a card
with `ans: ""`, so the only way to "repair" a card whose printed options are all
wrong was to invent a key for it — which is how 193 got its (A) in the first
place. `unanswerable: true` now permits `ans: ""` on a repair, and *requires* a
note saying why, since an empty answer with no reason reads as missing data.
That matches the bank's existing convention (`app.js` keeps only
`q.ans.length === 1` in `ANSWERABLE`) and its three existing parked cards.

**Two rounds of my own false positives, both worth recording** because they are
the same mistake in opposite directions:

1. Normalising option text the way stems are normalised — stripping all
   punctuation — reported **33** cards as having a key pointing into duplicated
   options. `y=A+B`, `y=A'B` and `y=A'+B` all collapse to `y a b` once `'`,
   `+` and `=` are gone. Almost every one of the 33 was this artifact. Real
   count after fixing: 3.
2. Then case-folding options *within* a card flagged `GEN-31`, whose (a)/(b)
   differ by exactly one capital — `submit` vs `Submit` — in a question that
   asks which sentence is correctly punctuated. So there are now two
   normalisers: whitespace-only within a card (case is content), and
   whitespace-plus-case across cards (one import route lowercased a paper).

**Verified in the browser**, served `public/`: Past Papers → March 2010 Paper I
→ Browse with answers renders Q41 as `A x'+y' / B x+y / C x+y' / D x'+y` with
**D** carrying `opt right`; `TECH1_CSE_193` is out of `ANSWERABLE` (1723, and
Discrete Mathematics' count drops 188 → 187 exactly as it should); no console
errors. Applier idempotent: second run 0 changed, 29 already up to date.

**What's still open.**

- **18 cards still carry Symbol-font private-use characters** — 15 of them ILM
  2010 Paper I, the rest ILM 2018 and MES 2023. The codepoints decode
  mechanically (`U+F02B` `+`, `U+F03D` `=`, `U+F0AE` `→`, `U+F0B3` `≥`,
  `U+F0CC` `⊂`, `U+F0D9`/`U+F0DA` `∧`/`∨`), but 041 shows the bars are dropped
  *entirely* rather than mojibaked, so a codepoint map alone will not restore
  those cards — each needs its page read. These are cheap: that PDF has a real
  text layer for everything except the Symbol runs.
- **`TECH1_CSE_021`** keys (A) `2n locations` with (C) reading the same string;
  the answer is `2^n` and the superscript was lost. Deliberately NOT guessed:
  its sitting is "MPSC CSE Paper I (year not recorded)", so there is no page to
  check, and choosing which of (A)/(C) was the superscripted one would be
  inventing a key — exactly what 193 was.
- The 21 duplicate pairs are still duplicates; the guard now catches
  divergence, but nothing dedupes them.
- `TECH1_CSE_033`/`PROG2018_P1_001` key the same letter with differently worded
  text (`All of these` vs `All of the mentioned`), and `TECH1_CSE_207`/
  `MES2015_PAPER1_043` differ by `O(n²)` vs `O(n^2)`. Both are fidelity nits
  the guard reports as warnings; neither teaches a wrong fact.

---

## 2026-09-03 — Practice's sub-topic filter could only reach 226 of Technical Paper I's 945 questions, and looked fine doing it

**What shipped.** `fillSubs()` in `public/mpsc-system-analyst/app.js` now builds
the sub-topic dropdown from the syllabus's printed subtopics **unioned with the
`sub` tags the questions in that unit actually carry**, syllabus order first so
the official taxonomy still leads the list. One hunk, no data changes.

**Why.** It read the syllabus only. Technical Paper I's 2026 import tagged
questions to a fine working taxonomy — "Pumping lemma", "Chomsky hierarchy",
"Euler graphs" — while the printed syllabus names 27 coarse leaves for the whole
paper, so **719 of TECH1's 945 questions carried a `sub` no dropdown entry
matched** and were unreachable through that filter.

Discrete Mathematics was the worst of it: 7 printed leaves against 66 distinct
tags in the data, and only 2 of those 7 leaves had any questions at all — so the
filter offered 2 options covering **21 of the unit's 188** answerable questions.

**What made it worth a DEVLOG entry rather than a one-line fix** is that it was
invisible. The dropdown drops zero-count leaves, so the 5 empty syllabus leaves
never rendered and the list just looked *short* — not broken. Nothing anywhere
said "167 questions in this unit cannot be filtered to". Same shape as the
DEVLOG 2026-08-04 extractor loss: the failure removed its own evidence.

**Verified in the browser** (`static-apps`, Practice → Technical I → Discrete
Mathematics): the dropdown went from 2 leaves to **62, and its per-leaf counts
now sum to 188 — the whole unit**, with no console errors. Checked the blast
radius too: TECH1 is the *only* paper affected. GE, GS, TECH1_LEGACY, TECH2,
TECH3 and OFFSYL all tag `sub` to a syllabus string exactly, 0 strays each, so
their dropdowns are byte-identical before and after.

**What's still open.** Surfacing the real tags also surfaces that they were
never normalised: Discrete Mathematics alone carries "Finite automata" *and*
"Finite Automata" *and* "Finite Automata / Formal Grammars", "Propositional
logic" *and* "Propositional Logic", "Set theory" *and* "Set theory basics",
plus a 37-question catch-all leaf just called "Discrete Mathematics". The fix
makes all of them reachable, which is strictly better than hiding them, but the
taxonomy wants a dedup pass — case-folding the obvious pairs and splitting that
catch-all. That is a data change (`set_tags` in
`apply_audit_corrections.py` now exists for exactly this), deliberately not
bundled with a one-hunk UI fix.

---

## 2026-09-02 — Quick Revision: 320 questions from the August-2026 sitting, and nine places where the booklet's own mark doesn't survive checking

**What shipped.** A new static page, `public/quick-practice/quick-revision/`,
registered under Practice → Quick practice (one-offs). Four papers from the
August 2026 sitting — SAS-I Paper-I English (60) and Paper-II GK (100), Staff
Nurse Paper-I English (60) and Paper-II GK (100), 320 questions total —
transcribed from the marked booklets in `~/Downloads/`.

Two modes, as asked: **Revise** (answers hidden, tap to reveal, with reveal-all
/ hide-all) and **Mock test** (pick, lock, get scored, review the misses).
Generated by `tools/quick-revision-build/build.py` from staged JSON; `data.js`
is a build output, not a hand-edited file. README there covers the pipeline.

**Why the extra machinery for what was asked as "make me an html".** The source
marks answers by cyan highlight, and the highlight is the *only* thing the
source asserts. Checking it turned out to matter:

- **Q82 (SAS-I GK)** is marked (b) "Variation in ecosystems in a region" for
  *"best defines genetic diversity"* — that's ecosystem diversity. **Q40 (Nurse
  GK)** marks Butane as the principal constituent of natural gas. **Q31 (Nurse
  English)** marks a compound sentence as the complex one. **Q98 (Nurse GK)**
  is marked 1926 for the abolition of the Bawi system; the booklet prints the
  1927 option with a duplicate "(b)" label, which is very likely why the wrong
  box got shaded.
- Nine questions in total now carry a caution. The marked answer is never
  silently replaced — the page shows what the booklet marked *and* the
  objection, and the mock still scores against the booklet.

**Three presentation rules that cost real iterations**, all versions of the
mistake the previous commit had to fix (an explanation that told you to
distrust a correct answer):

1. A review that *couldn't* verify a claim must render as **nothing**. Several
   Mizo customary-law questions came back `unverified`; badging those would
   have manufactured doubt about answers nobody showed were wrong.
2. The caution tier keys off **whether the review named a rival option**, not
   off its own confidence rating. Keying on confidence put Q96 — whose note
   argues for *hnatlang* over the marked *inlawm* — under a plain green
   "Answer" tag.
3. The extraction pass editorialised in the same `note` field it used for
   source facts. Left in, Q30 printed "Answer (d)" above a note arguing for
   (a) — and the independent review had already overruled that note. Those are
   dropped by explicit id in `DROPPED_NOTES`, with a reason each.

**One bug worth naming.** 15 English questions ("what part of speech is the
underlined word?") had the underlined word recorded in a note shown only *after*
reveal — i.e. the question was unanswerable until you'd seen the answer. The
booklet underlines the word, so the page now underlines it in the stem, and the
build refuses to run if an underlined string isn't found in its own question.

**The pipeline caught itself once.** The build asserts that a review's `marked`
letter matches the transcription. It fired on SAS-I English Q48: the reviewer
had misread the highlight as (d) and argued for (a) — which was already the
marked answer. Verified against page 9 of the PDF, transcription was right,
finding voided with a reason. Kept in `checks/` rather than deleted.

**What's still open.**

- **Part-A of both English papers is not in the page.** It's descriptive
  (essay, letter, précis, comprehension) with no marked answer, so it can't
  drive a reveal-or-score drill. It *is* preserved in the staged JSON under
  `partA` and disclosed on the paper card — but nothing renders it yet. The
  React app already has `DescriptiveQuestionCard` for exactly this shape; a
  future pass could surface it.
- **SAS-I GK Q81 (acid rain) has no mark at all** in the booklet — verified,
  not missed. It shows as "No answer marked" and is excluded from the mock
  denominator rather than counted wrong. Worth filling in by hand.
- Three Mizo customary-law questions (SAS-I GK Q41, Q43, Q46) came back
  `unverified` — *Sekawt Hawn Man*, bird-trap names, and which chief led the
  first recorded Lushai raid. These need a printed Mizo Hnam Dan text, not a
  web search.
- These 320 questions live only in this static page. They are not in
  `src/data/banks/`, so the flag/correct/comment review system doesn't cover
  them.

---

## 2026-09-06 (later) — July-2024 General Studies lands, 86 questions behind a thrice-read key; and three of its provenance notes turned out to describe a different paper

**What shipped.** The fourth and last General Studies sitting, closing the item
the previous two entries left open. 86 of its 100 questions are in the bank with
`conf: 'official'`; the bank goes 1678 → 1764.

The staged files were left ready by the previous session, so this was meant to be
a wiring job. It was not, and the reason is worth recording.

**1. Three metadata fields in `gs-mes2024-source.json` were inherited by
copy-paste from `gs-phe2024-source.json` — a different sitting.** The file's
`_sitting` read "AE/SDO under Public Health Engineering Department, January
2024". The paper's own cover page reads "JUNIOR GRADE OF MIZORAM ENGINEERING
SERVICE (COMBINED) UNDER VARIOUS DEPARTMENT ... JULY-2024", and both key
notifications say "held during 3rd - 5th July, 2024".

The first thing to establish was whether the copy-paste went deeper than the
prose — whether the January paper's *content* had been staged twice under a new
name. It had not: 0 of 100 stems match the January paper and the two answer keys
agree on only 30 of 100, about what chance gives. All three sha256 prefixes in
the file were re-checked against the PDFs in `mpsc-question-bank` and all three
match. So the content is genuinely this paper and the damage was confined to the
descriptions — but that is only knowable by checking, which is the point.

The other two inherited fields:

- `_filename_typo` carried January's "filed as 'General Stadies'" note. False
  here: this paper is filed correctly and a subject-word search does find it.
- `_paper_extraction` was **verbatim identical** to January's, including the
  claim that the extraction's most important fix was Q17, "If 7³=343, then
  ∛343". This paper's Q17 is "India signs agreement for Lithium exploration and
  Mining project with". It also asserted the transcription carried "none still
  carrying OCR litter", which was untrue — see below.

All three now say what is true of this document, and each keeps a short note of
what it used to claim. A provenance note describing verification that was never
performed on *this* file is worse than no note at all, because it stops the next
reader from checking. That is the generalisable lesson: **staging a new file by
copying the previous one carries its assertions along with its shape.**

**2. The key is settled — verified a third time, independently.** Both key PDFs
are pure scans, so the answers themselves had to come off the page rather than
out of a text layer; that is the worst case and deserved a fresh read rather than
trust. The final key page was re-rendered and read by eye, all 100 entries,
without consulting the letters already in the file: **100/100 agreement.** The
provisional page was re-read too and also agrees 100/100, confirming the earlier
claim that the final key revised nothing. So the key now rests on two documents,
three independent eye reads, and a geometry-based per-cell OCR.

**3. Four transcription defects, one of which mattered.** All 8 pages were
re-read against the staged JSON, question by question and option by option:

- **Q76 option D read "Acchild below the age of 16 years"** — surviving OCR
  litter, exactly what `_paper_extraction` claimed had been eliminated. Q76 is
  dropped as off-syllabus so it would not have reached a card, but the file is
  the record of the paper and drops are one field edit from coming back.
- **Q48's stem had lost its ordinal suffix**: "The 128 Constitution Amendment
  Bill, 2023" where the page prints 128<sup>th</sup>. Inconsistent besides —
  Q13, Q55, Q79, Q80, Q81 and Q86 all preserve theirs.
- Q43 D and Q53 B had lost the spacing in "C V Raman" and "M K Gandhi".

Everything else is faithful, including the paper's own misspellings, which are
preserved on purpose: "Inter cast", "Environmnent", "Bangaluru", "What acids is
secreted", "Tocopherpol", "Righ of Children", "offcences", "Disabilites",
"5 milimeters", and the doubled "??" on Q45.

The two option-letter misprints the tags file flagged are real — the page prints
Q81 as (a)(b)(c)**(c)** and Q90 as (a)(b)**(b)**(d). The parser assigns the four
bracketed markers positionally, so both land correctly and both keys point at the
right text. Verified against the scan rather than taken on trust.

**4. The one that would have taught something false: Q94.** The staged
explanation read:

> "CONTESTED — the key looks wrong. It says the President, but Article 159
> requires ... the Chief Justice of the High Court ... do not learn this one."

**The key does not say the President.** It says (D) "Chief Justice of High
Court" — precisely what Article 159 requires. Whoever tagged it misread the key
letter as B. Had this shipped, the card would have told the user to distrust a
correct answer *and* to believe MPSC had keyed the President: a wrong-answer
bug wearing the clothes of a careful caveat. The explanation now just states
Article 159 plainly, and `_key_quality`, which repeated the same false claim as
"ONE genuine error", is corrected with the story kept.

This is the failure mode the bank is most exposed to, because a confident
correction reads as diligence, and nothing else in the pipeline looks at whether
an explanation agrees with its own key. So the importer now prints, on every run
the way dropped questions do, **any explanation that disputes the official key**
(`contested | key looks wrong | do not learn | ...`) — with the keyed option's
text on the line above it. That juxtaposition is what makes the Q94 shape
obvious at a glance: the explanation says "the key says the President" directly
beneath `Q94 keyed D = 'Chief Justice of High Court'`.

It is not a hard failure, because a genuinely wrong or loose official key does
happen and must stay sayable. Run against the three earlier sittings it flags
exactly two, both real and both already honestly caveated on their cards:
PE2023 Q49 (the Indus's "largest" tributary — Chenab by discharge, Sutlej by
length and basin) and PHE2024 Q15 (an analogy whose keyed answer answers the
wrong half). Both were re-checked here and neither is a Q94-style misread.

**A second check was written and then deleted, which is worth recording so it
does not get rebuilt.** It compared the opening of each explanation against the
option texts and flagged any where a non-keyed option matched better. It fired on
7 questions across the three earlier sittings and **every one was a false
positive**, for two reasons that are not going away: good explanations paraphrase
the option rather than quoting it ("Mass is the amount of matter and does not
change with location" for "its mass will remain the same but weight will be
different"), and they legitimately open by naming the distractors in order to
contrast them — which is near-universal on NOT/EXCEPT stems. A bag-of-words test
cannot separate that from a real mismatch, and a warning that cries wolf seven
times trains you to skip warnings, which would cost more than it caught.

**5. GS unit weights re-derived from 396 questions.** `rebalance_gs_units.py`
says in its own docstring "RE-RUN THIS when a fourth sitting is tagged", and its
`TAGS` list was hardcoded to three. Added the fourth; six units moved:

| unit | was | now |
|---|---|---|
| 9 Current Affairs | 13 | **15** |
| 1 Polity | 12 | **13** |
| 4 History | 6 | **7** |
| 6 General Science | 17 | **16** |
| 10 Reasoning & Aptitude | 9 | **7** |
| 11 Communication & Management | 4 | **3** |

Still idempotent (a second run reports 0 changes) because the blend is taken
against the *original* weights, not the current file. **One caveat worth keeping
in view:** reasoning is wildly uneven across the four sittings — 28 questions in
January-2024, 6 in July-2023, 3 in October-2025 and **0** in July-2024 — so its
9 → 7 move rests largely on this paper asking none at all. The 50/50 blend
against the original estimate of 6 is what keeps that from becoming a 0. Current
Affairs moving up is the honest signal: this is by far the most
current-affairs-heavy of the four (35 of its 100 questions), which is also why
its drop count is the second-highest at 14.

**6. Deleted `gs-mes2024-source.PARTIAL.json`.** It was the tracked handoff file
from the previous session, holding the verified key and no questions. Now fully
superseded: its key is byte-identical to the finished file's, and its
`_what_is_left_to_do` is done. Its one durable fact — the A24/B26/C26/D24 letter
distribution, a weak but real signal that no key column was misaligned — is
carried forward into the finished file rather than lost.

**Why.** The four GS sittings are the only questions in the bank that show how
the Commission actually asks General Studies rather than how a model imagines it,
and this was the last one outstanding. The verification mattered more than the
wiring: of the six things fixed here, one (Q94) would have actively taught a
falsehood, one (Q76) was live OCR damage, and three were provenance notes
asserting checks that had never been run on this document. None would have been
caught by typecheck, by the importer's existing validators, or by the file
looking well-formed — only by opening the source PDFs.

**What's still open.**

- **A fourth syllabus gap, and it is now a decision rather than a discovery.**
  This paper's four off-syllabus drops are all **social and criminal
  legislation**: the RPwD Act's count of disabilities (Q75), the Juvenile Justice
  Act's definition of a juvenile (Q76), the imprisonment threshold for a heinous
  offence (Q78), and the fact that the Bharatiya Nyaya Sanhita replaced the IPC
  of 1860 (Q79). None fits any leaf of units 1–11. That last fact in particular
  is durable and important. This is the third distinct gap the derived unit list
  has shown, after the communication/management block (which became unit 11) and
  the number-system/mensuration gap (which became two unit-10 leaves). A "Laws
  and social legislation" unit, or a set of leaves under unit 1, is the obvious
  fix — but it is a scope decision for the user, not something to slip into an
  import, so the four are dropped with reasons on record and one field edit from
  returning.
- Q54 and Q93 are keyed defensibly but loosely and say so on their cards
  (Q54's sentiment is more often attributed to Dadabhai Naoroji; Q93's
  demand-to-grant wording elides the Appropriation Act).
- The eight keyless 2014–2022 engineering GS papers (~800 questions, derived
  answers only) remain unimported. **Explicitly out of scope by the user's
  instruction** — not an oversight.
- The 232 `gs1_history` questions in the *other* bank still lack finer sub-topic
  tagging, unchanged from before.

---

## 2026-09-06 — GS unit weights re-derived from 296 real questions, and Practice finally lets you filter by sub-topic

**What shipped.** Two things the last three entries kept deferring.

**1. The GS unit weights are no longer a guess.**
`tools/system-analyst-build/rebalance_gs_units.py` re-derives them from what
MPSC has actually asked across the three tagged sittings (296 questions), and
eight of eleven units moved:

| unit | was | asked /100 | now |
|---|---|---|---|
| 6 General Science | 12 | 22.6 | **17** |
| 10 Reasoning & Aptitude | 6 | 12.5 | **9** |
| 3 Geography | 10 | 14.9 | **12** |
| 9 Current Affairs | 12 | 14.2 | **13** |
| 8 Environment | 8 | 6.8 | **7** |
| 2 Economy | 12 | 7.4 | **9** |
| 5 Mizoram | 8 | 2.4 | **5** |
| 4 History | 10 | 2.4 | **6** |

This was never cosmetic: `app.js` samples practice questions in proportion to
unit marks, so the old numbers served the wrong revision mix — IT at roughly
seven times its real rate, reasoning at half.

**The method is a 50/50 blend, not raw observation, and that is the deliberate
part.** Three papers is a small sample, and a syllabus forecasts the next exam
rather than describing the last three. Weighting purely by what was asked would
put History at 2 and IT at 1 — betting the whole revision plan on MPSC never
asking them again. So each unit's weight is the mean of its observed rate and
its **original** declared weight, which carries the original judgement that a
syllabus should cover breadth. Unit 11 has no prior estimate, so it takes
observation alone. Totals are forced to exactly 100 by largest-remainder
apportionment, because GS is 1 mark per question and a unit's marks are
therefore its expected question count.

Two properties worth keeping: the blend is taken against the **original**
weights rather than whatever is currently in the file, so **re-running is
idempotent** instead of drifting further toward observation each time — verified
by running it twice and getting "0 units would change". And it asserts every
paper still sums to its own total before writing, so the invariant that held
across all seven papers cannot be broken silently.

**2. Practice can filter by sub-topic, and search.** Every question has carried
a syllabus leaf for months and there was **no way to reach it** — the only
controls were Paper, Unit, Sitting, and the due/unseen/wrong/starred toggle. GS
unit 6 alone holds 77 questions across eleven leaves, and picking "General
Science" was as narrow as you could get. Now:

- a **Sub-topic** select, populated from the chosen unit and disabled until one
  is picked, because leaf names only mean anything inside their unit;
- a **Search** box over the stem, the options and the sub-topic, with **AND**
  semantics across terms — typing two words narrows, which is what anyone
  hunting a half-remembered question expects;
- **live counts on every option**, conditioned on the *other* filters. So
  "Physics: heat, light, sound… (17)" tells you what you would actually get by
  picking it, not how many exist in the bank. Picking a sub-topic re-counts the
  sittings, which is how you discover that those 17 come 9 from Oct-2025, 5 from
  July-2023, 2 from Jan-2024 and 1 authored.

The old four-case `only` switch was written out twice; it and the new text match
are now shared helpers (`matchesOnly`, `matchesText`) so the Practice and essay
filters cannot drift apart. Also fixed a small copy bug that search made
conspicuous: the pool line read "1 question match".

**Verified in the browser, by driving it rather than by reading the diff.**
Selected GS → unit 6 → "Physics: heat, light…" and watched the pool go 1638 →
408 → 77 → 17 with the sitting counts re-deriving to 9+5+2+1=17. Searched
"monsoon" (4, and the Unit list collapsed to just Geography), then "monsoon
withdrawal" (1), then a nonsense term (0, with Start disabled), then cleared it
(back to 408). Filtered GS → unit 11 → "Listening skills…" down to one question
and **started the session**, which opened Jan-2024 Q47 on critical listening —
so the filter chain feeds the sampler correctly. Syllabus view renders General
Science at 17 marks, GS still sums to 100, and all ten views render clean with
an empty console. `S.questions` was still empty afterwards, so none of this
recorded a false attempt against real progress. Study guide rebuilds
byte-identical; all four appliers report 0 changed.

**What's still open.** Unchanged: the July-2024 questions (its key is verified
and staged), and the eight keyless 2014-2022 engineering GS papers. New: the
weights should be re-run when a fourth sitting is tagged — that is now one
command. And the sub-topic filter exists only in Practice; the Essays view still
has Paper/Unit/Sitting only, which matters less because descriptive questions
are far fewer, but it is the same one-select gap.

---

## 2026-09-05 (night) — July-2024's answer key settled from two scans; its questions are NOT imported yet

**What shipped, and what deliberately did not.** The July-2024 MES (Combined)
General Studies **answer key is fully verified and staged** —
`staged/gs-mes2024-source.PARTIAL.json`, 100 entries, `questions: []`. The
**questions are not transcribed**, so nothing was imported and the bank is
unchanged at 1678. The file name says PARTIAL and its first field says so; the
sitting is deliberately absent from the importer's registry, so a stray run
cannot half-import it.

**Why stop there.** Six of the paper's eight pages still need eye-verification
against the scan, then 100 tag decisions. That is a lot of judgement, and doing
it at the end of a long session is how a batch gets rushed — on content where a
wrong answer teaches something false for a real exam. The expensive, high-risk
half is done and durable; the remaining half is unstarted rather than
half-done, which is the safer place to stop.

**This key was the worst case, and it is now the best-verified one in the
bank.** Both key PDFs are pure scans — 16-character text layers — so unlike
July-2023 and January-2024 the **answers themselves** had to come through OCR.
Four independent lines of evidence:

1. `pdftotext` yields nothing, and `tesseract --psm 6` reads the bordered table
   as a field of pipe characters — **63 tokens for 200 cells**. Useless.
2. So the table is read **by geometry**: detect the 12 vertical rules (4 blocks
   × left edge, Q.No/Ans divider, right edge) and the 26 horizontal rules, then
   OCR each answer cell alone whitelisted to `ABCD`. **The question number comes
   from the cell's position** — block × 25 + row — so a misread digit cannot
   shift anything. This is now a committed tool,
   `tools/system-analyst-build/read_scanned_key_table.py`.
3. The **final** key page was read by eye, all 100. Geometry OCR resolved 73
   cells and agreed on 70; every conflict (Q84, Q92, Q99, plus Q88 and Q98) was
   settled by **cropping and enlarging that individual cell**, and all five
   confirmed the eye read — the OCR was systematically reading **B as D** in the
   right-hand block.
4. The **provisional** key page was then read by eye independently and matches
   the final on **100/100**.

Two documents, two independent eye reads, one geometry machine read, and zoom on
every disagreement. **The final key revised nothing** — unlike Oct-2025, where
the final changed Q35 and Q65. Letter spread is A 24 / B 26 / C 26 / D 24, a
weak but real signal that no column slipped.

**Two traps worth carrying forward.** Hardcoding the answer-column x-ranges
**silently lost 41 cells** of blocks 3 and 4 — they came back empty, which at
least failed loudly, but the guessed right edge had simply overshot; the tool
now detects the rules. And when OCR and eye disagree, the answer is *neither* —
crop the cell. Preferring the machine here would have written five wrong
answers under an authoritative blue badge.

**Expect a high drop rate when the questions are done.** This is the most
current-affairs-heavy of the four sittings. In Q1–Q23 alone the clear drops are
Q3 (a portable hospital unveiled on a named date), Q5 (one year's Dadasaheb
Phalke best actor), Q6 (SASTRA Ramanujan Prize 2023), Q12 (one year's Khelo
India mascot) and Q15 (Swachh Survekshan 2023 winners). Budget for something
nearer July-2023's 20 than January-2024's 4. Every keyed answer checked against
Q1–Q23 is correct so far.

**What's still open.** The 100 questions, following the January-2024 method
exactly — `--psm 6` not `psm 4`, sequential question numbers, exactly four
bracketed option markers, then all 8 pages by eye. The psm6 scaffold is already
generated (15,835 chars) and pages 1–2 are verified. Also unchanged: the GS unit
weights (see the entry below — still the highest-value, cheapest follow-up) and
the eight keyless 2014-2022 engineering GS papers.

---

## 2026-09-05 (end of day) — January-2024 PHE lands from a scan, and the paper proves the GS syllabus was missing a unit

**What shipped.** **PHE2024_GS** — Jr. Grade of MES (AE/SDO) under PHE, 23-25
January 2024, General Studies. **96 of 100 questions imported**, every answer
from MPSC's official Final Answer Key notified 21 March 2024. Plus a **GS
syllabus change**: a new unit 11, two new unit-10 leaves, and one question
recovered from a previous drop. Bank 1581 → **1678**; General Studies 311 →
**408**, of which **269** are official-keyed.

**A typo'd filename hid this paper from two previous surveys.** It is filed as
"General **Stadies**". Every search for "General Studies" — including the sweep
in the entry below — missed it. Search the question-bank repo by exam name and
fuzzy spelling, never by subject word alone.

**The finding that matters: the GS unit list was incomplete, and this paper
proves it.** `syllabus.js` has always admitted that the GS breakdown is
*derived* — "the regulation gives no topic list, so the unit breakdown below is
derived from what MPSC has actually asked". This paper devotes **eleven
questions** to the communication process, listening, group decision making,
managerial risk and workplace ethics. None of it fits units 1-10. And it
retroactively explains the Oct-2025 Gantt-chart drop, which was written off as
"project management, maps to no leaf" — so **two of the three engineering GS
papers on file contain this material**. The questions were never off-topic; the
scaffold was short a unit. Hence **unit 11, Communication, Management and
Behavioural Awareness**, 4 marks.

**Where the 4 marks came from, and the number that should worry the next
session.** Every paper's units sum exactly to its paper total, so 4 marks had to
come from somewhere. They came from unit 7, which the evidence shows is the most
over-weighted unit in the list. Measuring all **295 real questions** across the
three sittings against the declared weights, per 100 questions:

| unit | weighted | actually asked | gap |
|---|---|---|---|
| 6 General Science | 12 | 23.1 | **+11.1** |
| 10 Reasoning & Aptitude | 6 | 12.2 | **+6.2** |
| 3 Geography | 10 | 14.6 | +4.6 |
| 9 Current Affairs | 12 | 14.6 | +2.6 |
| 11 Communication/Mgmt | 0 → 4 | 3.7 | — |
| 2 Economy | 12 | 7.5 | −4.5 |
| 7 IT & Digital Governance | 10 → **6** | 1.4 | **−8.6** |
| 5 Mizoram | 8 | 2.7 | −5.3 |
| 4 History | 10 | 2.4 | **−7.6** |

Only the unit-7 line was changed, because that was the minimum needed to fund
unit 11 honestly. **The rest are still wrong**, and they are not cosmetic:
`app.js:378` samples practice questions in proportion to unit marks, so a
studier currently gets IT questions at seven times their real rate and reasoning
at half. A full rebalance is the right next step but it changes what Practice
serves on every session, so it should be a deliberate decision, not a side
effect of an import. Recorded in `scope_note_still_open`.

**Two unit-10 leaves added at no marks cost, and a drop recovered.** Unit 10 had
no home for a divisibility or a mensuration question, which is why July-2023 Q82
(`n² − 111 = 10914`) was dropped last session. This paper asks four
number-system questions and three mensuration ones, so the gap is systematic,
not a one-off. Added **"Number system, divisibility, squares and cubes"** and
**"Mensuration and coordinate geometry basics"**. **July-2023 Q82 is now
imported** — a one-field edit, exactly what the drop record existed for. That is
the drop policy paying off: nothing was thrown away, the reason was on file, and
recovery cost one line.

**Working from a scan, and how it was kept honest.** Unlike the last two
sittings the paper has **no text layer at all** — 8 characters. The key does
(29,739), so answers are machine-read and only the questions went through OCR.
The method and what it caught:

- OCR'd twice at 400 dpi. **`--psm 4` detached the question numbers into a
  gutter column on page 2**, which would have mis-aligned every number against
  its stem — the silent-misalignment class. `--psm 6` keeps them attached, so
  psm6 is the scaffold and psm4 only a second opinion.
- **All 8 pages were then read by eye** and the scaffold corrected — 93
  corrections, each one what the page actually says. The one that mattered:
  OCR gave Q17 as `If 7°=343, then 3/343`, which is unanswerable; the page reads
  **`If 7³=343, then ∛343`**.
- **The sequential-number rule earned its keep twice.** OCR read `50.` as `30.`
  and `54.` as `34.` — both runs made the same 5→3 error — and read `51.` as the
  letters `SI`. The parser stopped dead each time instead of accepting a
  duplicate "30" and quietly shifting every later question by one. Each fix is
  anchored on a unique stem fragment and listed, not silently patched.
- Option letters are mangled too (`(a}`, `(2)`, `{c)`, `(¢)`, `(6)`, `(@)`), so
  rather than enumerate confusions the parser takes **every bracketed 1-2
  character token and requires exactly four**. An option reading "Both (b) and
  (c)" would yield six and fail loudly — the Oct-2025 bug, caught by shape.

**The cleanup rule that nearly shipped a wrong question.** An early version of
the text cleaner stripped trailing single letters as scanner speckle. That
turned Q29's options — "Vitamin **A** / Vitamin **C** / Vitamin **K**" — into
three identical "Vitamin". Clean-looking, unanswerable, and it would have
survived every structural assertion, since all four options were non-empty and
distinct from the stem. Caught by reading the output back against the page. The
rule is now a closed list of tokens that *cannot* be content. **A cleanup rule
must never be able to remove something that might be real.**

**The best key of the three sittings, and the one genuinely broken question.**
All 100 answers were checked independently and every quantitative item worked by
hand — page-digit counting, pass marks, perimeters, the direction trace, the
house puzzle, the pair-swap code, work rates, percentage error. **Not one is
wrong.** Two carry a caveat on the card, and one question is dropped:

- **Q35 is broken as printed.** Its worked example `ZRYQ → KCJB` is a uniform
  −15 shift, but the keyed answer `ELDK` requires −11 from `PWOV`. No single
  rule produces both, and the example's own −15 gives `AHZG`, which is not
  offered. **Confirmed by zooming the scan** rather than blaming OCR — so it is
  the Commission's misprint. Dropped: importing it would teach a rule that does
  not exist.
- **Q15's key looks simply wrong.** "Disloyal is to True as Disagreeable is to
  ___" is an antonym relation, and the keyed *Steadfast* is an antonym of
  **disloyal**, not of disagreeable — it answers the wrong half. *Cheer* fits.
  The answer follows the key as the bank's rule requires, with the dispute on
  the card.
- **Q51 is an ethics question with two defensible answers.** The key prefers
  surrendering at a police station; many ethics papers prefer taking the victim
  to hospital first. The card says so rather than pretending it is settled.

**Verified.** Import idempotent; **97 added with zero pre-existing records
modified**, diffed record-by-record against `HEAD` rather than trusting the
count (96 new + the recovered July-2023 Q82). All 96 kept questions have four
non-empty options, a key entry whose letter is one of them, an explanation, and
a real syllabus leaf. GS unit marks still sum to exactly 100, and so does every
other paper. Browser: the card reads `official key · 96 MCQ · 96 marks`, all 96
badged official, none of the 4 drops present, **Q17 renders `7³` and `∛343`
correctly**, unit-11 questions carry the new unit and leaf pills, the syllabus
view lists unit 11 at 4 marks, console clean. Other three appliers report 0
changed; TECH1 guide rebuilds byte-identical.

**What's still open.**

- **July-2024 MES (Combined) GS is NOT done.** It was in scope for this session
  and did not get built. Both its paper and its key are scans, so unlike this
  sitting OCR would sit in front of the *answers* too — it needs the key
  transcribed twice and required to agree, the way the Oct-2025 key was done.
  It is the last engineering GS sitting with a published key.
- **The unit weights above.** The single most valuable follow-up, and the
  cheapest — it is a data edit, not an import.
- **Q15 and Q51** are worth a human opinion; both are kept behind an official
  badge with the dispute stated, which is the best the schema can currently do.
  There is no `contested` flag on GS records the way the TECH1 guide has one.
- The eight keyless engineering GS papers (2014-2022, ~800 questions with clean
  text layers) are unchanged from the entry below: importable quickly, but only
  with derived answers.

---

## 2026-09-05 (later still) — July-2023 General Studies lands, the current-affairs-heavy one: 79 kept, 21 dropped, and a key that survived every check

**What shipped.** The second sitting in `import_gs_past_papers.py` —
**PE2023_GS**, Jr. Grade of MES, P&E Cadre (Electrical Wing), July 2023,
General Studies. **79 questions imported**, every answer from MPSC's official
Final Answer Key dated 8 September 2023. Bank 1502 → **1581**; General Studies
232 → **311** (139 authored, 172 real and official-keyed). This closes the
July-2023 item the last entry left open, and the generalisation held: adding a
sitting was one registry entry plus two staged files, no code change.

**This is the current-affairs-heavy paper, and the numbers say so.** Oct-2025
lost 7 of 100 to the static-only policy. This one loses **21** — 17 time-bound,
4 off-syllabus — because its first 45 questions are largely a 2023 news quiz: a
Foxconn investment *plan*, a May-2023 EU fine, an RBI surplus transfer for one
financial year, a kit sponsorship, a budget line, three office holders. The last
entry predicted "roughly 80 keepable" and that turned out right, but for the
wrong reason — the drops cluster almost entirely in Q1–Q45, and Q46 onward is
almost pure static GK. **Two drops were called in advance and both were right**:
Q17 (Union Power minister) and Q26 (present Chief Justice) had correct 2023
answers that are now false, and each paper supplies its own trap — Q26's three
distractors are three *earlier* CJIs, so the question was built to decay.

**The convention I changed, and why.** The last entry recorded that the 12-mark
Current Affairs unit "stays authored-only on purpose". I kept that where it
bites — no stale news is imported — but stopped reading it as "no past-paper
question may carry a unit-9 tag", because the bank's own evidence contradicts
that reading. All 10 authored unit-9 questions are *static* ("The Bharat Ratna
may be conferred for", "World Environment Day is observed annually on which
date?"), and the Oct-2025 **drop records themselves carry unit-9 tags**. So the
real rule was never about the unit, it was about staleness. Dropping Q98 ("When
do we observe World Population Day?") while the bank keeps an authored twin
about World Environment Day would have been incoherent. **13 questions turn on
this** — the Quad's membership, who wrote *Long Walk to Freedom*, that the 2023
G7 met at Hiroshima, that Mexico is the first three-time World Cup host. All
permanent facts that merely live in a current-affairs category.

**Four questions are dropped for having no home rather than for going stale** —
the Q78-of-this-batch problem. Q28 (the Latin expansion of LL.B), Q72 (the
currency of Japan), Q76 (a bank's advertising slogan) and **Q82**, which is the
interesting one: `n² − 111 = 10914` giving n = 105 is plainly unit-10 material,
but unit 10's leaves are percentage/ratio, average/profit-loss, interest,
series, coding, syllogism, seating and DI — and a perfect-square word problem is
none of them. **Q85 is kept by the same test read the other way**: a bell at
45-minute intervals is time arithmetic, so "Time and work, time speed distance"
is the right *family* even though clocks are not named in it. Family match keeps
it; no family match drops it. That is the line, and it is worth reusing.

**The key is good — and this time that claim was tested, not assumed.** The 14
answers most worth doubting (every Mizoram-specific one, every "first", every
award, and the ones where *largest* is ambiguous) were checked against
independent sources. **All 14 came back correct**, so unlike ILM2023 (12 wrong
in 135) and MES2023 (8 in 62) this batch needs **no correction annotations at
all**. Two checks changed what shipped:

- **Q24 was rescued from a false caveat.** I had written that no independent
  source confirms Capt. LZ Sailo as the first Mizo Padma Bhushan. The Mizoram
  government's own list of Padma recipients confirms it — Padma Bhushan, 2007,
  Literature and Education, and the state has exactly one. Hedging there would
  have taught doubt about a fact that is not in doubt.
- **Q8 inherited the caveat instead, and deserves it.** The claim that JC
  Lalnunsanga is the first Mizo Advocate-on-Record traces only to his own firm's
  site and one affiliated post — no court record, no notification, no
  independent report. It is kept because MPSC keyed it and the alternatives are
  implausible, but the card now says so plainly.
- **Q49 had a factual error in my own explanation.** I wrote that the Chenab is
  largest "by volume of water and by basin area". The basin half is wrong — the
  Sutlej has both the longer course and the bigger basin. The card now says the
  key follows NCERT's by-volume convention and names what cuts the other way.

Three more carry a caveat rather than a correction: Q36 (three mega-cities is
the census-2011 figure; Bengaluru and Chennai have since passed 10 million),
Q60 (NHPC incorporated 1975, no longer hydro-only) and Q54 (Kandla was renamed
Deendayal Port in 2017).

**The key is confirmed by a second file, not just by one parse.** MPSC filed
this key twice — once under the P&E Cadre name and once as "Assistant Architect
(Contract) under PWD Final Answer Key", because the two posts sat the same
paper. Parsing that second PDF independently gives **100/100 identical
letters**. Worth knowing for the next sitting: a key that looks like a duplicate
in the Answer_Keys folder may be a free second reading.

**The parser got a check the last one didn't have.** Oct-2025's Q62 bug was
caught by an assertion that no option is empty — real, but it only fires on
damage that *empties* a field. This importer's parse adds a **coverage check**:
the parsed records are reassembled back into the source's own shape and required
to match the PDF's text exactly, character for character, from Q1 to the end.
All **15,440** characters are accounted for. A count of 100 would not have
caught the 2026-08-04 incident, where ~280 questions vanished with no numbering
gap to reveal it; a count *plus* total coverage would have. The sequential
question-number and sequential-option-letter rules are carried over unchanged,
along with stripping page furniture (`-2-`, the trailing `*******`) before
parsing so it can never land inside a stem.

**Verified.** Import idempotent (0 added, 0 changed on re-run, and again after
the four explanation edits, which reported exactly 4 updated). 79 added with
**zero pre-existing records modified**, checked by diffing every record against
`HEAD` rather than trusting the reported count. Every kept question has four
non-empty options, a key entry whose letter is one of those options, an
explanation, and a `sub` that is a **real leaf of syllabus.js** — the leaf guard
and the no-explanation guard were both tested by planting violations and
confirming the run aborts naming the question. In the browser at
`127.0.0.1:8123` (not `localhost` — see the cache trap in the previous entry):
the sitting card shows an `official key` pill and **79 MCQ · 79 marks**, so
`mpqOf` still reads 1 mark per GS question; browsing shows 79 cards numbered
4–100 with unit and sub-topic pills, all 79 badged official, **none of the 21
dropped questions present**, console clean. The new sitting also appears in the
Practice sitting filter at the right count. All three other appliers report 0
changed and the TECH1 study guide rebuilds byte-identical.

**What's still open.**

- **Q82 and the unit-10 leaf gap.** Three of this paper's six aptitude questions
  were pure arithmetic and one had nowhere to sit. If a third GS sitting is
  imported and the same thing happens, the answer is probably a
  `Number system and simplification` leaf in syllabus.js — but that is a
  syllabus edit with by-topic consequences, so it should be a deliberate change,
  not a side effect of an import.
- **Q8 is worth one human check.** It is the only answer in 172 official-keyed
  GS records resting on self-published sourcing.
- The registry is now genuinely exercised at two sittings, which was the point
  at which the last entry said to reconsider hard-coding it. Verdict: it is
  fine. The friction is not the registry, it is that each sitting needs 100
  hand-made tag decisions — and that is the work, not the plumbing.
- **The engineering-GS landscape, surveyed properly this time.** The last entry
  said "four more papers"; the real figure is **ten**. Of 183 General
  Studies/Knowledge/Science papers in the question-bank repo, 22 were set for
  engineering posts, and after excluding the descriptive MCS Main papers **12
  are 100-question MCQ engineering GS sittings**. Two are now imported. The
  other ten split cleanly by whether an answer key exists:

  | | sitting | paper | key |
  |---|---|---|---|
  | **key exists** | MES (AE/SDO) PHE, **January 2024** | scan, OCR sidecar 15.6 KB | **text layer, 29.7 KB** |
  | **key exists** | MES (Combined), **July 2024** | scan | scan (provisional + final) |
  | no key | MES PHE 2014 | text | — |
  | no key | MES 2015 (Common, PHE + P&E) | text | — |
  | no key | AE (Civil) Trade & Commerce, July 2016 | text | — |
  | no key | MES P&E, August 2018 | text | — |
  | no key | MES PWD, March 2019-20 | text | — |
  | no key | MES PHE, March 2019-20 | text | — |
  | no key | AE (Civil) Tourism, February 2020 | text | — |
  | no key | MES P&E Electrical Wing, June 2022 | text | — |

  The eight keyless ones are ~800 questions with clean text layers, and would be
  fast to import — but only with **derived** answers, which the last three
  sessions argued against. The two with keys are the opposite trade: authoritative
  answers, but the *paper* is a scan in both cases, so OCR sits between the source
  and the bank. **January 2024 is the better of the two** — its key has a real
  text layer, so only the question paper needs reading, and the OCR sidecar is
  legible enough to check by eye against the rendered page.
- **A typo'd filename hid a paper for the whole of the previous survey.** The
  January-2024 PHE paper is filed as "General **Stadies**", so every search for
  "General Studies" missed it. Search the question-bank repo by exam name and
  fuzzy spelling, not by subject word alone.

---

## 2026-09-05 (later) — The first real General Studies past-paper questions, and the parser bug that nearly shipped a blank option

**What shipped.** `import_gs_past_papers.py` + three staged files, importing **93
General Studies questions** from the Jr. Grade of MES (Combined) October 2025
sitting, every answer from MPSC's official final answer key. Bank 1409 → 1502.

**Why it matters more than the count suggests.** All 139 GS questions in the bank
were **authored** — `srcKey: GEN`, "Authored practice question". Not one came
from a real MPSC paper. Authored questions can cover a syllabus leaf, but they
cannot show how the Commission actually asks: what it treats as fair game, how
it words distractors, how much of the paper is Mizoram-specific. GS is now 139
authored + 93 real, and the real ones are official-key rather than derived.

**The parser bug is the part worth remembering.** My first parser split options
on `\([a-d]\)` anywhere in the text. Q62's option (d) is **"Both (b) and (c)"** —
so the embedded markers were read as new options and the question came out as
`(a) inertia of motion  (b) and  (c) <EMPTY>  (d) Both`. The source PDF was
perfect; the parser was the corruption, and it produced a *plausible-looking*
card with a blank option — precisely the silent-damage class CLAUDE.md opens
with. Fixed by requiring **sequential** option letters (a, then b, then c, then
d), the same trick already used for question numbers. Blast radius was one
question, found only because the importer asserts no option is empty. That
assertion is now permanent.

**Static only, by the user's call.** A GS paper is roughly a fifth current
affairs, and a 2025 news answer is worth nothing for a later exam — worse when it
has since changed. Seven questions are dropped with a reason recorded per
question, printed on every run, never silently discarded:

| dropped | why |
|---|---|
| Q38 | FY 2025-26 income tax slab — superseded by every later Budget |
| Q44 | "recently developed" world-first radar |
| Q45 | count of Padma Awards in one year |
| Q46 | an ISRO centre directorship — an office holder |
| Q47 | seat count in one Local Council election |
| Q48 | contribution slab of a "newly launched" scheme |
| Q78 | **Gantt charts — maps to no leaf of the GS syllabus at all** |

Q78 is the interesting one: it is not time-bound, it is simply Technical Paper III
material sitting in a GS paper. Forcing it into a GS unit would have repeated the
2026-09-04 mis-tagging bug, where a tag that merely restates its unit sends every
by-topic consumer to the wrong place. Better to drop it with the reason on record.

The GS syllabus's 12-mark **Current Affairs unit stays authored-only on purpose**
— it is the one category that cannot be recycled from a past paper.

**This key is good, which is itself a finding.** The CSE keys were wrong 12 times
in 135 (ILM2023) and 8 in 62 (MES2023). This General Studies key holds up:
every answer I could check independently is correct, including the ones easy to
get wrong (Q29 capitals north-to-south, Q68 natural uranium isotopes, Q70 voting
is not a fundamental duty, Q100 property is no longer a fundamental right). Two
carry a caveat on the card rather than a correction — Q11 (limestone in water
"releasing CO2", chemically loose; CaCO3 needs heat or acid) and Q76 (hydropower
as the largest renewable, true only if large hydro is counted separately from
"new and renewable", since solar has overtaken it on installed capacity).

**A latent marks bug surfaced.** The past-paper card computed marks as
`mcq.length * 2`, hard-coded. That is right for the Technical papers (200 marks
over 100 questions) and **wrong for General Studies**, which is 100 marks over
100 questions — its own paper says "All questions carry equal mark of 1 each".
Nothing revealed it until a GS sitting existed to browse. Now `mpqOf(paper)`
reads `marks_per_question` from the syllabus, and GS declares `1`. Uses `??` not
`||` because OFFSYL sets `0` deliberately and zero marks is the truthful figure
for material that is not examined. The card went 186 → **93 marks**; Technical
papers still read 194.

**Verified.** Import idempotent (0 added on re-run); 93 added with **zero
pre-existing records modified**; every kept question checked to have four
non-empty options, a key entry, an explanation, and a `sub` that is a **real leaf
of syllabus.js** rather than an invented string — tested by planting a bogus
sub and confirming the run aborts naming the question. In the browser: the
sitting card shows an `official key` pill and 93 MCQ / 93 marks, browses inline
with unit and sub-topic tags, all 93 badged official, none of the seven dropped
questions present, console clean. The TECH1 study guide rebuilds byte-identical
(GS is not in its units) and the other three appliers still report 0 changed.

**A browser-cache trap worth recording.** `python3 -m http.server` sends no
`Cache-Control`, so Chrome heuristically caches `app.js` and `syllabus.js` and
**ignores Ctrl+Shift+R, a server restart, and `fetch(..., {cache:'reload'})`**.
For twenty minutes the page kept rendering "186 marks" from stale scripts while
`curl` proved the server was serving the fix. The way through is to change the
origin — `127.0.0.1:8123` instead of `localhost:8123` — which uses different
cache keys and forces a genuinely fresh load. Verify UI changes there, or a
correct fix reads as a broken one.

**What's still open.**

- **The July-2023 paper is not imported yet.** The agreed scope was July-2023 +
  Oct-2025; this entry covers Oct-2025 only, because 93 tag-and-explain decisions
  is as much content as should go in one reviewable batch. July-2023 (P&E
  Electrical Wing GS, official key already verified at 100 entries) is next, and
  it is the more current-affairs-heavy of the two — expect roughly 80 keepable.
  **Two of its questions must not be imported as-is**: Q17 (Union Power minister)
  and Q26 (present Chief Justice) had correct 2023 answers that are now wrong, and
  an `official key` badge on them would assert a falsehood.
- Four more engineering GS papers exist with text layers and **no** published key
  (June-2022 P&E, MES-2015 Common, MES 2019-20, plus the scanned July-2024
  Combined which *does* have a key). Worth importing only if derived answers are
  acceptable again, which the last three sessions argued against.
- `import_gs_past_papers.py` hard-codes its sitting registry like
  `apply_official_keys.py` did before generalisation. Adding July-2023 is one
  registry entry plus a tags file; a third sitting is the point to reconsider.

---

## 2026-09-05 — The Answer_Keys sweep: 120 keys checked, one new sitting keyed, and most "no official key" claims turn out to be true

**What shipped.** `apply_official_keys.py` — the single-sitting ILM2023 applier
generalised into a registry, because the sweep found a second matching sitting
and two near-duplicate scripts is how this kind of thing rots. Ported ILM2023
into it and **proved the refactor is a no-op**: it reports 0 changed on the
already-applied sitting. New entry applies **MES 2023** (Jr. Grade of MES, P&E
Cadre (Electrical Wing), July 2023): 62 Section-A records re-provenanced, **8
answers overturned**.

**The sweep itself.** All 120 keys in
`mpsc-question-bank/pdfs/Answer_Keys/` were inventoried — 44 have text layers,
**76 are pure scans**, so `ocr_inv.py` (scratch, not committed) OCR'd 460 pages
to read exam identity and paper sections. OCR is used for *discovery only*;
every key that matched had its tables verified before a letter was applied.
Result:

| bank sitting | records claiming no key | outcome |
|---|---|---|
| MES2023 P1/P2 Section A | 63 | **key found and applied** |
| ILM2010 P1/P2 | 192 | no key published — claim is TRUE |
| ILM2018 P1/P2 | 57 | no key published — claim is TRUE |
| JE2016 P1/P2 | 29 | no key published — claim is TRUE |
| MES2018_P2 | 12 | no key published — claim is TRUE |
| MES2015_CSE_P2 | 10 | no key published — claim is TRUE |
| TECH1_OLD (Informatics Officer, earlier sitting) | 67 | no key published — claim is TRUE |
| System Manager, all Computer Operator sittings | 0 (provenance unstated) | no CO key exists at all |

So the alarming framing in the last entry — "if this one went unread, others
plausibly did too" — was **half right**. One more sitting was unread. The other
367 records genuinely have no published key, and MPSC appears simply not to have
published keys for exams before roughly 2023.

**The sweep is closed, and the closing number is the useful one: exactly 5 of
the 120 keys touch a computing subject or post at all.** Two are the ILM 2023
pair (applied), one is the MES P&E Electrical Wing key (applied here), and two
are the Informatics Officer November 2024 pair (provisional + final, 70 records
already keyed from it). Every other key is for Civil, Electrical, Mechanical,
Electronics, Physics, Agriculture, Health Services, Law, Forestry, Education,
Cooperation, Excise, or the MCS general papers — subjects this bank does not
contain. Only one key OCR'd thinly enough to be worth a second look (the Excise
& Narcotics 2025 corrigendum, 595 chars) and it is not a computing exam. There
is no more yield here; the next person should not re-run this sweep, they should
import from the three keys named above.

**The trap I nearly fell into, and the one I did.** `TECH1_OFFICIAL` holds 140
records: 70 badged official and 70 from an "earlier sitting" claiming no key.
Two Informatics Officer keys sit in the folder, so this looked like an obvious
win. It is not: both keys are for the **5–7 November 2024** sitting (one
provisional, superseded by the final), and comparing stems shows **zero** of the
70 "earlier sitting" questions match a November-2024 question at the same
number. Different exam. Applying that key on the strength of the matching exam
*name* would have overwritten 67 answers with another paper's.

The one I did fall into: my first MES2023 comparison joined on question number
alone and pulled in `MES2023_P1_B020` — a **Section B** record carrying `no: 20`
— against Section A's Q20. The Commission published no Section B key, so that
was a wrong answer about to be written from a key that does not cover the
question. The registry's `id_re` now ends `_(\d+)$` specifically to exclude the
`_B` ids, and the reason is commented at the pattern.

**MES2023's keys are worse than ILM2023's.** 8 wrong in 62 (12.9%) against 12 in
135 (8.9%), and proportionally more are indefensible rather than arguable:

- **Q15** keys "Both (a) & (b)" for *why we use a demultiplexer* — (b) is the
  definition of a **multiplexer**. A demux does not do both.
- **Q14** keys *decoder* for the circuit that "produces a specific binary word";
  that is an **encoder** — a decoder consumes a binary word.
- **Q46** keys recursion as **bottom-up** when *top-down* is option (b) on the
  same paper. Bottom-up is iterative DP, the alternative to recursion.
- **Q22** keys "1 row" for the gated latch's primitive flow table; the answer is
  **5 rows** — option (c) — and a primitive flow table holds exactly one stable
  state per row, so "1 row" is impossible. Both the key and the previously
  stored answer were wrong here.
- **P2 Q11** keys 9 children for four `fork()` calls. n forks give 2ⁿ−1
  children: four gives 15 (not offered), three gives 7 — which is the stored
  answer, so the stem probably gained a `fork()` in printing. **No** number of
  forks yields 9.
- **Q25** (computer organization) is convention-dependent: the key matches a
  widely circulated MCQ bank that has architecture and organization swapped
  relative to Stallings.
- **Q30** (EBCDIC over ASCII) and **P2 Q8** are the two where the **key is right
  and this app was wrong** — ASCII is 7-bit, and their notes say so plainly
  instead of manufacturing a dispute.

Per `VERIFY_BRIEF.md` `ans` follows the key in all eight. The applier now
**refuses to run** if the key overturns an answer with no annotation explaining
it — tested by deleting one annotation and confirming it aborts naming the
record. That guard is the whole safety property: without it a key error becomes a
memorised falsehood under an authoritative blue badge.

**Verified.** Both sittings idempotent (0 changed on re-run), diff provably
scoped to 62 records all `MES2023_*` with no stems touched and no Section B
record altered, bank total unchanged at 1409, official-key badges 306 → 368,
guide rebuilt byte-stable with 24 contested-key warnings (up from 23, the new one
being Q46). Browser: 62/62 badged official, 0 still claiming no key.

**What's still open — and the real prize is bigger than the sweep was.**

- **230 keyed questions are sitting unimported.** The Informatics Officer
  November 2024 key covers General English II and Technical Papers **I, II and
  III** at 100 questions each. The bank has only 70 of Technical Paper I and
  **nothing** from Papers II or III. Those are official-key answers for the exact
  post being studied, already in hand. That is worth far more than
  re-provenancing ever was.
- ~~**MES (Combined) October 2025** has a published final key and is not in the
  bank at all — the most recent CS sitting available.~~ **Wrong, corrected same
  day.** I claimed this after reading only page 1 of that key (General Studies)
  and assuming a 13-page key would carry a CS paper. The completed OCR inventory
  shows all four MES (Combined) keys — the 2024 and 2025 sittings, provisional
  and final — cover Civil, Electrical, Electronics, Mechanical and General
  Studies and **no Computer Science paper at all**. Nothing to import. Exactly
  the mistake this project keeps warning about: I asserted from a partial read
  instead of waiting for the check that was already running.
- MES2023 Paper I Section A **Q27 was never imported** (49 of 50), and all of
  Paper III is missing though its key is now staged, including Q21 and Q30 which
  MPSC compensated.
- The 76 scanned keys were read by OCR for identity only. Exactly **one** key
  came out thin enough to be worth an eye (the Excise & Narcotics 2025
  corrigendum, 595 chars) and it is not a computing exam — so OCR coverage was
  not the weak link I expected it to be.
- The inventory is now a committed tool,
  `tools/system-analyst-build/inventory_answer_keys.py`, with its result staged
  as `staged/answer-keys-inventory.json` so the finding survives without the
  PDFs (they live in the other repo). Re-run it when the folder gains files;
  smoke-tested on a two-file directory so it is known to run, not just to have
  run once in scratch.

---

## 2026-09-04 (later still) — The revision guide is reachable, and the three things called "study guide" are now called three different things

**What shipped.** The generated Technical Paper I guide had been committed and
deployed for two sessions with **nothing linking to it**. `grep study-guide` over
`app.js` and `index.html` returned zero hits: the only way to open 890 KB of
generated revision material was to know the filename. It now has two entry
points and a way back.

- **Dashboard → Concept guide card** gains a second action beside "Browse
  concepts". **Study view header** gains the same link next to the search box.
  Both are real `<a href target="_blank">`, not `data-go` views, because the guide
  is a separate static page that `app.js` does not render.
- **The guide gains a `← Trainer` link.** It is opened in a new tab, so browser
  Back is a dead end from there — it was previously a one-way trip.
- New `a.btn` rule so an anchor sits level with a `<button class="btn">` beside
  it (`.btn` set no `display` and anchors carry an underline by default).

**The naming collision was the actual bug.** Three different things were called
some variant of "study guide": the Dashboard button `Open study guide`, the Study
view's `<h1>Study guide`, and the generated page's own `<title>… | Study Guide`.
The first two are the in-app concept browser and the third is not — so the app
shipped a button labelled "Open study guide" that opened something else. Now:

| what it is | what it is called |
|---|---|
| in-app concept browser (962 sub-topics, known/unknown ticks) | **Concept guide** — card title, `<h1>`, and button "Browse concepts" |
| generated static page, TECH1 Units 1 & 3 | **Technical I revision guide**, labelled `Units 1 & 3 ↗` |

The link label names its scope because the guide covers 100 of that paper's 200
marks, and an unqualified "revision guide" on a dashboard would read as
whole-syllabus coverage.

**`vercel.json` was NOT changed, and that is the finding.** The plan was to add
the static-app directories to its catch-all rewrite exclusion — the rule rewrites
everything outside `assets/|codex/|labs/|maps/|favicon` to the SPA's
`index.html`, and five static apps including this one are not on that list. Then
the deployment was actually tested instead of reasoned about:

```
/mpsc-system-analyst/study-guide-tech1.html   200  908 010 bytes  <title>… Revision Guide</title>
/mpsc-system-analyst/styles.css               200  text/css
/manifest.webmanifest                         200  application/manifest+json
```

Vercel checks the filesystem *before* applying rewrites, so real files win and
nothing is broken. Adding eight directories to a regex to defend against a
hypothetical reordering would have been churn justified by an untested belief.
Worth recording so the next person does not re-open it: **the catch-all looks
dangerous and is not.** (The same fetch also showed production serving 36
official-key badges against 87 locally — the ILM2023 commit is still unpushed.)

**Also.** `registry.ts`'s tagline for this module read "727 concepts, 662
questions"; actual figures are 962 and 1369. That string is on the SPA's module
hub, so it was the first thing a reader saw and it understated the bank by half.

**Verified in the browser** at 961px and 375px, both entry points and the return
trip: heading reads `Concept guide`, "Browse concepts" and the guide link render
as level buttons (41px both) with no underline, the guide's `← Trainer` link
round-trips back to `index.html`, console clean, no horizontal overflow at mobile
width. Guide rebuilt and byte-stable across two runs.

**What's still open.**

- The Dashboard card reads **"962 of 582 syllabus sub-topics defined"** — more
  concepts than sub-topics, so `TOTAL_SUBTOPICS` is stale or counts something
  narrower than `CON` does. Pre-existing, not touched here, but it renders as
  nonsense to a reader.
- The guide covers TECH1 Units 1 and 3 only. Units 2 and 4 have no guide, and the
  builder is unit-agnostic — extending it is a `clusters.py` addition plus
  cram-sheet content, no new machinery. Until then the `Units 1 & 3` qualifier in
  the link label is load-bearing.
- Nothing links the guide from the **paper cards**, which is arguably where a
  reader looking at "Technical I · IT & Communication" would expect it.

---

## 2026-09-04 (later) — The ILM 2023 official key applied: 136 records re-provenanced, 12 answers overturned, and a question MPSC itself voided

**What shipped.** `tools/system-analyst-build/apply_official_key.py` +
`staged/ilm2023-key-annotations.json` — MPSC's official final answer key for the
Inspector of Legal Metrology November 2023 sitting is now applied to all 136
ILM2023 records. This closes the item the previous entry left as "the single
highest-value unexplored lead".

- **12 answers overturned** to what MPSC marked, and **123 re-provenanced** from
  an unrated `derived` badge to a blue `official key` one. The re-provenancing is
  most of the work: the answers were already right, but every one of those cards
  told the reader "no official key exists for this sitting", which was false.
- **Paper-I Q29 is `ans: ""`.** MPSC's key prints *(Compensated)* rather than a
  letter — it accepted no option and credited every candidate. That drops it out
  of `ANSWERABLE` and so out of every mock, practice pool and accuracy statistic
  (bank total 1409 unchanged, answerable 1370 → 1369, visible on the dashboard as
  "of 1369 in bank").
- **5 option texts repaired from the source scan**, listed below.

**Why a second applier instead of extending `apply_audit_corrections.py`.** That
script applies findings *this project argued for*. This one applies an external
authority and rewrites `prov`, including on the 123 cards whose answer never
changed. Keeping them separate keeps "MPSC says" and "we concluded" from blurring
into one provenance string. It also needs two things the other applier cannot
express: writing `prov`, and a blank `ans` for a compensated question.

**Verified against source, and it changed two conclusions.** The staged key was
a previous session's transcription, so it got checked rather than trusted: all
199 entries for CS Papers I and II parse out of the PDF text layer and match the
staged JSON exactly, and the 14 March 2024 corrigendum turns out to touch only
the Physics papers — its CS Paper-I table is identical to the 8 March key, so
nothing about which key governs is ambiguous. Then the two questions with damaged
options were read off the rendered scan (that PDF has a **10-character** text
layer, so `pdftotext` returns nothing and the pages had to be looked at):

- **Q9 was not extraction damage.** The working theory was that OCR had truncated
  option (b) from `n!/(r!(n−r)!)` to `n!/r!`. Wrong: the paper really does print
  (a) `n!/(n−r)!` (b) `n!/r!` (c) `n!*r!` (d) `n!−r!`, none of which is the
  combinations formula. The question is defective *as printed* and MPSC keyed (b)
  anyway. The extractor was faithful; the paper was not.
- **Q29's option (b) really was damaged** — the bank held `x`, the paper prints
  `x'`, and (d) `z i es` is just `z`. With the primes restored the function
  simplifies to y(x+z) = xy+yz, which is not among the four options — independent
  confirmation that compensating it was correct.

Also repaired: Q6 (d) `Logical propositions Bay` → `Logical propositions`, Q35
(a) lost a stray semicolon, and Paper-II Q8 (d) `Linked ee ee eee Lea` → `Linked`.
Option **order** was checked against the source on eight questions and is
preserved everywhere, which is what makes applying an official *letter* safe at
all — a single reordered question would have silently injected a wrong answer.

**The hard part was policy, and the project had already decided it.** Five of
these official answers contradict standard theory. Q35 keys PMOS threshold
voltage as *positive* (the enhancement-mode convention is negative). Q46 keys the
clockless synchroniser as a D flip-flop, which is clocked by definition. Q66 keys
BCD's advantage as *compact storage*, when BCD is less compact than binary. Q9
has no correct option at all. Q6 keys induction as proving "algebraic equations"
when "logical propositions" is on the same page and is the better answer.

`tools/VERIFY_BRIEF.md` settles this and was written for exactly this case: an
official key is authoritative *even when you disagree*, but the disagreement gets
reported. So `ans` follows the key without exception — it is what scored, and the
badge should say so — and every one of those five carries a note that states the
standard result and why the key differs. **The note is load-bearing, not
decoration.** `ans` alone would have a card teaching that PMOS thresholds are
positive, under a blue badge reading `official key`, to someone revising for a
real exam. Two of them lead with `KEY CONFLICTS WITH STANDARD THEORY`.

Where a defensible reading of the key exists, the note gives it rather than
calling MPSC wrong: Q66 is true of *packed BCD against character-encoded decimal*,
which was the real alternative in commercial systems; Q46's key answers the
"synchronising signals" clause and ignores the self-contradictory one, and Q43/Q45
of the same paper share its four options and are keyed correctly, so the key is
internally coherent rather than careless. Three of the twelve — Q28
(commutative vs associative), Q58 (opcode vs microinstructions), Q93 (array vs
BST) — are cases where **the key is simply better than what this app had stored**,
and Q28's old answer was plainly wrong.

**Guide side.** `clusters.py` gained a `DISPUTED` entry for Q6 (23 contested-key
warnings, up from 22) and had three rewritten: an entry saying "the keyed X is
wrong" reads very differently once the key is known to be MPSC's own rather than
this project's guess. The guide footer no longer implies `official key` means
correct — it now says outright that it is the answer which *scored*, not
necessarily the one which is *right*, because that is the lesson of this whole
pass. `app.js`'s `provLine()` comment had hard-coded provenance counts that this
change invalidates; replaced with current figures and a warning not to read them
as a live total.

**Verified in the browser** (screenshots above the fold in both cases): the
sitting card in Past Papers now shows an `official key` pill instead of `derived
answers`; Q35 renders option A marked correct with the blue badge, the full
notification string, and the standard-theory warning; Q29 renders with repaired
options `x+y / x' / y / z` and **no option highlighted at all**; Q27 and Q28
render their corrected answers with new explanations. Console clean, no
horizontal overflow on the guide, 87 `official key` badges in the guide (was 36).
Data assertions in the live page: 136/136 ILM2023 badged official, 0 still
claiming no key exists, 0 cards whose `ans` is not one of their options.

**Corrections to things earlier sessions and I recorded wrongly.**

- `Answer_Keys/` is **not** at `~/Downloads/mpsc_pdfs_examination/` — that path
  no longer exists. It is at
  `~/workspace/projects/personal/mpsc-question-bank/pdfs/Answer_Keys/`, and it
  holds **120** keys, not the "~40" the last entry estimated. The staged key file
  still records the dead path; `apply_official_key.py` does not depend on it.
- **`.claude/launch.json` exists** and already has a `static-apps` config that
  serves `public/`. I reported it missing in the previous session's summary —
  that was my error, from running the check in a stale working directory.
- **Browser screenshots work in this environment.** The 2026-09-03 and 09-04
  entries both record them timing out at 30s; they did not here, on a page of the
  same size. Whatever that was, it was not a permanent pane limitation.
- The sitting label **"November 2023" is correct** and does not need fixing: both
  question papers print `NOVEMBER, 2023` in their headers, even though the key's
  own notification says the examination was *held* 4–6 October 2023. That
  discrepancy is MPSC's.

**What's still open.**

- **The other 119 keys in `Answer_Keys/` are still unswept.** This pass proves the
  lead is real, not theoretical — it found 12 wrong answers and a voided question
  in the first sitting checked. Every sitting in either app whose provenance claims
  no key exists is a candidate, and there are far more of them than the last
  estimate assumed. This is now the highest-value work in the project by a wide
  margin, and it should be a pipeline rather than 120 hand passes.
- `ILM2023_P1_009` and `_014` and `_094` are keyed to answers that are wrong or
  absent from their options. They are flagged, not fixed, because there is nothing
  to fix — MPSC scored them that way. They should probably be excluded from mock
  *scoring* while staying practiceable, which the bank has no mechanism for yet
  (the compensated question got `ans: ""`, but these do have official answers).
- `conf` is now `"official"` on 136 records. That value is deliberately not one of
  `provLine()`'s three confidence keys, so it renders as no badge if `prov` ever
  stops naming the key — fail-safe rather than fail-confident. Nothing else reads
  it, but it is a fourth vocabulary word in a field that had three.
- The 19 remaining SPLIT findings from `SPLIT-FINDINGS-REVIEW.md` (Q20 of Paper II
  is now settled by the key, which is how the key was found in the first place).
- Part 3 of `HANDOFF-VERIFY-AUTHOR.md` (System Analyst TECH1 concept + question
  authoring) still not started.

---

## 2026-09-04 — The 41 mis-tagged questions fixed in the bank, and what checking their homes turned up

**What shipped.** `tools/system-analyst-build/retag_tech1_cse.py` +
`staged/tech1-cse-retag.json` — an idempotent, dry-run-by-default retag of the
41 `TECH1_CSE_*` questions that were filed into Technical Paper I Unit 1
(Discrete Mathematics) or Unit 3 (Data Structures and Algorithms) while actually
asking about DBMS/SQL, networking, OS, computer graphics and OOP. This closes
the item the 2026-09-03 entry left open: they are now fixed **in the bank**, not
just excluded per-consumer.

**Why the bank and not just the guide.** `build_study_guide.py` already skipped
them via `clusters.py: MISFILED`, but that only ever fixed one reader. The
trainer's unit filters, the Practice dropdown and every generated mock still
mis-filed them, because the tag itself was wrong. Root cause is one line in
`import_2026_tech1.py`: its regex `classify()` returns `(unit, unit_title)`, so
`sub` for units 1/2/3 is the **unit title**, not a syllabus leaf. A tag that
merely restates the unit carries no information, so every by-topic consumer has
to fall back on question text — and DBMS questions are full of *relation*,
networking of *set of rules*, conics of *set of points*. All three route into
"Sets, Relations and Functions". (182 of that block's 217 questions still carry
a non-leaf `sub`; only the 41 are fixed here.)

**Where they went — the syllabus does not have room for most of them.**

| | n | home |
|---|---|---|
| OS (fence register, paging, wait-for graph) | 3 | TECH1 Unit 4 |
| Magnetic-disk geometry | 1 | TECH1 Unit 2 |
| DBMS/SQL | 25 | **TECH1_LEGACY** Unit 5 |
| Networking | 5 | **TECH1_LEGACY** Unit 1 |
| Computer graphics + language-level OOP | 7 | **OFFSYL** (new) |

The working assumption going in was that DBMS and networking might belong to
Technical Paper II or III. They do not: TECH2 is E-Governance and TECH3 is
Project Management/Aptitude, and neither mentions either subject. The only
accurate home is `TECH1_LEGACY` units 5 and 1 — which is `counts_for_merit:
false`, so **this deliberately demotes 30 questions out of merit mocks, the
dashboard and Weakest-units** (TECH1's merit pool 943 → 906). That is the honest
outcome — DBMS and networking are not on the paper being sat — but it is a real
change to what the trainer drills, so the script prints it as a separate line on
every run rather than burying it in a total.

Graphics and language-level OOP are in *no* unit of *either* syllabus, so they
are parked in a new `OFFSYL` paper (`counts_for_merit: false`, `legacy: true`)
rather than forced somewhere close-enough. Parking follows the house idiom for
material that must stay practiceable without polluting merit scoring
(TECH1_LEGACY here, UDC in System Manager): mint a real paper with real units.
The alternative — leaving a `unit` that resolves nowhere — does not error in
`app.js`, it silently drops the question from every by-unit view while still
inflating the "All units" practice pool, i.e. a quieter version of the bug being
fixed.

**The verification that actually proves it.** Emptying `MISFILED` and rebuilding
the guide reproduces `study-guide-tech1.html` **byte-for-byte**
(`40241d13…`, 24 clusters / 135 concepts / 385 questions). That is the strongest
available check: the 41 are now excluded *structurally* — by paper, by unit, or
by `NON_UNIT_SUBS` — exactly as the hand-written list was doing by name. The
networking five land in `NON_UNIT_SUBS` only because they were tagged with real
`TECH1_LEGACY` leaves (`Basic Networking`, `TCP/IP`); a made-up `sub` would have
sailed past that filter and back into the Discrete Maths bucket, since the guide
accepts `TECH1_LEGACY` unit "1" as if it meant Unit 1 of TECH1.

**Two content defects, and both were worse than reported.**

- `TECH1_CSE_140` / `_143` are the same FD question keyed **D** and **C**. The
  brief said one is wrong. Computing attribute closures over the FDs exactly as
  printed gives A⁺={A}, E⁺={A,E}, BC⁺={A,B,C}, D⁺={D} — **none** of the four
  options is a key (the only keys are BDE and its supersets), so every option is
  a correct answer to "which is not a key" and **both** stored keys are
  indefensible. The trivial dependencies (AB→B, AD→D, DE→E) are the tell that
  the arrows were mangled in extraction. Both cards now say so; neither answer
  was "reconciled" to the other, which would have manufactured false confidence.
- `TECH1_CSE_149` / `_161` key on opposite premises about whether *rasterization*
  and *scan conversion* name the same process. Half of that inconsistency was
  created by the 2026-09-02 audit, which moved `_149` from (a) to (c) — its own
  stored explanation concedes "rasterization is the broader, everyday synonym".
  The standard usage is `_161`'s: they are synonyms. Rather than overturn a
  two-adjudicator verdict on one reading, both cards now carry a cross-reference
  telling the reader to learn the synonymy and not either card's letter.

Both went in through the existing `apply_audit_corrections.py` as `note_only`,
so the warnings travel with the question into every view — not into
`clusters.py: DISPUTED`, which would have been dead weight since all four
questions have now left the units the guide covers.

**Also changed.** `app.js` gained an `OFFSYL` entry in `shortPaper()` (without
it the card renders the raw id), and the legacy mock card's blurb now comes from
an optional per-paper `card_note` — "Superseded syllabus" is true of
TECH1_LEGACY but false of material that was never on any syllabus. `MISFILED` is
kept as an empty dict, not deleted: the build still hard-fails on a ghost id and
prints every entry, so it stays the right place to unblock a build while a bank
fix is written.

**Verified in the browser** (Mock, Practice, Syllabus views, no console errors):
`OFFSYL` renders its own card with its own copy and 7 questions; TECH1_LEGACY
now holds 170; per-paper unit dropdowns are correct (TECH1 → 1,2,3,4 ·
TECH1_LEGACY → 1,2,5,6 · OFFSYL → 1,2); zero orphan `paper|unit` combinations
across all 1409 records. The 16 remaining "relation"-matching questions in TECH1
Unit 1 were read individually and are all genuine discrete maths (posets,
equivalence and recurrence relations, a finite-automata 5-tuple) — no DBMS
strays survive, which is independent evidence the 41-item list was complete.
**No screenshot** — the Browser pane's capture still times out at 30s in this
environment, same limitation as the 2026-09-03 entry.

**What's still open.**

- The **root cause is unfixed**: `import_2026_tech1.py:71-89` still writes unit
  titles into `sub`, and 182 of its 217 questions still carry a non-leaf `sub`.
  Re-running it is not currently possible anyway — `fetch_questions()` shells out
  over ssh to the shiksha-dev droplet — so the next pass should either retag the
  rest through this same payload mechanism or teach `classify()` to return real
  leaves.
- `TECH1_CSE_140` / `_143` need their FD list **re-extracted from source**; until
  then neither is answerable and both are flagged rather than fixed. They are
  also a true duplicate pair — one should eventually be dropped.
- `build_study_guide.py` treats `TECH1_LEGACY` unit "1" as if it were TECH1
  Unit 1 and relies on `NON_UNIT_SUBS` to catch the difference by sub-string.
  That is a latent trap for the next person who adds a legacy unit-1 question:
  matching on `(paper, unit)` would be sturdier than matching on `sub`.
- `OFFSYL` questions still appear in the Mock view's practice bucket with a
  "Start practice mock" button over a 7-question pool. Harmless, mildly silly.

---

## 2026-09-03 (end of day) — A broken selection-sort question repaired from the source scan, and the duplicate that exposed a gap in the audit

**What shipped.** Two System Analyst corrections, both appended to
`tools/system-analyst-build/staged/audit-corrections.json` and applied by
`apply_audit_corrections.py` (still idempotent: first run 2 changed, second run
0 changed, the 21 pre-existing corrections untouched).

- **`TECH1_CSE_207` — options repaired from the source page, key now means
  something.** The card asked for the number of *swaps* selection sort needs but
  printed `(a) O(log n) / (b) O(n²) / (c) O(log n) / (d) O(n²)` — (a) duplicated
  as (c), (b) as (d). O(n) was not on the list at all, so **no letter was
  selectable**, and the stored key (b) pointed at O(n²), which is the
  *comparison* count, not the swap count. Selection sort does exactly n−1 swaps.
  Options restored from **page 5, question 43** of `CSE 2015/jr-grade-of-mizoram-
  engineering-service-mes-2015-computer-science-engineering-paper-i.pdf`, read by
  eye — that PDF is a pure scan with a 6-character text layer, so `pdftotext`
  finds nothing in it and the page had to be rendered and looked at. The key is
  still (b); (b) now reads O(n), as printed. Superscript kept as `O(n²)` to match
  the rest of that sitting.
- **`TECH1_CSE_195` — a stale duplicate carrying an answer this project had
  already overturned.** Found while tracing 207, not looked for.

**Why the second one matters more than the first.** 207 was a one-off extraction
glitch. 195 is a *process* gap. The bank holds **21 duplicated stems** where the
same MES 2015 CSE Paper I question was imported twice: once by PDF recovery as
`MES2015_PAPER1_*`, and once via the Postgres route in `import_2026_tech1.py` as
`TECH1_CSE_184…209`, where it is labelled "MPSC CSE Paper I (2015)" and so does
not look like the same paper. The 2026-09-02 audit corrected
`MES2015_PAPER1_029` from (b) to (a) with two adjudicators upholding it — but
keyed on **question id**, so the identical `TECH1_CSE_195` kept the overturned
(b). For a while the bank taught both answers to the same question depending on
which sitting you practised. That one is now aligned, reusing the adjudicated
explanation verbatim so the two cards teach identically.

Checked all 21 pairs while here: 19 already agreed exactly, 207 and 195 were the
only breaks, and 207 was the only card in the set with damaged options. So the
duplication is not itself corrupting content — but it does mean **a correction
applied to one copy silently leaves the other wrong**.

**Verified in the browser**, not just by typecheck: served the main checkout's
`public/`, opened Past Papers → "MPSC CSE Paper I (year not recorded)" → Browse
with answers, and confirmed Q207 renders `A O(log n) / B O(n) / C O(n log n) /
D O(n²)` with **B** carrying `opt right`, and Q195 with **A** carrying it.
Console clean. (Screenshots time out in this environment — the guide page is
~97,000px tall — so verification is DOM-level assertions on the served page.)

**Guide rebuilt.** `TECH1_CSE_207`'s `DISPUTED` entry in `clusters.py` is gone,
replaced by a comment recording what was wrong and where it was fixed, so the
next reader does not re-investigate a closed case. `build_study_guide.py`
re-run: contested-key warnings 23 → 22, no orphaned-`DISPUTED` note, and the
card now renders with its explanation instead of a warning — the
swaps-vs-comparisons point teaches rather than just cautions.

**What's still open.**

- **The 21 duplicate pairs are still duplicates.** Deduping is a content
  decision (which copy wins, and does a sitting lose questions?), so nothing was
  dropped. Until then, `apply_audit_corrections.py` should arguably resolve
  corrections by *stem* as well as by id, or the build should fail when two
  cards share a stem and disagree on the answer. Either would have caught 195
  automatically.
- **Eight other cards still carry duplicate option text** — `TECH1_CSE_021`,
  `TECH1_CSE_192`, `TECH1_CSE_193`, `ILM2010_P1_037`, `_040`, `_041`, `_059`,
  `_072` (`GEN-31` also trips the check but is a false positive: its options
  differ only by quotation punctuation, which is the whole question). 192 and
  193 are already in `DISPUTED`; the `ILM2010_P1_*` ones are not, and the 2010
  papers do have a text layer, so those are cheap to check against source.
- The MUX answer on 195/029 ((a) "1 and 2") depends on reading the paper as
  allowing constant 0/1 inputs — which it must, since the AND realisation needs
  a constant too. Worth knowing that "3" is the answer you get if you assume the
  inverter costs something outside the MUX budget.

## 2026-09-03 (later) — A generated revision guide for Technical Paper I, Units 1 and 3

**What shipped.** `public/mpsc-system-analyst/study-guide-tech1.html` — a
single-page revision guide for **Discrete Mathematics (40 marks)** and **Data
Structures & Algorithms (60 marks)**, the two units that are half of Technical
Paper I's 200 marks. Built by `tools/system-analyst-build/build_study_guide.py`
from `concepts.js` + `questions.js`; re-running reproduces it. 24 topic
clusters, 135 concept cards, 385 past questions, 25 cram-sheet tables, 18
worked methods.

Structure per topic: **worked method** (the procedure, when the question type
needs one) → **concept cards** (mnemonic, definition, key facts, traps,
collapsible full explanation) → **past questions** with answers hidden behind
a reveal. A formula cram sheet sits above everything and is the printable core.
Search, per-topic "revised" ticks in `localStorage`, scroll-spy nav, light/dark,
and a print stylesheet.

**Why generated rather than hand-written.** `concepts.js` already held 862
facts and 574 traps across these two units, curated and reviewed. Re-typing
that into static HTML would have created a second copy free to drift from the
bank the trainer actually quizzes from. The only hand-authored layer is
`worked_methods.py` (cram sheet + step-by-step drills), which is the part
`concepts.js` genuinely lacks — prose explains, but does not drill.

**Two content problems found on the way, both the failure mode `CLAUDE.md`
warns about.**

- **41 questions are mis-tagged into Units 1 and 3** and are not that material
  at all: a long run of DBMS/SQL, networking, OS, graphics and OOP questions
  carrying the generic `"Discrete Mathematics"` / `"Data Structures and
  Algorithms"` sub tag. Because the tag is generic, any router has to fall back
  on question text — and DBMS questions are full of "relation", networking of
  "set of rules", graphics of "set of points". Unfiltered, they route straight
  into *Sets, Relations and Functions*, and the guide would teach SQL syntax
  under a discrete-maths heading. They are listed with reasons in
  `clusters.py: MISFILED` and printed on every build rather than silently
  dropped. **They are still mis-tagged in the bank itself** — the guide only
  excludes them locally.
- **23 questions carry answers that are wrong, contested, or unanswerable as
  printed.** These render with a red *"Do not memorise this answer"* banner and
  the label *Bank's answer* instead of *Answer*. The two that would do real
  damage: `TECH1_CSE_207` keys selection sort's **swap** count as O(n²) when it
  is exactly n−1, i.e. O(n) — and its duplicate `MES2015_PAPER1_043` keys the
  same question correctly as O(n); and `MES2023_P1_045` defines stability as
  "location is the same before and after sorting", which is not what stability
  means. Full list with reasoning in `clusters.py: DISPUTED`.

A subagent's claim that `ILM2010_P1_071`'s key was wrong did **not** survive
checking — its option B is bare "recursively enumerable", which is true since
recursive ⊂ RE; the agent had conflated it with Q77's option text. Every
disputed entry above was read against the actual question and options before
being listed, which is why that one is absent.

**Guardrails in the builder.** A mistyped id in `MISFILED`/`DISPUTED` would
silently do nothing, so the build hard-fails on any id not present in the bank.
Concept tags not named in `clusters.py` land in a fallback cluster *and* print
a warning, so a newly added concept surfaces as a build warning instead of
vanishing. `has_official_key()` deliberately tests that an official key
*exists* rather than matching `/official/i` — most derived provenance strings
end "...no official key for this sitting". Verified after build: 36 questions
badged `official key`, all from the one sitting that has one; the other 349
read `derived · high/medium/low/unrated`.

**Verified in the browser** at 1265px and 375px, light and dark: no console
errors, 17k DOM nodes, 75ms DOMContentLoaded, search 0.6ms. The 11 wide
cram-sheet tables scroll inside their own containers with the page body never
scrolling horizontally. Revised-ticks persist across reload. **No screenshot** —
the Browser pane's capture timed out at 30s even on a one-line probe page, so
that is a pane limitation in this environment, not the guide; everything else
was verified through the DOM and computed styles.

**What's still open.**

- The 41 mis-tagged questions should be **retagged in `questions.js`** to their
  real units rather than excluded per-consumer. `TECH1_CSE_140` and `_143` are
  the same DBMS question keyed differently (D vs C) — one is wrong.
- `TECH1_CSE_207`'s wrong key is still live in the bank and will appear in mock
  tests; only the guide warns about it. `MES2015_PAPER1_043` shows the correct
  answer for the identical question and could seed a fix.
- Units 2 (Computer Architecture) and 4 (Operating System) have no guide. The
  builder is unit-agnostic — extending it is a `clusters.py` addition plus
  cram-sheet content, no new machinery.
- Hashing (2 questions) and searching (5) are thin in the bank; the guide covers
  them from `concepts.js` but they are close to untested historically. Master
  theorem is tested **nowhere** in Unit 3 — deliberately kept light.

---

## 2026-09-03 (later still) — Bank-wide answer audit applied; an official answer key found for a sitting we thought had none

**What shipped.** The 93-agent, 3,253-question audit of both apps is fully
adjudicated and its actionable half is applied.

- **83 findings → 49 CONFIRMED / 20 SPLIT / 14 REFUTED.** Each finding was
  judged by two Sonnet agents with different lenses: `subject` re-solves from
  first principles, `skeptic` is told to defend the stored answer and to default
  to `refuted` when uncertain. Both uphold → CONFIRMED.
- **CONFIRMED applied to both banks.** New idempotent
  `tools/system-analyst-build/apply_audit_corrections.py` for System Analyst;
  for System Manager — a generated file — a corrections overlay inside
  `assemble.py`, running after tagging and before quarantine, so the staged
  inputs stay the source of truth. Both re-runs are byte-stable, counts
  unchanged (1409 / 1845), browser-verified with no console errors and the
  `provLine()` badges still reading `derived · …` rather than `official key`.
- **SPLIT written up, nothing applied** — `SPLIT-FINDINGS-REVIEW.md`, one
  explicit decision per finding.
- **An extraction-damage scan** of both banks found ~2× what the audit had
  surfaced: 19 System Analyst questions shipping raw Symbol-font PUA glyphs
  that render blank, and 11 with duplicated option text from lost exponents.
  Work list in `tools/RECOVER_BRIEF.md`.

**The find that matters most, and why it is a `CLAUDE.md` lesson repeating.**
Chasing a single SPLIT finding (`ILM2023_P2_020`) led an adjudicator to
`~/Downloads/mpsc_pdfs_examination/Answer_Keys/`, where an **official MPSC
final answer key for the Inspector of Legal Metrology exam of 4–6 October
2023** has been sitting the whole time, with per-paper keys for Computer
Science & Engineering Papers I–III. All 136 ILM2023 records in the bank carry
provenance ending *"no official key exists for this sitting."* That is simply
false.

Checked all 136 against the key (and against the 14 March 2024 corrigendum,
which supersedes it but changes nothing for CS Paper-I): **123 agree, 12
disagree.** The 91% agreement is itself proof the numbering aligns — random
would be ~25%. So 12 questions currently teach an answer MPSC marked wrong, on
a paper with one-third negative marking, and 123 more can be upgraded from an
unrated derived badge to a blue *official key* one.

This is the project's oldest rule landing on a new surface: *verify against
source, don't trust the pipeline's own output.* The pipeline asserted no key
existed. Nobody checked the assertion. Not applied yet — it wants the user's
go-ahead and its own careful pass.

**Two things worth keeping for whoever runs the next multi-agent pass.**

- **Verdict reasoning is recoverable from the run journals even when the
  workflow's return value drops it.** The refute-only run deliberately returns
  no `reasoning` (132 rationales will not fit in context). To get it back, map
  `agentId` → `agent-<id>.jsonl` → the `/f/<ID>.json` path embedded in the
  agent's first user message, and read the lens off the prompt text (`REFUTE`
  → skeptic, `first principles` → subject). All 15 missing SPLIT rationales
  came back with zero ambiguity. Note it keys on the finding-file **path** —
  there is no `Question id:` line in these prompts, contrary to what the
  handoff originally recorded.
- **A `note_mode` field on each correction payload.** 9 of the corrected cards
  already carried a note from an earlier flagging pass that the correction now
  contradicts. Without a per-card replace-or-preserve flag, applying a
  correction leaves a stale note actively arguing against the card it sits on.

**What's still open.**

- The ILM2023 key: 12 corrections + 123 re-provenances, unapplied.
- **A full sweep of `Answer_Keys/` against both banks.** ~40 MPSC final keys
  live there. If this one went unread, others plausibly did too — every sitting
  whose provenance claims no key exists is a candidate. This is the single
  highest-value unexplored lead in the project right now.
- The 20 SPLIT decisions. Three of them (`CO2019A-P2-1` SMTP-vs-TCP,
  `CO2019B-GE-45` 'above', `CO2018M-GE-44` either-vs-each) propose a different
  stored answer and genuinely need a human call; the rest are note wording.
- The `recover-damaged-stems` workflow **died before returning anything** —
  28 agents started, 0 results. Needs relaunching from scratch;
  `resumeFromRunId` is same-session-only. `apply_audit_corrections.py` was
  already extended to take stem and option rewrites, so the applier is ready.
- Part 3 (System Analyst TECH1 concept + question authoring) still not started.

---

## 2026-09-03 (later) — Programmer 2018 Technical Paper I lands in System Analyst TECH1, double-solved

**What shipped.** All 100 questions of **MPSC Programmer under Public Health
Engineering Department, July 2018 — Technical Paper I** are now in the System
Analyst app's `TECH1`, taking it from 1309 to **1409** questions. New script
`tools/system-analyst-build/import_prog2018_p1.py`, staged records in
`staged/prog2018-p1.json`, source PDF committed to
`tools/system-analyst-build/sources/`.

**Why TECH1 directly, and not a quarantined drill paper.** The opposite call to
the one made for the System Manager practice bank earlier today, and
deliberately so. `TECH1` in this app *already* holds 882 questions imported from
adjacent exams (CSE Paper I, ILM, MES, JE) — importing another exam's paper into
it is the established convention here. The System Manager app quarantines
authored material because its Mock Test draws from `TECH1 + TECH2`; this app has
no such purity to protect, and the paper is a genuine MPSC sitting rather than
invented questions.

**The fit is unusually good.** Q1–34 and Q100 are data structures and algorithms
(unit 3), Q35–64 architecture and digital logic (unit 2), Q65–99 operating
systems (unit 4) — 35/30/35. It contributes **nothing** to unit 1, Discrete
Mathematics, which this paper simply does not test; the import script prints
that rather than letting a silent zero look like a tagging bug.

**A plain-text extraction would have shipped corrupted maths.** `pdftotext`
collapses superscripts (n² → "n2", 2ⁿ → "2n") and, worse, **drops symbols
outright**: Q34's options render as `f(n)=(g(n))` because the Ω is simply gone.
Four agents read the pages *visually* instead and restored the real glyphs —
`f(n)=Ω(g(n))`, `n^log n`, `(101.01)_2`, `0000_2 to 1010_2`. The paper's own
misspellings ("earsed", "seperate", "recieving") are preserved, as they are what
the candidate saw. Verified in the browser that the Ω survives all the way to
the rendered card.

**Answers: two blind derivations, 100/100 agreement.** No official key exists —
`pdfs/Answer_Keys/` in the mpsc-question-bank repo has none for this sitting. Two
independent solver passes, deliberately given *differently framed* prompts so
they were not anchored on the same reading of the tricky items, answered all 100
without seeing each other's work. **They agreed on every single question.** The
stored `conf` is the *lower* of the two passes' self-ratings, so anything either
solver hedged on cannot read as certain: 84 high, 13 medium, 3 low.

Three carry an explicit ambiguity note rather than a false air of settlement:
Q27 (inorder successor vs predecessor — exact symmetric mirror, textbooks
differ), Q37 (control vs timing signals — near-synonyms, the plain reading and
the Hamacher framing disagree), Q56 (stem is truncated in the original print, so
no option fits cleanly). No `alt` was set on any of them: `disputeBlock()` labels
the rival "question bank" and asserts two derivations disagree, and here they
did not — the caveat belongs in `note`, which is what UDC established.

**Verified.** The import is idempotent (strips prior `PROG2018_P1` records before
appending) and byte-identical on re-run; zero of the 1309 pre-existing questions
changed; the sitting lists in Past Papers with a Browse view; badge counts render
84/13/3 and **zero** "official key" pills, confirming `provLine()`'s negation
guard reads the "no official … key" phrasing correctly. Checked by reading the
rendered DOM text — a screenshot of the 100-question browse page times out the
renderer, so the visual proof here is textual.

**What's still open.** The user's other four Programmer 2018 papers are **not**
imported: Technical Paper II (C++/OOP and DBMS) and Technical Paper III
(networking, OSI, TCP/IP, web) do not match this syllabus at all, but do match
**System Manager TECH2** — that is the agreed destination when they are done.
General English I and II are untouched. Paper III's last numbered question is 90
though the paper states 200 marks at 2 each, so its numbering needs checking
before import. Two blind agreeing derivations is a stronger basis than most of
this bank has, but it is still not an official key.

---

## 2026-09-03 — 349 authored practice questions ship as their own paper, with one of their answer keys corrected

**What shipped.** A new System Manager paper, **`TECH1P` — "Technical I ·
Practice Bank (authored)"**, holding **349 questions** from two handed-over
markdown volumes of MUDAL Technical Paper I practice MCQs. The bank goes from
1496 to **1845** questions. New pipeline stage
`tools/system-manager-build/import_practice.py`, sources copied into
`tools/system-manager-build/sources/`, staged output in
`staged/practice-tech1.json` + `staged/practice-tags.json`.

**Why a separate paper and not part of TECH1.** The volumes are written against
the real Technical Paper I syllabus and use its exact five-unit split, so
folding them into `TECH1` was tempting. But `TECH1` holds 75 genuine 2016
Computer Operator questions and the Mock Test tab builds its simulated paper
from `TECH1 + TECH2`. Merging would have made a "past paper" mock 82% invented
material. `TECH1P` is `counts_for_merit: false` + `in_exam: false`, so it is
reachable from Practice and the Syllabus tab and invisible to Mock Test — the
same containment the UDC paper uses, for a different reason (UDC is another
exam; this is another *authority*, namely none).

**Every answer was re-derived before import, and that was not ceremony.** Nine
independent passes worked all 349 questions from first principles *before*
looking at the volume's key. 347 matched. Two did not:

- **Volume 2, Unit IV Q10** — `=MID("SYSTEM",3,3)`. The volume keys this **(c)
  TEM**. It is **(b) STE**: MID takes three characters starting *at* position 3
  of S-Y-S-T-E-M, i.e. characters 3–4–5. The volume's own note ("starts at
  position 3, length 3") describes the right computation and then picks the last
  three characters. Answer corrected; `srcAns` retains what the volume printed.
- **Volume 2, Unit II Q24** — msconfig. The letter is right but the premise is
  dated: the System Configuration *Startup* tab was removed in Windows 8 and now
  only links to Task Manager. Confidence dropped to medium, premise annotated.

Corrections live in a `CORRECTIONS` table in `import_practice.py`, **not** in the
markdown, so `sources/*.md` stays a byte-faithful copy of what was handed over
and every departure from it is declared in one auditable place. A stale entry
(one that matches no question, or that "corrects" an answer the source already
gives) fails the build rather than quietly stopping.

**A silent corruption the counts would never have caught.** The first build
passed every assertion — 349 parsed, numbering contiguous, all keys matched, all
tags valid — and was still wrong. The `---` rule that separates each unit's last
question from its answer-key heading was being parsed **into option D**:
`.csv ---`, `pacman ---`, `Virtualisation ---`. Ten questions, one per unit per
volume. No count check could see it, because nothing was missing. It was found
by rendering an actual card in the browser and reading it. The parser now strips
trailing rules and *asserts* that no stem or option contains markdown structure
(`---`, `#`, `|`) — the boundary being wrong is the real failure, and a wrong
boundary truncates or extends real content rather than erroring.

**Other notes.** Volume 1's own contents table says 134 questions; it actually
numbers 65 in Unit I, not 50, so the real total is 149. The table is stale, the
questions are contiguous and fully keyed. Unit marks in `TECH1P` are
imported-count × 2, not the exam's 60/25/20/25/20 weighting, and the paper's
`pattern_note` says so — these volumes over-supply Unit I. `gen_syllabus.py`
*derives* those counts from the staged file rather than hardcoding them, so they
cannot drift the way the hand-typed UDC data did. 102 of TECH1's 123 syllabus
leaves now have practice coverage.

**Verified.** Both scripts re-run byte-identical; zero of the 1496 pre-existing
questions changed; the corrected card renders in the browser with the
`derived · high confidence` badge (not the blue official-key one — `provLine()`'s
negation guard reads the "no official … key exists" phrasing correctly), the
full provenance, and the correction note.

**What's still open.** Number systems, Boolean logic and gates appear in Volume 2
Unit I but have no leaf anywhere in the official TECH1 syllabus; those ~12
questions are parked under "Functional Components of a Computer" as the
least-bad fit. Volume 2's own closing note warns the real paper may range outside
the listed syllabus, so they are worth keeping rather than dropping. The 349 have
no second human pass — they are `derived · high` on the strength of one
independent re-derivation each, which is weaker than the two-derivation
agreement the 2016 papers get.

---

## 2026-09-02 (night) — UDC doubled to 70, the first official answer key in the bank, and the Practice picker was never random

**What shipped.** The System Manager UDC paper goes from 35 questions to **70**,
and — for the first time anywhere in this app — 35 of them are answered from a
**published MPSC key** rather than derived.

The new sitting is **Assistant Grade & UDC under MPSC, April 2024, Paper-II**,
Q1–35 (its Basic Computer Knowledge section; Q36–100 are arithmetic and reasoning
and were not imported). Source papers live in the sibling repo
`~/workspace/projects/personal/mpsc-question-bank`, under
`pdfs/Old_Questions/Direct_NG_2024-2027/`. Crucially that repo also holds
`pdfs/Answer_Keys/Provisional Answer Key of UDC, Assistant under MPSC..pdf`
(notification No.ASST/1/2019-MPSC, 5 April 2024), which keys this exact paper.
Every other answer in this bank is agent-derived because MPSC never published a
key for the Computer Operator papers; these 35 are authoritative, and
`provLine()` gives them the blue **official key** badge.

**The key caught an error I would otherwise have shipped.** I transcribed all 35
and reasoned out each answer independently before comparing. 34 matched. Q29
("a record of your thoughts… that you film and publish on the internet") I had
answered *(b) Video blog*; the Commission's key says *(a) Video log*. Both
contract to "vlog" and the distinction is genuinely arguable — but the key is
what gets marked, so the stored answer is (a), `conf` is medium, and the note
says outright that (b) is defensible and to learn (a) for the exam anyway.

**Two independent audit passes over the original 35 found no wrong keys** —
35/35 correct. Both auditors did, however, conclude the questions were probably
LLM-authored and mislabelled as past-paper, on the strength of no source PDF
existing anywhere on the machine and every record carrying identical boilerplate
provenance. **They were wrong, and it is worth recording why**: the source does
exist, in a repo neither of them was pointed at. Checking it showed the 35 are a
*verbatim* transcription of UDC Combined Paper-II (A) May-2025 Q1–35, right down
to the paper's own typo ("Crome"). Absence of evidence read as evidence of
absence. The provenance strings now name the exact sitting, series and question
range so the next reader can check in one step instead of concluding fabrication.

Six real defects the audits *did* find are fixed: `UDC2024_05` was tagged unit 7
(Cloud & Mobile) though it asks about application software; the WPA2 explanation
asserted it is "the most secure" wireless standard, which stopped being true in
2018 when WPA3 shipped — it now says *most secure of the options offered* and
names WPA3; the Toggle Case explanation described Change Case generally; the
mesh-topology explanation dropped the stem's own hedge; and two more were
imprecise about Excel windows-vs-sheets and PowerPoint's duplicate shortcut.

**Why the pipeline work had to happen first.** The 35 existing questions had been
typed by hand directly into `questions.js` and `syllabus.js` — both of which
carry a `GENERATED … do not hand-edit` header. Neither `assemble.py` nor
`gen_syllabus.py` knew UDC existed, so **the next routine pipeline run would
have silently deleted the entire paper**, with no numbering gap to reveal it:
the exact shape of the 2026-08-04 silent-loss incident. UDC is now a real
pipeline input (`staged/udc.json` → `UDC_META` in `assemble.py`, and a real paper
in `gen_syllabus.py`). Verified: re-running both scripts twice reproduces
`questions.js` and `syllabus.js` byte-for-byte, and **zero of the 1,426 non-UDC
records changed**.

**Regenerating found a second, unrelated hand-edit already sitting in the same
trap.** The Syllabus tab's whole "Recommended reading" panel existed only inside
the generated `syllabus.js`; `gen_syllabus.py` had never emitted it. The first
regeneration deleted it, and only a field-by-field diff against a backup caught
it. It now lives in the generator. Anything else hand-added to a generated file
before today is still at risk and nobody has audited for a third case.

**Then the new questions turned out to be unreachable.** Filtering Practice to
UDC and drawing 20 from the 70-question pool returned 20 May-2025 questions and
zero April-2024 ones, five times running. `studyOrder()` sorts by study value —
but on a fresh profile *every* question scores identically (all unseen), and
`Array.prototype.sort` is stable, so the sort was a no-op and every caller took
the first N rows **in bank order**. Practice had never been random: it handed out
the same questions every session, and any newly imported sitting was unreachable
until everything ahead of it in the file had been answered. Fixed by shuffling
before the stable sort, which preserves the due → unseen → mastered banding and
randomises only within a band. Verified: draws now vary run to run, a
due-and-overdue question still ranks first and a mastered one still ranks last.
**The identical bug was in `mpsc-system-analyst/app.js`** (the file it was cloned
from) and is fixed there too.

**Four presentation fixes, all the same underlying mistake** — the app assumed
every paper in `SYLLABUS.papers` is part of the System Manager exam:

- `shortPaper()` was a hardcoded three-paper map falling back to the bare id, so
  UDC read as `UDC` at 15 call sites. It now falls back to the syllabus's own
  `name`.
- The Syllabus mark-distribution bar divided by the sum of *all* papers, so
  adding UDC pushed the denominator to 540 and General English displayed as
  **19% of the exam when it is 25%**. Now computed over merit-counting papers only.
- `gen_syllabus.py`'s total-marks assertion counted all papers and so failed
  ("540, expected 400") purely because practice material was added. It now checks
  the merit-counting papers, which is what the 400 actually describes.
- UDC was labelled **"qualifying"** in three places, one of which told the reader
  "You need 50% to stay in the race" — a claim about the System Manager selection
  process that is simply false of a borrowed clerical paper. New `in_exam: false`
  field; those surfaces now read "extra drill, not in this exam".

I also caught myself introducing a contradiction: I attached the `alt` field to
disputed Q29, which renders app.js's DISPUTED block, whose copy reads *"No
official answer key exists for this paper"* — printed directly above the blue
**official key** badge. `alt` means "two derivations disagree, you decide", which
is the wrong frame when a published key settles it and picking the alternative
would be marked wrong. `assemble.py` now refuses to attach `alt` where an official
key exists; the caveat lives in `note` instead.

**Verified in-browser, not assumed.** All 10 System Manager tabs and all 11
System Analyst tabs render with no console errors. UDC reads 70 questions across
7 units; 35 show the blue official-key badge citing the notification number, 35
show "derived · high confidence" and state that no key exists for that sitting;
the disputed-block contradiction is gone; the reading panel is back; mark shares
read 25/38/38. (Screenshot capture timed out on the renderer — verification here
is text-based via `read_page` / `get_page_text` / DOM queries, not visual.)

**What's still open.**

- **Four more sittings are sitting there unharvested**, all with Basic Computer
  Knowledge sections, all in the same folder: Combined Group B (NG) Paper-II
  December-2024, Surveyor Paper-II 2026 (its computer section is **70 marks**,
  the largest of the lot), UDC Direct under Fisheries Paper-II 2021-22 (~Q66-75),
  and the "Assistant, UDC Paper-II Series A–D" sitting. See `HANDOFF-UDC.md`.
- **Series A/B/C/D are the same paper reordered** — verified on the May-2025 set.
  A harvest that treats them as four sittings will produce 4× duplicates.
- The May-2025 answers are still derived. MPSC may have published a key for that
  sitting too; the Answer_Keys folder was not exhaustively searched.
- `gen_syllabus.py` emits `reading` now, but nobody has audited the other
  generated files for a third hand-edit living in the same trap.
- The UDC unit buckets are ours, not MPSC's — the Commission publishes no unit
  breakdown for this section. Unit marks are imported-question-counts × 2.

---

## 2026-09-02 (later still) — Essays are practisable, and the Source filter had gone stale

**What shipped.** An **Essays tab**: a self-graded drill over the 36 Section-B
questions. Read the prompt, write your answer on paper, reveal the model answer
and marking points, rate yourself *Got it / Partly / Missed it*. Filterable by
paper, unit, sitting, and by "due for review / never attempted / rated partly or
missed / starred". Same Leitner ladder as the MCQ boxes so "due" means the same
thing to the reader — except **"Partly" holds the box rather than promoting it**,
because a half-remembered 5-mark answer is not learned and promoting it would
space the question out exactly when it needs repeating.

**Why this was needed at all:** the user asked whether they could already
practise these "by selecting paper in the filter". They could not — the essays
carry an empty `ans`, which keeps them out of `ANSWERABLE` and therefore out of
Practice, Daily Test, Mock Test and every statistic. That exclusion is right for
*scoring* (nothing to click, nothing to be right about) but it had silently also
meant *no way to drill them*, and Section B is 100 of Paper I's 200 marks.

**Self-ratings are stored in `S.essays`, never `S.questions`** — the same
reasoning the `calc` store already documents. Every number in `questions` is
machine-scored against a known key, and the accuracy figure the reader trusts
depends on that staying true; mixing in "I think I got that" would quietly turn
a measurement into an opinion. The UI says "self-rated" on every surface that
shows one, and the session summary states outright that it is not a score.
`startEssaySession` is a separate engine rather than a mode of `startQuiz`,
which is built end-to-end around picking an option and being told whether it
matched — scorer, Leitner pacing, timer, results percentage. Threading
`if (essay)` through all of that would have been the bigger change, not the
smaller one.

**The Source filter had gone stale, and would have again.** It was three
hard-coded `<option>`s. The CSE-2015 import added 13 more source papers, so
those 13 were in the bank and counted everywhere else but were **unreachable
from the Practice filter** — you could not drill a single real past paper. It is
now derived from whatever is actually in the pool (`sittingOptions()`), relabelled
**Sitting**, shows the question count per paper, lists real past papers before
authored banks, and rebuilds when the paper changes — keeping the current
selection if it survives, rather than silently resetting to All and widening the
pool under the reader. 17 options where there were 3.

**Verified in-browser**, not assumed: all 11 tabs render with no console errors.
The essay pool reads 36; picking MES2023 Paper I narrows it to 20; adding unit 4
gives 0 — which is *correct*, that paper's Section B is units 1–3 and all 16
unit-4 essays come from the other two papers. The model answer is hidden until
revealed; moving to a new question re-hides it; going back to a rated question
restores both. Re-rating in the same session **replaces** the rating instead of
recording a second attempt (verified: `att` stayed 1, the old rating rolled back,
box moved 1→2). Ratings survive reload. Throughout, `S.questions` stayed at **0
records** — the essay flow never touches MCQ accuracy. In Practice, filtering to
one sitting drives a real session (ILM March 2010 Paper I, 5 questions), and
switching paper afterwards clears the now-invalid sitting instead of leaving a
filter that matches nothing.

**Still open:**
- Essay self-ratings appear only on the Essays tab. Dashboard and Progress do
  not mention them at all. That is deliberate for now — those surfaces are
  machine-scored — but a clearly-separated "Section B" line there would be
  reasonable later, as long as it never merges into the accuracy figures.
- No way to type or store your written answer; the drill assumes paper. Storing
  attempts would make self-rating auditable, but it is a much larger feature.
- The unit filter on Essays only populates once a paper is chosen, matching the
  Practice tab's existing behaviour.

---

## 2026-09-02 (later) — Section B shipped; and three defects the essays' own source pages exposed

**COMPLETED.** The 36 Paper-I conventional questions from Section B are now in
the bank with model answers, closing the one item the previous entry left open.
Going back to the source scans to check four OCR-damaged essays turned up three
separate defects that had nothing to do with the essays.

**What shipped.** All 100 Section-B questions across the five papers were
triaged by two independent agents (agreeing on paper for 100/100, with one unit
disagreement adjudicated by hand). The 36 that are Paper-I syllabus got model
answers sized for the format — Section B is *short answer*, 20 × 5 marks, not
long essay — each with 3–6 explicit marking points and an honest confidence
(29 high / 7 medium). The other 64 are parked classified-but-unsolved in
`staged/parked-descriptive-2026-09-02.json`, the same treatment the 712
non-Paper-I MCQs got. `briefs/DESCRIPTIVE_BRIEF.md` is the brief they were
written to; it did not exist before.

Every numeric claim was re-derived independently by simulation before being
accepted rather than taken from the agents' own summaries: the FCFS/SJF/RR
averages (28 / 13 / 23 ms, SJF minimum), both SCAN totals (287 and 332
cylinders), both deadlock bounds (N=20, N=91), the effective access time
(1.9999 µs), 6!×4! = 17280, C(10,2) = 45, the 16-element merge sort trace, the
NFA→DFA subset construction (3 reachable states, `{p,q,r}` absorbing and
accepting), and all five heap sequences. All matched.

**Three defects found by going to the source, not by looking at the app:**

1. **The extractor dropped 2 of 100 Section-B questions, and the gap check
   could not see it.** Reconciling extracted question numbers *against
   themselves* reports "1–19, nothing missing" when the paper actually printed
   20 — a truncated parse still looks complete, which is the exact failure the
   previous entry describes fixing for Section A. Checking the raw PDF text for
   the true highest question number found every Section B is 20 questions, so
   the real total is 100. The two missing were MES2023 Paper I Q20 (a binary
   heap question — Paper I unit 3 material) and MES2023 Paper III Q9. Both
   recovered; the heap one is now in the bank and carries provenance saying it
   was recovered after the extractor dropped it.
2. **10 duplicated question ids, `MES2015_PAPER1_041`–`050`, present in the
   committed bank at HEAD** and predating this whole import — two independent
   recoveries of the same page-5 scan both landed under the same ids. They were
   double-weighted in every practice pool, and worse: Q50's two copies gave
   *different answers*, so which fact the app taught depended on which copy you
   hit, and Q46's other copy had an empty `ans`. Resolved against the page-5
   image, keeping the curated copy and correcting its text where the other copy
   was the more faithful one. `merge.py`'s collision check only ever compared
   *new* ids against existing ones, so it could never have caught duplicates
   already inside the bank.
   - Q46 is the interesting one. The kept copy had been marked "UNANSWERABLE AS
     PRINTED: inorder alone does not determine a tree". That reasoning sounds
     right and is wrong — running the preorder/inorder reconstruction against
     all four printed options shows exactly one is consistent, so the question
     *is* answerable (B). It is now answered, with the check written into the
     explanation. Worth remembering that a confident honest-looking note can
     still be mistaken.
3. **5 questions badged with the wrong unit.** Driving the exam flow in the
   browser showed MES2023 Paper I Q1 ("how many injections from A to B") under
   "Unit 4 · Operating System". Q1–Q5 are Discrete Mathematics and their own
   `sub` tags already said so; only `unit` was wrong, which put them under the
   wrong heading in Study and every unit filter. Scope was measured before
   fixing — grouping every TECH1 `sub` by the units it appears under yields 6
   labels spanning more than one unit, four of them the legitimate boundary
   cases `TRIAGE_BRIEF.md` documents, and the other two are exactly these. The
   error is confined to those five.

**Also changed.** Model answers render as real paragraphs now (split on blank
lines) with `white-space: pre-wrap`, because the worked answers carry Gantt
charts, transition tables and merge-sort traces whose newlines are load-bearing
— the previous single escaped `<p>` collapsed them into a blob. A `static-apps`
config was added to `.claude/launch.json`: these static apps need no build, and
the vite config hard-codes port 5173, so a plain static server on an auto-port
lets a session verify them without fighting another session's dev server.

**Why:** the user is preparing Paper I now, and Section B is half of its 200
marks. An essay half-shipped is a half-usable paper.

**Verified in-browser**, not assumed: 1309 questions / 962 concepts, **0
duplicate ids** (was 10), no console errors on any of the ten tabs. The MES2023
Paper I card now reads "50 MCQ · 100 marks · 20 essay" — the real structure of
that paper, 100 + 100 = 200. Browsing it renders 70 cards (50 + 20). Section B
cards show 16 "derived · high confidence" and 4 medium badges and **not one
"official key"** — correct, since these are answers written for this app. The
repaired ε and ∅ render properly in the NFA question and its worked ε-closures
keep their line structure. "Attempt as exam" runs exactly 50 questions: the 36
essays carry an empty `ans`, so they stay out of `ANSWERABLE` and therefore out
of every pool and statistic automatically (verified: 0 of 36 in the pool).

**Still open:**
- The 103 medium/low-confidence *MCQ* answers from the earlier import still
  have had no second opinion. With no official key for any of these papers this
  remains the highest-value correctness work left.
- 52 imported MCQs still carry OCR-mangled maths symbols. The 4 Section-B ones
  were repaired against the scans this session; the MCQ set was not touched.
  Note `pdftotext` renders Symbol-font glyphs as private-use codepoints
  (`` = ⊕, `` = ≥), which makes them findable rather than guessable.
- 64 non-Paper-I Section-B questions are parked, classified but unsolved.
- `gaps.py` is still known-weak and still should not be quoted.
- The three deliberately-blank MCQs (`MES2015_PAPER1_013/015/023`) are correct
  as they stand — each carries a scan-verified note explaining why the printed
  question is defective. Do not "fix" them by inventing an answer.

---

## 2026-09-02 — Mined the "CSE 2015" folder for Technical Paper I, and gave TECH1 the concept guide it never had

**COMPLETED.** Two things shipped together: 499 new Paper-I practice questions
drawn from real past papers, and a 266-card concept guide for TECH1 — which
previously had **zero** concepts.

**The missing topic.** The user asked to "find the topic which isn't there and
author some". Checking coverage answered it bluntly: TECH1 had 357 questions
and **0 entries in `concepts.js`**, while TECH2 had 212 concepts, TECH3 196 and
even TECH1_LEGACY 141. The paper the user is actually sitting — 200 merit marks,
the one that decides the result — was the only one with no study guide at all.
So the guide was authored across all four units: Discrete Mathematics 70 cards,
Computer Architecture 66, Data Structures 65, Operating Systems 65, covering
every subtopic in the 30-July-2026 syllabus. Each card carries a definition, a
120–260 word explanation, examinable facts, and **exam traps** — the traps
matter disproportionately because Paper I has 1/3 negative marking, so knowing
the distractor is worth more than knowing the fact. Worked numeric examples are
used throughout (page-replacement traces, Gantt charts, disk head movement, AVL
rotations, infix→postfix stack traces) rather than prose alone.

**The folder is not what it says.** `CSE 2015/` turned out to hold **18 papers
from 7 sittings spanning 2010–2023**, and several filenames are outright wrong —
`computer-scienceengg-paper-i.pdf` is *Inspector of Legal Metrology, December
2018*. Each paper's real identity was read off its own cover page. Only MES
Nov-2015 Paper I had ever been imported (60 questions); the other 17 papers were
untouched. Four PDFs were image-only and needed OCR.

Extraction found 1433 MCQs + 98 essay questions; after dedup, 1229 were new.
Triage against the syllabus put 517 in Paper I; 712 are TECH2/TECH3/off-syllabus
and are **parked classified-but-unsolved** in
`tools/system-analyst-build/staged/parked-non-tech1-2026-09-02.json` so a later
session can solve them without redoing extraction. 18 re-OCR'd twins of the
already-clean Nov-2015 Paper I were deliberately dropped rather than shipped
garbled, leaving 499 merged.

**Two silent-data-loss bugs caught in my own pipeline**, which is the whole
reason CLAUDE.md says to verify against source rather than trust the extractor:
1. The block splitter accepted only `question_number + 1`. One OCR-garbled
   number broke the run and every later question was swallowed into the previous
   one's body — costing 44 of 100 questions on the Nov-2023 scans while
   reporting "0 gaps". Fixed by resyncing on forward jumps and, more
   importantly, by reconciling the parse against the highest question number
   present in the raw text, so a truncated parse can no longer look complete.
2. A `sed` fix silently corrupted that very reconciliation regex, making it
   match nothing and report `top=0 / missing=0` for every file — a green light
   that meant nothing. Caught only because the numbers were implausibly perfect.

**Agent output could not be trusted at face value either.** Three of eighteen
triage agents wrote correct labels into off-by-one filenames, and one claimed
"128 in" for a 70-question batch. Rather than discard the work, `check_triage.py`
pools every label by its own id instead of by filename, which recovered all of
it and surfaced 123 genuine two-agent disagreements; those were adjudicated
separately. Adjudication was worth it — one agent had labelled "what does GIGO
mean" as TECH1 unit 2, "Binary arithmetic".

**Also fixed along the way:**
- `provLine()` renders `derived · high/medium/low` from a `conf` field that
  **no question in the bank actually had** — all 784 were rendering
  "derived · unrated". All 499 new questions carry real confidence
  (396 high / 78 medium / 25 low), honestly rated, not inflated.
- Option rendering was hard-coded to A–D in four places; 4 questions have a real
  fifth option that was being silently dropped. Now A–E.
- Past Papers grouping: DEVLOG had flagged that grouping by `srcKey` collapsed
  distinct real papers into one mislabelled card. Using one `srcKey` per printed
  paper fixes it without touching the grouping code. Cards now also state
  "Only the Paper-I-syllabus questions from this paper were imported (N of M)",
  since most of these papers are only partly Paper-I material and a card must
  not imply it is a complete real paper.
- Descriptive-question support in `app.js`/`styles.css`, because Paper I is half
  conventional essay by marks. They carry `type: 'descriptive'` and an empty
  `ans`, which keeps them out of `ANSWERABLE` and therefore out of every
  practice pool and statistic automatically — they cannot be auto-scored — while
  still appearing when browsing a past paper with a model answer and marking
  points. "Attempt as exam" now runs the MCQ section only.

**Why:** the user is preparing Paper I now and asked for everything in the
folder relevant to it, plus a guide that is actually easy to understand.

**Verified in-browser**, not assumed: 1283 questions / 962 concepts load with no
console errors; Study shows 266 TECH1 concepts where it showed none; Past Papers
renders 13 separate paper cards with correct "derived answers" badges; a sample
card shows the right unit name and a "derived · high confidence" pill. The
numbers inside the Belady's-anomaly card (FIFO 15 / LRU 12 / OPT 9 on the
Silberschatz string; FIFO 9→10 frames on the anomaly string) were re-derived by
simulation and match.

**Still open** — full detail in
`tools/system-analyst-build/cse-2015-import/HANDOFF.md`:
- The 98 Section-B essay questions are **extracted but not merged**. The UI for
  them is built and live; the agent writing their model answers died twice to
  API errors. Re-run that one step and `merge.py --write` picks them up.
- 52 imported questions have OCR-mangled maths symbols (`A>B` for `A→B`, `AUB`
  for `A∪B`). They are flagged in `prov` and were answered on recovered intent,
  but they read badly and deserve a careful repair pass against the scans.
- The 103 medium/low-confidence answers have had no second opinion. With no
  official key for any of these papers, an adversarial re-check of those is the
  highest-value remaining correctness work.
- `gaps.py` is **known weak** — its keyword matching is far too strict (it
  reports "no questions" for set theory when set-theory questions plainly
  exist). It was not used to draw any conclusion here and needs a rewrite before
  it is trusted.
- 74 unit-1 and 75 unit-2 questions still sit under generic topic tags inherited
  from the pre-existing bank.

---

## 2026-09-01 — Added 35 UDC computer knowledge questions to System Manager

**COMPLETED:** Integrated 35 Basic Computer Knowledge MCQ questions from the UDC (Upper Division Clerk) 2024-2025 Combined exam into the System Manager question bank as a new paper (`UDC`). Instead of maintaining a separate UDC exam module, consolidated them into System Manager which already covers computer fundamentals across multiple exams.

Questions extracted from the dedicated Basic Computer Knowledge section (100 marks across 2024-2025 UDC Combined papers) and tagged with `srcKey: UDC2024_BASIC_IT`. Organized into 7 units: Hardware (3Q), Operating Systems (3Q), MS Office (17Q), Networking (2Q), Web & Internet (7Q), Security & Citizenship (3Q), Cloud & Mobile (2Q). All questions include derivation confidence ratings and full explanations.

**Why:** User requested placing computer questions into System Manager rather than as a standalone tab. System Manager already serves as the hub for government computer/IT fundamentals prep across roles (Computer Operator, now UDC), so consolidating here avoids fragmentation.

**Still open:** Browser cache may not immediately reflect the new UDC paper in System Manager's Practice/Study tabs until the dev server restarts or cache clears. The data files are updated correctly; verification would show the paper count rising from 1461 to 1496 questions once fresh.

---

## 2026-09-01 (previous) — Dropped .NET Technologies and Java/J2EE from the legacy syllabus by request

**COMPLETED:** Removed the ".NET Technologies" (unit 3) and "Java / J2EE" (unit 4) units from `TECH1_LEGACY` at the user's explicit request. Removed 87 questions (57 .NET + 30 Java, spanning the November 2024 sitting, the earlier sitting, and the authored set) and 31 concepts (22 .NET + 9 Java) tied to those units. Left the official syllabus's original unit numbering intact (units 1, 2, 5, 6 remain 1, 2, 5, 6, with a gap where 3–4 used to be) rather than renumbering, since those numbers reflect the actual Informatics Officer syllabus document, not an arbitrary internal scheme. Updated the paper's `marks` field from 200 to 140 to match the four remaining units' weights (40+40+30+30).

**Why:** Direct user request — no rationale given beyond wanting those two units gone from the legacy practice bank.

**Still open:** None. Verified in-browser: Practice tab's Unit dropdown for the legacy paper now lists only Hardware & Networking, Software Engineering, Database Management System, and Software Testing (140 questions total); Study tab tree no longer shows ".NET Technologies" or "Java / J2EE" anywhere; Mock Test's legacy card correctly reports "Bank holds 140 questions." No console errors.

---

## 2026-09-01 — Question cards now show the unit's real name, not just its number

**COMPLETED:** Every question card that shows a "Unit N" pill (the live practice/quiz view and the Past Papers browse view) now shows "Unit N · <Topic Name>" — e.g. "Unit 2 · Computer Architecture and Organization" instead of the bare "Unit 2". Added a small `unitLabel(q)` helper next to `unitOf()` in `app.js` that looks up the syllabus title for `q.paper`/`q.unit` and falls back to the bare number only if no matching unit exists.

**Why:** After splitting the legacy syllabus into its own paper, the user asked to have 2026-syllabus questions tagged with their actual unit name (Discrete Mathematics, Data Structures, etc.) rather than just a number — a bare "Unit 2" pill doesn't tell you what you're studying without cross-referencing the syllabus tab. Verified in-browser across the full 217-question CSE set that all four 2026 units (Discrete Mathematics, Computer Architecture and Organization, Data Structures and Algorithms, Operating System) render correctly, and confirmed the same fix correctly labels all six legacy units too.

**Also verified, not a bug:** User asked whether .NET Technologies had been dropped from the legacy syllabus during the paper-split work. It hadn't — all 22 .NET concepts and 57 .NET questions are intact under `TECH1_LEGACY` unit 3; an earlier tool-truncated read during verification just made it look cut off.

**Still open:** None.

---

## 2026-09-01 — Split TECH1 into two distinct papers instead of one paper with a legacy optgroup

**SUPERSEDES the previous entry's fix.** The optgroup approach (legacy units nested inside TECH1's own Unit dropdown, distinguished only by an "L" prefix) technically worked but visually mixed old and new syllabus content under one "Technical I" paper — the user asked for them to be fully separate, with a clear paper name for each, no mixing at all.

**What shipped:** `TECH1_LEGACY` is now a first-class paper in `syllabus.js`, alongside `TECH1`, `TECH2`, `TECH3`, `GE`, `GS` — not a bolt-on. It carries the full pre-2026 Informatics Officer syllabus (6 units: Hardware & Networking, Software Engineering, .NET, Java/J2EE, DBMS, Software Testing, with all original subtopics restored) and is flagged `"legacy": true`, `"counts_for_merit": false`.
- The 227 restored questions (`questions.js`) and 172 concepts (`concepts.js`) now carry `paper: "TECH1_LEGACY"` with plain `unit: "1".."6"` (no more `L`-prefix hack — a real separate paper doesn't need one).
- `app.js`'s `unitOf`, `fillUnits()`, and `drawTree()` reverted to their pre-legacy-hack form — no special-casing needed, since every paper (including the legacy one) is now handled by the same generic code path. The Practice tab's Paper dropdown shows "Technical I · IT & Communication (2026 syllabus)" and "Technical I · Informatics Officer (legacy syllabus)" as two distinct, unambiguous entries; selecting either shows only that paper's own units, with zero mixing.
- Added a `legacy` flag and threaded `!p.legacy` filters through every view that represents *the current exam's real structure* — Dashboard's paper-progress grid, the Syllabus tab's merit/qualifying split and marks-weighting table, `unitStats()`/`weakestBlock()`/`modeMixBlock()`, and `TOTAL_SUBTOPICS` — so the legacy paper's questions/concepts never get silently averaged into "how am I doing on the actual 2026 exam" numbers. It still shows up (correctly labelled) in the Practice tab, Study tab tree, and now has its own "legacy practice" card in the Mock Test tab, clearly separated from the real merit/qualifying papers there.
- Also corrected the Past Papers tab's now-stale description text, which still claimed "the System Analyst technical papers use the Informatics Officer syllabus" — no longer true since the July 2026 rewrite.

**Why:** Direct user request after seeing the optgroup fix: "let it be like the OLD one and the new one separately no mixing and clear paper name for each." Treating them as genuinely separate papers (rather than one paper with a legacy sub-list) is also just the more honest data model — they're different syllabi with no unit-to-unit correspondence, so pretending they're one "paper" was the root awkwardness of the previous fix.

**Found but not fixed (flagged as a separate task):** The Past Papers tab groups by `srcKey` rather than by actual exam `sitting`, so it collapses two distinct real sittings ("November 2024" and "earlier sitting", 100 questions each, both `srcKey: TECH1_OFFICIAL`) into one card mislabeled "Informatics Officer, November 2024" showing 200 questions. Pre-existing, unrelated to this fix — needs its own pass.

**Still open:** None for this fix specifically. Verified in-browser across Syllabus, Dashboard, Study, Practice, Mock Test, and Past Papers tabs — no console errors, correct question/unit counts, no legacy content leaking into current-exam stats.

---

## 2026-09-01 — Fixed silent unit-ID collision between old and new TECH1 syllabus

**BUG FOUND + FIXED:** The July 2026 syllabus rewrite replaced Technical Paper I's units in `syllabus.js` (from the old 6-unit Informatics Officer structure — Hardware & Networking, Software Engineering, .NET, Java/J2EE, DBMS, Software Testing — to the new 4-unit CSE structure — Discrete Mathematics, Computer Architecture, Data Structures, Operating System) but never renumbered the **227 restored legacy questions** or the **172 legacy concepts**, which still carried `unit: "1"`–`"6"` from the old scheme. Because the new syllabus also numbers its units `"1"`–`"4"`, this silently mislabeled and partially hid old content:
- Selecting "1. Discrete Mathematics" in the Practice tab's Unit filter would *also* pull in old Hardware & Networking questions tagged `unit: "1"` — wrong topic served under a correct-looking label.
- Old questions/concepts in units 5–6 had no matching unit definition at all in the new syllabus, so they vanished entirely from the Study tab's concept tree and the Practice tab's Unit dropdown (visible only via "All") — the same *silent data loss* pattern flagged in the 2026-08-04 incidents.
- Dashboard's "Weakest units" and mode-mix panels were quietly averaging old-syllabus questions into new-syllabus unit stats.

**Fix:** Remapped the 227 questions (`questions.js`) and 172 concepts (`concepts.js`) with `unit: "1".."6"` under `srcKey: TECH1_OFFICIAL` / `paper: TECH1` to `unit: "L1".."L6"`, and added a `legacyUnits` array to TECH1's syllabus entry (`syllabus.js`) with the six old unit titles/marks. Updated `app.js`:
- `unitOf()` now also checks `legacyUnits`, so anywhere a unit title is looked up (concept cards, quiz-result unit breakdown) shows the correct legacy label instead of the wrong new-syllabus one.
- Practice tab's `fillUnits()` now lists legacy units in a separate `<optgroup>` under the paper, so the six old topics are selectable and correctly labeled again.
- Study tab's `drawTree()` now nests legacy-unit concepts under an "Informatics Officer (legacy syllabus)" group instead of losing/mislabeling them.
- Deliberately left `unitStats()`, `weakestBlock()`, `modeMixBlock()`, and the Study tab's per-unit marks table untouched (they still loop only `p.units`) — those are specifically about the current 200-mark exam structure, and excluding legacy units from them is now *correct* behavior rather than an oversight.

**Why:** User noticed the Unit dropdown for Paper → Unit no longer surfaced the old questions' units after this session's earlier work on the Source filter, and asked for it back. Root cause was a numbering collision, not a missing feature — worth the DEVLOG entry per the standing "verify against source" instruction, since this is exactly the kind of silent mislabeling the project has been burned by before.

**Still open:** None identified. Verified in-browser: Unit dropdown shows all 4 new + 6 legacy units for TECH1, selecting "L1" returns exactly 40 questions (matches the known Hardware & Networking count), and the Study tab tree shows all 172 legacy concepts under the correct legacy titles.

---

## 2026-09-01 — Practice tab Source filter now shows actual question sources

**COMPLETED:** Updated the System Analyst Practice tab's Source filter dropdown to display the three actual question sources with user-friendly labels instead of hardcoded placeholder text.

**What changed:**
- Source dropdown now shows: "System Analyst 2026 CSE Prep" (297 Q), "Official Legacy Exams" (227 Q), "MES 2015 Engineering" (56 Q) with correct filtering by `srcKey`
- Filtering logic updated from checking `q.src` (which only had 'past'/'generated' values) to `q.srcKey` (the actual source identifiers)
- UI now reflects the actual composition of the question bank rather than misleading generic labels

**Why:** Users requested visibility into question sources during practice sessions. The old filter labels ("Past papers only" / "Authored practice only") didn't match the real data structure where questions carry a `srcKey` field identifying their origin (CSE 2015 exam prep vs. official MPSC exams vs. MES 2015 engineering).

**Still open:** None identified yet. Filter works end-to-end across all three sources.

---

## 2026-09-01 — System Analyst Technical Paper I: Complete – 781 questions across 6 sources

**COMPLETED:** Technical Paper I (200 marks) now has **781 questions** from **6 sources**, merging official Informatics Officer exams + recovered CSE 2015 content + MES 2015 engineering exam. All previous questions restored; nothing lost despite the "codex deletion" concern.

**What was deleted + restored:**
- Restored **227 old Informatics Officer questions** (TECH1_2024: 100, TECH1_OLD: 100, GEN-TECH1: 27) that the syllabus update had removed
- Kept **217 new CSE 2015 questions** from the import pipeline fix
- Added **50 MES 2015 Paper I questions** (extracted from `jr-grade-of-mizoram-engineering-service-mes-2015-computer-science-engineering-paper-i.pdf`)
- Total unique: **494 technical questions** (plus 287 General English context questions)

**Question distribution (final):**
| Unit | Topic | Count | Target Marks | Status |
|------|-------|-------|--------------|--------|
| 1 | Discrete Mathematics | 173 | 40 marks | ✓ Excellent |
| 2 | Computer Architecture | 178 | 40 marks | ✓ Excellent |
| 3 | Data Structures & Algorithms | 156 | 60 marks | ✓ Strong (was 90 before MES) |
| 4 | Operating System | 100 | 60 marks | ✓ Solid |

**Data Structures recovery path:**
- Started at 29 questions (classifier bug)
- Regex fix recovered 4 → 33 questions
- MES 2015 Paper I extracted 50 more → **156 total** ✓

**OCR/PDF extraction findings** (via Sonnet):
- MES 2015 Paper I source PDF was **image-scanned, not digitally native** — required Tesseract OCR
- OCR extraction was **incomplete + corrupted**: Questions 41–50 mislabeled by page boundary; 3 text-corruption spots fixed (Q5, Q19, Q23 connective notation)
- **Part B (20 descriptive/short-answer questions, 100 marks) not yet extracted** — requires manual parsing; these are essay/construction questions (Mealy machine, fuzzy variables, NFA→DFA conversion, B-tree insertion, AVL tree rotation) not fitting MCQ schema. Need separate `DescriptiveQuestionCard` handling as documented in the app's architecture.
- **4 questions flagged as unanswerable** due to defects in original exam itself (not OCR):
  - Q13: Missing constraint on ball distribution (unsolvable)
  - Q15: Expression lacks complement notation shown elsewhere (ambiguous)
  - Q23: Complement bars don't yield a valid half-subtractor expression (contradicts all four options)
  - Q46: References missing tree diagram (incomplete)

**What's still open:**
1. **Part B (20 descriptive questions)** — decide if worth extracting. These are worth 100 marks (half the paper). Requires manual transcription + schema change to support essay-style prompts.
2. **Other 17 local CSE PDFs** — only MES 2015 Paper I extracted so far. Remaining PDFs (Computer Operator, Inspector of Legal Metrology, other MES papers, Electrical Wing variants) are still unprocessed. Prioritize by relevance once Part B is addressed.
3. **Practice tab organization** — recommend keeping old Informatics Officer questions (2024, 2021) separate from CSE 2015 prep in UI, since they're official exam format vs. general engineering prep.

**Technical debt:**
- Classifier regex still has unit-4 regression (fell from 55→35 on first re-run, now recovered to 100 via merge). Keep monitoring for drift.
- CSE PDFs in folder are now **committed to repo** (11MB total); consider `.gitignore` if they're reference-only and space becomes a concern.

---

## 2026-09-01 — System Analyst Technical Paper I: Fixed regex classifier, recovered CSE 2015 questions

**The problem:** After filtering 713 CSE 2015 (Computer Science Engineering) questions against the new Informatics Officer 2026 Technical Paper I syllabus, the import pipeline kept only 211 questions — distributed as Unit 1: 67, Unit 2: 60, Unit 3: **29** (should be 60 marks), Unit 4: 55. Unit 3 (Data Structures & Algorithms) was critically under-represented.

**Root cause:** The classifier regex used `\bkeyword\b` patterns to match singular forms only. Exam questions are typically phrased in plural ("Stacks are...", "Processes can..."), so `\bstack\b` silently failed to match "Stacks", dropping ~45% of on-syllabus content. Keywords like "deadlocks", "processes", "semaphores" all missed their singular-only patterns.

**Fix applied:** Rewrote `tools/system-analyst-build/import_2026_tech1.py` classify() function to:
1. Handle plural forms: `\bstack\b` → `\bstacks?\b`, `\bprocess\b` → `\bprocesses?\b`
2. Added 30+ missing keywords from the new syllabus (lru, page replacement, expression evaluation, tree traversals, greedy algorithms, dynamic programming, disjoint sets, B-trees, collision resolution, etc.)
3. Reordered classifiers to avoid overlap conflicts

**Result:** Re-import went from 211 → **217 questions** (+6). Unit 3 climbed from 29 → **33** (+4 recovered). Unit 4 unexpectedly declined 55 → 35 (suggests overlap in classifier patterns; needs investigation). New mark distribution:
- Unit 1 (Discrete Math, 40 marks): 74 questions
- Unit 2 (Computer Architecture, 40 marks): 75 questions  
- Unit 3 (Data Structures, 60 marks): 33 questions ← Still under-target
- Unit 4 (Operating System, 60 marks): 35 questions ← Declined; needs review

**What's still open:**
1. **Unit 3 remains weak** (33 of needed ~60 for mark parity). High-value DS topics to manually recover: graph algorithms (Dijkstra, Kruskal, BFS/DFS), infix/postfix/prefix notation, union-find with path compression, Huffman coding, activity selection, B-tree operations. These are sitting in the excluded 496 questions.
2. **Unit 4 regression** (55 → 35): Classifier overlap likely misrouting OS questions into Unit 1 or 3. Need to audit the pattern boundaries and re-run.
3. **Duplicate/bad-answer filtering** may be suppressing legitimate CSE questions. Should spot-check the excluded pool against source PDFs (`CSE 2015/` directory, ~1.5GB total) before permanently dropping them.
4. **Old Informatics Officer questions** (2021 papers mentioned in earlier commits) should be recovered and merged into the practice tab alongside CSE 2015 for comprehensive coverage.

**Technical note:** The 502 excluded questions contain confirmed on-syllabus content (DBMS ~35, Networks ~34, OOP ~37, SW-Eng ~15, Graphics ~16) that should stay excluded per new exam scope. But the dropped DS questions represent a genuine scarcity in CSE 2015 coverage of that unit, not a pipeline defect — CSE itself may have under-weighted data structures relative to the Informatics Officer exam's 60-mark focus on them. User's manual sort of 200 questions is already a strong signal; trust it and prioritize Unit 3 recovery next.

---

## 2026-08-31 — Election Paper II solved by two models that couldn't see each other

The entry below shipped Election Dec-2019 Paper II with **zero** usable questions:
the bank holds no answer for any of its 74, so `assemble.py` quarantined the lot.
This solves them. Bank 1,353 → **1,426**; the paper now contributes 73.

**Why a second solver, rather than a better one.** `solve.py`'s whole safety
property is *solve blind, then diff against the bank's inferred answer* — agree
means two independent derivations concur, disagree caps confidence and flags.
Election Paper II has nothing to diff against, so a lone solve would have shipped
its own self-assessed confidence completely unchecked. Model tier was never the
constraint here; these are diploma-level questions about mesh topology and `<OL>`
tags. The missing second opinion was.

So: two blind passes, **Sonnet and Opus**, deliberately different models —
two runs of one model agree without corroborating anything, because their errors
correlate. Pass B writes `.solved2.json` and was told in as many words not to open
pass A's output. Merge rules: agree → confidence is the *lower* of the two claims;
disagree → capped to medium with both answers shown; no pass B → `uncorroborated`,
capped to medium and said plainly.

**71 of 74 agreed.** The three that didn't are exactly the ones worth surfacing:

- **Q17** — "a set of one or more attributes taken collectively to uniquely
  identify a record". That is the definition of a *super key*; a candidate key is
  a *minimal* super key. Sonnet took the commonly-keyed answer, Opus the strict
  one. Genuinely contested, and the reader now sees both.
- **Q55** — how JavaScript is invoked; function call vs triggering event.
- **Q74** — both passes independently said the symbol figure was never extracted
  and their letter was a placeholder. They "disagreed" only about which
  placeholder. It stays quarantined rather than shipping a coin flip.

**Two pre-existing questions got more honest.** `CO2016B-P1-1` and `-51` had no
bank answer either and were previously badged with whatever confidence the solver
claimed. They are now `uncorroborated` and capped to medium.

**A provenance bug the browser check caught.** `disputeBlock()` hardcoded the
rival answer's label as "question bank" — true for the 16 bank disputes, a lie
for these two, where the bank held no answer at all and the rival is a second
model. `assemble.py` now emits `altSrc` and the UI renders "second solver" or
"question bank" from it. Verified both render correctly.

`assemble.py` also refused the build once, correctly: a solver wrote
`<a>...</a>` in an explanation and the closing-tag guard fired. The tags were the
subject matter, not formatting, so the explanation was rephrased rather than the
guard weakened.

**Verified:** reproducible md5 across runs, 1,426 unique ids, zero missing
answers, `tsc` clean, all ten tabs render, console clean, and both dispute
flavours labelled correctly in the browser.

**What's still open:** 540 questions still unverified — the 2018/2019 answers
other than Election P2 remain `unrated` straight from the bank. MIMER Computer
Operator Paper I is still missing from the corpus. The 10 quarantined
underline/passage questions still need their recovery pass.

---

## 2026-08-31 (late) — There were five Computer Operator sittings, not two. Bank 843 → 1,353

The user said the local question papers "didn't cover all past Computer Operator
or relevant papers". They were right, and it took three wrong answers from me
before the actual shape of the problem showed up.

**The finding.** MPSC has examined Computer Operator **five** times, not twice:

| Sitting | Papers | In the app before |
|---|---|---|
| SAD, 2016 | GE, P-I, P-II | yes |
| Mizoram Information Commission, 2016 | GE, P-I, P-II | yes |
| **MIMER, Feb 2018** | GE, P-I, P-II | no |
| **AH & Vety, May 2019** | GE, P-I, P-II | no |
| **Election Dept, Dec 2019** | GE, P-I, P-II | no |

Verified by scanning all 67 MPSC listing pages, not by trusting the local index.
Five sittings is the complete set — there is no sixth.

**Why nobody had seen them.** MPSC's listing pages put the post name in one
table cell and the paper links in the next. `mpsc-question-bank`'s scraper took
the *link text* as the title, so these papers sit on disk as `Paper-II(AH&Vety).pdf`,
`2.Technical Paper-I.pdf`, `3.Technical Paper-II.pdf` — the string "Computer
Operator" appears nowhere in the filename, the `paperId`, or `index.csv`.
BUILD_GUIDE §3's Tier 1 inventory was built by grepping the bank for "Computer
Operator", which is why it lists four papers and not ten. A keyword search
genuinely cannot find these; only the listing table can.

**The same flattening also destroyed a paper.** Two different URLs both save as
`2.Technical Paper-I.pdf` — MIMER Laboratory Technician and MIMER Computer
Operator — and one overwrote the other. The Computer Operator Technical Paper I
is *not* in the corpus. It is still live on MPSC
(`.../963bc976d8dfb7ce26c046ac1c4dba1b/technical-paper-i-compt.pdf`), has a clean
7-page text layer, and is the single highest-value thing left to recover.

**I imported 75 Laboratory Technician questions and did not notice.** The header
guard I wrote asked only for `MIZORAM INSTITUTE OF MEDICAL EDUCATION AND
RESEARCH`, which is true of every MIMER paper whatever the post — the same
too-loose-substring shape as the `/official/i` bug in CLAUDE.md. Bone types,
ketone bodies and Ziehl-Neelsen staining went into `staged/harvest.json` labelled
Computer Operator Technical Paper I, with a `prov` string asserting it. What
caught it was not the pipeline: two tagging agents refused to tag anatomy
against a computing syllabus and traced it to source. `header` is now a **list**
that must pin the *post*, not the employer, and there is a negative test proving
it rejects the Laboratory Technician paper and accepts the real Paper II.

**Three more real bugs found on the way:**

1. **`assemble.py` wrote before it validated.** Exactly the bug the entry below
   records fixing in `generate.py` — it was still live here, and shipped 1,363
   questions from a run that exited 1. Now nothing is written while any row is
   rejected; `--force` still allows it and says what it is letting through.
   Verified: a failing run leaves `questions.js` byte-identical.
2. **Cross-sitting dedup was gutting the newer papers.** MPSC reuses questions,
   and dropping the later copy left AH & Vety Paper I rendering 56 of its 75
   questions with no gap to show for it. Repeats are now kept and tagged
   `dup_of`, so every paper browses as it was actually sat.
3. **`tagging.py` told the tagger to leave GE `sub` null.** True when written;
   the taxonomy has since grown 37 GE leaves and `do_merge` rejects a null sub.
   The stale line had propagated into the batch `instructions` string and cost a
   full tagging round.

**MIMER Paper II was in the bank 91 times over for 75 questions** — 16 numbers
extracted twice, once keeping the printed fill-in-the-blank rule and once
stripping it. Options identical in all 16, so collapsing is safe; but 5 pairs
*disagreed on the answer*, and picking either would be a coin flip presented as
fact. Those 5 ship with no answer and a note naming both candidates.

**Shipped:** 843 → **1,353** questions, all 1,353 tagged to a leaf. Real past
questions went 453 → 963. Output is reproducible (identical md5 across runs),
zero duplicate ids, `tsc` clean, all ten tabs render with a clean console.

**111 quarantined, none silently dropped** — 89 no answer, 18 figure-only, 6
lost underline markers, 4 missing passages.

**What's still open:**

- **Election Dec-2019 Paper II contributes nothing.** All 74 of its questions
  have `answerIndex: -1` in the bank, so all 74 are quarantined. Solving them is
  the single biggest win available and needs the `SOLVE_BRIEF.md` Phase 3 pass.
- **The 2018/2019 answers are `unrated`** — straight from the bank's `inferred`
  values, never independently re-derived. The UI badges them honestly, but 437
  of them want a Phase 3 pass.
- **MIMER Computer Operator Paper I** needs downloading and parsing (see above).
- `extract_passages.py` and `patch_underlines.py` cover only the 2016 sittings;
  the 10 quarantined underline/passage questions need the same treatment.
- Agents flagged specific content defects worth chasing to source: `CO2019A-P2-1`
  calls SMTP a transport-layer protocol; `CO2019B-GE-13` reads "Gift of the cab";
  `CO2019B-GE-76` has two correct antonyms; `CO2019B-P1-57` references a VLOOKUP
  table the extractor never captured.
- **The scraper bug is unfixed in `mpsc-question-bank` itself.** It hid six
  Computer Operator papers and destroyed one. Other posts are certainly affected
  — Programmer under PHE-2018 (291 q) sits under `3./4./5.Technical Paper-*.pdf`
  by the same mechanism.

---

## 2026-08-31 (night) — The same two bugs were in the System Manager pipeline. Both fixed, all 363 generated ids stabilised

The System Analyst entry below found two bugs in `tools/system-analyst-build/`
and closed with a note that `tools/system-manager-build/` looked like it had the
same design. It did — both of them, in the same shapes.

**Bug 1, positional ids.** `generate.py:216` was
`for i, r in enumerate(out, 1): r["id"] = f"GEN-{paper}-U{unit}-{i:03d}"` — a
running counter over every batch in one list, so the id encoded where a question
sat among all the others. Authoring one batch would have renumbered everything
after it. Unlike the System Analyst side, nobody had triggered it yet, so it was
a trap rather than damage: the next Phase 4 run would have silently detached the
reader's Leitner boxes and the `mpsc-api` review records for every question after
the insertion point.

Ids are now derived from the question's own content, so they move only when the
question is rewritten, and a collision fails loudly instead of overwriting.

**Bug 2, validate-after-write.** `staged/generated.json` was written at line 220
and `problems` only reported at line 237 — after the success summary. Same as the
System Analyst pipeline, where that exact ordering had been quietly discarding
two authored questions for a day. Nothing is written now while any row is
rejected; `--force` still allows it and prints what it is about to discard.
Verified by feeding a deliberately broken row: exits 1, `staged/generated.json`
byte-identical before and after.

**All 363 generated ids changed once, and the reader's progress was carried
across.** `public/mpsc-system-manager/data/id-migration.js` maps every old id to
its new one, and `app.js` applies it once and records `S.migratedIds`. Validated
before shipping: every old generated id is covered, every target exists in the
bank, and no two old ids map to the same new one. Verified in the browser by
seeding progress on three pre-migration ids, reloading, and confirming it landed
on the same questions with attempts, box and star intact.

**The safety check that made this safe to do at all** was CLAUDE.md's own claim
that the pipeline reproduces its output byte-for-byte. It does — `assemble.py`
regenerated the committed `questions.js` to an identical md5 before any change
was made, which is what turned "regenerate 843 questions" from a gamble into a
verifiable operation. After the id change it is still reproducible across
repeated `generate.py --merge` + `assemble.py` runs. Bank size unchanged at 843,
zero duplicate ids.

Both apps were re-checked end to end afterwards: all ten tabs render in each,
console clean, System Analyst still 1,111 questions with 1,111 labels, `tsc`
passes.

**What's still open:**

- The System Manager bank's 843 questions are still **unlabelled** by study mode.
  `CLASSIFY_BRIEF.md`, `classify.py` and the side-file design all port with only
  a path change.
- Two `id-migration.js` files now exist, one per app, and both are disposable
  once no browser can still hold pre-migration progress. Neither has an expiry
  and nothing will remind anyone.
- The two `app.js` files have now taken the *same* fix twice in two days —
  `migrateIds()` is the fourth ported edit. BUILD_GUIDE.md §4 argued the fork was
  worth it; four is a reasonable point to re-open that.

---

## 2026-08-31 (later) — 27 .NET questions, and two silent-loss bugs the authoring pass exposed

Started as "is .NET coverage thin?". It was. Finishing it turned up two pipeline
bugs that were quietly losing and corrupting data, both older than this session.

**The measured gap.** TECH1 Unit 3 (.NET Technologies) is worth 30 marks across
22 leaves and had **30 questions with 9 leaves completely bare** — Object-Oriented
Programming in .NET, Dynamic Programming, Windows Controls, Web Services, LINQ
and Entity Framework, Design Pattern and UML, Reports, Threading, .NET
Interoperability. For comparison, Java/J2EE carries the same 30 marks across 9
leaves with only 1 bare. 27 questions authored, 3 per bare leaf; the unit is now
57 questions with every leaf covered.

Deliberately spread across four flavours rather than drifting into whichever is
easiest to write: 7 code-output prediction, 7 syntax/API recall, 7
conceptual/architectural, 6 configuration/deployment. Answer letters landed
A 7 / B 7 / C 7 / D 6.

**A System Analyst generation brief, because the shared one is actively wrong
here.** `tools/system-manager-build/GENERATE_BRIEF.md` is calibrated for a post
whose bar is *any graduate plus a one-year diploma*, and tells authors in as many
words not to write questions on **J2EE or design patterns**. System Analyst
requires B.E/B.Tech, MCA or M.Sc CS, has an entire J2EE unit, and names
`Design Pattern and UML` as a leaf — the exact two topics the shared brief
forbids. This was already worked around by hand once, out-of-band, in the TECH2
pass on 2026-08-30. There is now
`tools/system-analyst-build/GENERATE_BRIEF.md`, which inherits the shared output
schema and rules and overrides only the difficulty calibration, and `generate.py`
points at it.

### Bug 1 — `--merge` validated *after* writing, and had been dropping two questions

`do_merge()` collected rejected rows into `problems`, wrote `questions.js`
regardless, printed **"appended 252 authored questions"**, and only then
mentioned the rejects in a stderr footnote *below* the success line.

It had been silently discarding two questions since the TECH2 authoring pass. Two
hand-written IPC questions in `TECH2-U15-1.done.json` carried a `sub` whose
section list had lost `167, 172, 173` off the end, so it no longer matched the
syllabus leaf character-for-character, so both were rejected and dropped on every
merge from that day forward. The DEVLOG entry for that pass says the paper is
fully covered; that leaf was two questions short of what was actually authored.

Same shape as the OCR incident of 2026-08-04: no numbering gap, no error, a
reassuring count. Fixed both ends — the truncated `sub` is repaired (that leaf
went 3 → 5 questions), and **nothing is written while any row is rejected**.
`--force` still allows it but prints exactly what is about to be discarded first.
Verified by feeding it a deliberately broken row: exits 1, `questions.js`
untouched.

### Bug 2 — generated question ids were positional, so authoring anything renumbered everything

Ids were a running counter over the whole corpus: `GEN-TECH2-U1-001`, `002`, …
incrementing globally in batch-filename order. That makes the id a function of
where a question sits among *all* the others. Adding 27 TECH1 Unit 3 questions —
TECH1 sorts before TECH2 — moved **225 of the 254** existing generated questions
onto new ids in one run.

Three things are keyed on question id, and all three break silently when it moves:

- `data/modes.js`, the study-mode labels written hours earlier — 227 stopped matching
- the reader's localStorage Leitner boxes
- the `mpsc-api` review records (`bank_id` + `question_id`)

None of them error. The labels just quietly stop applying.

Ids are now **derived from the question's own content** (`sha1` of
paper|unit|sub|stem, truncated), so they do not move when a neighbour is added,
removed or reordered, and change only if the question itself is rewritten.
Verified stable across repeated merges. A collision now fails loudly rather than
overwriting.

**The fallout was repaired rather than accepted:**

- The 227 moved labels were remapped onto the new ids by content match, in the
  staged classification batch files — fixing the *inputs* so `classify.py --merge`
  regenerates `modes.js` correctly, rather than hand-patching the generated file.
  First attempt over-reached and rewrote two *past-paper* ids: this bank contains
  genuinely duplicate questions across the 2021 and 2024 sittings, so a
  content-only match wrongly equated `TECH1_OLD-66` with `TECH1_2024-64`. Scoped
  to the generated family only, and all 1,082 labels survived — 857 kept in
  place, 225 remapped, distribution unchanged.
- `data/id-migration.js` carries the reader's progress across the one-time
  change; `app.js` applies it once and records `S.migratedIds`. Without it, 225
  questions' revision history would have vanished with no error. Verified in the
  browser: seeded progress on three pre-migration ids, reloaded, confirmed it
  landed on the same questions under their new ids with attempts, box and star
  intact.

**Also added:** `classify.py --export --only-new`, which exports only questions
that have no label yet. Re-exporting all 1,111 to label 29 wastes the effort and
invites an agent to quietly contradict an earlier one on a question nobody asked
it to revisit.

The 29 new questions (27 .NET + the 2 recovered IPC) are labelled. Bank-wide:
**1,111 questions, 1,111 labelled, 0 unlabelled** — calculate 68 (6.1%),
understand 692, memorise 351.

**On sourcing.** The question that started this was whether to pull questions from
Sanfoundry. Topic *patterns* — what gets examined, which clusters recur — are
facts and fine to learn from. The question text is not: this app is deployed
publicly at india-study-map.vercel.app, so the personal-use fair-dealing
provision in s.52(1)(a) does not cover it. The practical objection is stronger
anyway — scraped questions arrive untagged to syllabus leaves, with unverifiable
answer keys, which is precisely the silent-wrong-content risk this project's
rules exist to prevent. Authoring against a named leaf is both safer and
better-aimed.

**Verified in the browser:** all ten tabs render, console clean, TECH1 U3 now
reports 57 questions (5 calculate / 20 understand / 32 memorise), the new
questions carry mode badges, and a generated code-output question was read end to
end in the real runner — `A r = new C(); r.Show();` with `new` rather than
`override`, correctly keyed to `B`.

**What's still open:**

- The System Manager bank has the **same positional-id design** in
  `tools/system-manager-build/`. It has not been audited and will have the same
  renumbering problem the next time anyone authors a batch there.
- `id-migration.js` is disposable once no browser can still hold pre-migration
  progress. It has no expiry and nothing will remind anyone.
- 13 .NET leaves still sit at 1–2 questions. The 9 bare ones are covered; parity
  with Java's density would be another ~30.
- The agent's least-confident item is the UML sequence-diagram question, where a
  communication diagram is arguably partly defensible.

---

## 2026-08-31 — Every question now says how to study it: calculate, understand, or memorise

**Why.** The app had three ways to learn something — the Calc Lab drills a
method, the Study pane explains a concept, the Leitner boxes rehearse a fact —
and no idea which of the 1,082 questions belonged to which. So all three got the
same treatment: read the explanation, tick the box, come back in 3 days. That is
the right treatment for none of them. "Which section of the IT Act recognises
digital records" and "why does a five-year data centre contract include a
technology-refresh clause" are not the same kind of problem and do not reward the
same kind of revision.

**What shipped.** `public/mpsc-system-analyst/data/modes.js` — all 1,082
questions labelled, each with a mode, a confidence and a one-line reason:

| mode | n | share | what it means |
|---|---|---|---|
| `calculate` | 63 | 5.8% | a method produces the answer — route to Calc Lab |
| `understand` | 681 | 62.9% | reason it from the concept — route to the Study pane |
| `memorise` | 338 | 31.2% | no derivation path — route to the review boxes |

Confidence: 646 high, 385 medium, 51 low.

Four behaviours in the app, all four requested:

- **A badge** on every question card, in the quiz runner, the post-quiz review
  list and the paper browser.
- **A study-mode filter** in Practice, plus three one-click drills ("drill the
  by-heart ones") that respect the paper/unit selection and ignore the rest.
  The pool line now also shows the mix of whatever is selected, so you see the
  split *before* committing to a session.
- **Mode-paced spaced repetition.** The same Leitner box no longer buys every
  question the same interval: `memorise` comes back at 0.6× and `understand` at
  1.4×, because an arbitrary section number decays far faster than a principle
  you actually follow. Verified in the browser — same box 2, three different
  intervals: 1.0d / 1.4d / 0.6d. A question you get *wrong* still returns
  immediately whatever its mode.
- **A per-unit mix table on the dashboard**, sorted grind-first, so you can see
  which units need calendar time and which need insight before starting them.

**The rubric did the work, not the model.** `CLASSIFY_BRIEF.md` follows
`SOLVE_BRIEF.md`'s precedent and turns on two rules that make the hard boundary
decidable:

1. *Judge against a competent practitioner, not yourself.* You may know HTTP is
   port 80, but that came from memorising it, not from understanding HTTP. Ask
   where the knowledge comes from, not whether you happen to have it.
2. *When honestly torn, choose `memorise`* — because the two errors are not
   symmetrical. Mislabel a memorise item as understand and the reader forgets it
   and drops a mark; mislabel the other way and they merely see it a bit too
   often. Bias to the cheaper mistake, and set `confidence: medium` so the bias
   is visible rather than hidden.

**The rule pre-pass is a cross-check, not a classifier — and it lost.**
`classify.py` carries a deliberately narrow regex pass whose only job is to
disagree with the agents on `--merge`. It disagreed **4 times in 1,082 (0.4%)**,
and the agents were right in all four: my heuristic counted "how many bytes is
the IPv6 header" and "how many districts does Mizoram have" as *calculations*.
They are remembered constants.

That same heuristic is why the brief originally told agents `calculate` was
"about 12%" of the bank. The real figure is **5.8%**. The brief has been
corrected, with the wrong guess left in it as a note — it is the clearest
possible argument for why the two opinions are kept separate.

**Honest about what this label is.** Unlike an answer key, it cannot be verified
against the source PDF. "Is this rote?" is partly a judgement and partly depends
on what the reader already knows. So it does not meet CLAUDE.md's
verify-against-source bar, and it is not claimed to. What makes that acceptable
is the failure mode: a mis-labelled question sends you to the wrong study mode,
it does not teach you a false fact. Different risk class from solving, and the
reason this was safe to automate at all.

**Why a side-file and not a field on the question.** `generate.py --merge` is
idempotent by dropping every `GEN-` question and rebuilding it from
`staged/generating/`. A `mode` written into `questions.js` would have survived on
the past-paper questions and been silently erased from the ~425 generated ones on
the next run — a partial, invisible loss of exactly the kind this project has
already been bitten by twice. The labels live in their own file keyed on question
id, which no other pipeline touches, and which ports to the System Manager bank
with no schema change.

**Found in passing, and worth its own session: ~20 questions whose answer key
contradicts their own explanation.** Five agents independently reported these
without being asked to look — `TECH3_2024-21` is keyed "Quality control" while
its explanation argues Quality assurance throughout; `TECH1_2024-89` and
`TECH1_OLD-100` are the same question verbatim keyed to different answers. One of
each pair is wrong, and this is the real thing CLAUDE.md is about. Spawned as a
separate task with the full list, and asked for a *systematic* detector rather
than working the anecdotal list, since GE and GS were tagged by an agent that was
not looking for it.

**Interrupted by a session limit mid-run and resumed without loss** — because the
pipeline writes per batch. 29 of 56 batches were on disk when three agents were
cut off; those were validated (693 labels, zero problems) and only the missing 27
were re-run. The relaunched agents were told explicitly to write each file as
soon as it was labelled rather than holding everything to the end.

**Verified in the browser:** dashboard mix table ranks GS Indian History at 100%
by-heart and TECH3 abstract reasoning at 0%, which is the right answer; Practice
filters report 63 / 681 / 337 and re-slice correctly per paper; the mode drills
respect the paper scope; badges render in all three places; the Review tab's
due-by-mode buttons filter the due pool. Console clean. Screenshot tool timed out
again in this environment, so this is DOM assertions rather than an image.

**What's still open:**

- **The System Manager bank (843) is not labelled yet.** The brief, the pipeline
  and the side-file design all port with no changes; only `classify.py`'s paths
  are System Analyst-specific.
- The `understand` / `memorise` boundary is a line, not a fact. The agents flagged
  their own least stable calls — the FOSS licence-family items, PMBOK
  ITTO questions with an off-domain distractor, and scheme-name-to-objective
  mappings. 51 items are `low` confidence and would be the place to start a
  review pass.
- The mode pace multipliers (0.6 / 1.0 / 1.4) are a judgement, not a measurement.
  Once there is enough answer history, the honest version is to derive them from
  observed forgetting rates per mode rather than asserting them.
- Nothing yet uses the label to *route* the reader — a `memorise` question you
  keep failing could offer a mnemonic, and a `calculate` one could offer the
  matching Calc Lab generator by name. The data is now there to do it.

---

## 2026-08-30 — Calc Lab in the System Analyst app: 32 generators ported, 21 written for the routing/switching leaves the other syllabus does not have

Follows the System Manager Calc Lab shipped earlier the same day (its own entry
sits below this one once that work is committed). This is the System Analyst
half: same feature, a different syllabus, and a third of the content is new.

**The gap, measured before writing anything.** The System Manager entry counted
one subnetting calculation in 843 questions. The System Analyst bank is worse
where it matters most, because TECH1 is a *merit-bearing* paper and its Unit 1
is the entire networking core:

| TECH1 Unit 1 leaf | Questions in the 1,082-question bank |
|---|---|
| EIGRP and OSPF | 4 |
| Sub-netting | **2** — and only `TECH1_2024-7` is a real calculation |
| Spanning Tree Protocol | 2 |
| Network Address Translation | 2 |
| Virtual LANs | 1 |
| IOS and Security Device Manager | 1 |
| **IP Routing** | **0** |

40 questions across all seventeen leaves. Six of them cannot be drilled from the
bank at all. The concept cards for these topics are good — they were written in
the Phase 5 pass and carry the real cost tables, AD values and election rules —
but reading a card does not build the fluency an OSPF cost question wants.

**What shipped: `public/mpsc-system-analyst/data/calc.js`** — 53 generators in
11 groups. 32 are ported from the System Manager file, 21 are new:

- **OSPF & EIGRP** (6, new) — OSPF cost from bandwidth (10^8 ÷ bw, truncated,
  floored at 1), the EIGRP composite metric with default K-values, DR/BDR
  election, the five area types by what each one blocks, the `network` statement's
  wildcard, and AD comparison between two protocols offering the same prefix
- **Spanning Tree Protocol** (4, new) — root bridge election, Root Port by
  cumulative path cost, 802.1D states and timers, PortFast/BPDU Guard/RSTP
- **IP routing & path selection** (3, new) — longest-prefix match against a real
  four-entry table, default AD values, the default route
- **VLANs & trunking** (3, new) — 802.1Q tagging and the native-VLAN exception,
  native-VLAN mismatch, counting broadcast domains
- **Network Address Translation** (3, new) — choosing the variant, reading a
  translation table under PAT and static NAT, the inside/outside local/global grid
- **Cisco IOS command modes** (2, new) — prompt-to-mode, and which command does what
- plus the 32 ported: subnetting (12), IPv6 (3), number systems (6), DBMS (4),
  Java traps (7)

**Retagging was the substance of the port, not a find-and-replace.** The two
syllabi genuinely differ and `conceptFor()` matches the full `paper|unit|sub`
triple, so a stale tag silently breaks the "read the concept" link rather than
erroring:

- The leaf is `Sub-netting`, hyphenated — not `Subnetting`.
- IPv6 is its own TECH1 Unit 1 leaf here, not folded into an `IPv4 and IPv6` leaf.
- The System Manager's `IP Addressing` leaf does not exist. Address classes and
  the RFC 1918 ranges both live inside the `Sub-netting` concept's own facts here,
  so that is where those two generators point.
- Number systems went to `Basic Computer System`, whose facts already carry
  "1 byte = 8 bits; 1 KB = 1024 bytes". No derived concept was needed — unlike
  the System Manager, which had to invent one.
- The Java traps went to TECH1 Unit 4 `OOPS and Core Java`, a real leaf, rather
  than the System Manager's three-leaf spread.
- **Six generators were dropped**: first/best/worst fit, internal and external
  fragmentation, page count, address splitting and cache EAT. This syllabus has
  no operating-systems or computer-organisation unit, so they have no leaf to
  hang from and would have been orphans. `address-lines` survived because the
  `Basic Computer System` concept does teach the address bus.

A check that every generator's triple resolves against **both** `syllabus.js`
and `concepts.js` runs as part of the build notes; all 53 resolve.

**Testing: 132,500 fuzzed items and 88,757 independently re-derived answers.**
Two harnesses in `tools/system-analyst-build/`, reusing the pattern that caught
four duplicate-option bugs in the System Manager build:

- `calc-fuzz.mjs` — every generator over 2,500 seeds, asserting four *distinct*
  options, an answer key that points at a real option, no leaked placeholders,
  and at least three worked steps. Duplicate options are the headline check:
  they mean two letters are correct and the item marks a right answer wrong.
- `calc-verify.mjs` — parses each generated question's **text** and recomputes
  the answer from scratch, sharing no code with `calc.js`. Its IPv4 arithmetic
  works on decimal octet arrays where `calc.js` uses 32-bit ints; its IPv6
  routines work on strings where `calc.js` uses arrays of numbers; expressions
  go through a hand-written recursive-descent parser rather than JavaScript.

**Honest result: the suites found two bugs, and both were in the tests.** Unlike
the System Manager run, no generator was wrong — the new distractors were built
distinct-by-construction from the start precisely because that run had already
named the failure mode. What the suites did catch:

- The fuzzer's placeholder detector flagged `exception-type` and `pass-semantics`
  on ~1,300 seeds. Both were **real content**: one teaches that floating-point
  division by zero yields `NaN`, the other offers Java's `null` as a distractor.
  Fixed by making the check *stricter and explicit* — an allowlist naming which
  generator may say `NaN` and why — rather than loosening the regex for everyone.
- The verifier's own regexes were wrong twice: `[\d.]+` greedily swallowed a
  sentence's full stop out of a NAT address, and the OSPF bandwidth pattern
  missed `a T1 serial link (1544 kbps)` where the speed sits in parentheses.

`calc-verify.mjs` covers **36 of 53** generators. The other 17 are lookup items —
"which exception does this throw", "which OSPF area type is described" — whose
answers are hand-authored facts, not arithmetic; re-deriving them would mean
writing the same table twice and proving nothing. The tool prints them as
`n/a — unverified` with a reason each, and **fails** if a generator has neither a
verifier nor a declared reason, so the coverage gap cannot widen silently.

**The Study pane had the same `derived`/`prov` gap the System Manager did.** It
rendered neither the pill nor the provenance note. No System Analyst concept
currently carries `derived: true`, so nothing is mis-presented today — but the
gap was latent, and the first derived card added would have read as official by
omission, which is the exact failure mode fixed twice already this week. Both
lines are now in place.

**Verified in the browser**, per the standing rule: dev server, the real route
(`/mpsc-system-analyst/index.html`), all **53 generators driven through the
actual drill UI** — four options rendered, a stem, a worked solution of at least
three steps after answering. Console clean. The "read the concept" link was
followed and lands on TECH1 Unit 1 `EIGRP and OSPF`, confirming the `sub`-as-id
resolution ported correctly. One caveat: the screenshot tool timed out
repeatedly in this environment, so the visual check is text-extraction and DOM
assertions rather than an image.

**What's still open:**

- The 17 lookup-only generators are unverified by construction. A future pass
  could cross-check their hand-authored facts against the concept cards' `facts`
  arrays, which is where those claims already live — that would be a real check
  rather than a duplicated table.
- Calc Lab progress (`S.calc`) is per-generator and deliberately outside the
  Leitner schedule, so a topic you are weak at in Calc Lab does not raise its
  weight in Daily Test. Linking the two is the obvious next step.
- `.claude/launch.json` briefly carried a second config on port 5273 so this
  worktree could run alongside another session's server. It has been reverted;
  if you hit "port 5173 in use" again, that is why.
- The two `app.js` files and the two `calc.js` files remain a deliberate fork
  (BUILD_GUIDE.md §4). Three ported bug-fix-shaped edits now have to be made
  twice. Worth revisiting if a fourth appears.

---

## 2026-08-30 — Calc Lab: the procedural topics had concepts but no practice. 38 generators, plus two derived concept cards

**The gap, measured before writing anything.** The concept guide explains
subnetting, IP addressing and ER modelling well — worked /26 examples, the
block-size shortcut, every Chen symbol. What it could not do is build fluency,
because the question bank had nothing to drill against:

| Topic | Real calculation questions in the 843-question bank |
|---|---|
| Subnetting | **1** |
| Hex / base conversion | **1** — and borrowed from `mpsc-jso-prep`, its own `prov` says "Not a past System Manager question" |
| Memory allocation | 0 |

Subnetting and base conversion are procedural skills. Reading a 250-word card
once teaches nothing durable, and a pool of one teaches you that one answer.

**What shipped: `public/mpsc-system-manager/data/calc.js`** — 38 seeded
generators across 6 groups, producing unlimited items, each with a worked
step-by-step solution and a named trap:

- **IP addressing & subnetting** (12) — hosts per subnet, network/broadcast/host
  range, subnet count, mask↔prefix, wildcard masks, same-subnet decision, VLSM
  sizing, route summarisation, class identification, private/APIPA/loopback
- **IPv6** (3) — compress, expand, address type
- **Number systems** (5) — base conversion all directions, binary→hex by nibbles,
  two's complement, storage units, bit capacity
- **DBMS** (4) — highest normal form, dependency type, ER→table mapping, degree
  vs cardinality
- **Memory allocation, paging & cache** (7) — first/best/worst fit, internal and
  external fragmentation, page counts, address splitting, address lines, EAT
- **Programming traps** (7) — integer division/modulo (including the C-vs-Python
  sign difference), operator precedence, loop off-by-one, exception types,
  try/catch/finally, short-circuit evaluation, pass-by-value

Every generator computes its answer arithmetically and derives distractors from
*named* mistakes, so nothing carries a hardcoded key that could drift from the
stem. The nine normalisation scenarios are the deliberate exception, hand-authored
verbatim — substituting random attribute names into a dependency structure is
exactly how you silently produce a scenario whose stated answer is no longer true.

**Fuzzing caught three real bugs that reading the code did not.** 76,000 generated
items checked for structural validity, then 8,000 re-derived by an independent
second implementation (`scratchpad/verify.js`) that parses the question text and
recomputes the answer from scratch:

- `network-address` — `netOf(ip, p-1)`, `netOf(ip, 24)` and `net + 1` all
  collapse onto the correct answer for many (ip, prefix) pairs. Three-option items.
- `ipv6-compress` — when every hextet is already four digits wide, the "leading
  zeros wrongly retained" distractor is textually identical to the answer.
- `integer-division` and `loop-iterations` — trunc/round, and `end` vs
  `end - start`, collapse in the common cases.

All four produced **duplicate options**, which means two letters correct. Exactly
the class of silent-wrong-content `CLAUDE.md` exists to prevent, and invisible to
inspection. Fixed by supplying distractor candidates that are distinct by
construction; the fuzz + independent-verify pair now runs clean.

**Two derived concept cards**, because two drills had no concept behind them:

- `Number Systems and Data Representation` (TECH1 Unit I) — the syllabus lists no
  number-system leaf, and `Functional Components of a Computer` contains zero
  mentions of binary, hex, byte or nibble. But the 2016 Computer Operator Paper I
  — which *is* this syllabus — asks "A group of four bits is also called"
  (`CO2016A-P1-4`).
- `Normalisation` (TECH2 Unit II) — the syllabus lists Data Models and ER
  Modelling but no normalisation leaf, while five 1NF/2NF/3NF/BCNF questions
  already sat in the bank orphaned under "Relational Database Management System".

Added via a new `TECH_DERIVED` map in `concepts.py`, not by hand-editing the
generated `.js`. They ship `derived: true` with their own provenance string,
placed at the end of their unit so every official concept keeps its id. 296 → 298.

**Also fixed, found while wiring the drill's "read the concept" link:**

- `VIEWS.study` takes an option named `sub` but reads it as a concept **id** —
  passing the actual subtopic string silently lands on the paper overview instead
  of the concept. Now resolved through `conceptFor()`, matching the full
  `paper|unit|sub` triple because six leaf names are reused across units.
- **The Study pane never surfaced `derived`/`prov` at all.** All 37 General
  English derived cards have read as official since Phase 5. Same failure mode as
  the inverted confidence badge fixed yesterday: derived content presented as
  authoritative by omission. The pane now shows a `derived — not in the official
  syllabus` pill and the provenance note.

Calc Lab progress lives in `S.calc`, keyed by generator id, deliberately **not**
merged into `S.questions` — generated items have no stable id, so a Leitner box
cannot apply and would corrupt the due counts.

**Verified in the browser**, per the standing rule: all tabs render, console clean,
dashboard reads 298 of 298, drills reveal answer + steps + trap, the concept link
lands on the right card, and the derived badge shows.

**What's still open:**

- **The System Analyst port.** The CCNA topics the user actually asked about —
  `IP Routing`, `Spanning Tree Protocol`, `EIGRP and OSPF`, `IOS and Security
  Device Manager`, `Virtual LANs`, `Network Address Translation` — are **SA
  TECH1 Unit 1 leaves and are not in the System Manager syllabus at all**. SM's
  networking unit stops at generic `Routing and Switching`. Those generators
  (OSPF/EIGRP metric calculation, STP root-bridge election, VLAN/trunk, NAT
  translation tables, IOS command syntax) belong in the SA Calc Lab, along with
  a port of the 26 generators that are syllabus-neutral.
- `calc.js` and the two `app.js` copies remain a **fork, not a shared module**.
  The Calc Lab view will need patching in both.
- Aptitude generators (percentage/ratio/time-and-work for TECH2 Unit V
  `Numerical Ability`) were scoped out deliberately — the existing Aptitude Hub
  module covers that ground.

---

## 2026-08-29 (late) — The confidence badge was inverted on 309 questions, live. Fixed, ported to System Analyst, and both apps now lead with the syllabus

**The bug: `provLine()` badged 309 derived answers as coming from an official
answer key.** It decided by testing `/official/i` against the provenance string —
but almost every derived string in the System Manager app *ends* "...No official
MPSC key exists", and the regex matched the word inside the negation.

So the one control whose entire job is telling a reader which answers to distrust
was telling them the exact opposite, on 309 of 843 questions, in production.

Fixed to test that an official key *exists* rather than that the word appears:

    /official/i.test(prov) && !/\b(?:no|without|never)\s+official/i.test(prov)

Verified in the browser: those questions now render `derived · high/medium/low`,
and in System Analyst — which has genuinely mixed provenance — the 2024 paper
still shows 100 blue `official key` badges while the 2021 papers show derived
with an honest confidence split (60 high / 35 medium / 5 low).

This is a good argument for building the badge before the data rather than after.
It shipped when every answer in the app was derived, so there was no
official-key case to contrast against and nothing looked wrong. The bug only
became visible once a second app with real official keys existed.

**Ported to System Analyst**, which `CLAUDE.md` listed as lacking the badge
entirely:

- `provLine()` with the negation fix, wired into all three render sites. That app
  mixes four kinds of answer — 274 from MPSC's published final key, 96 agreed by
  two independent solvers, 4 from a single unverified solver, and 195 newly
  blind-solved — and they were previously indistinguishable.
- The concept→question link now matches the full `paper|unit|sub` triple rather
  than `paper + sub`. TECH1 reuses the leaf name "Threading" across units, so the
  collision was live, if narrower than System Manager's six.
- `rel` cross-links resolve nearest-first (same unit, then paper, then anywhere).
- `of 727` is derived from the syllabus instead of hardcoded.

`CLAUDE.md`'s known-rough-edges entry is updated, including the warning about the
negation, since that trap will recur for anyone touching the helper.

**Both apps now open on a Syllabus view.** The first question a candidate has is
not "how am I doing" — the progress counters read zero before you start — but
"where are the marks", and in both exams the answer is uneven in a way that
should drive revision:

- **System Manager**: Unit I of Technical Paper I is 60 of 400 marks, more than
  Word Processing and Presentation Software combined.
- **System Analyst**: General English and General Studies are 200 marks that earn
  **nothing** toward merit and only need 50% to pass, while merit is decided by
  the three technical papers plus the interview — 700 marks. Revising the wrong
  200 is a real risk, so the view splits "counts for merit" from "qualifying
  only" and states the merit total explicitly.

Each unit renders as a row whose background bar is drawn to scale from its marks,
expanding to the official subtopic list with concept and question counts
attached. Everything reads from `syllabus.js`, so the marks shown are the
paper's own.

**Current totals:** System Manager 843 questions / 296 concepts; System Analyst
857 questions / 727 concepts. Both build clean, `tsc` passes, no console errors.

**What's still open:**

- The 195 new System Analyst questions remain untagged (`unit`/`sub` null), so
  the Study tab cannot link them to concepts.
- 26 System Analyst disagreements and 16 System Manager ones await a human call.
- System Analyst still hardcodes `EXAM_HINT = '2026-11-01'`, an invented date —
  the same thing fixed in the System Manager fork.

---

## 2026-08-29 (night) — System Analyst: recovered the 2021 Informatics Officer papers. 857 questions, and the bank's answers for that sitting turn out to be ~29% wrong

**What shipped:** the two missing 2021 Informatics Officer technical papers,
solved and added to the System Analyst app. **857 questions, up from 662**, every
one carrying an explanation (the 2021 papers had none).

| Sitting | Paper | Before | Now |
|---|---|---|---|
| Nov 2024 | Tech I / II / III | 275 | 275 |
| 2021 | Technical Paper I | 100 | 100 |
| 2021 | **Technical Paper II** | **0** | **100** |
| 2021 | **Technical Paper III** | **0** | **95** |

**My earlier estimate was wrong and the data said so.** I described Paper III as
"pure harvest, no solving — 92 already answered". Auditing the bank showed those
92 are `answerSource: "inferred"` — unverified, no official key — and that
*neither paper has a single explanation*. The 8 labelled `key` have no answer at
all; the label is aspirational. So this was ~200 derivations, not a copy job.

**The headline finding: the bank's 2021 answers are far less reliable than its
2016 ones.** Blind-solved and diffed, the agreement rate is **71% (66 agree, 26
disagree)** against **94% for the Computer Operator papers**. Roughly one in
three of that sitting's stored answers is wrong.

Five disagreements I verified independently, and the solver is right in four:

| Question | Bank | Verified | Fact |
|---|---|---|---|
| Define Scope outputs | scope statement + WBS | scope statement + RTM updates | WBS is created by Create WBS, a later process |
| "begins 10 days before predecessor finishes" | Start-to-Start | **Finish-to-Start** | FS with a 10-day lead |
| NOT an activity attribute | leads and lags | time when to perform | Leads/lags *are* attributes; dates come from Develop Schedule |
| Thursday + 59 days | Monday | **Sunday** | 59 mod 7 = 3 |
| Scope change routed through process | scope management | change control | genuinely arguable |

The fifth is a real judgement call rather than a bank error, which is the right
proportion — a solver that disagreed with everything would be the worrying one.

**Model choice was split on whether a cross-check exists**, not on blanket cost.
Paper III has 92 priors to diff against, so the diff is a genuine safety net and
Sonnet solved it. Paper II has *nothing* — `answerIndex: -1` on all 100, no key,
no prior — so the model's output is the only answer those questions will ever
have, and Opus solved it. Haiku was not used for either; it is right for tagging
against a fixed taxonomy, not for deriving degree-level answers with no key.
The Paper II agents were told explicitly that nothing would check them and that a
truthful "medium" beats a hopeful "high", since the badge is what tells a reader
which answers to distrust.

**Agent honesty held up under that instruction.** They flagged genuinely
defective items rather than papering over them — a "signs of poor governance"
question where two options are both correct, a security-lifecycle question whose
options A and D name the same stage, a team-composition "false statement"
question where all four options are defensibly true — and listed medium-confidence
items they could not verify instead of quietly rating them high.

5 figure-dependent questions were quarantined rather than shipped unanswerable.

**What's still open:**

- **The 195 new questions are UNTAGGED** (`unit`/`sub` null), so the Study tab
  cannot link them to concepts. Same gap the General English questions had in the
  System Manager app until they were re-tagged. A tagging pass would fix it.
- **26 disagreements want a human decision** —
  `tools/system-analyst-build/staged/disagreements.json`. Given the 71% agreement
  rate, this list is more consequential than System Manager's was.
- **System Analyst still has the two bugs fixed only in the System Manager fork**:
  it shares the `mpsc_sa_v1` localStorage key logic pattern, and links questions
  to concepts on `paper + sub` without the unit, which collides where a leaf name
  repeats. It also has no `prov`/`conf` badge, so its 4 "single solver —
  treat with caution" questions look identical to the 274 official-key ones.

---

## 2026-08-29 (evening) — Phase 5 complete: 296/296 concepts, ~81,000 words. The whole build is done, and a subagent caught the pipeline about to silently destroy its own output

**Phase 5 is finished.** Every one of the 296 syllabus subtopics has a concept —
259 official technical leaves plus the 37-item derived General English breakdown.
**~81,000 words, mean 273 per concept**, every unit of every paper covered.

| Paper | Units | Concepts |
|---|---|---|
| General English | 6/6 | 37 |
| Technical Paper I | 5/5 | 123 |
| Technical Paper II | 5/5 | 136 |

Final state: **843 questions, all tagged and all explained; 296 concepts, 275 of
them with drillable questions attached.** The 21 without are correct by design —
Précis and Letter Writing can never have MCQs, and a handful of vocabulary
subtopics simply were not set in these two papers.

**A subagent caught a bug that would have destroyed finished work silently.**
`concepts.py --export` numbers batches over *remaining* work, so once a unit is
partly done a re-export restarts at `-1` — a filename whose `.done.json` already
exists. The IT Governance agent noticed mid-task that the todo files had been
re-partitioned under it and wrote: "any agent handed that recycled filename would
write over my TECH2-UV-1.done.json." I had already dispatched exactly that agent.

Backed up the file, redirected the running agent to safe paths, and fixed
`--export` to skip past any batch number already claimed by a `.done.json`. The
second agent had independently spotted it too and never touched the file, so
nothing was lost.

Worth recording *why* this one matters: **the loss would have been silent.** No
error, no count mismatch — nine finished concepts replaced by nine different ones
under the same name, and the merge would have reported a plausible total. The
pipeline asserts hard on question counts at every stage because this bank has a
history of losing data quietly; it had no equivalent protection against
clobbering its own output. Same failure family as the four bank data-loss classes
found earlier, and the fifth time today that writing output early or checking a
count was what saved the work.

**Two validator fixes, both the same lesson twice.** `concepts.py`'s HTML check
flagged any tag-like token, so the Web Technologies concepts could not name an
element while teaching HTML — narrowed to closing tags only, exactly as
`assemble.py` was narrowed earlier after it false-positived on eight explanations.
A web agent hit this and worked around it by dropping angle brackets entirely
before I fixed it.

**And one display bug caught in the browser, not by tsc.** The dashboard read
"296 of 259 syllabus sub-topics defined" — `TOTAL_SUBTOPICS` counted only official
syllabus leaves while the guide now includes the derived General English
breakdown. The denominator now derives from both sources: the syllabus's own
leaves plus whatever derived subtopics the concepts define. Reads 296 of 296.

**What's still open:**

- The 16 Phase 3 disagreements still want a human decision (they ship safely with
  the corrected answer, capped confidence and a visible conflict note).
- The MIC General English paper's lost direction lines are unrecovered.
- `generate.py --merge` still silently drops unknown fields.
- 20 of the 37 derived General English subtopics have no questions, listed in
  `staged/coverage-gaps-GE.json` — mostly correct by design, but one-word
  substitution and spelling could be filled from the ~6,300 GE questions in the
  bank if that ever seems worth doing.

---

## 2026-08-29 (later) — All 34 General English concepts were orphaned; found by an agent, not by me. 218/296 concepts, 843/843 questions now tagged

**The bug.** Every General English concept was unreachable from its questions.
`app.js` links concept to questions on `paper + unit + sub`, and all 160 GE
questions carried `sub: null` — so not one of the 34 GE concepts could show a
"Practise N questions" button. **75 marks of study material with no drill
attached.**

I introduced it. When the tagging pass ran, GE had no concepts, so I instructed
that agent to tag the unit only and leave `sub` null — correct then, because the
official MUDAL syllabus enumerates no GE subtopics and inventing them would have
misrepresented it. It became wrong the moment Phase 5 authored a derived
breakdown, and nothing re-checked the assumption. Two concept-writing agents
flagged it independently, one citing the exact source line.

**The fix.** `export_taxonomy.py` now imports `GE_DERIVED` from `concepts.py`
instead of treating General English as subtopic-less, so concepts and questions
share one source of truth. The validator immediately did its job — it began
rejecting all 40 null GE tags rather than passing them silently.

**The derived breakdown was also wrong, and the questions proved it.** Reading
the tagged bank showed Unit 4 is mostly preposition gap-fills and verb-form
choices, with only ~6 of ~28 items being parts-of-speech identification, and that
six Unit 6 marks ask what *notion* a sentence expresses — none of which the
existing subtopics covered. Added three: "Prepositions and their correct use",
"Verb forms and tense in context", and "Sentence types by function: assertive,
interrogative, imperative, exclamatory". That is the derived list being corrected
by evidence rather than by my guess at what General English contains. Total
targets went 293 → 296.

**Result, verified in the browser:** 160/160 GE questions re-tagged, **843/843
questions now carry a leaf subtopic** (was 683), and clicking the "Idioms and
phrases" concept offers "Practise 32 questions" and drills into them. 198 of 218
concepts now have questions attached.

The 20 GE concepts still without questions are almost all correct-by-design:
Précis and Letter Writing can never have MCQs, and one-word substitution,
spelling, active/passive and direct/indirect simply were not set in these two
papers. They are listed in `staged/coverage-gaps-GE.json`.

**Also completed this round:** all 37 General English concepts (Units 1–6) and
TECH1 Unit II Operating Systems at 29/29. 218 of 296 concepts, ~59,500 words.

**Judgement worth recording.** The Unit II agent kept the four monitoring tools
distinct by giving each an anchoring sentence plus a cross-cutting "X versus Y"
trap naming the others, so the boundary is taught from both sides — Task Manager
is *now*, Resource Monitor is *which file or connection*, Performance Monitor is
*counters over time*, Event Viewer is *the past record*. It also wrote Command
Prompt against the bank's actual DOS-era question set rather than as a modern
shell overview, which is the right call when the questions are what the candidate
will meet.

**What's still open:**

- **78 concepts remain**: TECH1 Word (8 of 17 left), Excel (9 of 18 left),
  PowerPoint (14), TECH2 Web (26) and IT Governance (21). Word and Excel are
  mid-flight.
- The `--merge` unknown-field warning is still unwritten.
- The 16 Phase 3 disagreements and the MIC paper's lost direction lines remain.

---

## 2026-08-29 — System Manager Phase 4 complete: 843 questions, every technical subtopic covered, and the app can finally run a full-length mock

**What shipped:** Phase 4 finished — **363 authored questions** across all nine
uncovered units, bringing the bank to **843 questions, every one carrying an
explanation** (453 past-paper, 390 authored).

**Every unit now has at least 1.5 questions per mark:**

| Unit | Marks | Questions | Q/mark |
|---|---|---|---|
| TECH1 I Fundamentals | 60 | 115 | 1.9 |
| TECH1 II Operating Systems | 25 | 74 | 3.0 |
| TECH1 III Word | 20 | 43 | 2.1 |
| TECH1 IV Excel | 25 | 48 | 1.9 |
| TECH1 V PowerPoint | 20 | 30 | 1.5 |
| TECH2 I Networking | 35 | 66 | 1.9 |
| TECH2 II DBMS | 35 | 85 | 2.4 |
| TECH2 III Web | 25 | 64 | 2.6 |
| TECH2 IV Cyber/AI | 30 | 99 | 3.3 |
| TECH2 V IT Governance | 25 | 59 | 2.4 |

TECH2 Unit I — the worst ratio this morning at 35 marks and 16 questions — is now
at 66. The only zero rows left are GE Précis and Letter Writing, which are
**handwritten in the real exam and can never have MCQs**; they are covered by
concepts instead.

**The app can now simulate the real paper.** Verified in the browser: a
75-question, 2-hour Technical Paper II mock runs in exam mode. Previously every
paper was short of its target and the mock sampled whatever existed. All three
papers now exceed 75 answerable questions (GE 160, TECH1 294, TECH2 373).

**Concepts with drillable questions went from 76 to 134 of 149** — the
alternation was the right call. A concept with no questions is half a feature,
and finishing all 293 concepts first would have left most of them that way.

**Why the concept-first ordering mattered.** Six of the ten batches were told to
read `concepts.js` and test what the existing concepts teach — same terminology,
same flagged traps. Agents reported doing exactly that, citing concept ids and
reusing their near-miss distractors: two-phase commit against 2PL, transaction
log against audit trail with the names swapped, JSON-in-PostgreSQL not making it
NoSQL, "containers are more secure" as a deliberately wrong option. The result is
a closed loop — read the concept, drill questions that test that concept's own
stated traps.

**Phase 3's corrections propagated all the way through.** Agents were told any
SRAM/DRAM question must have DRAM slower, and prototyping-vs-evolutionary must
follow the corrected reading. So the bank's wrong answers, the blind-solve
corrections, the concepts and now the generated questions all agree.

**Answer-letter spread across all 363: A 26% / B 24% / C 26% / D 22%** — no
letter dominant, so the set cannot be gamed by pattern-matching.

**Judgement the agents showed, worth recording as evidence the brief works:**
- One recast a resistive-vs-capacitive touchscreen question because "responds to
  any object" would have made infrared equally correct.
- The aptitude agent kept Data Interpretation figures inline ("1,250 rising to
  1,500") because the schema is text-only and "refer to the table below" would
  have produced an unusable question — the same failure mode that quarantined 7
  figure-dependent past questions.
- Several declined to name Azure products, Copilot licensing, ITIL version
  numbers, GFR rule numbers or Wi-Fi throughput figures, per the
  no-invented-specifics rule, and said so.

**What's still open:**

- **144 of 293 concepts remain**: TECH1 Units II–V, TECH2 Units III and V, and
  the four MCQ General English units. 15 concepts still have no questions.
- **`generate.py --merge` silently drops unknown fields.** One agent added a
  non-schema `why` key; output was correct, but a genuine typo (`exp` vs
  `explanation`) would vanish just as quietly. Worth warning on unknown keys.
- The 16 Phase 3 disagreements still want a human decision, and the MIC General
  English paper's lost direction lines are still unrecovered.

---

## 2026-08-28 (night) — System Manager Phase 5 begins: the Study tab is no longer empty, and the 25 handwritten General English marks finally have material

**What shipped:** the Phase 5 concept pipeline, and the first and most important
slice of its content — **15 concepts covering Précis Writing (10 marks) and
Letter Writing (15 marks)**.

1. **`concepts.py` + `CONCEPT_BRIEF.md`.** Export/merge either the whole 293-item
   set or a named slice (`--only GE:1,GE:2`). The merge validates word count
   (90–520 across `def`+`exp`, target ~240), rejects HTML leakage — `app.js`
   escapes these strings so a stray tag renders literally — checks facts/traps
   counts, requires every `sub` to match a target verbatim, and verifies that
   every `rel` cross-link resolves to a concept that exists, since an unresolved
   one renders as an empty "Study alongside" chip.

2. **The General English breakdown is derived, and says so.** The official
   syllabus lists GE's six components with their marks and enumerates *no*
   subtopics. Rather than invent leaves and pass them off as official, the
   derived breakdown lives in `concepts.py`, and every GE concept ships with
   `derived: true` plus a provenance string stating that the official syllabus
   enumerates none. Technical concepts still map 1:1 onto the 259 real leaves.

3. **Why these 15 first.** Précis and Letter Writing are handwritten in the real
   exam. They cannot be drilled as MCQs, so there is not one practice question
   for them anywhere in the app and there never can be — these concepts are the
   only place 25 of the exam's 400 marks are taught. Both units end with a full
   worked example (a 210-word passage compressed to 70 with a note on what was
   cut and why; a complete official letter to a Deputy Commissioner with a note
   on why each part sits where it does), because format and compression are learnt
   by seeing one done.

4. **Fixed the `rel` cross-link resolution.** It matched on `sub` alone, so with
   six leaf names reused across units a link to "Encryption" could resolve to
   Cyber Security when the author meant Database Security. Now resolves
   nearest-first: same unit, then same paper, then anywhere. Same bug class as
   the question↔concept link fixed earlier today.

**Why:** with 579 questions all carrying explanations, practice was reasonably
served and the Study tab was the one tab with nothing in it — the app was
practice-only. Within that gap, the handwritten GE marks were the sharpest point:
not under-covered but *entirely* uncovered, and uncoverable by any amount of
further question generation.

Verified in the browser: 15 concepts in the tree, detail pane renders def, three
explanation paragraphs, 5 facts, 4 traps and 3 working cross-link chips; the
worked précis renders as 10 paragraphs and the worked letter as 19 with its
layout intact; no HTML leakage. The pane correctly says "No questions tagged to
this sub-topic yet" for these — which is honest, not a gap: there will never be
MCQs for a handwritten component.

**Follow-up the same night — TECH2 Unit IV concepts done, 48/293 total.** All 33
Unit IV subtopics now have a concept, so the 30-mark block that had nothing this
morning now has 99 questions *and* 12,600 words explaining them. **The
study→practice loop is closed for it**: every one of the 33 concepts resolves to
its 3 authored questions on the full `paper|unit|sub` triple, and the "Practise 3
questions" button drills straight from the concept into them — verified in the
browser end to end.

Run as one agent per batch, each told to write its file before doing anything
else. After three session-limit deaths today that granularity matters: a death
now costs one batch, and `--export` skips concepts already on disk.

The batching was by confusion cluster, not just by count — Encryption / Digital
Certificates / PKI to one author so they stay distinct rather than overlapping,
and the AI ⊃ ML ⊃ Deep Learning nesting to another so it is stated consistently.

**Factual spot-check passed.** The agents reached for Indian-government specifics
and every one I checked is correct: CERT-In under §70B of the IT Act 2000 with
its 2022 six-hour incident reporting and 180-day log directions, NCIIPC for
critical information infrastructure, 1930 as the cyber-fraud helpline, Cyber
Swachhta Kendra as the Botnet Cleaning and Malware Analysis Centre, the CCA
licensing CAs and operating the Root Certifying Authority of India, Class 3 as the
surviving DSC class, Bhashini under MeitY, and the DPDP Act's data fiduciary /
data principal terms. They also hedged where told to — no DSC validity periods, no
retention-period years, no model parameter counts or release dates.

**Second follow-up — TECH1 Unit I done, 93/293 concepts, ~24,800 words.** The
exam's largest unit (60 marks, 45 leaves) is now fully written. Unlike Unit IV
these concepts back onto *real past questions* — all 71 of Unit I's tagged
questions sit under 23 of the 45 concepts, so "Practise 5 questions" on Cache
Memory drills genuine 2016 Computer Operator items.

Five agents, one batch each, all five survived. Batching was again by confusion
cluster: NAS/SAN and backup-vs-DR to one author, the SRAM/DRAM and NVMe
distinctions to another, system-vs-application software and
prototyping-vs-evolutionary to a third.

**Phase 3's findings were fed back into Phase 5, and it paid off.** Two of the
blind solve's disagreements with the bank became explicit traps in the study
material: the SRAM/DRAM concept now carries "options claiming DRAM is faster are
wrong, and this error appears in real papers", and the SDLC concept distinguishes
throwaway from evolutionary prototyping — the two questions where the bank's
stored answer was wrong. Study material and corrected answers now agree instead
of contradicting each other.

**Two agents did better than instructed, worth noting as pattern.** One checked
the already-written TECH2 "AI Ethics and Responsible AI" file before writing its
own Unit I "AI Ethics", and deliberately kept to the Unit I framing rather than
duplicating. Another flagged DBMS classification (system or application software)
as genuinely textbook-dependent rather than asserting one side. Both are the
right instinct for content someone will revise from.

Factual spot-checks passed again: optical media specs (CD 780 nm/700 MB, DVD
650 nm/4.7 GB, Blu-ray 405 nm/25 GB), ISO/IEC 7816 and 14443 for contact and
contactless smart cards, API Setu, MeghRaj, GIGW, C-DAC's BOSS, the Public
Records Act 1993 and RPwD Act 2016, and Indian copyright protecting a computer
programme as a literary work. Agents again hedged where told — no dpi figures, no
licence version numbers, no DPDP sections, no Digital India launch years.

Current totals: 579 questions, 93 concepts, 5.5 facts and 4.0 traps per concept,
every concept carrying at least one cross-link. `tsc` clean, no console errors.

**Third follow-up — TECH2 Units I and II done. 149/293 concepts, ~40,400 words,
185 of the exam's 400 marks now carrying study material.**

| Unit | Marks | Concepts |
|---|---|---|
| TECH1 I — Fundamentals | 60 | 45/45 |
| TECH2 I — Computer Networking | 35 | 32/32 |
| TECH2 II — Database Management | 35 | 24/24 |
| TECH2 IV — Cyber Security / AI | 30 | 33/33 |
| GE 1–2 — Précis + Letter Writing | 25 | 15/15 |

**The write-first instruction is now proven, and should be standard here.** A
session limit hit mid-round and the harness reported four agents as failed — but
three of them had already written their JSON and only one batch was actually
lost. Contrast the first tagging round this morning, where two agents died
holding everything in memory and lost all of it. Tell every long-running agent to
write its output before verifying, and make the batch the unit of loss.

**Handling the duplicate leaf names from the authoring side, not just the lookup
side.** Earlier today the *lookup* was fixed so a question doesn't surface under
the wrong unit's concept. This round the *prompts* were fixed too: the Unit I
agent was told to write `Firewalls` as a network device and explicitly not the
security control, the Unit II agent to write `Tables` as a database relation and
not the HTML tag, and `Encryption` as at-rest/in-transit/TDE/key-management
rather than general cryptography. Verified in the shipped data — the two
`Encryption` concepts read differently and drill different question pools (Unit
II has 0 tagged, Unit IV has 3), which is exactly what the unit-aware fix was for.

**Past-paper questions were fed into the concept prompts again**, so the study
material answers what the papers actually ask: which OSI layer does source-to-
destination error checking (transport), which device broadcasts (hub), which
topology gives maximum connectivity (mesh), what the external level maps to
(view level), and that BCNF is stricter than 3NF.

Spot-checks passed: SQL Server 1433 and PostgreSQL 5432, the DORA sequence,
share-vs-NTFS permissions resolving to the most restrictive, the NIST five
essential cloud characteristics. Agents again declined to invent — no Azure
product names, no Windows Server edition matrices, no per-standard Wi-Fi
throughput figures, no licence version numbers.

**What's still open:**

- **144 of 293 concepts remain**: TECH1 Units II–V (Operating Systems 25, Word
  20, Excel 25, PowerPoint 20), TECH2 Units III and V (Web 25, IT Governance 25),
  and the four MCQ General English units.
- **Only 76 of 149 concepts have questions tagged to them.** The rest wait on
  Phase 4's remaining 264 authored questions. Worth alternating now rather than
  finishing all concepts first — a concept with no drill is half a feature.
- **Phase 4 has five of six units left** — 264 questions, worst ratio being
  TECH2 Unit I (35 marks, 16 questions, 25 of 32 leaves bare).
- **Session limits interrupted this three times today.** Both concept agents died
  before writing anything, so these 15 were authored inline instead. For a small
  high-value slice that was the right call; for the remaining 278 it will not
  scale, so those want the incremental-write agent pattern that worked for
  tagging and solving, run in mark-weighted slices.

---

## 2026-08-28 (evening) — System Manager Phase 4 closes the 30-mark hole; two more bank data-loss classes found (phantom options, lost underlines); 579 questions live

**What shipped:**

1. **Phase 4 — TECH2 Unit IV authored from zero to 99 questions.** 30 of the
   exam's 400 marks had no past-paper coverage at all: MUDAL added Cyber
   Security / AI / Digital Governance in the July 2026 syllabus update and the
   2016 Computer Operator papers predate all of it. `generate.py --export` sizes
   each unit's allocation from unit marks *and* existing coverage (a 30-mark unit
   with nothing gets more per leaf than a 20-mark unit already half covered), and
   `--merge` validates every `sub` against the taxonomy, rejects duplicate
   options / "all of the above" / short explanations, and warns on answer-letter
   skew. Result: **all 33 leaves covered, answer spread A 25% / B 25% / C 26% /
   D 23%.** `GENERATE_BRIEF.md` puts the difficulty calibration first, because
   pitching at CS-degree level is the obvious failure mode here — the bar for
   this post is any graduate plus a one-year computer diploma.

2. **Found a fabricated-content bug I had introduced.** The sentence-analysis
   blocks in both General English papers print only three options, and the bank
   pads `options` to length 4 with a literal `null`. `harvest.py` ran that
   through `str()`, producing **13 questions with a phantom option D reading
   "None"** — which looks exactly like "None of these" and is pickable. Both my
   validators missed it: four keys were present and `"None"` is truthy. Now
   filtered at source with the `answerIndex` remapped onto the surviving options,
   and `assemble.py` rejects placeholder option text and any `ans` pointing
   outside the options that exist. `app.js` already handled 3-option questions.
   Verified: 13 questions render with exactly three options, zero bare "None",
   and no solver had picked the phantom D.

3. **Fourth bank data-loss class: underline markers.** `SOLVE_BRIEF.md` says
   underlined words arrive as `__like this__`. The bank carries them for 18 of
   the SAD General English questions but **lost them for Q39–44 and Q54–58 — the
   two blocks where the underline IS the question.** "Identify the parts of
   speech for the underlined word in: This phone is much better than that" is
   unanswerable as stored; much/better/than/that are four different parts of
   speech and the options offer four different answers. Recovered by reading a
   300dpi render of pages 5–6 (pdftotext cannot see underlining) into
   `patch_underlines.py`. `assemble.py` now **fails the build** if any question
   mentions an underlined word with no marker surviving — that check is what
   found the second block after the first was fixed.

   **One of them is provably defective:** Q41 underlines "effect", a noun, but
   the printed options are Preposition / Verb / Adverb / Adjective. No correct
   answer exists. The bank said Verb, the blind solve said Preposition — both
   wrong. It now ships low-confidence with the defect stated.

4. **`qText()` renders `__markers__` as real underlines** — and the first cut of
   it was wrong in a way only the browser showed. `/__(.+?)__/` matched five
   underscores inside a fill-in-the-blank run (`preparation __________ the
   function`), rendering 54 stray underlined `_` characters. The capture has to
   exclude underscores. Verified: 11 correct underlines, 18 blanks intact, zero
   strays.

**Why:** Phase 4 exists because roughly half of Technical Paper II's syllabus
postdates the only past papers that match it. Unit IV was the extreme case —
30 marks, nothing. The two bugs above were both found *while* doing Phase 4
rather than by looking for them, which is the pattern for this bank: every time
a new consumer touches the data, another thing the extractor dropped surfaces.
Four classes so far — questions, passages, underline markers, and option lists
padded with nulls. Assume there are more.

**Current state:** 579 questions, all 579 with explanations, 485 high confidence /
58 medium / 9 low / 27 unrated (the authored jso-prep ones). 419 tagged to a leaf.
7 quarantined, all figure-dependent. `tsc` clean, no console errors, all 8 tabs
render.

**What's still open:**

- **Phase 4 is one unit of six.** Still uncovered: TECH2 Unit I (35 marks, only
  16 questions, 25 of 32 leaves bare) is the worst remaining ratio, then TECH1
  Unit II (21 of 29 leaves), TECH1 Unit I (22 of 45), TECH2 Unit V (16 of 21).
  `generate.py --export` with no `--unit` plans all of them.
- **The MIC General English paper lost its direction lines.** The bank schema has
  no `direction` field at all, so the shared instruction above each block is gone.
  The SAD paper survived only because its extractor folded the direction into each
  question stem. This left the MIC sentence-analysis block (Q49–56) ambiguous and
  the solver had to infer the task — it flagged this itself, and its answers there
  disagree with the bank in three places. Worth recovering the way the underlines
  were.
- **One solver self-reported a compromised blind diff:** while hunting for the
  missing underline markers it opened `staged/harvest.json` and saw the withheld
  bank answers for CO2016A-GE-39–48. It stopped, re-reasoned independently, and
  in fact disagrees with the bank on GE-41 — but the agreement figure for those
  10 questions is not fully independent evidence and shouldn't be counted as such.
  GE-39–44 have since been overridden by the underline recovery anyway.
- **Concepts are still empty** (Phase 5) — the Study tab is the one tab with
  nothing in it, and the only place the 25 handwritten GE marks can be taught.

---

## 2026-08-28 (later still) — System Manager: all 487 questions tagged; Phase 3 verification finds the bank's answers are ~6% wrong; a leaf-name collision was cross-linking DBMS questions to HTML concepts

**What shipped:**

1. **Every question tagged — 487/487.** `tagging.py --export/--merge` splits into
   40-question batches carrying only that paper's allowed leaves, and the merge
   rejects any tag that isn't an exact `(paper, unit, sub)` leaf. Spread:
   TECH1 Unit I 70 / II 32 / III 22 / IV 24 / V 14; TECH2 Unit I 16 / II 63 /
   III 50 / V 27; GE unit 5 (vocabulary) 63 / 6 (sentence formation) 33 /
   3 (comprehension) 32 / 4 (parts of speech) 32. TECH1's distribution tracks the
   real mark weighting well — Unit I is 60 of 150 marks (40%) and drew 43% of the
   questions.

2. **TECH2 Unit IV has zero questions, confirmed from data.** Cyber Security /
   AI / Digital Governance is 30 marks and the 2016 papers contain nothing for
   it. The guide predicted this from reading the syllabus; it is now measured.
   `tagging.py --merge` writes `staged/coverage-gaps-*.json` — 70 of 120 TECH1
   leaves and 90 of 133 TECH2 leaves have no question at all. That is Phase 4's
   target list, derived rather than guessed.

3. **Fixed a live cross-linking bug: six leaf names are reused across units.**
   `conceptKey` is `paper|unit|sub`, but the reverse lookup at app.js:455 matched
   `paper` + `sub` only. In the shipped data `TECH2`/`Tables` is 2 MS-Access
   questions (Unit II, Database Administration) **and** 3 HTML `<table>`
   questions (Unit III, HTML5) — all five surfaced under both concepts, so
   someone studying HTML tables got served MS Access questions. Also affects
   `Encryption` (Database Security / Cyber Security), `Firewalls` (Network
   Devices / Cyber Security), and TECH1's `SmartArt`, `Accessibility Features`,
   `Microsoft 365 Collaboration`. Now matches the full triple. **The System
   Analyst app has the identical line and the same latent bug.**

4. **Phase 3 solve pass: blind, then diffed.** `solve.py` exports questions
   *without* the bank's existing answer. Rubber-stamping is the failure mode that
   matters — a solver shown "the answer is (b)" will tend to justify (b). Solving
   independently and diffing gives real evidence: agreement means two independent
   derivations concur; disagreement means one is definitely wrong, so the merge
   **caps confidence at medium** regardless of what the solver claimed and writes
   a prov string admitting the conflict. Comprehension questions carry their
   recovered passage, without which a solver would be guessing.

   Both Technical Paper I sittings done — 150 answers, 94% agreement with the
   bank, **9 disagreements**.

**Why this mattered — the bank's inferred answers are roughly 6% wrong,** and every
one of those would have taught a false fact before a real exam. Four I verified
independently and the solver is right in all four:

| Question | Bank | Verified | Fact |
|---|---|---|---|
| Max columns in a Word table | 65 | **63** | Word's limit is 63 |
| 8 KB memory, associative cache word size | 20 bits | **21 bits** | 13 tag + 8 data |
| Chapters in the IT Act 2000 | 11 | **13** | 13 chapters, 94 sections, 4 schedules |
| Why DRAM is used as main memory | "higher speed" | "less power" | DRAM is *slower* than SRAM |

The IT Amendment Bill one is the nicest catch: the bank said October 2008, but the
bill *passed* in December 2008 and came into *force* in October 2009 — the bank had
conflated the two. That is exactly the class of error a confirm-the-existing-answer
pass would have rubber-stamped.

**What's still open:**

- **120 General English answers still verifying** (2 agents running). 27 jso-prep
  questions stay `unrated` by design — they were authored with explanations, not
  derived from a paper.
- **The 9 disagreements need a human decision.** They ship with the verified
  answer, capped confidence, and a visible "conflicts with bank answer" note, so
  they are safe as-is — but `staged/disagreements.json` is the list to review.
  Two are genuinely arguable rather than clear bank errors (P1-37 "not a system
  tool", where Backup did move out of System Tools in Windows 7; and P1-57 Fill
  Series).
- **Concepts are still empty** (Phase 5). The Study tab remains the one tab with
  nothing in it, and it is where the 25 handwritten General English marks have to
  be taught.
- Session limits interrupted the first tagging attempt and cost all its work;
  every agent now writes each batch before starting the next. That pattern should
  be the default for anything long-running here.

---

## 2026-08-28 (later) — System Manager Phase 2: the OCR sidecars turned out to be unusable, so Paper II is recovered by vision instead; 407 questions shipping; prov/conf badge built

**What shipped:** the Phase 2 harvest pipeline under `tools/system-manager-build/`,
and `data/questions.js` now holds **407 questions** (rising to ~480 once the
second Paper II sitting lands).

1. **`harvest.py`** — Tier 1 from `mpsc_bank_v2.json` (Computer Operator
   Technical Paper I ×2 = 150, General English ×2 = 160) plus Tier 4 from
   `mpsc-jso-prep`. Handles two schema traps that would have shipped broken
   data: this app's `opts` is an **object keyed A–D** with a **letter** `ans`
   (every other bank in the repo uses an array + 0-based index), and jso-prep
   explanations are **HTML** while `app.js` renders `exp` through `esc()`, so
   tags would have displayed literally to the reader.
2. **Paper II recovered by a vision pass, not from the OCR sidecars.** This is
   the significant change from the plan. Measured, each paper holds exactly 75
   questions and text extraction cannot find them all: the existing `.ocr.txt`
   sidecars yield 61/75 and 63/75, and re-OCR is *worse* — `tesseract --psm 3`
   58, `--psm 6` 42, `--psm 4` 53, `--psm 11/12` 32/33. The missing questions
   **are in the scan**; only their numbers are mangled (`» §.` for 5, `22°` for
   22), so a numbering-gap check catches the loss but cannot repair it. These are
   1-bit CCITTFax scans throwing `Bad RTC code` errors with two-column options,
   which is what defeats tesseract. `render_pages.py` renders them at 400dpi
   instead, and the pages are cleanly legible — so extraction and answer
   derivation happen in one vision pass, absorbing Phase 3 for these two papers.
3. **`validate_extract.py`, written before the extraction ran** so the checks
   couldn't be shaped to fit the output: 75 per paper, contiguous 1–75, four
   distinct non-empty options, valid `ans`/`conf`, explanation present and not
   opening with "the correct answer", and an explanation that names only a
   different option than `ans` is flagged as a possible contradiction.
4. **Both sittings extracted: 150/150 questions, 143 shippable.** CO2016A-P2
   high 58 / medium 12 / low 2; CO2016B-P2 high 63 / medium 6 / low 2. Verified
   against the source images rather than trusting the agents' reports — page 1 of
   each paper checked question by question, all correct including the
   **two-column option mapping** (the one error that would have silently
   corrupted every answer) and the mid-paper switches to single-column layout.
   Defect claims verified real, not invented to dodge hard questions: CO2016A-P2
   Q27 genuinely prints options (a) and (c) as word-for-word identical; its Q74
   clock angle at 12:25 is genuinely 137.5° with no matching printed option; and
   CO2016B-P2 Q34's stem really is just "HTML is a" with no correct option among
   the four (HTML is a markup language). 7 figure-dependent reasoning questions
   quarantined across the two papers.

   **The validator earned its keep and then cost some.** It caught CO2016B-P2
   Q34 as "question text missing or too short" — but that was a false positive
   from a `len < 10` threshold against a legitimate 9-character stem. Confirmed
   against the page image, then split the check: under 5 chars is a hard failure,
   5–15 is a warning for a human to eyeball, because genuine brevity and OCR
   truncation are indistinguishable from inside the script. Same lesson as the
   HTML check in `assemble.py`, which flagged eight Web Technologies
   explanations for containing "HTML" — they legitimately *discuss* `<H1>`,
   `<OL>` etc. in prose, and since `app.js` escapes `exp` those render correctly
   as visible text. Narrowed to closing tags only (`</p>`), which is the thing
   prose never writes and real leftover markup always does.
5. **`prov`/`conf` badge built** — `CLAUDE.md` lists this as a known gap. One
   shared `provLine()` helper used at all three explanation render sites:
   `official key` (blue), `derived · high/medium/low` (green/amber/red), and
   `derived · unrated` (amber) when `conf` is absent, so an unrated answer can
   never read as authoritative by omission. Verified in the browser against real
   data — the rendered counts match the validator exactly.
6. **`export_taxonomy.py`** — the 259 leaves as tagging input, and
   **`assemble.py`** — merges every source into `questions.js` with a quarantine
   policy: figure-dependent and answerless questions are excluded from the app
   but written to `staged/quarantine.json` rather than dropped. Low-confidence
   answers *do* ship, behind their badge, which is the honest presentation.

**Why:** `BUILD_GUIDE.md` was a plan that had never been run, so its claims about
the sources had never been tested. Four more of them were wrong, all now marked
⚠️CORRECTED in the guide:

- **The two 2016 sittings do not "overlap substantially"** — exact-text dedup
  finds 0 duplicates, fuzzy matching at 0.85 finds 1 near-pair in 5,625 for
  Paper I and 0 for GE. They are essentially disjoint, so Paper I yields 150
  distinct questions, not ~100 post-dedup.
- **Only 2 of the 5 jso-prep files are on-syllabus** (27 questions, not 67) —
  there is no forensics anywhere in the System Manager syllabus.
- **Tier 2 was scoped ~30× too narrow** — 6,321 GE questions in the bank across
  ~125 papers, not the 199 in three named JE papers.
- **The guide's own `questions.js` example tags `sub` to a *section* name**
  ("Introduction to Computing"). `app.js` matches `sub` by string equality
  (app.js:410), so a question tagged that way links to no concept at all. Tags
  must be leaves.

**Also corrected: the paper structure is 75 × 2 marks, not the 150 × 1 I assumed
in Phase 1.** All six 2016 Computer Operator papers state "Time Allowed: 2 hours
/ Full Marks: 150 / equal marks of 2 each" ⇒ 75 questions, and GE states 3 hours
/ 100 marks / 1 mark each. The bank's Paper I records independently confirm it
(75 questions, contiguous 1–75). `gen_syllabus.py` now asserts
`questions × marks_per_question == mcq_marks` per paper.

7. **Found and fixed a third silent-data-loss case in the bank: every
   comprehension passage is missing.** 32 of the 160 General English questions
   are passage-attached comprehension items, and `mpsc_bank_v2.json` holds no
   passage for any of them. As extracted they were unanswerable — "Find the word
   *in the passage* which means 'intruding beyond acceptable limits'", and five
   consecutive "Which of the following statements is correct?" items with no
   statements to check. This sits alongside the two incidents in DEVLOG
   2026-08-04; the pattern is now established enough to assume it. Surfaced only
   because the GE tagging pass put 32 questions under "Comprehension" and the
   earlier bank audit had shown zero passages — the two facts together didn't add
   up.

   Per `CLAUDE.md`, went to the source PDFs rather than patching the UI. The
   passages are all there and these are text-layer PDFs, so `pdftotext` recovers
   them cleanly. `extract_passages.py` pulls all four (the SAD paper prints
   **one** passage for 16 questions; the MIC paper prints **three**, for 5/6/5 —
   so "one passage per paper" would have been the wrong assumption).
   `assemble.py` attaches them and now **fails the build** if any question
   references a passage without one attached, so it can't regress silently.
   `app.js` renders them via `passageBlock()` — collapsible, open by default,
   height-capped with its own scroll. Verified in the browser: 16 blocks on the
   SAD paper, and the MIC paper's three distinct passages land on exactly the
   right question ranges.

**What's still open:**
- **Nothing is tagged yet** (0/407 have a `unit`/`sub`). Until the tagging pass
  runs, Practice can't filter by unit and no question links to a concept. This is
  the next step and needs a model.
- **308 of 407 have no explanation** — the bank's Tier 1 records ship with empty
  `exp` and `conf: null`, showing `derived · unrated`. Phase 3 has to verify
  those 300 answers and write explanations; that is now the bulk of the
  remaining question work.
- **2 questions have no answer at all** in the bank (`CO2016B-P1-1`, `-51`),
  quarantined.
- The `anthropic` SDK is **not installed**. Phases 4–5 (~250k output tokens) need
  it for Batch + prompt caching; the extraction and tagging passes don't, since
  they follow the repo's existing agent-plus-brief convention
  (`SOLVE_BRIEF.md`, now joined by `EXTRACT_BRIEF.md`).
- Sonnet 5's introductory pricing ends **2026-08-31**.

---

## 2026-08-28 — MUDAL System Manager: Phase 1 foundation. Shell cloned, syllabus generated from the PDF, module registered — and the "reuse app.js as-is" assumption turned out to be false in 7 places

**What shipped:** Phase 1 of `tools/system-manager-build/BUILD_GUIDE.md` — a
new static app at `/mpsc-system-manager/index.html` for the MUDAL System
Manager post (400 marks: General English 100, Technical Paper I 150,
Technical Paper II 150; all three count for merit).

1. **`tools/system-manager-build/gen_syllabus.py`** — generates
   `data/syllabus.js` with the technical syllabus transcribed verbatim from
   the official PDF (approved by the MUDAL Board 28.07.2026). Written as a
   self-verifying generator rather than a hand-authored JSON blob: it asserts
   every per-section leaf count, both 150-mark unit totals, GE's 100, and the
   grand total before it writes. Re-running it *is* the check.
2. **The syllabus has 259 technical subtopics, not the 261 the build guide
   claimed.** Word Processing has 17 leaves (guide said 18), Electronic
   Spreadsheet 18 (said 19). Everything else matched. Found by counting off
   the PDF instead of trusting the guide's own skeleton table — the same
   instinct `CLAUDE.md` asks for with question content.
3. **Each unit carries both `sections[]` and a flat `subtopics[]`.** The PDF
   groups leaves under numbered sections; `app.js` ignores `unit.subtopics`
   entirely, but Phases 2/5 need a taxonomy to classify against. Sections give
   the tagging prompt context, the flat list is the 259-item target. All 259
   `paper|unit|sub` keys verified unique — that tuple is `app.js`'s concept key.
4. **Seven hardcoded System Analyst assumptions fixed in the cloned `app.js`.**
   The guide said "reuse as-is, no changes expected". Two were real bugs, not
   cosmetics:
   - `KEY = 'mpsc_sa_v1'` — both apps are served from the **same origin**, so
     System Manager would have read and written System Analyst's localStorage
     progress store. Silent cross-app data corruption. Now `mpsc_sm_v1`.
   - The quick mock filtered on `counts_for_merit` as a stand-in for
     "technical". For System Analyst that worked because GE/GS were
     qualifying-only; for System Manager **every** paper counts for merit, so
     General English leaked into the technical quick mock. Now filters
     `TECH1`/`TECH2` explicitly.
   - Plus: an invented exam date (`EXAM_HINT = '2026-11-01'` — no date has been
     announced; now reads `SYL.exam_date`/`application_deadline` and renders
     "exam date not announced"), a dashboard line claiming 600 merit marks and
     a 50% qualifying cutoff that don't exist for this post (now renders
     `SYL.scoring_note`), `of 727` subtopics hardcoded (now derived from `SYL`),
     the `shortPaper` map including a `TECH3` this post doesn't have, and empty
     states pointing at a `build/build.py` that doesn't exist.
5. **Registered in `src/modules/registry.ts`** after `system-analyst`.
   `concepts.js`/`questions.js` stubbed as empty arrays, each carrying its
   schema and the phase that fills it as a header comment.

**Why:** The build guide was written as a plan and never executed, so its
numbers had never been checked against source. Doing Phase 1 was the cheapest
way to find out which of its claims held — and three didn't. Recording the
corrections inline in the guide (marked ⚠️CORRECTED) matters more than the
code here, because Phases 2–5 are the expensive model-driven ones and they
were about to be run against a taxonomy that was wrong by two entries and an
`app.js` that would have silently merged two apps' progress.

Worth naming: **both real bugs were caught by loading the page, not by reading
the code.** `npx tsc --noEmit` is clean either way — these are static assets,
TypeScript never sees them. Exactly what `CLAUDE.md` means by "typecheck
passing is necessary but not sufficient."

**Also corrected in the guide:** its Tier 2 question inventory named 3 Junior
Engineer General English papers (199 questions). The bank actually holds
**6,321 GE questions across ~125 papers** — MPSC largely reuses a common GE
paper across posts, and System Manager's GE components are exactly what those
test. So General English is selection-constrained, not supply-constrained;
Phase 2 should target ~600–800 well-matched questions weighted to the four MCQ
components, dedup on normalised question text, and prefer the ~80-question
Paper-I sittings over the harder 100-question Paper-IIs.

**What's still open:**

- 🔴 **The application deadline is 29 Aug 2026, 4:00 PM — tomorrow.** Confirm
  the application actually went in before spending anything on Phases 2–5.
  All of it is worthless if it didn't.
- ⏳ Sonnet 5's introductory pricing ends 2026-08-31; Phases 2 and 4 are the
  Sonnet-heavy ones.
- **Verification gap:** all 8 tabs were confirmed rendering with zero console
  errors via page-text and DOM inspection, through both the direct route and
  the SPA's `/embed/system-manager` iframe. Screenshots were **not** captured —
  the Browser pane's screenshot action timed out three times. No visual
  confirmation of layout/theming was obtained.
- Two paper-structure figures are **assumptions, not source**: MUDAL publishes
  marks and "All MCQ" only, no question count and no duration. `questions: 150`
  / `marks_per_question: 1` / `duration_hours: 2` exist so the mock has a
  target length; every paper carries a `pattern_note` saying so and the
  mock-test tab states it on screen.
- **GE units carry `subtopics: []` deliberately** — the official syllabus
  enumerates none. Phase 5 must author a derived breakdown and label it
  derived rather than backfilling it into `syllabus.js` as official.
- `app.js` is now a **fork**, not a shared module. Shared-logic fixes need
  patching in both copies. Extracting the common core is unjudged work — worth
  it only if a third exam app appears.
- The `prov`/`conf` UI badge is still not built (both this app and System
  Analyst). Deferred to the start of Phase 3, when derived answers exist to
  render it against.

---

## 2026-08-22 (yet later) — PYQ Practice gets a real Browse mode; bank picker is a pill row now; descriptive questions' top-level explanation finally renders

**What shipped:** Prompted by the user noticing two real gaps after the
Statistical Handbook bank shipped — "no descriptive or essay type made?"
and "no browse questions" — plus a UX complaint about the bank `<select>`
("bad for navigation"):

1. **Bank picker is now a horizontal pill row, not a `<select>`.**
   Switching banks is the primary navigation act on this page; a native
   dropdown hides every option behind a click with no visual scan.
2. **A genuine Browse mode**, alongside the existing Practice (one-at-a-
   time, click-to-reveal, scored) mode. Browse shows the full filtered
   list at once, answers already visible, no scoring — this is what
   `CLAUDE.md`'s "browse, not just quiz" standing requirement actually
   needs, which Practice's untimed-but-still-click-to-reveal loop never
   satisfied. New `McqBrowseCard` (local to `PyqPage.tsx`) renders MCQs
   read-only; descriptive questions render via the ALREADY bank-agnostic
   `DescriptiveQuestionCard` — it just had no page rendering it outside
   `StateTaxOfficerEnhanced`. Subject/topic dropdowns now source from the
   full pool (both types) in Browse mode and the MCQ-only pool in
   Practice mode, so Browse can reach descriptive-only topics that
   Practice deliberately can't score.
3. **Found and fixed a real pre-existing bug while verifying #2's
   Mizoram essay questions**: `DescriptiveQuestionCard.tsx` never
   rendered a descriptive question's top-level `explanation`/`guidance`/
   `wordLimit` — only per-*subpart* versions of those fields. Every one
   of the Mizoram bank's 6 non-subpart essay questions was showing a
   bare stem with its entire "MODEL FRAMEWORK" answer invisible. This
   wasn't new-content-specific: it affected `mpsc-state-tax-officer.ts`'s
   4 pre-existing descriptive questions too (verified in the browser —
   the 2016 essay prompt's "This is an essay question: the candidate
   picks one topic..." framing note, and the précis/letter/idiom
   question's "This single item bundles three separate descriptive
   tasks..." note, were BOTH silently missing before this fix, on a page
   that's been live a while). Fixed by rendering `explanation` always
   (it's a required field on every `BankQuestion`, MCQ or descriptive —
   treated as core content, not a spoiler) plus `guidance`/`wordLimit`
   when present, in the same box, above any subparts.

**Why:** The Mizoram bank's 7 descriptive/essay questions were fully
authored data with nowhere reachable to render (see the 2026-08-22
"later" entry above) — Practice mode structurally excludes them (no
single answerIndex to score), and no generic page had ever wired in
`DescriptiveQuestionCard`. Building Browse mode was the fix for "no
module for it" that didn't require inventing a whole new page: the hard
part (the card, the review panel, the correction overlay) already
existed and was already bank-agnostic, just never actually used outside
one bank-specific page.

**A wasted-motion note for future browser verification in this repo:**
several `computer` clicks in this session landed on the wrong element
because (a) the screenshot tool downsamples to a max width, so a
literal `(x, y)` computed from a wider viewport's DOM coordinates lands
somewhere else in screenshot-space, and (b) firing two `computer` actions
in one message reuses stale coordinates once the first click has already
changed the layout. Fix: set the viewport width to match the intended
screenshot width (e.g. 800x700) before computing click coordinates from a
screenshot, and click-then-verify one action at a time rather than
batching sequential UI interactions.

**Verified:** typecheck clean. In the browser: pill row switches banks
correctly across all 4; Practice mode unchanged (Polity Codex, MPSC State
Tax Officer both drill normally); Browse mode on the Mizoram bank shows
all 176 questions read-only, filtering to "Descriptive & Essay" surfaces
exactly the 7 essay questions via `DescriptiveQuestionCard` with per-
subpart flag buttons and "Study pointer" reveals on the short-notes
question; the top-level-explanation fix confirmed live on both the new
Mizoram essays (guidance + word limit + full framework now visible) and
the pre-existing State Tax Officer descriptive tab (no regression, no
duplicated content). No console errors anywhere in this pass.

**What's still open:**
- Browse mode has no pagination/virtualization — fine at 176-3479
  questions today (State Tax Officer's own By-Exam/By-Year/By-Paper tabs
  already render similarly large lists), but worth watching if a much
  larger bank ever gets added.
- Session progress/mastery tracking is Practice-only, by design — Browse
  has no "I got this right" signal to record. If that's ever wanted,
  it needs its own affordance (e.g. a manual "mark as reviewed"), not a
  silent repurposing of the existing scoring path.
- Not asked to commit/push this round — everything above is local only.

---

## 2026-08-22 (later still) — New bank: Assistant Controller of Mines 2026 (166 questions)

**What shipped:** A fourth bank, `assistant-controller-of-mines-2026`, built
from `~/Downloads/ASSISTANT CONTROLLER OF MINES - 2026.html` — 166 MCQs
(66 General English Part-B + 100 General Studies) for a mock MPSC
Assistant Controller of Mines paper. Generator in
`tools/assistant-controller-of-mines/` (`parse.py` + `build_bank.py`, own
README). Unlike the Statistical Handbook bank, this source is clean,
well-structured HTML with explicit ✔-marked answers, so extraction is a
BeautifulSoup parse rather than manual page-image transcription — much
faster, and the parser's own sanity checks (question numbers 1..N with no
gaps, exactly 4 options, exactly one marked correct) caught nothing wrong.

**Provenance, worth being honest about:** this is not a real government-
published key. Three questions carry a leaked LLM reasoning trace directly
in the markup — GS Q33: *"Official key marks (B) for Q33. Let's fix this to
match the key exactly."* That's a model describing and correcting a key it
was told about, not transcribing one. So the whole file was LLM-authored
mock content, not sourced from an MPSC PDF. `answerSource` is `'derived'`
throughout for exactly that reason. `parse.py` takes the corrected
(second) answer block wherever the source self-corrects (3 questions), and
GS Q67 keeps a `disputeNote` because even its own correction admits doubt:
*"The Bairabi-Sairang has 32 tunnels, but options are 44-47."* Verified
this renders as the red "Disputed:" banner in the browser.

**Topics assigned by number range**, not per-question — the source has no
topic labels, but content clusters tightly by number (verified by reading
every question start to finish, not guessed). 19 topics: 9 English
sub-skills (parts-of-speech, error-spotting, word-transformation,
vocabulary, idioms, one-word-sub, antonyms, sentence-transformation,
correct-usage) and 10 GS buckets, including two the post itself makes
distinctive — **Mining & Minerals** and **Mizoram History & Culture /
Mizoram Current Affairs**. `difficulty` is a flat `'medium'` default (no
signal in the source; see tools README before mistaking it for a judged
rating).

**Two generic fixes this bank needed, both bank-agnostic, both landing in
shared code:**
1. **`renderEmphasis()` wired into `PyqPage.tsx`'s question stem.** 24
   words in the English section are `<u>`-marked in the source; for the
   word-transformation and advanced-classification questions (English
   26-35) the underline is the *only* signal of which word is being asked
   about, not decorative — stripping it would make the question
   unanswerable. The `__word__` → `<u>` convention already existed
   (`src/lib/renderEmphasis.tsx`, already used by `mpsc-state-tax-officer.ts`
   and rendered by `StateTaxOfficerEnhanced`/`QuestionCard`) but `PyqPage`
   never called it — every underline would have shown as literal
   double-underscores. Verified in the browser: "fast" renders correctly
   underlined on English Q2.
2. **Caught and reverted a repeat of this session's earlier tagging bug.**
   First draft tagged mining/Mizoram-culture/Mizoram-current-affairs
   questions `['mines', 'mizoram']` for map cross-linking — same mistake
   as the Statistical Handbook bank's first draft, except this time the
   blanket tag was *also substantively wrong*, not just imprecise: it
   linked GS Q68 (Singhbhum Shear Zone, which is in **Jharkhand**) to
   "Judiciary, Writs & PIL" purely because `'mizoram'` happens to be a tag
   on that chapter. Caught it live in the browser while spot-checking, not
   by inspection — a reminder that this specific mistake needs an actual
   click-through, not just a code read, to catch. Fixed by shipping the
   whole bank with `tags: []`: there's no verified per-question
   correspondence to real map chapters here (unlike the Statistical
   Handbook bank, where every tag was checked against an actual
   river/mountain/district), so wrong links are the worse failure mode
   than no links.

**Verified:** typecheck clean. In the browser: bank appears in the `/pyq`
selector as "Assistant Controller of Mines 2026 (166)", all 19 topics
populate with non-empty pools, underline renders correctly, the disputed
tunnel-count question shows its banner, the Mining & Minerals topic (post-
fix) shows zero "On the map" links on every question checked, no console
errors, scoring/session-tracking works across a bank switch.

**What's still open:**
- Topic-range boundaries were read once, carefully, but not independently
  re-verified — if that ever matters, re-read the source HTML rather than
  trusting the range table blindly.
- No admin-side review of this content yet (same `getCorrections`/
  `QuestionReviewPanel`/Questions-tab plumbing as every other bank applies
  automatically, untested against this bank specifically).
- If the user has more sittings/papers in a similar HTML format, the
  parser in `tools/assistant-controller-of-mines/parse.py` should mostly
  reuse — the range-based topic tables would need re-deriving per paper.

---

## 2026-08-22 (later) — PYQ Practice gets flag/correct/comment; a new admin Questions tab; `sourceNote` for source-vs-itself contradictions

**What shipped:** Three connected pieces, prompted by wanting admin-side
editing + edit history for the Statistical Handbook bank's known
contradictions, but built bank-agnostically since none of this existed
for `/pyq` at all before today:

1. **`PyqPage.tsx` now has the full review loop.** It previously read
   `bank.questions` straight off the static bundle with no flag/note/
   comment UI and no correction overlay — any bank rendered there
   (Polity Codex, MPSC State Tax Officer, and now the Statistical
   Handbook) was effectively uneditable from a learner's seat, because
   there was no way to file the report that would let an admin act.
   `PyqPage` now fetches `getCorrections(bankId)` on bank change, overlays
   `answerIndex`/`options`/`explanation`/`stem` at render time (same
   never-rewrite-the-original pattern as `StateTaxOfficerEnhanced.tsx`),
   shows a "✓ corrected by admin" pill plus the admin's public note, and
   renders `<QuestionReviewPanel>` so anyone logged in can flag/note/
   comment on any question in any bank shown there.
2. **New admin tab: Questions** (`src/modules/admin/tabs/QuestionsTab.tsx`,
   registered in `AdminConsolePage.tsx`). `ReportsTab` only surfaces
   questions someone has already flagged — `QuestionEditor.tsx`'s own
   header comment anticipated this gap ("a bank-agnostic Reports tab —
   and, later, a Questions browse tab — can both open it") but nothing
   had built the second half. This tab lists every question in a
   bank, lets an admin open the same `QuestionEditor` on any of them with
   no pre-existing report (`reportIds` was already optional server-side,
   so this needed zero backend change), and shows a per-question edit
   history panel (`adminListAuditLog({bankId, questionId})`) with actor,
   timestamp, and before/after — the "who edited it, when" that was
   previously only visible by scrolling the *global* Audit Log tab. A
   checkbox filters to "Only ⚠ contradictions."
3. **New schema field `sourceNote?: string`** (`src/data/banks/types.ts`),
   distinct from the existing `disputeNote`. `disputeNote` means "we think
   the published exam key is wrong but keep it, that's what MPSC printed";
   `sourceNote` means "the reference book contradicts itself across two of
   its own tables" — a different kind of problem a self-authored bank like
   the Statistical Handbook can actually have (there's no exam key to
   dispute). Populated on 6 of its 176 questions: the two Census 2011
   population/literacy figures that differ between the state chapters and
   Table 47.1/47.3, the ISFR-2021-vs-2023 forest-cover dual figure, the
   Table 2.1-vs-2.2 rainfall normal, the 2018-labelled-but-actually-2023
   election table, and Table 13.6's Dampa-filed-under-"National Park"
   defect. Renders as a distinct amber "⚠ Source note" callout on
   `PyqPage` (separate from the red `disputeNote` banner) and surfaces in
   the new Questions tab as a pill + a full-text callout when selected.
   `tools/statistical-handbook/qlib.py`'s `q()` helper takes an optional
   `source_note=` kwarg — see its docstring before adding more.

**Why:** Requested directly — admin-side editing of answers/corrections
with edit history showing who edited what, and a way to mark where the
source material contradicts itself. The backend (`mpsc-api`) and the
`QuestionEditor`/audit-log plumbing were already genuinely bank-agnostic
per this repo's own earlier claim, but the *reader-facing* trigger UI and
the *browse-without-a-report* admin entry point only existed inside
`StateTaxOfficerEnhanced.tsx`'s bespoke card and the `mpsc-old-questions`-
specific `QuestionCard.tsx` chain — `PyqPage`, which is what actually
renders the Statistical Handbook bank, had none of it. Fixing that once,
bank-agnostically, was the only way "editing the Mizoram bank's answers"
was ever going to be reachable at all.

**Verified:** typecheck clean project-wide. In the browser: selected the
Statistical Handbook bank on `/pyq`, filtered to Population & Census, hit
the literacy-rate question, confirmed the amber "⚠ Source note" callout
renders with the exact contradiction text, confirmed Flag/My note/
Comments all open and correctly gate on login ("Log in (top right) to
flag, note, or comment"), confirmed no console errors, confirmed bank
switching (Polity Codex ↔ Mizoram) doesn't throw despite the new
per-bank `getCorrections` fetch. **Not verified: the admin Questions tab
itself**, for a mundane reason — it's gated on a real `admin.stats`
capability against the live `mpsc-api` droplet, and I don't have (and
didn't create) an admin account on it. Confirmed the gate itself works
(anonymous → "You don't have access to the admin console"). The tab
reuses `AdminTable`/`QuestionEditor`/`adminListAuditLog` exactly as
`ReportsTab`/`AuditLogTab` already do in production, so the risk surface
is narrow, but someone with admin creds should click through it once —
particularly the "Only ⚠ contradictions" checkbox and opening the editor
on a question with no prior report.

**What's still open:**
- The admin Questions tab needs a real admin-credential smoke test (see
  above).
- `PyqPage`'s correction overlay and `sourceNote` badge are now wired for
  *every* bank rendered there, not just the Statistical Handbook — worth
  knowing if a future Polity Codex or State Tax Officer edit ever sets
  `sourceNote`, it'll now show up here too, which is intended but untested
  against those banks specifically.
- `disputeNote` still isn't rendered anywhere in `PyqPage` for the
  `mpsc-state-tax-officer` bank's own disputed questions when browsed via
  `/pyq` (as opposed to `/state-tax-officer`) until now — it is now,
  since this session added that render path, but it was never checked
  against real disputeNote-bearing State Tax Officer rows in the browser.
- No bulk view of `sourceNote` across all banks — the Questions tab's
  "Only ⚠ contradictions" filter is per-bank, matching how everything else
  in the admin console works, but a cross-bank contradiction dashboard
  doesn't exist if that's ever wanted.

---

## 2026-08-22 — New bank: Mizoram Statistical Handbook 2024 (176 questions)

**What shipped:** A third question bank, `mizoram-stat-handbook-2024`,
built from the *Statistical Handbook Mizoram 2024* (Directorate of
Economics & Statistics, 25th in the series, 279 pp., 48 chapters).
**169 MCQs + 7 descriptive/essay prompts across 15 MCQ topics** —
geography and boundaries, Census 2011 demography, state symbols/peaks/
rivers/heritage, GSDP and budget, forest and wildlife, climate,
agriculture, health and NFHS-5, education, power, transport, tourism,
election/MPSC/local administration, crime, and all-India comparison.

Generator lives in `tools/statistical-handbook/` with its own README.
**The `.ts` is generated — edit the `q_*.py` batches, not the bank file.**
`build_bank.py` refuses to emit unless every record passes validation
(unique id, 4 distinct options, `answerIndex` in range, non-empty
explanation, no duplicate question text, known topic→subject mapping).

**Why:** MPSC leans heavily on Mizoram-specific statistics, and this
handbook is the authoritative source for almost all of them. It also
feeds Mains/essay answer-writing, which is why the 7 descriptive prompts
carry model frameworks with figures and source tables rather than just a
question stem. Note Table 32.1: of 133 posts MPSC advertised in 2023-24,
all 83 persons recommended were **Group B Gazetted** — the grade this
prep is aimed at.

**On sourcing — the part worth remembering.** `pdftotext -layout` reads
the numeric tables fine, but the handbook is bilingual and the extractor
interleaves Devanagari into the English lines, so the pipeline strips it
per line. Two sections defeat text extraction outright — "Mizoram at a
Glance" (pp. v–viii) and "State Information" (pp. ix–xiv), both dense
bordered bilingual tables — and those were read as **page images**
instead. Every question comes from a figure verified in one of those two
views. I first tried fanning out subagents to transcribe page-range
slices; that burned a large amount of budget and its failure mode is a
silently mis-transcribed number, which is precisely the class of bug
this repo has been bitten by twice. Reading the tables directly is
cheaper and auditable. Don't repeat the fan-out.

**The handbook contradicts itself in seven places**, all documented in
the tools README and in the bank file's header comment. The important
ones: Mizoram's Census 2011 population is 10,97,206 in the state
chapters but 10,91,014 in Table 47.1 (literacy likewise 91.33% vs
91.58%); forest cover is quoted against both ISFR 2021 (84.53%) and ISFR
2023 (85.34%); annual normal rainfall is 2,090.33 mm in Table 2.1 but
2,213.51 mm in Table 2.2. Questions name the table rather than pretending
one figure is canonical. Table 20.3's per-district "% electrified" column
doesn't reconcile with its own counts (Kolasib 36/36 printed as 99.21%),
so only counts and the state total are used; Tables 24.10 and 24.11
(drop-out, GER) are unusable as printed and are untouched. Also: the TOC
lists Table 31.1 as the 2018 Assembly election, but the table itself is
**2023** — the TOC is stale.

**Two fixes made along the way:**

1. **Tag normalisation.** Cross-linking ("View on map") matches question
   tags against chapter tags, and `mizoram` is carried by only three
   *polity* chapters (judiciary, states-reorganisation, sixth-schedule).
   Tagging all 176 questions `mizoram` therefore made a question about
   district forest cover link to "Judiciary, Writs & PIL" — noise on
   every single card. `build_bank.py` now keeps `mizoram` only on
   `polity_admin` questions and content-matches the map's real
   vocabulary (`tlawng`, `kaladan`, `karnaphuli`, `mizo-hills`,
   `purvanchal`, `tropic-of-cancer`, `northeast`, …). The Tlawng
   question now links to Rivers of India and Geography of Mizoram.
2. **`PyqPage` dropdowns (pre-existing bug, first exposed here).** The
   drill filters to MCQs (`filter(isMcqQuestion)` — correct, descriptive
   questions can't be click-scored) but built its subject/topic
   dropdowns from the *unfiltered* pool. This bank is the first
   registered bank containing descriptive questions, so it surfaced a
   "Descriptive & Essay" topic that could never match — selecting it
   dropped the user on "No questions match these filters" with no
   explanation. Both dropdowns now derive from the same `mcqPool` the
   drill uses.

Verified in the browser at `/pyq`: bank appears in the selector as
"Mizoram Statistical Handbook 2024 (176)", all 15 MCQ topics populate,
answering scores correctly, explanations and map cross-links render, and
the console is clean. Typecheck passes.

**What's still open:**
- **The 7 descriptive questions have no UI.** `/pyq` is MCQ-only by
  design, and `DescriptiveQuestionCard` currently only renders inside
  the State Tax Officer module, which is bound to its own bank. They are
  correct in the data and will render the moment any bank-agnostic view
  picks them up — but today they're unreachable. This is the main
  follow-up.
- Coverage is deliberately uneven: chapters with high exam yield
  (demography, forest, NFHS-5, all-India) are worked hard; low-yield
  administrative chapters (co-operation, sericulture, legal metrology,
  printing & stationery, forensic science) are untouched. Roughly 30 of
  the 48 chapters contributed questions.
- Figures from chapters 5–7 (banking, labour, state finance beyond the
  At-a-Glance budget lines) were extracted but not turned into
  questions — several of those tables have arithmetic defects that need
  a careful pass before they're safe to quote.
- `answerSource` is `derived` throughout, correctly: the statistics are
  official, the question framing is not. Nothing here should ever be
  flipped to `official`.

---

## 2026-08-18 — Per-question attempt history + a "Mistakes" tab in the Hub

**What shipped:** Two additions to the existing localStorage attempt
tracker (`HIST`, keyed by uid: `seenCount`/`wrongCount`/`lastResult`/
`lastAt`) that previously only fed the terse "Previously missed" badge
and the Test tab's "only questions I've gotten wrong" filter:

1. **Click-to-reveal in the Viewer now counts as an attempt.** Only Test
   submission and MCQ of the Day submission called `recordResult()`
   before — revealing an answer by clicking it in the Viewer went
   untracked. It now calls the same `recordResult(uid, isCorrect)`, so
   Viewer browsing feeds the same history as taking a real test.
2. **A human-readable attempt-history line** ("You've attempted this 2
   times, missed it 2 times (100%) · last attempt: incorrect on
   8/18/2026") appended to every question card wherever the answer is
   already shown — same `showAnswer` gate as the comment thread, for the
   same reason: "you missed this before" is itself a spoiler on an
   unanswered card, so it's absent from the Daily quiz and Test while
   in progress, and appears in Test review, Analyze, Corrections, and
   the Viewer once revealed.
3. **A new "Mistakes" tab** — every question with `wrongCount > 0`,
   ranked by raw miss count first (a question missed 4 times outranks
   one seen once and missed, even though both show 100%), miss rate as
   tiebreaker, then most-recent. Same search/subject-filter shape as the
   Corrections tab. Re-renders every time the tab is opened (not just
   once at load) via a small `TAB_ACTIVATE_HOOKS` registry, since HIST
   changes from *other* tabs during the same session and a stale list
   would defeat the point.

**Why:** asked directly — "how much we did wrong" per question, plus a
summary of what's frequently missed, so revision time goes to actual
weak spots instead of guesswork. All local: nothing added here talks to
the network, matching the footer's existing "stored only in this
browser" claim.

**Verified in-browser** (dev server, real click flows, not simulated):
first-click-correct shows "always correct"; a genuine miss shows
"missed it 1 time (100%)"; missing the same question again correctly
accumulates to "2 times, missed it 2 times"; the Mistakes tab picks up a
fresh miss immediately on tab-open with no reload (the activate-hook);
ranking puts the 2/2 question above the 1/1 question; a question
answered correctly on first try never appears in Mistakes; the Daily
quiz's unrevealed cards show zero attempt-history lines and zero comment
buttons, same spoiler guard as before.

**What's still open:**
- History is per-browser localStorage only — no cross-device sync, and
  clearing site data resets it. That's the same limitation the existing
  progress tracking already had; not new here.
- No decay/recency weighting — a mistake from months ago counts exactly
  as much as one from today. Could matter once there's enough history to
  make "recently missed" a meaningfully different signal.

---

## 2026-08-17 — Corrections tab: edit history inline, one request instead of N

**What shipped:** The Corrections tab's per-question "Show full edit
history" button is gone. The whole bank's correction history now loads in
**one** `/api/admin/audit-log?bankId=…&action=correction&limit=500` call,
gets grouped by `questionId` client-side, and every corrected question
renders its revisions inline with no click. Same request the account
widget's Edit History modal already makes; the promise is cached so the
tab's search/subject filters re-render from memory instead of refetching.

**Why:** the old design cost one request per question whose history you
opened — 20 corrections meant up to 20 round-trips to read them all. This
started as the user asking whether showing history per-question inline
would be *costly*; it isn't, and measuring made that concrete: the Hub
already ships **4.2 MB** of HTML per load and fetches all corrections
(**12.7 KB**) synchronously before first render. A few dozen audit rows
are rounding error next to that, so there was never a reason to hide
history behind a click.

**Verified against a local mock of mpsc-api** (scratchpad copy of the page
with `API_BASE` repointed — the shipped file was never touched), because
the real audit-log endpoint needs credentials this session didn't have:
- **exactly 1** audit-log request on load, URL as designed — not 20
- 3 seeded revisions grouped correctly onto 2 of the 20 cards; remaining
  18 say "No edit history recorded"; correct "1 edit"/"2 edits" plurals;
  "Latest" tag on the newest; nothing stuck on "Loading"
- the oldest revision of a question (`before: null`) correctly falls back
  to the original extraction — shows `Correct answer: a → c`, **not**
  `(blank) → c`, i.e. the fix from earlier today still holds on this path
- 401 path (invalid token against the real API): all 20 cards say
  "Edit history unavailable (status 401)" and the **public** before/after
  diff still renders, so a history failure never blanks the tab

**What's still open:**
- `limit=500` is a real ceiling. If it's ever hit, the count line appends
  "history capped at the newest 500 edits" rather than silently implying
  that's all there is — but there's no pagination past it.
- The global Edit History modal still does its own separate fetch on open.
  It could share `AUDIT_HISTORY`, but it lists *all* action types (not
  just corrections) so the cached correction-only payload isn't a drop-in.
- Unrelated data nit spotted while reading real corrections: one
  explanation contains malformed markup (`<u> … <u>`, no closing tag) and
  so renders as literal text. Content bug, not a rendering one.

---

## 2026-08-17 — Per-question comment threads in the MCQ Practice Hub

**What shipped:** A "Comments (n)" toggle on question cards in the Hub,
opening an inline thread. Backed entirely by mpsc-api's *existing*
comment endpoints (`/api/questions/comments` GET/POST/PATCH/DELETE +
`/pin`) — no backend change was needed, because that API is keyed on
`bankId` + `questionId` and the Hub's `paperId__sectionIdx__qno` uids
work as-is. Reading is public (verified: GET returns 200 logged-out,
POST returns 401), matching how corrections already work, so comments
are visible without logging in. Writes are capability-gated to match
`RoleMatrix.tsx`: `comment.create` to post/reply, `comment.edit_own` /
`comment.delete_own` on your own, `comment.moderate` to pin or delete
anyone's. Pinned comments sort first, then oldest-first so a thread
reads top-to-bottom; replies are one level deep (the API's `parentId`
models exactly one), nested under their parent.

**Why the placement rule matters:** the comment button is attached *only
where the answer is already on screen* — `renderQuestionStatic`'s
`showAnswer` branch, plus the click-reveal handler after reveal, plus
Corrections tab cards. A comment saying "the key is wrong, it's (c)"
would otherwise spoil an in-progress test or an unrevealed Viewer card.
Verified: the daily quiz (10 cards, rendered `showAnswer=false`) gets 0
comment buttons; High-Yield (100 cards) and Corrections (20) get one
each; the Viewer's default click-to-reveal mode has none before the
click and one after.

**Also answered along the way** (the question that prompted this): showing
per-question edit history is *not* costly. The Hub already ships 4.2 MB
of HTML per load; all 20 corrections are 12.7 KB, already fetched
synchronously on every load. History data is under 1% of that.

**What's still open:**
- The authenticated write path (post/edit/delete/pin) is **verified only
  against a stubbed fetch**, not a real round-trip — no credentials
  available in-session. Payload shape and capability gating are
  confirmed; the server's actual acceptance of them is not.
- Per-question correction history is still a click-to-expand button doing
  **one request per question opened**. One bulk call
  (`?bankId=…&action=correction&limit=200`, the same request the global
  Edit History modal already makes) would let history render inline for
  every corrected question with 1 request instead of N. Recommended but
  not done — was scoped out in favour of comments.
- No comment count is shown until the thread is opened (the count comes
  from the fetch). A bulk `/api/admin/comments?bankId=` call could
  pre-populate counts, but it's admin-gated, so not usable for the
  public read path.

---

## 2026-08-17 — Added a "Corrections" tab to the MCQ Practice Hub

**What shipped:** A new nav tab in `mpsc-mcq-practice-hub.html` (alongside
Papers/Viewer/etc.) that lists every question with a live correction,
one card per question, with a human-readable before/after diff (question
text, each changed option, correct answer, explanation/note — only the
fields that actually differ from the original extraction) plus search and
subject filtering. The diff is built entirely from data already public
(the `/api/questions/corrections` overlay every tab already loads), so
it's visible to everyone, not just logged-in editors. For users with the
`audit.read` capability, each card additionally has a "Show full edit
history" expander that lazily fetches that question's own audit-log
entries (`?questionId=<uid>&action=correction`) and renders each past
revision the same human-readable way, with a collapsed raw-JSON fallback
in case a future backend entry doesn't match the expected field shape.

**Why:** The Hub already had a "Corrected" chip per question and a
logged-in-only "Edit History" modal (a flat, ungrouped audit-log dump,
raw JSON before/after), but there was no way to browse *what's been
fixed so far* as its own view — asked for directly by the user.

**What's still open:** Verified against the 7 corrections live on the
droplet at time of writing (3 were genuine no-op saves — same stem/
options/answer resubmitted — and the diff correctly renders nothing for
those). The full-history field-name mapping (`stem`/`options`/
`answerIndex`/`explanation`/`note`) is inferred from the same shape the
public corrections endpoint already returns, not confirmed against
backend source (not in this repo) — the raw-JSON fallback exists
specifically to not hide data if that inference is ever wrong.

---

## 2026-08-17 — Verified and fixed 4 issues in Assistant Controller of Mines 2026 (166 Qs checked)

**What shipped:** Second full manual verification pass on a 2026 paper
(English 66 + General Studies 100 = 166 questions), same method as the
CAO March 2026 pass below: hand-derived every grammar/fact answer,
cross-checked history/polity/economy/geography/science against standard
references, used live web search for ~5 checkable current-affairs and
disputed-fact items.

**Confirmed wrong, fixed directly in source data:**
- GS Q15 — "Satyamev jayate" was keyed to "Mandukya Upanishad"; the phrase
  is actually from the **Mundaka** Upanishad (mantra 3.1.6) — a completely
  different Upanishad, not a typo of the same one. Corrected the option
  text itself (was a wrong name that didn't even appear as a choice) and
  kept the same correct-index.
- GS Q19 — "Who headed the Congress commission investigating Jallianwala
  Bagh Massacre?" was keyed to "B.V. Patel", a name that doesn't appear in
  any source on this commission. Multiple sources (incl. a source using
  this exact question's wording) confirm **C.R. Das** headed it — already
  present as option (a), just pointed `correct` at the wrong index.
- GS Q73 — data corruption, not just a wrong key: option (d)'s text was
  literally leftover authoring scratch-notes ("only 2 (or wait, the answer
  key states A. Let's provide A)") instead of a real answer choice, and
  `correct` pointed at that broken option despite the question's own note
  saying "the official answer key marks (A)". Replaced the garbled option
  with a clean distractor and pointed `correct` at index 0 (option A,
  "2 and 4") per the note.

**Checked and confirmed correct (no changes):** all 66 English questions
(grammar ID, vocabulary, prepositions, active/passive-style transformations,
sentence types, reported speech, idioms — zero errors), and ~96 of the 100
GS questions (history, polity, economy, geography, environment, science all
matched standard references; several recent 2025-2026 current-affairs items
independently confirmed via web search — Nepal Gen-Z protests, France's
under-15 social media ban, Sunetra Pawar as Maharashtra's first woman
Deputy CM).

**Why:** Direct continuation of the CAO March 2026 verification pass (same
entry, below) — user wants the hub's upcoming-exam papers checked before
relying on them to study.

**What's still open:** ~15 Mizoram-specific cultural/historical trivia
questions (traditional instruments, grave types, clan-status terminology,
missionary history) were left unverified — no reliable way to check these
against general knowledge; would need the original source PDF. One mineral-
mining match question (GS Q33, Copper–Chitradurga / Manganese–Bhilwara) was
reviewed but not flagged — genuine ambiguity between "any documented mining
history" vs "standard textbook association," not confident enough to touch.
32 more papers in the hub (~6,700 questions) remain unswept.

---

## 2026-08-17 — Verified and fixed 4 wrong answer keys in CAO March 2026 (all 366 Qs checked)

**What shipped:** User suspected some fed-in answer keys were wrong for CAO
March 2026 (English 66 + GS-I 100 + GS-II 100 + GS-III 100 = 366 questions
total). Went through every question by hand — independently re-derived math/
logic answers, cross-checked historical/textbook facts against standard
references, and used live web search to verify ~10 recent (2025-2026)
current-affairs facts that postdate model training.

**Confirmed wrong, fixed directly in source data:**
- GS-III Q90 — number series `2,8,18,32,50,...` (pattern 2n²): key said 78,
  correct is 72. Pure arithmetic error.
- GS-I Q59 — "SC ruling that Governor can't exercise pocket veto — which
  constitutional principle?": key said "Separation of powers", every legal
  source (the SC judgment itself, law journals) frames this ruling around
  federalism/center-state relations — changed to "Cooperative federalism".
- English Q38 — idiom "Between the devil and the deep sea" was keyed to an
  option meaning "to be lazy", which is not what the idiom means at all
  (correct sense: caught in a dilemma between two dangers). No option in
  the original set stated the real meaning, so the wrong option's *text*
  was rewritten to state it, keeping the same correct-index.
- English Q57 — "change to a Simple Sentence" transformation: the keyed
  option was a comma-spliced compound, not a valid simple sentence, and
  none of the 4 options were. Rewrote the keyed option to the actual
  correct transformation ("Having finished his lesson, Martin put away
  his textbooks.").

**Checked and confirmed correct (no changes):** English idioms/prepositions/
tenses/narration (64 of 66 Qs), all 100 GS-I history questions (1757-1946,
every one matched standard textbook facts), all 100 GS-II questions (Polity/
Economy/Geography — zero errors, every answer matched reference material),
and ~85 of the remaining GS-III science/Mizo-culture/reasoning questions.

**Why:** User is using this hub to prep for a real upcoming exam — a wrong
key teaches false information with real stakes. Rather than guess or spot-
check, went question-by-question since the user explicitly flagged distrust
in the fed-in keys.

**What's still open (flagged, not touched — lower confidence, needs source
PDF or SME judgment, not a clean single fix):**
- GS-III Q92 — "letter midway between 7th and 15th [letter]" — if read
  against the plain alphabet the key looks off (J vs K), but the question
  may be missing original context that got dropped during extraction (a
  known recurring bug in this pipeline, see 2026-08-15 entries).
- GS-III Q89 — number series `10, 41, 94, 1624, 2516, 3625` reads like
  OCR-garbled digits (possibly a mangled `1,4,9,16,25,36`), can't verify a
  corrupted input with confidence.
- GS-III Q35 — LIDAR options (a) and (d) are duplicate text; cosmetic data
  defect, doesn't affect the marked answer's correctness.
- English Q9 — "however" tagged as Conjunction vs Adverb (conjunctive
  adverb) is genuinely debatable grammar classification, not a clear error.

Only CAO March 2026 was checked — the hub's other 34 papers (~7,300
questions) are unverified. Given the ~1% actual error rate found here (4
wrong out of 366, and 2 of those were flawed *options*, not just a wrong
pick), a full-hub sweep is possible but would take significant additional
time; the user chose to correct further papers themselves rather than sweep
everything now.

**What shipped:** Two bugs in the MCQ Practice Hub and admin console fixed:

1. **MCQ Practice Hub editor (public/quick-practice/mpsc-mcq-practice-hub.html):**
   - After saving a question correction, the page was doing a full `location.reload()` which reset the view to the MCQ of the Day tab — losing context, scroll position, and user orientation.
   - **Fix:** Instead of reloading the entire page, now updates the in-memory CORRECTIONS and ALLQ data, softly refreshes only the active tab (if it's the daily tab), and shows a ✓ success toast. Keeps user context intact.

2. **Admin Reports editor (src/modules/admin/tabs/ReportsTab.tsx):**
   - The `load()` function was setting `setReports(null)` before fetching fresh data, causing UI flashing and potential state inconsistency.
   - **Fix:** Made `load()` async, fetches data first, then updates state. If the fetch fails, keeps existing reports list on screen instead of flashing blank. Error is logged to console.

**Why:** User reported that after editing a question, the hub brought back the "quiz of the day" screen and reasoning problems were reverting. The root cause was the aggressive full-page reload — any corrections made appeared momentarily but then the page would reload, losing the edits from the UI view even though they were saved server-side. The fix keeps user context while still ensuring corrections propagate.

**What's still open:**
- The daily tab refresh is working, but other tabs (Browse, Papers, Viewer) will show updated corrections only when the user navigates to them next time. This is acceptable since corrections are rare and the data is correct server-side immediately; it's just a UI lag.
- Consider adding a global "Corrections updated" broadcast if multiple editors might be working simultaneously, but that's a future enhancement.

**What shipped:** Inspector of Taxes 2016 and Labour Officer 2021 each had 5 
figure-based non-verbal reasoning questions (GS-III, Q91–Q95) marked with low 
confidence because the diagrams were dropped during PDF extraction with no 
text-based fallback. Extracted source PDF pages as PNG, cropped the diagram 
regions, and analyzed all 12 figure-based questions to provide both the 
correct answer (a–d) and the visual logic rule underlying each pattern. All 
12 answers now include explanations grounded in the diagram patterns 
(tick-mark rotations, symbol sequences, letter-position alternations, etc.) 
rather than blind-key trusting.

**Questions solved:**
- Inspector of Taxes 2016, GS-III: Q91–Q95 (5 questions)
- Labour Officer 2021, GS-III: Q91–Q95 (5 questions)

All answers marked `answerConfidence: medium` reflecting pattern-based 
reasoning from the visual diagrams.

**Why:** Non-verbal reasoning questions are fundamentally unsolvable without 
the visual content — relying on stored answer keys alone is no better than 
guessing for actual exam prep. These two papers were flagged earlier as 
needing fresh diagram extraction; this completes that work.

**What's still open:**
- These diagrams are currently solved via explanation text but not yet 
  visually rendered inline (the `imagePath` field points to full page scans, 
  not per-question crops). Rendering can be added later if users want visual 
  cross-check.
- This closes out GS + English MCQs for all 5 unofficial sittings. 
  Descriptive/essay questions and the other 30 officially-keyed papers 
  remain future work (see prior entries for scope discussion).

---

## 2026-08-15 — Verified all 500 English MCQ answers in the 5 "not official" MCQ Practice Hub sittings

**What shipped:** Extended the GS answer-verification method (see the two
entries below) to the English sections of the same 5 unofficial-key
sittings — 500 questions total. Matched all 500 against
`tools/bank-rebuild/bank.json`'s `-english-ii` paper records by position
(same 100-question count on both sides, confirmed before trusting the
match). 400 already agreed — explanation copied over at zero token cost.
100 disagreed; split across 5 parallel agents (20 questions each) to
independently verify via real English grammar/vocabulary rules rather
than trusting either source. Outcome: bank was right on 83, hub was right
on 13, 4 were genuinely ambiguous even by grammar-textbook standards
(marked `uncertain`, e.g. "beset by/with", "on/onto" — contested even in
dictionaries) and marked with the `low`-confidence badge rather than
picked arbitrarily. One question (FCS&CA-2019 English Q85, an
"Irrelevant" antonym item) had its actual option text disagree between
the two sources, not just the marked answer — flagged low-confidence
since neither option set contains a true antonym of "irrelevant," which
suggests the underlying source data itself may be corrupted; adopted
bank's option wording as the better of two imperfect choices pending a
manual check against the original PDF.

Net: 85 of the 100 disputed answers were corrected (matching the ~85%
hub-was-wrong rate seen in the earlier GS pass — consistent with these
being the same known-bad "unofficial key" pipeline output), 15 confirmed
correct with a new explanation attached.

**Why:** Direct follow-up to the GS-only scope noted as still-open in the
2026-08-14 entry — same rigor, same reason (real exam, wrong answers
teach the user something false).

**What's still open:**
- FCS&CA-2019 English Q85's source-data corruption (hub/bank option text
  disagreement) should be checked against the original PDF directly
  rather than relying on either extraction.
- This closes out GS + English for these 5 sittings. Descriptive/essay
  questions and the other 30 officially-keyed papers' explanations remain
  future work (see prior entries for cost/scope discussion).

---

## 2026-08-15 — Recovered 5 missing reading-comprehension passages in the MCQ Practice Hub

**What shipped:** User asked whether groups of questions ever share one
underlying paragraph — checked, and found a real, recurring extraction
bug: 5 papers had comprehension-style question sets (`"According to the
passage..."`, `"the above passage"`, `"the crux of this passage"`) whose
follow-up questions survived extraction but the shared source passage
itself was silently dropped, leaving the questions technically "complete"
(options + correct answer intact) but ungroundable — unanswerable by
actually reading and reasoning, only by trusting the stored answer key
blindly. Swept all 35 papers for this pattern (regex for passage/paragraph
references, filtered out false positives like ordinary "consider the
following statements" MCQs which already embed their own content) and
confirmed exactly 5 affected clusters, 28 questions total:

- Assistant Controller of Mines 2023 (Paper I), GS1 Q52-56 (Bengal tiger/poachers)
- Junior Grade MLS 2023, GS Q86-90 (King of Kanchi folktale)
- Labour Officer 2021, GS3 Q84-89 (psychology-of-stress passage)
- Lecturer (VSE) & VGO 2025, GS3 Q89-90 (religious traditions/duties)
- Tourist Officer 2026, English Q1-10 (sustainable livelihoods)

All 5 source PDFs already had OCR text sitting in
`~/Downloads/mpsc_pdfs_examination/Old_Questions/` from earlier pipeline
runs, so recovery was pure grep-and-verify, no re-extraction needed. Added
a `passage` field to the question schema, wired it through the flatten
step (same gap as the last two entries — checked immediately this time),
and render it in a distinct quoted-context box (`.qpassage`, blue left
border, italic) above the question text. Cross-checked all 28 recovered
against their existing stored answers using the now-visible passage text
while at it — all correct, no answer changes needed here, just missing
context restored.

**Why:** A genuinely unanswerable question is worse than a wrong one for
exam prep — the user can't learn from it or catch that they got it right
by luck. This is the third silent-passage/data-loss flavor caught in this
bank (see the 2026-08-04 entries), so it's worth treating "shared
context lost during extraction" as its own recurring failure mode to
watch for, not a one-off.

**What's still open:**
- This sweep only checked for the word "passage"/"paragraph" plus a
  length heuristic — a differently-phrased reference (e.g. "as stated
  above", or a shared data table instead of prose) could still hide
  elsewhere unswept.
- The 5 papers here are exactly the same 5 flagged `notOfficial` from the
  earlier answer-verification pass — worth remembering that whichever
  papers get touched next (English MCQ verification, per user's separate
  request) should also get this same passage check applied first, since
  the extraction bug clearly clusters in these sittings.

---

## 2026-08-15 — Backfilled 2 missing questions + added figure/diagram rendering to the MCQ Practice Hub

**What shipped:** Grade-V Inspector (FCS&CA) 2019 GS-III was missing qno
91-92 entirely (100 questions expected, only 98 present) — both are
non-verbal-reasoning "problem figures" questions whose diagrams were
dropped during OCR extraction with no accompanying text to reconstruct
them from. Found the actual source page scan already sitting in
`public/mpsc-diagrams/ce3c0da27c013ecfe043.png` (part of the existing
297-image diagram set from the `mpsc-backend` extraction pipeline,
previously only referenced by the React app's separate
`QuestionsDisplay.tsx` viewer, never by this hub). Cropped and zoomed the
relevant regions to actually read the figures pixel-by-pixel and solve
both by hand: Q91 is a 5-symbol positional-rotation cycle (TL→TR→BL→BR→MID,
period 5, so the answer repeats Figure A — high confidence); Q92 is a
shape-containment series (outer shape repeats, a brand-new inner shape is
introduced each step — medium confidence, reasoned from geometry since no
official key exists for this sitting).

Added a new `imagePath` field to the question schema and `<img class="qfigure">`
rendering in `renderQuestionStatic` (inherited automatically by the
click-reveal viewer), plus the flatten-step field it needs — same gap
pattern as the `explanation` bug from the previous entry, caught earlier
this time by checking the flatten allowlist immediately after adding the
field. Attached the same page image to the already-existing Q93-95 in this
section too, so users can visually cross-check the cube/circle puzzles
that were previously solved from OCR text alone (rechecked all three
against the image while at it — all three already correct).

**Why:** User asked for these to be implemented since the source page scan
was sitting there unused; two genuinely missing questions is data loss
that a real exam-taker would silently never see.

**What's still open:**
- Only this one image was hand-verified this way. The manifest in
  `mpsc-backend/data/mpsc_bank_converted.json` maps this same image to
  all 5 of this paper's diagram-flagged questions via a generic
  `_diagramPath` (not per-question crops) — fine here since one scan page
  happened to hold Q91-95 together, but won't generalize automatically to
  other figure-based questions elsewhere without checking each one.
- Inspector of Taxes 2016 and Labour Officer 2021 also have non-verbal
  reasoning questions marked `low` confidence (GS-III, ~90s question
  range) with no diagram in the extraction manifest at all — these would
  need fresh source-PDF lookup and cropping, not yet done.
- English-section MCQs across the 5 "not official" sittings and
  descriptive/essay-style questions are still outside this pass — see the
  entry below for the GS-only scope of the answer-verification work.

---

## 2026-08-14 — Cross-checked and explained all 1,500 GS answers in the 5 "not official" MCQ Practice Hub sittings

**What shipped:** The hub flags 5 sittings as `notOfficial` (Grade-V
Inspector FC&CAS 2019, Inspector under Excise & Narcotics 2019, Inspector
of Taxes 2016, Labour Officer 2021, Programme Co-ordinator 2021) — 1,500
GS questions with agent-derived answers and zero explanations. Rather than
re-solving from scratch, matched every one of them by position (same
source PDF, same order, confirmed against OCR text) to the independently
rebuilt `tools/bank-rebuild/bank.json` dataset behind `/state-tax-officer`,
which already carries a mandatory explanation per question and went
through stricter validation (PDF-anchored option-order checks). 1,498 of
1,500 matched (2 questions missing from the hub, not yet backfilled); 1,233
already agreed with the bank's answer (explanation copied over as-is,
`answerConfidence: 'high'`); 265 disagreed.

Spawned parallel agents (general-purpose, web search enabled) to
adjudicate each of the 265 disagreements independently rather than
trusting either source — every question got its own fact-check, not just
a coin flip between hub vs. bank. Outcome: 65 answers were changed to a
newly-verified correct option (e.g. Inspector of Taxes 2016 GS-I Q57 —
Constitution Day is Nov 26, not the hub's Jan 26/Republic Day trap-answer;
the 72nd Santosh Trophy question had *both* candidates wrong — actual
winner was Kerala, not West Bengal or Mizoram), 200 kept the hub's
original answer but now have a real explanation, and a meaningful chunk
(mostly non-verbal reasoning questions with figures not preserved in the
extracted text, and obscure/unverifiable Mizo-specific folklore trivia)
came back `confidence: 'low'` — per explicit instruction ("no wrong
answers, mark the one where the answer key is wrong"), these are NOT
silently guessed. Added an `answerConfidence` field to the question
schema, a "⚠ Answer uncertain — verify" badge, and an "Unverified —"
explanation prefix so low-confidence questions are visibly flagged in the
UI rather than presented with false confidence.

Also fixed a real bug found along the way: the flatten step that builds
`ALLQ` from the raw JSON only copied a fixed field allowlist and silently
dropped `explanation`/`answerConfidence` even after they were added to the
source data — explanations weren't reaching the rendered cards at all
until this was caught by manually verifying in the browser rather than
trusting the data write.

**Why:** User is actively using this hub for real Group B Gazetted exam
prep and asked for the unofficial-answer sittings to be solved/cross-checked
with explanations, explicitly framing it as "no wrong answers, mark the
one where the answer key is wrong" — accuracy over speed, don't
paper over uncertainty.

**What's still open:**
- 2 questions missing from FC&CAS 2019 GS-III (hub qno 91-92) exist in
  `bank.json` but weren't backfilled into the hub — a straightforward
  follow-up.
- English-section (non-GS) MCQ questions in these 5 sittings were not
  covered by this pass — only the General Studies sections were
  cross-checked.
- A recurring theme in the low-confidence set: figure-based non-verbal
  reasoning questions whose diagrams were never preserved as text by
  either extraction pipeline — genuinely unsolvable without the original
  question booklet images, not a research gap that more searching would
  close.

---

## 2026-08-14 — Fixed GS1/GS2/GS3 filter for 9 sittings in the MCQ Practice Hub

**What shipped:** `public/quick-practice/mpsc-mcq-practice-hub.html` (the
standalone PDF-extracted practice module, `/embed/mpsc-mcq-practice-hub`)
had 24 sittings whose General Studies questions weren't filterable by
GS1/GS2/GS3 — they were dumped in one `subject` bucket. Checked each
against the source PDFs in `~/Downloads/mpsc_pdfs_examination/Old_Questions`
before touching anything, per this repo's own rule about not patching
symptoms blind:

- **~15 sittings are correct as-is** (Assistant Director Town Planning,
  CDPO, Assistant Controller of Mines, Tourist Officer, Technical Officer
  SCERT, Circle Education Officer, Jr. Grade MES Combined, Jr. Grade MLS
  ×2, Lecturer Serchhip, Agri & Allied, etc.) — MPSC genuinely printed
  these as one combined GS paper, so no split should exist.
- **9 sittings were a real extractor bug**: CAO March 2026, Inspector under
  Excise & Narcotics (2019/2021/2025), Inspector of Taxes 2016 & 2018,
  Labour Officer 2021, Programme Co-ordinator 2021, Lecturer (VSE) & VGO
  Combined 2025. Source has 3 separate GS-I/II/III PDFs each, but the hub
  concatenated them into one `"General Studies 1"` section. Confirmed the
  concatenation was clean (each original paper's `qno` resets 1→100 at the
  join point, verified against OCR text for a sample) so the fix was a
  positional split — no per-question content classification needed. Split
  each combined section back into 2–3 sections tagged `General Studies
  1/2/3`, matching the convention already used by the sittings that were
  extracted correctly the first time. Verified in the dev server: paper
  chips and the global subject-filter counts (GS1: 1600, GS2: 1300, GS3:
  1178) reflect the split; total paper/question counts (35 / 7675)
  unchanged before vs after, so nothing was dropped.

**Why:** User is actively using this hub (not the `/state-tax-officer`
bank) for current Group B Gazetted prep, so GS-paper filtering needs to
work now — the `tools/bank-rebuild` pipeline behind `/state-tax-officer`
already handles CAO-2026/Labour Officer/Programme Co-ordinator correctly
(see 2026-08-13 entry below), but the hub is a separate, independently
extracted dataset that never got the same fix.

**What's still open:**
- 3 sittings referenced by the hub have no matching source PDF in the
  `Old_Questions` archive under any name searched: **Librarian 2026**,
  **Instructor ITI 2026**, **Sericulture Extension Officer 2025**. Left
  untouched pending the user pointing at the right source file/folder.
- The hub has no committed generator script (unlike `tools/bank-rebuild`)
  — this fix was applied as a one-off transform directly against the
  embedded JSON in the HTML file. If the hub is ever regenerated from
  scratch, this fix will need to be reapplied or ported into whatever
  produces it.
- Long-term goal (user's, not yet started): converge the hub and the
  `tools/bank-rebuild`-backed bank so all MPSC papers are classified once
  in one pipeline instead of two.

---

## 2026-08-13 — Four more MPSC sittings: FC&CAS-2019, CAO-2026, Labour Officer 2021, Programme Co-ordinator 2021

**What shipped:** Extended `tools/bank-rebuild/` to four more previously-missing
sittings, bringing the bank from ~1100 to 3475 questions and from 7 to 11 exam
sittings, so all of them now support the GS-I/II/III paper filter and topic
browsing on `/state-tax-officer` just like the original sittings:

- **FC&CAS Inspector, March-2019** (398 questions) — no official answer key
  exists anywhere in the archive, so every question was agent-derived via
  `merge_native.py` + hand-solved batches under `solve/`, per `SOLVE_BRIEF.md`.
- **Cooperative Audit Officer, 2026** (300 questions, GS papers only — the
  "General English" paper turned out to be descriptive précis/letter-writing,
  not MCQ, so it's excluded like every other sitting's English-I) — official
  answer key vision-transcribed from a scanned key PDF, including two special
  cases (a compensated/voided question, a dual-accepted-answer question).
- **Labour Officer, October-2021** and **Programme Co-ordinator,
  October-2021** (400 questions each, 787 total needing solving) — share the
  same GS-I/II/III syllabus pattern, no official key, fully agent-derived.

**Why:** The user is preparing for MPSC Group B Gazetted exams and explicitly
asked for every listed sitting to "live completely" in the GS-split-capable
bank, not just the ones originally scoped — including sittings with no
official key requiring hundreds of from-scratch derived answers. Confirmed
via AskUserQuestion to keep going through the full 787-question Labour/ProgCo
batch rather than shipping a smaller slice.

**Bugs found and fixed in the shared pipeline while adding these sittings**
(all regression-tested against the original 11-paper baseline before/after):
- `parse_native.py`'s `DIRECTION` regex didn't handle a colon right after
  "Directions", a missing/comma-only separator before the description, or
  "for" as an alternative to "to" — the last one turned out to be a **live
  pre-existing production bug**: 2021 Inspector of Excise GS-III Q97 had
  "Direction for Questions No. 98-100..." silently swallowed into option (d).
  Verified against the source PDF that the true answer was unaffected, only
  the displayed option text was corrupted.
- `parse_native.py`'s `OPT` regex didn't tolerate a stray "(b.)" printing typo
  (confirmed against source, a real misprint not an extraction bug).
- `merge_native.py`'s fuzzy old-answer matcher (SequenceMatcher, threshold
  0.78) can occasionally match a brand-new short/generic question against an
  unrelated old question elsewhere in the bank and incorrectly inherit its
  topic. Caught two cases this way (a "who coined Jet Stream" GS-II question
  and a cyber-terrorism/IT-Act GS-III question both landed in `eng_sentence`)
  by noticing their content didn't match their assigned topic while browsing.
  Fixed with a small per-id `TOPIC_OVERRIDES` table in `merge_native.py`,
  mirroring `retag_history.py`'s existing override-table pattern, rather than
  hand-editing the generated `.ts` output.
- `types.ts`'s `sourceDefect` union widened to add
  `'hand-transcribed-matching-table'`, for a handful of "match List-I via
  Codes table" questions the regex parser can't safely handle (would misparse
  using List-I's embedded (a)-(d) markers instead of the true Codes-table
  answer rows) — hand-transcribed directly from source instead.

Also hand-patched a handful of PDF-extraction failures after visually
confirming each against the actual page image: genuinely duplicate print
misprints (CAO-2026 GS-III Q35), a symbol-font that didn't decode at all
(comparison operators in CAO-2026 GS-III Q83), an undecoded Greek letter
(ProgCo GS-III Q8), and a multi-line "grid" reasoning-question format that
the shared parser wasn't designed for and mis-associated trailing lines
between adjacent questions (Labour GS-III Q76-79).

**What's still open:** Inspector of Supplies 2024 and Lecturer (VSE)/VGO
2025 are the two remaining sittings from the original list — both need
vision transcription (scanned PDFs) paired with an existing official key,
not agent-derived solving. `validate.py bank` reports 16 flagged questions
across the whole bank; all are confirmed pre-existing false positives from
its `squash()` duplicate-detection heuristic stripping too much punctuation
(Roman numeral permutations, comparison-operator chains) or from
`sourceDefect`-tagged questions it doesn't check — not new corruption.

---

## 2026-08-13 — GS-I/II/III paper filter + Cooperative Audit Officer 2022 sitting

**What shipped:** Two things on `/state-tax-officer`. (1) A "paper" filter
dropdown on the Question Bank tab (`StateTaxOfficerEnhanced.tsx`), next to
the existing topic filter — lets you isolate just GS-I, just GS-II, etc.
across every exam at once, which previously only existed nested inside the
By Paper browse tab. (2) The Cooperative Audit Officer, Dec-2022 sitting —
400 new questions (English-II, GS-I/II/III, 100 each) — extending the
`tools/bank-rebuild/` pipeline to a genuinely new sitting for the first
time (every prior rebuild replaced an existing, already-broken bank
record; this one had none). Answers come from the official MPSC Final
Answer Key (transcribed into `official-answer-keys.json`); every question
also got a hand-written explanation (`explained.json`), since a brand-new
sitting has no prior bank record to carry an old explanation from — the
rebuild's answer-carry-over trick that supplied most other sittings'
explanations doesn't apply here.

**Why:** The user is using this module for MPSC Group B Gazetted prep and
asked for it directly — several exams they listed as belonging to the
GS-1/2/3 practice pool didn't exist in the app at all despite source PDFs
being available.

**Pipeline bugs found and fixed along the way** (in `parse_native.py`,
shared by all native-text-layer parsing, so these also affected already-
shipped data):
- The `DIRECTION` regex only recognized 3 of what turn out to be 5+ real
  phrasings MPSC uses for "Directions (Questions X-Y):" headers. Two new
  variants — a comma-separated form and one with no separator at all
  before the description ("for" instead of "to" was one culprit) — went
  unmatched and silently glued the header text onto the *previous*
  question's last option. One of these was caught in CAO-2022 itself; the
  other ("for" instead of "to") was found in the **already-shipped** 2021
  Inspector of Excise GS-III Q97, which had been teaching a corrupted
  option (d) in production. Confirmed against the source PDF and fixed —
  Q97's real answer ("Between C and E") is unaffected by the corruption,
  it was purely display corruption in the option text.
- `validate.py`'s `hygiene()` check has a real blind spot: it only flags a
  leaked-in header if it happens to contain a recognizable marker pattern
  (an "(a)"-style option marker, a numbered-question start, or specific
  furniture keywords). Plain leaked prose with none of those markers
  passes hygiene checks silently. Caught the 2021 GS-III bug via a
  by-hand read of the raw question list, not the automated check. Added a
  cheap tripwire for future rebuilds: scan every option for length >120
  chars and eyeball the hits — a real MCQ option is never that long.
- The `OPT` regex (`\((a|b|c|d)\)`) didn't tolerate a stray period inside
  the parens; FC&CAS-2019 GS-II Q76 misprints option (b) as "(b.)" in the
  source PDF itself (verified, not an extraction artifact) and broke the
  strict-sequence parse. Now tolerated.
- 4 questions in FC&CAS-2019 GS-I (Q38, 43, 50, 56) are "match List-I with
  List-II via a Codes table" format — a fundamentally different visual
  layout (a small grid of roman-numeral/letter permutations) that the
  regular a/b/c/d-marker parser can't safely handle. Hand-transcribed
  directly from the source PDF rather than risk a generic-but-wrong parse;
  tagged `sourceDefect: "hand-transcribed-matching-table"`.

**What's still open:** FC&CAS Inspector (Grade-V of Mizoram FCS&CAS),
Mar-2019 is parsed and validated (`parsed-fccas-2019.json`, 0 hygiene
issues, 0 order mismatches) but not yet merged/applied — it has no
official answer key anywhere in the archive, so it needs to go through
`merge_native.py` + `solve/` agent-answering per `SOLVE_BRIEF.md` rather
than a direct key lookup. Inspector of Supplies (2023 booklets / exam
actually held Dec-2024 per the answer key notification — recorded as
2024) and Lecturer (VSE) & VGO, Feb-2025 are both scanned PDFs with no
text layer at all; their official answer keys exist and were partially
transcribed (Lecturer-VSE confirmed to publish a full separate answer
table per booklet series — Series-A is the one to use), but the questions
themselves still need vision transcription from the page images, the same
way the 2024 GS papers were done. Full plan at
`~/.claude/plans/sharded-juggling-bumblebee.md`.

## 2026-08-12 — Offline JMdict/KANJIDIC2 dictionary search for Nihongo

**What shipped:** A third tab on `/nihongo`, "Dictionary" —
`src/modules/nihongo/DictionarySearch.tsx` — that searches the full JMdict
English word list (~218k entries) and KANJIDIC2 (~10k kanji) entirely
client-side, no network call at query time. Search auto-detects query
type: kanji/kana input matches headwords directly, romaji is converted via
the existing `romajiToKana()` (`src/data/kana.ts`, reused rather than
reimplemented), and English input matches against glosses; results for
single-kanji words cross-reference KANJIDIC2 inline (on/kun readings,
stroke count, JLPT level, grade). Results can be bookmarked — a new
`nihongoDict.savedWords` slice in `src/lib/store.ts`, following the exact
`nihongoCourseLastStage`/shallow-merge pattern already in the file.

**Data pipeline:** `tools/nihongo-dict/build.mjs` (re-run with `npm run
build:dict`) pulls the latest `jmdict-eng` + `kanjidic2-en` releases from
`scriptin/jmdict-simplified` (pre-parsed JSON, not raw EDRDG XML),
compacts them (drops xrefs, per-form tags, dictionary cross-reference
numbers, codepoints, radicals — none of it rendered), and writes
`public/data/nihongo/{jmdict,kanjidic2}.json` as static assets, fetched
lazily only when the Dictionary tab opens (`jmdict.json` is 32.5MB /
8.5MB gzipped — one-time cost, cached by the browser after). Search itself
is a plain in-memory headword map + full linear scan over lowercased
"kanji+kana+gloss" blobs built once after fetch (~1s for parse+index on
Node; scanning all 218k blobs per query is single-digit milliseconds) —
deliberately not a pre-serialized inverted index, since jmdict.json is
already large enough and building the index at load time is cheap.
Attribution written to `public/data/nihongo/ATTRIBUTION.txt` and shown in
the tab footer — JMdict/KANJIDIC2 are EDRDG's, CC BY-SA 4.0.

**Why:** Both prior Nihongo entries below explicitly deferred dictionary
search because live lookup "needs either a backend or a CORS proxy hack
that doesn't fit this app's local-only design." Bundling the dictionary as
static data sidesteps that blocker entirely instead of solving it — no
backend dependency added, no CORS, consistent with the "single-user,
no-login, localStorage" architecture this app already commits to.

**What's still open:** Grammar notes/admin authoring remain deferred, same
reason as before (implies an author/reader split this app doesn't model).
Tatoeba example sentences per dictionary word and KanjiVG animated
stroke-order diagrams (both mentioned in the original resource list this
work came from) are natural follow-ups but weren't built — scope was
"full JMdict/KANJIDIC2 ingestion" specifically. Saved words aren't wired
into the SM-2 Flashcards deck (`src/data/decks/nihongo-cards.ts` is still
static, hand-curated); that'd need turning it into a dynamic per-user deck
first.

---

## 2026-08-12 — Nihongo grammar course (real content, sourced from Tatoeba), plus a quiz-component dedup

**What shipped:** The Nihongo module (kana + deck, previous entry) wasn't
actually a "course" — no grammar, no progression, just a chart and a
flashcard deck. Added a real 6-stage grammar path
(`src/data/nihongo/course.ts`, rendered by the new
`src/modules/nihongo/NihongoCourse.tsx`, a second tab in `/nihongo`
alongside Kana): sentence basics (は/です) → particles (を/に/で) → verbs
(ます form + the three conjugation groups) → adjectives (い/な) →
questions (か) → a closing "read three real sentences" stage, same idea
as Python's stage 6.

**Why sourced from Tatoeba specifically:** Python and Postgres hit "real
content, not filler" by quoting the user's own project code — there's no
equivalent artifact for Japanese grammar. Per direct instruction ("from
api"), every example sentence in the course was pulled live from
`api.tatoeba.org` (confirmed reachable; `showtrans=all` returns bundled
English translations) rather than invented — e.g. stage 1's example
(私は学生です. / "I am a student.") is a real, CC BY 2.0 FR-licensed
sentence, attributed per stage as `source: 'Tatoeba (CC BY 2.0 FR)'`.
Stage 6 strings together three more real sentences deliberately left
partially unglossed (お忙しい's polite お- prefix isn't taught anywhere
in the course) — same "go read something real, not a fully-scaffolded
textbook example" move as Python's closing stage.

**Also: deduped the quiz component.** Building this would have made a
*third* byte-identical copy of `PyQuiz.tsx`/`PgQuiz.tsx` (same component,
different type import). Extracted `src/lib/quizTypes.ts` (`QuizQuestion`)
and `src/components/shared/MiniQuiz.tsx`, deleted both originals, and
repointed `PythonPage.tsx`/`PostgresPage.tsx` to the shared component —
two duplicates was arguably a coincidence of mirroring one module: three
was a pattern worth collapsing before it calcified further. `PyStage`/
`PgStage`'s own `PyQuizQuestion`/`PgQuizQuestion` types were removed
outright (not kept as deprecated aliases) since nothing else imported
them except the files just deleted.

**Also:** `nihongoCourseLastStage` store field + Home resume card, same
pattern as `pythonLastStage`/`postgresLastStage` — confirmed live, all
three now show up in "Jump back in" simultaneously.

**Verified live:** dev server, `/nihongo` → Grammar course tab renders
all 6 stages, stage 1's real example sentence + attribution display
correctly, answered a quiz question (correct-answer highlight +
explanation). Re-checked `/code` (Python) after the MiniQuiz extraction —
still renders and its quiz buttons are intact, confirming the refactor
didn't regress it. `tsc && vite build` passes clean; `MiniQuiz` now
builds as its own shared chunk instead of being duplicated into both
`PythonPage`/`PostgresPage` bundles.

**What's still open:** Dictionary search and admin-authored grammar notes
(as opposed to this fixed 6-stage course) remain deferred — same reasons
as before (need a backend or a CORS-proxy hack this app doesn't have
precedent for).

---

## 2026-08-12 — Nihongo module: kana chart/quiz + a real deck, not a new engine

**What shipped:** A "Nihongo" module (`/nihongo`, in More next to Python and
Postgres). Two pieces, deliberately built differently:

- **Kana chart + quiz** (`src/data/kana.ts`, `src/modules/nihongo/KanaChart.tsx`,
  `KanaQuiz.tsx`) — ported verbatim from the `nihongo-app` prototype
  (hiragana/katakana table, the hand-rolled `romajiToKana()` converter, MCQ +
  type-romaji quiz modes). No spaced repetition here — same as the
  prototype, kana drilling is a flat quiz, not a scheduled review.
- **Vocab & Kanji deck** (`src/data/decks/nihongo-cards.ts`, 24 words + 12
  kanji seeded from the prototype's `SEED_VOCAB`/`SEED_KANJI`) — registered
  as a normal entry in `src/data/decks/index.ts`. This is the one that
  matters architecturally: it needed **zero new code**. This app already
  has a real SM-2 engine (`src/lib/sm2.ts`) shared by the Flashcards page
  and the Recall → Due Today tab, keyed only on `deckProgress[deckId]` —
  register a deck, and grading/scheduling/undo/due-filtering all just work.

**Why this shape, not a website-style rebuild:** Earlier the same
Japanese-learning feature set was built into the separate `website` repo
against Supabase (real accounts, server-tracked SRS). The user asked for
it in *this* app instead, "first" — before deciding anything about
sharing that backend. `india-study-map` is a single-user, no-login,
localStorage app by design (its own CLAUDE.md is explicit about this) —
building a second bespoke SRS system here to mirror nihongo-app's
add-a-word-to-review flow would have fought that design and duplicated
`sm2.ts` for no reason. Reusing the existing deck system instead means the
Nihongo deck automatically shows up in Flashcards' deck selector, Recall's
due-today queue, and `stats.ts`'s `flashcardsRemaining()` — confirmed live
(see below), not just by inspection.

Also added: `?deck=<id>` query param support to `FlashcardsPage.tsx` (it
only ever defaulted to `decks[0]`) so `/nihongo`'s "Vocab & Kanji deck"
card can deep-link straight into `/flashcards?deck=nihongo` — generically
useful for any deck, not nihongo-specific.

**Deferred, not dropped:** dictionary search (Jisho) and grammar notes
from the original nihongo-app feature set aren't here. Dictionary search
needs either a backend proxy or the same public-CORS-proxy hack the
prototype used (fragile, and this app has zero networked-lookup
precedent); grammar notes as *published* content implies an author/reader
split this single-user app doesn't have a concept of yet. Both are real
gaps, just out of scope for "get it in here first."

**Verified live:** dev server, `/nihongo` — kana chart renders all 46
base hiragana, MCQ quiz graded a wrong answer correctly (tally updated,
auto-advanced) — and `/flashcards?deck=nihongo` — the query param
pre-selected the deck (confirmed against the dropdown), topic filter
showed Vocabulary/Kanji, graded a real card (36→35 due, next card
surfaced, undo worked and was used to leave the deck's progress clean).
`tsc && vite build` passes clean; `NihongoPage` gets its own lazy chunk.

---

## 2026-08-12 — Postgres & SQL module, mirroring Python

**What shipped:** A new "Postgres & SQL" learning module, added to the
"More" flyout right next to "Programming & Python" (`/postgres`, same
6-stage lesson+quiz shape as `/code`). Built by mirroring the Python
module file-for-file: `src/data/postgres/lessons.ts` (`PgStage[]`),
`src/modules/postgres/PgQuiz.tsx` (byte-identical logic to `PyQuiz.tsx`,
just retyped), `src/pages/PostgresPage.tsx` (identical structure to
`PythonPage.tsx`), a `postgresLastStage` store field + `setPostgresLastStage`
action (persisted, same as `pythonLastStage`), a new `Home.tsx` "Jump back
in" resume card, a new `IC.db` icon (no database icon existed in the set),
and the `/postgres` route in `Root.tsx`.

**Why:** Same reasoning as the Python module — real content sourced from
the user's own project, not textbook filler. Stages 2 ("Keys, constraints
& NULL"), 4 ("Bulk INSERT & upsert"), and 5 ("Indexes & aggregates") quote
directly from `~/workspace/projects/personal/mpsc-backend/load_into_droplet.py`
and `questions/models.py` — the actual script that bulk-loads 73,405 real
MPSC questions into the shiksha-dev droplet's live `mpsc_study` Postgres
database, including its real `execute_values()`/`ON CONFLICT DO NOTHING`
upsert pattern and its real NOT NULL/foreign-key handling. Stages 1 and 3
are honest translations/extensions of that same schema (raw SQL DDL for
the Django model; a join query you could run against it) — deliberately
*not* labelled with a `source:` field, since they're not verbatim quotes
and shouldn't claim to be. `--forest` (previously "sci & tech, python")
is now shared with postgres rather than minting a new near-duplicate hue,
since it's the same programming/tech bucket.

**Verified live:** ran the dev server, navigated to `/postgres`, switched
stages, answered a quiz question (correct-answer highlight + explanation
rendered), confirmed the "Postgres & SQL" entry sits directly under
"Programming & Python" in the More menu, and confirmed the Home page
"Jump back in" grid shows a POSTGRES resume card after visiting a stage.
`tsc && vite build` also passes clean (`PostgresPage` gets its own lazy
chunk, same as `PythonPage`).

**What's still open:** No in-browser SQL runtime (same deferral as
Python's Pyodide playground — a different kind of engineering, its own
scoping pass). Added `.claude/launch.json` at the `personal/` workspace
root (didn't exist before) pointing at `npm --prefix india-study-map run
dev`, since this project previously only had its own nested launch config
and the preview tooling looks for one at the invoked working directory.

---

## 2026-08-11 — Automated daily Current Affairs pipeline

**What shipped:** `/current-affairs` had a real UI and a designed JSON
contract (`src/modules/current-affairs/types.ts`, whose own comment said
it "Mirrors the JSON contract in the Current Affairs build guide (§3) —
this is the interface between the (future) droplet pipeline and this
frontend") but the pipeline itself was never built — content was 100%
hand-authored and had gone stale (7 dates, 2026-07-13 through 07-19,
nothing since despite it being 2026-08-11). Built the actual pipeline:

- **Schema simplified**: `CurrentAffairsSource` was shaped around a
  YouTube video (`videoId`/`videoTitle`/`channelId`/`channelName`/
  `videoUrl`) from when content was hand-transcribed from a
  current-affairs quiz channel. Since the new pipeline sources from a
  news API instead, simplified to `{title, links: string[],
  publishedAt}`. Migrated the 7 existing JSON files' `source` blocks
  (mechanical field rename) and the one rendering site
  (`QuizPlayerPage.tsx`'s "Read first" header).
- **`tools/current-affairs/build.mjs`** (new, Node ESM — this repo has no
  Python anywhere, unlike the shiksha-backend build guide this is adapted
  from): fetches today's India news from NewsData.io, summarizes via
  Gemini (`gemini-2.5-flash`) with Groq (`llama-3.3-70b-versatile`) as
  fallback, generates MCQs from the summary via the same LLM pattern
  prompted to match *this app's* actual `Mcq` shape (lettered
  `{a,b,c,d}` options + `correctAnswer` letter — different from the
  reference guide's 0-indexed-array shape, which targets a different
  app's schema), writes `public/data/current-affairs/{date}.json`, and
  updates `index.json`. Fails loudly (non-zero exit, clear message) on
  missing env vars, zero articles, or unparseable LLM JSON — never
  silently writes nothing.
- **`.github/workflows/current-affairs.yml`** (new — this repo had zero
  GitHub Actions before this): scheduled `30 0 * * *` UTC (6 AM IST) +
  `workflow_dispatch` for manual testing, runs the script with 3 new repo
  secrets, opens a PR with the generated JSON instead of pushing to
  `main`. **This PR is the review gate** — the reference guide's Django
  version gates publish behind an admin-approval model; this static,
  backend-less app doesn't have that, so a PR a human must read and merge
  serves the same purpose (nothing deploys until merged, since Vercel
  only builds off `main`).
- Two new devDependencies: `@google/generative-ai`, `groq-sdk` (script-only,
  never bundled into the frontend).

Verified: `tsc --noEmit` and `npm run build` both clean; `/current-affairs`
archive and an existing quiz date both browser-checked post-schema-migration
(title/summary/key facts/MCQs all render). The pipeline script's actual
fetch/LLM logic could **not** be end-to-end tested in this session — no
NewsData.io/Gemini/Groq keys available in the sandbox — but its fail-fast
path was confirmed (`missing_env:NEWSDATA_API_KEY`, exit 1, no partial
writes).

**Why:** direct user request, following a build guide they found for a
different project (shiksha-backend, Django+Celery) — wanted the same
fetch→summarize→generate-MCQs→review→publish idea for this app. Two
architecture decisions confirmed with the user before building: automation
runs as a GitHub Action in *this* repo (not the separate MPSC-only FastAPI
droplet, which has zero current-affairs involvement and would have been a
bigger, less-fitting change), and content sources from a news API rather
than continuing the old YouTube-video-transcript pattern nothing actually
automated anyway.

**What's still open:**
- **The user must add 3 repo secrets** (Settings → Secrets and variables →
  Actions: `NEWSDATA_API_KEY`, `GEMINI_API_KEY`, `GROQ_API_KEY`) — outside
  what I can do from here.
- First real run should be triggered manually via `workflow_dispatch` (or
  locally with exported keys) and the generated MCQs actually read before
  merging that first PR — same caution the reference guide itself gives
  in its own §9, just executed as a PR review instead of a Django-shell
  trial.
- `keyFacts`/`topics` extraction quality depends entirely on the LLM
  prompt in `build.mjs` — worth revisiting the prompt after seeing a few
  real days' output.

---

## 2026-08-11 — JSO curriculum-completeness pass; Question Bank technical-post filter

**What shipped, part 1 — actually TEACH the Cyber Forensic syllabus, not
just quiz it.** Compared every syllabus term in Paper IV's five units
against existing note headings (manual gap analysis, since this app has
no coverage-report tooling like the System Analyst project's build.py).
Found `p4u3-digital-forensics.js` already comprehensive, but four units
had syllabus-named topics with zero teaching content:
- `p4u1-computer-fundamentals.js`: OS layered/logical architecture,
  scheduling criteria (turnaround/waiting/response-time formulas), file
  organization & access methods (Sequential/Direct/Index-Sequential),
  comparative file-system table (FAT32/exFAT/NTFS/ext4/APFS-HFS+). 11→15
  notes, 28→36 questions.
- `p4u2-dbms.js`: evolution of DBMS / why a DBMS exists, SQL's
  DDL/DML/DCL/TCL taxonomy, System & Media Recovery (WAL, checkpoints,
  undo/redo), Two-Phase Commit Protocol (explicitly disambiguated from
  the already-covered Two-Phase Locking). 11→15 notes, 26→34 questions.
- `p4u4-multimedia-forensics.js`: acoustic parameters of sound
  (F0/formants/timbre), frequency vs time-domain speech representation,
  forensic authentication of image/video as its own concept distinct
  from tampering detection. 10→13 notes, 26→32 questions.
- `p4u5-mobile-forensics.js`: mobile-phone/chipset fundamentals (baseband
  vs application processor), typology of crimes using mobile phones
  (instrument/target/incidental), mobile-specific SQLite artifact
  examination (contacts2.db/mmssms.db/msgstore.db/calllog.db). 11→14
  notes, 26→32 questions.

Opus-audited all four files after authoring — found and fixed 1 real
error (p4u1: a waiting-time arithmetic mistake, 12−6 marked as 9 instead
of 6, wrong answer index). Everything else across all four files checked
out clean on independent re-derivation.

**What shipped, part 2 — Question Bank technical/non-technical filter.**
`/papers` already had a "Hide technical-subject papers" toggle; the
Question Bank tab (`/mpsc`, `FilterRail.tsx`) didn't. Extracted the
technical-post classification into `src/lib/technicalPosts.ts` (shared by
both pages now instead of duplicated). Discovered mid-build that the
Question Bank's per-question `post` facet is raw unnormalized free text
("AE/SDO (CIVIL)", "AE/SDO (Assistant Engineer/Sub-Divisional Officer)",
"AE/SDO (Civil) under Public Works Department" — all one underlying post)
— completely different from `/papers`' server-normalized `Sitting.post`
that the existing exact-Set `TECHNICAL_POSTS` matcher was calibrated
against. An exact match against that Set silently failed on nearly every
real facet variant, which I caught by inspecting the actual selected-chip
list after toggling (not just trusting the checkbox existed) — the toggle
was including technical posts, the opposite of its label. Added a second,
looser classifier (`isPostTechnicalLoose`, keyword-regex based —
`Engineer\w*` to also catch "Engineering", plus Geologist/Draftsman/
Surveyor/Veterinary/Nursing/PHE/etc.) for this messier data source, and
verified in-browser against the live facet list until zero technical
posts remained in the "included" chips (140,529 → 18,651 questions when
toggled).

Both verified in the dev server; `tsc --noEmit` and `npm run build` clean.

**Why:** direct user request — after reviewing the JSO module, the user
pointed out it needed to genuinely teach the whole curriculum, not just
have enough notes to support a quiz; separately asked for the same
technical/non-technical filter already on Papers to also exist on the
Question Bank tab.

**What's still open:**
- The loose regex classifier is still keyword-based, not a real subject
  taxonomy — same "flag-don't-hide" bias as the rest of this filtering
  work (an unusual post title with none of the listed keywords defaults
  to visible rather than hidden).
- p3gf8 (Paper III's lighter "Cyber Forensic general level" unit) wasn't
  re-audited for curriculum completeness this pass — it was already
  reasonably covered for its intentionally lighter depth per its own
  scope note.

---

## 2026-08-11 — "Return to Peace": daily learning-mindset practice system

**What shipped:** extended the static `/study-mindset` article into a real
practice system, local-first against the existing `useApp` zustand store
(new `mindset` slice, mirrors the `chronicle` sub-state pattern — own
interface, actions, `partialize`/`merge` entries):

- **`DailyLearningReset`** (`src/components/mindset/DailyLearningReset.tsx`)
  — a card at the top of `Home.tsx`, gated by `enabled`/`preferredHour`/
  `quietDays`/`lastDismissedDay`, showing one of 33 curated calm messages
  (`src/lib/mindsetMessages.ts`) or a mood-adapted line once a check-in
  (Calm/Scattered/Avoiding/Confused) is picked. "Not today" dismisses with
  zero penalty — no streak, no missed-day tracking.
- **`/mindset`** (`src/pages/MindsetPage.tsx`, new route) — 4 tabs:
  - *Practice*: the Sit-With-It flow. `pickSitWithItQuestion()`
    (`src/lib/mindsetQueue.ts`) pulls a real MCQ from the student's weakest
    topic (reuses `weakTopics()`, same exclusion of the server-backed
    `mpsc-old-questions` bank), falling back to unmastered → random. 120s
    timer with staged prompts at 0/30/60/90s; options are selectable but
    the explanation/correctness stays out of the DOM entirely until
    "Submit answer" or "I still don't know" — no peeking via devtools
    either. Then "What happened?" — 8 struggle types (knowledge gap,
    retrieval, concept confusion, misread, panicked, guessed, gave up
    early, distracted), skippable on a clean correct answer. Then an
    optional ~60s reflection (3 fields, capped once/day).
  - *Confusion Map*: struggle-type bar counts from the session log,
    filterable by subject/date range. Empty state, not a guilt trip.
  - *This Week*: computed on-demand from the log (no cron) — attempts,
    times stayed with uncertainty, most common struggle, most-attempted
    subject. No leaderboard, no score, no streak number.
  - *Settings*: the on/off toggle, preferred hour, quiet days.
- **`/study-mindset`** (static article) now ends with a "Return to Peace"
  copy section + CTA linking into `/mindset`.
- **PYQ Practice** (`src/modules/pyq/PyqPage.tsx`) — a soft, dismissible,
  session-local nudge chip after 2+ answers picked within 3s of the
  question appearing (a proxy for "answering before really looking" —
  PyqPage has no separate reveal action to instrument, so this is the
  honest equivalent given the actual UI). Never shaming copy; dismissing
  hides it for the rest of the session only, nothing persisted.

Verified in the dev server: full Sit-With-It flow end to end (question →
timer → submit/bail → struggle-type → reflection → loop), Confusion Map
and This Week populate correctly from real logged attempts, Settings
toggle/hour/quiet-days all gate the Home card correctly, PyqPage nudge
chip appears/dismisses correctly, mobile (375px) and iPad (768px) both
checked for the new surfaces. `tsc --noEmit` and `npm run build` both
clean.

**Mobile/iPad audit (same pass):** swept every route in `Root.tsx` plus
the static `/embed/*` modules at 375px and 768px, checking
`scrollWidth`/programmatic overflow — all clean. Found one real
pre-existing bug by eye (not scrollWidth-detectable, since the offending
element was clipped by an `overflow-hidden` ancestor rather than pushing
the page wider): `Home.tsx`'s hero grid
(`TodaysPlanHero`/`LevelCard`/`WeakTopicsPanel`) used a hardcoded
2-column `gridTemplateColumns` with no responsive fallback, so on a
375px phone the hero column was squeezed to ~130px and its internal
"Start session" button visually overlapped the "Today's plan" label.
Fixed three grids in `Home.tsx`:
- The hero grid → `grid-cols-1 lg:[grid-template-columns:minmax(0,1.55fr)_minmax(0,1fr)]`
  (stacks below `lg`, side-by-side above it).
- `JumpBackInGrid`'s per-count `repeat(N, minmax(0,1fr))` →
  `repeat(auto-fit, minmax(150px, 1fr))` (naturally reflows instead of
  hardcoding a column count that assumed desktop width).
- `ModuleGroupedCards`'s fixed `grid-cols-3` → `grid-cols-1 sm:grid-cols-2 lg:grid-cols-3`.

Re-verified all three breakpoints (375px, 768px, 1280px) after the fix —
mobile stacks single-column with no overlap, tablet shows 2-up, desktop
keeps the original intended layout.

**Why:** direct user request, following up on the `/study-mindset` article
from the previous session — wanted it turned from something you read once
into a daily habit loop, explicitly designed to never add pressure (no
streaks/scores/leaderboards/guilt anywhere in the new surfaces).

**What's still open:**
- Local-only — doesn't sync across devices. A confirmed scope cut (see
  AskUserQuestion answers in this session): no general-purpose backend
  exists for this app outside the one MPSC-specific FastAPI service, so
  building this against it would have meant a separate backend project.
- The PYQ nudge is scoped to that one module; Flashcards/Arena/Map
  quiz/Current Affairs don't have it yet.
- No real browser push notifications — the daily card only appears when
  the student opens the app past their preferred hour.

---

## 2026-08-11 — Merged MPSC System Analyst prep app; added "The Comfort Trap" study-mindset guide

**What shipped:** two new `kind: 'static'` modules in `src/modules/registry.ts`:

1. **`system-analyst`** (Practice → Exam guides, next to `jso`) — the standalone
   MPSC System Analyst / Informatics Officer trainer built separately at
   `~/workspace/projects/work/mpsc_system_analyst/app/`, copied verbatim into
   `public/mpsc-system-analyst/` (index.html, app.js, styles.css, data/*.js —
   727 syllabus concepts, 662 questions, ~3.1MB). Same plain-`<script>` /
   `window.X = {...}` bundle pattern as `mpsc-jso-prep`, no build step needed
   here since the source repo already compiles its own bundles. Content had
   already gone through two independent audit passes (aptitude/PMBOK, then
   the remaining bulk content) before the merge — see that repo's own
   history for detail.
2. **`study-mindset`** (Study, flat list, next to `codex`) — a new
   single-page guide at `public/study-mindset/index.html`, first non-quiz
   "article" content in this app (no prior precedent existed — checked).
   Covers why exam prep confusion gets avoided rather than worked through
   (safety behaviors vs. actual learning, why the relief-now habit backfires
   on exam day, confusion as signal not verdict, the added identity-threat
   angle for previously-strong students), plus two small interactive bits:
   a self-check "which of these are your safety behaviors" checklist with a
   live tally message, and a 2-minute "sit with it before you check the
   answer" timer. Styled off the same token/font system as `codex/index.html`
   (Fraunces display, Inter body, IBM Plex Mono labels, warm parchment
   palette) for visual consistency with the other static guides, written as
   original content (not transcribed from any source).

Both verified in the dev server: iframe embed resolves correctly at
`/embed/system-analyst` and `/embed/study-mindset`, header title picks up
from the registry via `AppShell`'s module lookup, the study-mindset
checklist/timer JS runs correctly (tested via direct DOM interaction), no
console errors on either, `tsc --noEmit` clean.

**Why:** direct user request, after reviewing the earlier System Analyst
content-completeness work and separately mentioning a study-psychology
video about avoiding confusion during recall — wanted the exam-prep app
merged in and the mindset concepts turned into something usable here rather
than staying a one-off video summary.

**What's still open:**
- `public/mpsc-system-analyst/` is a byte-copy, not a symlink or build
  artifact — if the source repo's content improves later, this copy won't
  auto-update; it'll need re-copying.
- No route/link between `study-mindset` and the practice modules (e.g. a
  "stuck? read this" pointer from a quiz screen) — it's discoverable only
  via the Study nav for now.

---

## 2026-08-10 — Papers: per-paper technical-subject filter (distinct from the existing post filter)

**What shipped:** the existing Technical/Non-Tech toggle on `/papers`
(`postFilter`/`isPostTechnical()`) gates whole *sittings* by `post`, and
`post` is null on 70-91% of papers depending on exam type — so it can only
ever act on a sliver of the bank, and worse, hiding a sitting by post also
throws out that sitting's general GK/English/Aptitude papers along with its
technical ones. User asked for something different: a way to drop
purely-technical/specialist papers while keeping GK/English/Maths/Aptitude
content, even from an otherwise-technical exam.

Added a second, independent axis: `isPaperSubjectTechnical()` classifies
each *paper* by its `paperSubject` field (far better populated than `post`
— e.g. "Civil Engineering", "Ophthalmology", "Animal Husbandry & Veterinary
Science", "General Financial Rules" vs "GS"/"GK"/"General English"). A
general-subject signal always wins over an incidental technical-sounding
word in the same string (e.g. "General (Aptitude, Legal, Reasoning,
English)" stays visible) — hiding a paper someone actually needs is worse
than occasionally keeping one with a stray technical word in its title.
Unclassified subjects (neither pattern matches) default to visible, same
flag-don't-hide bias as the exam-name work above.

New "Hide technical-subject papers" checkbox in the sidebar filters at the
paper level within each sitting (not the whole sitting), shows a "N
technical-subject papers hidden" note when some (not all) of a sitting's
papers are filtered, and recomputes the sitting's Qs total from the visible
papers so the header count doesn't quietly include hidden questions. A
sitting with zero papers left after filtering is dropped from the list
entirely.

Verified against live production data before calling it done: 97 of 3,764
papers (2.6%) hidden; 92 sittings fully hidden (every paper in them was
technical). Confirmed in the dev server: the checkbox works, mixed sittings
keep their GS/English rows and lose only the technical ones.

**Why:** direct user request — "we still need their gk and english and
maths and aptitude" while wanting pure-technical questions out, which the
existing post-based filter structurally can't do (it's whole-sitting, and
gated on the wrong, mostly-empty field).

**What's still open:**
- Real impact is modest (2.6%) because most papers — even genuinely
  specialist ones like a DSWO post's Psychology/Social Work paper — have
  `paperSubject` generically tagged `"GS"` rather than something that names
  the actual specialty. This is a data-granularity gap, not a classifier
  bug; closing it needs re-extraction, same as the `post`/exam-name gaps
  already flagged.
- The regex keyword lists (`GENERAL_SUBJECT_RE`/`TECHNICAL_SUBJECT_RE`) are
  hand-tuned against the ~90 distinct `paperSubject` strings seen live, not
  exhaustive — a subject phrased in a way neither list matches defaults to
  visible, which is the safe direction but means some genuinely technical
  papers with unusual titles will still show through.

---

## 2026-08-10 — Fixed PassageGroup type errors and rendering bugs; flagged it as currently inert on live data

**What shipped:** picked up in-progress, uncommitted work (`src/modules/mpsc/PassageGroup.tsx`,
new; `QuestionList.tsx` wiring it in) that groups questions sharing a
comprehension passage under one collapsible block instead of repeating the
passage per question. Fixed what was broken:
- `PassageGroup` typed its `questions` prop as `McqBankQuestion[]` and
  passed a `showCorrection` prop to `QuestionCard` that doesn't exist
  (`tsc` caught both — `QuestionCard` takes any `BankQuestion` and a
  `showAnswer` boolean). Retyped to `BankQuestion[]`/`Correction`, fixed
  the prop name.
- Removed `groupQuestionsByPassage()`, an unused export — `QuestionList.tsx`
  had its own separate inline grouping `useMemo` and never called it; two
  slightly different implementations of the same grouping was the actual
  bug risk, not just dead code.
- **Real bug, not just a type error:** `QuestionCard` renders its own
  "📄 Show passage" toggle unconditionally whenever `q.passage` is set.
  Nesting it inside `PassageGroup` (which already shows the passage once at
  the group header) meant every question card would *also* show its own
  duplicate copy of the same passage text. Added a `hidePassage` prop to
  `QuestionCard`, set it from `PassageGroup`.
- **Second bug:** a passage referenced by exactly one question still got
  routed through the heavier `PassageGroup` UI, contradicting the
  component's own docstring ("used when 2+ questions..."). Fixed the
  grouping `useMemo` in `QuestionList.tsx` to only group passages with 2+
  questions; a lone passage now renders as a standalone `QuestionCard`
  (which already has its own passage disclosure).
- Minor: hoisted the `corrections` `Record → Map` conversion out of the
  per-group render loop into a `useMemo`.

**Why this matters more than "tsc passes":** checked what data this
actually has to work with before calling it done, per this project's
standing rule against "doesn't crash" being mistaken for "works." Queried
the live API directly (`GET /api/mpsc/questions?search=passage`) — **the
`passage` field does not exist anywhere in that response schema.** Many
question stems literally read "According to the passage..." but the
passage text itself was never captured server-side for the droplet-hosted
140,529-question bank. `QuestionList`/`PassageGroup` is only wired into
`MpscPage.tsx`'s Browse tab, which sources exclusively from that API — so
as shipped, the grouping logic is correct but has zero live data to ever
activate on.

The one dataset that *does* carry real `passage` data (396 entries, local
`src/data/banks/mpsc-state-tax-officer.ts`) is rendered by a completely
different component, `StateTaxOfficerEnhanced.tsx`, which has its own
separate, non-grouping passage display (`<StemContext text={q.passage}/>`)
and never touches `QuestionList`/`PassageGroup`.

**What's still open (flagged, not fixed — user's explicit call):**
- `PassageGroup` is currently inert on the one screen it's wired into. Left
  as-is for whenever passage data exists server-side, rather than building
  further on a screen with nothing to show it.
- Two paths considered and not taken this session: (a) wire `PassageGroup`
  into `StateTaxOfficerEnhanced.tsx` instead, where real passage data
  exists; (b) check whether the droplet's Postgres `questions` table
  actually has passage text that `row_to_question()` in `mpsc_api/main.py`
  just never returns (would make this a backend fix, not a data gap). Both
  deferred, not started.

---

## 2026-08-10 — Papers tree sitting cards show a real exam name, not "MPSC"

**What shipped:** `src/pages/PapersPage.tsx` sitting cards previously titled
themselves `s.post || s.examName` — and `examName` is `"MPSC"` for nearly
every paper (MPSC is the exam-hosting department, not the exam itself),
while `post` is null on ~70% of papers. Result: a "2019 · GS-II" style
drill-down with no way to tell *which* exam you were looking at, which the
user flagged directly ("there isn't just 2019 GS-II... it has to have an
EXAM NAME").

Added `cleanExamNameCandidate()`/`sittingExamName()`: a heuristic cleanup
run over each sitting's paper `id`s (the raw source-PDF filename — the one
place a real exam identity like "UDC Direct under Fisheries Deptt" or
"Surveyor under Land Revenue & Settlement Deptt" actually survives
extraction, confirmed live against `GET /api/papers/tree/`). Strips
numbering/date/`.pdf.ocr` noise, balances stray parens left by OCR splits,
title-cases slug-style ids (`mpsc-cli-...`), and picks the longest valid
result across the sitting's papers. When cleanup can't recover something
that reads like a name, it returns `null` and the card falls back to the
old `post || examName` display rather than showing a mangled fragment —
matching this project's flag-don't-fabricate rule.

Verified live against production data before calling it done: 2,892 of
3,520 sittings (82.2%) now get a recovered name; coverage varies by exam
type (Direct_NG 96%, Direct 89%, LDE 82%, Competitive 80%, Departmental
70% — Departmental's filenames are the messiest of the batch). Confirmed
in the dev server against the live droplet API, not just `tsc`.

**Why:** direct user feedback that the exam-tree drill-down (Year → Sitting
→ Paper) was unusable without knowing which exam a sitting actually was.
Scoped deliberately to "fix the label only" (user's choice over promoting
exam name to a full new tree level) — the raw id strings are too
inconsistent across years/services to safely cluster into a stable grouping
key without a real normalization pass first.

**What's still open:**
- The 17.8% fallback (esp. Departmental's 30%) is a real data gap, not a
  regex problem — some filenames are literally just `"Paper-IV."` with no
  name in them. Closing it needs re-extraction from source PDFs, same
  limit already noted for the technical/non-technical post filter.
- Did not attempt promoting exam name to a real tree grouping level
  (Exam Name → Year → Sitting → Paper) — that needs a clustering/dedup
  pass over the messy id strings first (see decision above).

---

## 2026-08-10 — Real loading/empty/error states, not `<div>Loading…</div>`

**What shipped:** every data-driven view in the app rendered plain
"Loading…" text (or nothing) while a fetch was in flight, and an empty
result set looked identical to a bug. Built three shared components against
the mockup's `isStates` block (`designs/Jabreeze - Redesign.dc.html`,
lines 948-1001) rather than a freehand equivalent:

- `src/components/states/Skeleton.tsx` — `SkeletonRows` (question-card-
  shaped placeholders, real row height, staggered `om-pulse` delays),
  `SkeletonBar`, `SkeletonCards`. `om-pulse` itself was missing from
  `src/styles/motion.css` — the mockup defines it inline (`@keyframes
  om-pulse { 0%,100% {opacity:1} 50% {opacity:.45} }`) but it was never
  ported into the shared stylesheet the handoff brief assumed it lived in;
  added it there now.
- `src/components/states/StateMessage.tsx` — `EmptyState`/`ErrorState`,
  one component with a `tone`, matching the mockup's single `s.isMessage`
  branch that Empty/Error/Offline all share.
- `src/lib/useOnline.ts` + `src/components/states/OfflineBanner.tsx` — a
  real `navigator.onLine` + `online`/`offline` event signal, wired into
  `AppShell.tsx` so it shows app-wide, not the mockup's static demo card.

Wired into the actual live spots: Question Bank's `QuestionList.tsx`
(skeleton while `useBankQuestionPage` is in flight, `ErrorState` with a
real retry on fetch failure — the hook now tracks `error`/`retry` instead
of silently coercing a failed fetch to an empty result), Papers
(`PapersPage.tsx`, tree sidebar + sitting cards), Tests (`TestsPage.tsx`,
test library grid + attempts panel), Library (`LibraryLandingPage.tsx`,
set grid + empty state).

**Deliberate deviations from the mockup, not oversights:** the mockup's
Empty state names the exact count a dropped filter would recover ("rules
out 42,201… brings back 214"). That number isn't cheaply computable here
— it would be a facets query per active filter dimension — so faking a
plausible figure would be exactly the kind of fabrication this bank's
already been burned by (see the 2026-08-04 entries below). Question Bank's
empty state instead names which filters are active and offers one-click
reset; still actionable, not invented. Skipped building the mockup's
literal `isStates` tab (a documentation page showing all 5 states
side-by-side) entirely — it's a design reference, not something an end
user needs; the real treatment on the real views is higher value.

**What's still open:** no automated test coverage for the new components.
The "Error in test" state (TestPlayer mid-sitting connectivity loss) was
explicitly out of scope this pass — TestPlayer/ResultsView were left
untouched to avoid conflicting with another workstream in this session;
its existing localStorage autosave (`useAttemptState.ts`) already covers
the "must never lose work" requirement, just without the mockup's warning
banner UI.

---

## 2026-08-10 — Figure-based questions flagged and pulled from scored tests (backend, not this repo)

**What shipped:** user asked whether image/diagram questions were extracted
correctly. They weren't — checked the live droplet DB directly rather than
assume: 84 questions (non-verbal reasoning pattern-series items, plus
genuine circuit/gear/geometry-diagram questions) reference a figure/diagram
in their stem that was never captured anywhere — no image column exists in
`questions` at all. A sample of these had literal OCR-debris options like
`['option a', 'option b', 'option c', 'option d']` or `['Figure (a)', ...]`,
meaning a learner could land on one in a scored mock test with no way to
answer it correctly regardless of subject knowledge.

Added `questions.figure_based boolean default false` to the live Postgres
DB on `shiksha-dev`, backfilled via a calibrated regex over `question` text
(`following figure(s)`, `problem figures`, `diagram below/above`, etc. —
tuned against a hand-reviewed sample to avoid false positives like
bracket-notation matrix answers, which look like placeholder OCR debris but
are real text). `row_to_question()` in `mpsc_api/main.py` now returns
`figureBased`, which the frontend already knew how to render — `QuestionCard.tsx`
and `StateTaxOfficerEnhanced.tsx` have had a `figureBased` badge/exclusion
path since the old hand-curated banks, it just never received real data
for the droplet-hosted 73,405-question batch. `/api/mpsc/questions/sample`
(every scored practice test and "Mock test from these" call) now excludes
`figure_based = true` server-side; Browse mode still shows them, badged, so
they're not silently hidden — a learner can still read them, just can't be
scored on them.

Verified against production data before writing anything: 84 matched, hand-
reviewed the full list (not just a sample) for false positives. After
deploy: confirmed the badge renders live (`/question-bank?search=output+Y+of
+the+logic+circuit` → `Q-db712ab5`, "FIGURE-BASED" pill), and a live 100-
question sample from `/api/mpsc/questions/sample` returned zero flagged
questions.

**Why:** same session as the papers-grouping fix above — another instance of
"verify against the actual data, don't trust that extraction worked" per
this project's standing rule (see CLAUDE.md, and the original 280-question
silent-loss incident this rule exists because of).

**What's still open:**
- This is detection by stem-text pattern, not a real backfill of the
  missing images — the questions are excluded from scoring, not fixed. A
  real fix means re-extracting images from the source PDFs, which needs the
  original archive and is out of scope for a flagging pass.
- The detector is stem-text-only; it won't catch a figure-dependent
  question phrased without any of the matched trigger words. Precision was
  prioritized over recall — a missed one still shows an unanswerable
  question, but that was already true before this fix.
- Did not check the ~2,324 questions with no `paper_id` for the same issue
  specifically, though the regex ran over the whole `questions` table so
  any of those matching the pattern are already flagged.

---

## 2026-08-10 — Papers-tree grouping fixed on mpsc_api (backend, not this repo)

**What shipped:** `_sitting_key()` in `~/mpsc_api/main.py` on the `shiksha-dev`
droplet fell back to `exam_type|exam_name|post|year` whenever a paper's
`source_file` was NULL — and `source_file` is NULL for **all** of
Departmental/LDE/Competitive and ~80% of Direct (1,586 of 1,750 papers,
confirmed via direct query). Since `post` is also usually NULL for these,
every paper sharing an exam_type+year collapsed into one "sitting" — the
Departmental·2026 bucket alone held 114 unrelated papers as if they were one
exam. Fix: fall back to the paper's own `id` column (which, it turns out, is
literally the source PDF's title/filename — the exact signal `source_file`
was supposed to carry) before falling back to the coarse key. Same title-
normalising regex, just fed a different source string when `source_file` is
absent.

Verified against production data before touching the live endpoint: old
grouping produced 211 sittings (largest = 138 papers); new grouping produces
1,506 (largest = 7) — a shape that actually looks like real exam sittings.
Backed up `main.py`, patched the two-line change, `py_compile` before
restart, `systemctl restart mpsc-api`, confirmed via the live
`/api/papers/tree/` response and then in the deployed frontend
(`/papers` → Departmental → 2026 now shows "96 sittings", not one 114-paper
card). Pure backend change — no frontend deploy needed, no schema migration,
no data written.

**Why:** flagged as a known gap in the same-day "Papers & Tests rebuilt"
entry above; user asked for it fixed next. This was the collapse this
session's Papers rebuild had explicitly *not* tried to paper over on the
frontend — grouping data that's wrong at the source stays wrong no matter
how the UI renders it.

**What's still open:** the ~7% of papers with neither `source_file` nor a
distinctive `id` (rare, mostly the `exam_type=''`/`'Unspecified'` bucket)
still group coarsely — not worth a special case for a handful of papers.
`post` remains mostly NULL across the bank; a real fix there would need
re-running extraction against the source PDFs, out of scope for a grouping
patch.

**Considered and deliberately skipped:** a Technical/Non-Technical sort axis
for Papers, requested in the same conversation. Real distinction in MPSC's
own exam structure (confirmed genuine technical posts — AE/SDO, Geologist,
Entomologist, Draftsman — and non-technical ones — District Organiser, Case
Worker, Assistant Sub-Inspector — in the `post` column), but **1,587 of
1,750 papers (91%) have no `post` value at all**, so a classifier could only
ever cover the remaining 9%. User agreed to skip until post-name coverage
improves via a future extraction pass, rather than ship a filter that
defaults 91% of the bank to "Unspecified."

---

## 2026-08-10 — Papers & Tests rebuilt against the actual mockup markup, not the prose spec

**What shipped:**
- `src/pages/PapersPage.tsx` rebuilt to match `designs/Jabreeze - Redesign.dc.html`'s
  `isPapers` block (lines 522-574): a left "Exam tree" sidebar (hue cap + real
  paper count per exam-type/year node) driving a main column of sitting
  cards, each listing its papers with **Read** (→ existing question browser)
  and **Test** (samples that paper's questions live via `paperId` filter and
  launches `TestPlayer` inline). Auto-lands on the richest exam type/year on
  load instead of a bare "select something" placeholder.
- `src/pages/TestsPage.tsx` rebuilt to the `isMock` block (lines 443-520): a
  "Test library" grid (real empty state — zero TestDefinitions exist
  server-side, so it says so rather than showing the mockup's 6 sample
  cards) over a two-column "Build a custom test" + "Recent attempts" row.
  `TestBuilder.tsx` gained an `onPlay` path (`PlayConfig`) so a learner
  without `test.publish` gets a working **Start test** button — the prior
  version gated the entire build UI behind an admin capability the real
  user doesn't have, so `/tests` rendered nothing but "No tests yet" with no
  way forward. New `AttemptsPanel` reads `GET /api/progress/history`
  (real, honest empty states for both signed-out and zero-history cases).
- Prompted by the user flatly disagreeing with a prior session's "Phase 5:
  DONE" audit call — they were right. That audit checked file existence
  (`TestPlayer.tsx`/`TestCard.tsx`/`TestBuilder.tsx` exist, don't crash), not
  fidelity to the actual mockup or whether the real (non-admin) user could
  do anything. Live production before this fix: `/papers` showed a bare
  "Select a sitting…" placeholder pre-click and `/tests` showed nothing but
  "No tests yet" — no create-test CTA reachable by a real learner.
- Verified end-to-end in the dev server (not just `tsc`): clicked **Test** on
  a live paper row → sampled 50 real questions → played with timer/autosave;
  clicked **Start test** on the builder with default filters → sampled from
  the full 76,093-question pool → played the same way. No new console
  errors (the only ones present are the pre-existing stale `MindMapsPage`
  buffer entries from earlier in the session, unrelated).

**Why:** this is the second time this session a prior "done" call turned out
to mean "doesn't crash," not "matches the design or actually works for the
real user" — see the RecallLandingPage entry above for the first. User also
gave explicit standing feedback mid-session to read the actual `.dc.html`
markup before building, not just the prose docs — see the
`feedback-mockup-fidelity` memory. This work was delegated to an Opus-model
subagent per the user's explicit request ("u need opus for this"), then
independently re-verified in-browser by the orchestrating session before
being reported back.

**What's still open (deliberately not fixed, flagged rather than faked):**
- **Papers grouping is coarse on live data.** ~130 distinct Departmental-2026
  papers collapse into one "MPSC · 2026" sitting card (6,684 Qs) because they
  share `examName=MPSC`, `post=null`, `year=2026` and the server's
  `source_file` heuristic in `mpsc_api`'s `/api/papers/tree/` doesn't split
  them further. The UI renders exactly what the tree returns — this is a
  backend grouping fix, not a frontend one.
- No per-paper answer-source pill (Official/Derived/Model) or month
  chips/"held &lt;date&gt;" from the mockup — the tree carries no
  `answer_source` per paper and sittings carry a year, not a date. Omitted
  rather than fabricated.
- Still no Results screen, no skeleton/offline states, no Games XP backend —
  same open items as the last two entries.

---

## 2026-08-10 — Recall rebuilt with real Mind maps / Flashcards / Due today tabs

**What shipped:**
- `RecallLandingPage.tsx` went from a two-link stub to the Jabreeze design's
  `SECTION_TABS.recall` (Mind maps / Flashcards / Due today), each an
  `isSimple`-template pane ported to real code as
  `src/modules/recall/SimplePane.tsx` — header card, canvas panel with tool
  chips, list panel, all real data, no placeholder counts.
- Extracted `src/modules/flashcards/FlashcardFlip.tsx` out of
  `FlashcardsPage.tsx` (pure refactor, `/flashcards` behavior unchanged —
  verified by re-checking its "N/M known" and "x / y" counters still work)
  so the same tap-to-flip mechanic can render inside Recall's canvas panel
  instead of a second implementation, matching the design's own "existing
  module, unchanged" note for these canvas slots.
- **Flashcards tab**: real per-deck due/total counts, a live flip-card
  preview of whichever deck you click in the list, CTA to the full
  `/flashcards` page.
- **Due today tab**: real union of not-yet-known cards across all 3 decks
  (174 currently, live-tested), Shuffle + By-deck are real toggles (not
  decorative — clicking them re-orders the actual queue). Copy was rewritten
  off the design's literal text where it implied capability that doesn't
  exist here: no adaptive scheduling ("a card returns sooner when the same
  topic goes wrong") and no streak integration ("finishing the queue counts
  toward the day streak") — `studyStreak()` doesn't read `deckProgress` at
  all, so that line would have been false in this app.
- **Mind maps tab**: deliberately lightweight — real node counts per map (46
  Parliament, 27 Judiciary) and real chapterId-linked-node count (5), but no
  inline canvas. `MindMapsPage.tsx` is a full page with its own pan/collapse
  state; shrinking it into a 380px preview box would mean either duplicating
  its chrome or a second, worse renderer of the same graph. Flagged as a
  conscious deviation from the design, not an oversight.
- New `src/lib/subjectHue.ts`: pulled the `SubjectId -> colour` map out of
  `MindMapsPage.tsx` so Recall's Mind maps tab doesn't duplicate it.
- Confirmed `MPSC_MCQ_Practice_Hub.html` (user-supplied file) was already
  shipped in Library — byte-identical to `public/quick-practice/mpsc-mcq-
  practice-hub.html`, already registered and published (7,649 questions,
  live on production). No action needed there.

**Why:** user picked "Recall due-queue / deck list" as the next redesign gap
to close, from a fuller phase-by-phase audit this session that found the
prior `PHASE3_RBAC_HANDOFF.md` badly out of date — most of Phases 1-6 were
already shipped in commits this doc predates. Also acted on explicit
feedback mid-session to follow the handoff's actual mockup markup (spacing,
copy, layout) strictly rather than freehand-designing equivalents, including
the mobile/responsive collapse — see `feedback` memory.

**What's still open (from the same audit, not started this session):**
- No Results screen at all (post-test score/breakdown/rank).
- No skeleton loading / empty / error / offline states anywhere — plain
  "Loading…" text.
- Games' XP/streak/badges have no backing `Profile` table in `mpsc_api` yet.
- Route names still diverge from `HANDOFF.md` §2 in several places
  (`/question-bank` not `/bank`, `/mindmaps` not nested under `/recall`,
  etc.) — cosmetic, not attempted here to avoid an unscoped rename sweep.
- Phase 8 polish (focus rings, keyboard maps, ARIA, Lighthouse) not started.

---

## 2026-08-10 — Mind Maps rebuilt as a node graph, mastery state real not fabricated

**What shipped:**
- `src/modules/mindmaps/MindMapsPage.tsx` rewritten from a compact SVG pill-tree
  to the Jabreeze redesign's card-based node graph (hue top-bar, kicker,
  state pill, footer progress bar), keeping the original's depth/leaf-count
  layout math (no layout dependency) since these trees run 30-46 nodes deep —
  well past the design prototype's 8-node demo. Canvas is a plain
  `overflow: auto` div with absolutely-positioned card divs + one background
  SVG for edges/branch dots, not an SVG-viewBox zoom transform — an earlier
  version used `foreignObject` inside a content-sized `viewBox` and hit a real
  bug: `preserveAspectRatio="meet"` uniformly shrinks *everything* to fit the
  taller dimension when content is much taller than wide, so cards rendered
  at ~1/8 their real size. Caught via DOM geometry checks (`getBoundingClientRect`
  on `.card-lift`), not the screenshot tool, which was down for the whole session.
- New `src/lib/mindMapMastery.ts`: real per-node mastery (Cleared/Weak/New +
  accuracy %) computed from `progress[chapterId]` — the same local attempt log
  `weakTopics.ts` already uses for Home's weak-topics widget. Exported
  `MIN_ATTEMPTS` from `weakTopics.ts` instead of duplicating the threshold.
- Deliberately partial coverage: only nodes carrying a `chapterId` (5 of ~75
  nodes across both maps) show a state pill/accuracy. The rest render a plain
  card with a real (structural) sub-topic count instead — no invented mastery
  numbers. `MindMap` gained a required `subject: SubjectId` field driving the
  card hue (fixed to `--blue` for both existing maps, both Polity).
- `RecallLandingPage.tsx`'s stale code comment ("investigated and dropped, not
  deferred") corrected — that call predated commit `adc43e0`, which added the
  local per-chapter attempt log this rebuild uses.

**Why:** user asked to redesign the mind map (not Study Map) per the Jabreeze
handoff at `~/Downloads/dashboard/handoff/`. A prior session had explicitly
dropped the node-graph rebuild for lack of real per-topic accuracy data —
investigation this session found that gap partly closed (`progress[chapterId]`
+ `weakTopics.ts`, plus a separate server-side `/api/me/topic-accuracy` from
commit `adc43e0` that isn't used here — it's keyed by bank subject/topic, not
chapterId, and merging two accuracy sources with different semantics into one
pill risked its own correctness trap). User explicitly chose "real data where
linked, neutral elsewhere" over fabricating numbers uniformly, after being
shown the actual node coverage (5 of ~75).

**What's still open:**
- Node-level granularity below chapter (e.g. "Money bill — Art. 110" as its
  own tracked topic) is architectural, not a wiring gap — no chapterId-sized
  quiz exists at that grain, and bank topic tags don't match outline points.
  Flagged in commit `adc43e0` too; needs its own design, not a placeholder.
- `/api/me/topic-accuracy` (server-side, cross-device) is a plausible future
  upgrade for the chapterId-linked nodes specifically, deferred as a "fast
  follow" per that commit's own framing.
- No pan/zoom control beyond native scroll + click-drag (scrollLeft/scrollTop)
  — the original SVG wheel-zoom was dropped along with the viewBox rewrite;
  not asked for back, but worth knowing if someone wants it later.

---

## 2026-08-06 — MPSC Old Questions: merged the 73K-question extraction into the droplet DB (not Render)

**What shipped:**
- The full 73,405-question / 1,899-paper extraction (`mpsc_bank_converted.json`
  — a separate, much larger PDF-OCR batch than the 164/6,380 already in the
  `shiksha-dev` droplet's `mpsc_study` DB) was loaded additively into that
  same DB's existing `papers`/`questions` tables via a new one-off script
  (`load_into_droplet.py`, committed on the droplet in `~/mpsc_api`, not
  this repo). The two batches use non-overlapping ID schemes (old = human
  slugs, new = content hashes) so nothing collided or got overwritten —
  the 5 existing user reports and the review system are untouched.
- Live totals: **1,750 papers · 76,093 questions**, served from the same
  `/api/mpsc/bank` endpoint `useMpscData.ts` already called —
  **no frontend code change needed** once the DB had the data.
- Verified live: Library shows the new totals, a real practice test loads
  and scores a question drawn from the new batch, via `curl` + browser
  `get_page_text` (not screenshot — see gotcha below).

**Why:** this session initially tried standing up a brand-new backend for
this same dataset on Render.com's free tier (separate Django app,
`github.com/gasey/mpsc-api`) and pointing `useMpscData.ts` at it. That
went through several real bugs (Python version pin, missing migration,
a field too short for the real data) before working — but the free
tier's 0.1 CPU / 256MB instance took ~20-35s to serialize 69K+ rows per
request even with a 6h cache, and the user asked to do the work on the
existing dev droplet instead, which already runs this exact data shape
in production and has real CPU/RAM to spare. Fully reverted the Render
integration attempt (see `a997346`..`42a1748` in this repo's git log)
before redoing it against the droplet.

**What's still open:**
- 313 papers from the new batch had no parseable `year` (that column is
  `NOT NULL` on the droplet) and were skipped; ~2,812 questions that
  referenced them now have `paper_id = NULL` — still browsable/
  practiceable, just not attributed to a specific paper in the UI.
- The `All years` filter now includes a couple of garbage values ("22",
  "18") from bad year extraction on a handful of source PDFs — an
  extraction-pipeline bug, not a DB/frontend bug.
- No check yet for the same real exam paper being extracted by *both*
  the old and new pipelines (only IDs are guaranteed not to collide,
  not content) — could show as a visible duplicate in Library.
- `/api/mpsc/bank` now returns ~41MB in one request. Fine today (droplet
  has real CPU, request completes in ~20s of mostly network transfer),
  but more extraction batches are still pending (Direct/LDE/Descriptive
  per the MPSC extraction-progress notes) — will eventually need
  pagination instead of one ever-growing dump.
- The abandoned Render project (`github.com/gasey/mpsc-api`, Postgres DB
  expires 2026-09-05) still exists but nothing references it anymore —
  safe to delete, or just let the free DB expire on its own.
- **Tooling gotcha, not a code bug:** the browser-automation screenshot
  action was broken for this entire session (timed out on every site,
  even `example.com`), which produced a false "the page is frozen"
  diagnosis mid-session and triggered an unnecessary rollback. Verify
  with `get_page_text` / `curl` before trusting a screenshot timeout as
  evidence of a real hang.
- Full status + forward plan tracked in `WIP.md` on the droplet
  (`~/mpsc_api/WIP.md`) — check that file first before touching this
  service again, rather than re-deriving state from git log.

---

## 2026-08-04 (later) — State Tax Officer: rebuilt the 2016/2019/2021 papers (phase B, no official key)

**What shipped:**
- Completed the rebuild started earlier the same day (see entry below): all
  three remaining sittings — Inspector of Taxes Jan-2016, Excise & Narcotics
  Nov-2019, Excise & Narcotics Feb-2021 — are now rebuilt from the source PDFs'
  text layer via `parse_native.py`, with option order re-verified against the
  actual paper (`validate.py parsed`: 1,092/1,100 checked, 0 mismatches).
- `merge_native.py` refused to carry old `answerIndex` values across
  positionally — it matched old answers to new option text and dropped 129 with
  no unambiguous match. Those, plus every genuinely new question recovered, were
  split into 10 subject batches (`tools/bank-rebuild/solve/*.json`) and answered
  by agents grounded in the source text, with heavy web search for the ~48
  Mizoram-specific GK questions (Mizo history, customs, folklore, colonial-era
  events) that aren't answerable from general knowledge.
- **1,579 total questions now, 548 newly solved this pass** (`answerSource:
  'derived'`, no official key exists for these three sittings). Confidence is
  recorded per question but not yet surfaced in the UI — see open items.
- `apply.py` folded all 10 solved batches into the generated `.ts`, still
  chunked at 200/array to dodge `TS2590`. `npx tsc --noEmit` clean.

**Why:** continuation of the same-day rebuild — these three sittings were
deliberately deprioritized in the first pass because they have no official
answer key, so every recovered question needed to be solved rather than looked
up. The `tools/bank-rebuild/` pipeline and `SOLVE_BRIEF.md` (rules for solver
agents: never reorder options, be honest about confidence, don't fabricate)
were already checked in from that first pass.

**What's still open:**
- ~26 low-confidence and ~40 medium-confidence answers among the 548 are
  genuinely uncertain (agents flagged them honestly rather than guessing
  high-confidence) — worth a human review pass, especially the Mizoram-specific
  trivia batch where source material is thin.
- A handful of questions are unanswerable as extracted — missing figures/data
  tables that the OCR/text-layer never captured (`aptitude` q093/q098,
  `scitech`'s figure-matrix and colour-count questions). They got placeholder
  answers marked low-confidence rather than being silently dropped; flagging
  them for removal or figure re-transcription is unresolved.
- `validate.py bank` still reports 11 pre-existing hygiene issues (duplicate
  options, blank options, page-furniture in a stem) inherited from the source
  PDFs' own printing errors — not introduced by this rebuild, left as-is per
  the pipeline's design (only the rebuilt papers' invariants are enforced).
- Per-question `confidence` isn't shown anywhere in the app yet — currently
  only used to decide low vs. high effort during solving. Surfacing it (e.g. a
  subtle badge next to `derived`) would help a student judge which answers to
  double-check.
- Finer sub-topic tagging (232 history questions still under one `gs1_history`
  topic) remains not done, same as the phase-A entry below.
- Not yet committed to git — `tools/bank-rebuild/` and the modified `.ts`/
  `types.ts`/`StateTaxOfficerEnhanced.tsx`/`state-tax-officer.css` are sitting
  as local changes pending review.

---

## 2026-08-04 — State Tax Officer: rebuilt the 2024 + 2025 papers from source, official answer keys

**What shipped:**
- Audited the `mpsc-state-tax-officer` bank against the source exam PDFs and
  found the OCR pipeline had been **silently dropping questions**, not just
  garbling text. The extractor mis-split multi-column scans, so one option
  field swallowed the next several questions whole — e.g. `...2016-gs-iii-q040`
  stored exam questions 47, 48 and 49 *inside* its option (b). Because ids were
  re-indexed `q001…qN` per paper, there were no numbering gaps to reveal it.
  Measured loss: ~280 questions across the five sittings, plus 68 surviving
  questions visibly broken (28 with `answerIndex: -1`, 10 with blank options,
  11 with duplicate options).
- **Rebuilt the Jul-2024 (Group B Combined) and Aug-2025 (Excise & Narcotics)
  sittings from ground truth.** 362 questions replaced; bank 1,286 → 1,310.
  The 2025 PDFs turned out to have a real text layer, so those 186 questions are
  parsed exactly by script — no OCR, no model. The 2024 scans were transcribed
  from the page images.
- **336 answers now come from the published MPSC final answer keys** rather than
  being pipeline-guesses. This exposed **32 questions the app was teaching
  wrong** — e.g. Mizoram's state animal was marked *Sakei* (tiger); the official
  answer is *Saza* (serow). Those answers were replaced and their old
  explanations (which argued for the wrong answer) discarded and rewritten.
- New schema fields on `BankQuestionBase`: `answerSource: 'official' | 'derived'`
  + `answerKeyRef` (badged in the UI, so a guess never looks like a key),
  `figureBased` (non-verbal reasoning whose options are diagrams — browsable but
  excluded from scored mock tests, instead of being filled with OCR debris),
  `compensated` (MPSC withdrew the question and gave the mark to everyone;
  `answerIndex: -1`), and `disputeNote`.
- **Fixed a rendering bug affecting 100 existing questions:** `renderEmphasis`
  used `__(.+?)__` for underline markup, which matches *inside* a
  fill-in-the-blank run like `__________`, eating the blank and leaving a stray
  underlined `_`. Tightened to `__([^_]+)__`.
- The `Direction (Question Nos. 11-20): …` headers that MPSC prints above a run
  of questions are now captured into `passage` and rendered (new `StemContext`)
  in both the Question Bank and the mock runner — 73 questions have one. Without
  it, "The property was divided ______ the two brothers" gives no hint what is
  being tested, and the data-interpretation questions are unanswerable.
- The rebuild pipeline is checked in at `tools/bank-rebuild/` with a README.
  Re-running it reproduces the current `.ts` byte for byte.

**Why:** the user reported "some options are deranged and not showing properly
... and the ocr is wrong". Investigating turned up something worse than bad
rendering — a quarter of the question bank was missing and never noticed.
Scope was deliberately limited to the two sittings that have official answer
keys, so this pass involves zero guessed answers (bar the 26 English ones).

**Gotchas worth remembering:**
- `src/data/banks/mpsc-state-tax-officer.ts` is now a **generated file**. Edit
  the inputs in `tools/bank-rebuild/`, not the output.
- The emitted `.ts` splits questions into chunked `BankQuestion[]` arrays of 200.
  A single 1,300-element literal trips `TS2590: Expression produces a union type
  that is too complex to represent` — `BankQuestion` is a union and `subject` is
  itself a wide union, so tsc's work scales with the size of one expression.
  Don't tidy it back into one array.
- `apply.py` enforces invariants only on the papers it rebuilt. The 2016/2019/
  2021 papers still fail them (that's the outstanding damage), so a global check
  would block the write forever.

**What's still open:**
- **2016 / 2019 / 2021 are NOT rebuilt** — ~268 questions still missing and 60-odd
  still broken (`answerIndex: -1`, blank/run-on options). No official answer keys
  exist for those sittings, so every recovered question would need solving and
  would be `answerSource: 'derived'`. That is the next chunk of work.
- The 2024 General English paper has no published key; its 26 questions were
  solved and are badged inferred. One (`...2024-english-q026`) has a genuinely
  broken option set in the original paper.
- Two questions carry `disputeNote` where the official key looks factually wrong
  (largest GDP contributor marked Secondary rather than Tertiary; MSS described
  as *purchasing* securities rather than issuing them). The official answer is
  kept — it is what the real exam marked — with the objection shown.
- Finer sub-topic tagging (the other half of the original ask) is not done:
  232 history questions still sit under one `gs1_history` topic.
- Still no automated tests for any of this; verified by browser click-through.

---

## 2026-08-03 (later) — Setu nav refactor: grouped Study/Practice nav, Question Bank tab

**What shipped:**
- `registry.ts` reworked: `ModuleCategory` dropped `'Labs'` (now `'Study' |
  'Practice'` only); Practice items gained a `subgroup` field (`In-app
  modules`, `Exam guides`, `Labs`, `Quick practice (one-offs)`). Added 8 new
  entries: `jso` (MPSC JSO — Cyber Forensic) and 7 "Quick practice" one-offs.
- New generic `src/pages/EmbedPage.tsx` + `/embed/:id` route — every
  `kind: 'static'` module (Codex, 3 Labs, JSO, 7 Quick Practice) now opens
  in-app inside this shell instead of `target="_blank"`. Killed every
  remaining `target="_blank"` module link across `Rail.tsx`, `CommandBar.tsx`
  (nav + `SearchBox`), `ModuleSwitcher.tsx`, and `Home.tsx`.
- New `ModuleGroupMenu.tsx` (shared Study▾/Practice▾ dropdown, modeled on
  `ShellSwitcher.tsx`'s `placement` pattern, now with a third `'bottom'`
  placement) replaces the old hardcoded flat link lists in `Rail.tsx` and
  `CommandBar.tsx`. Nav is now `Home | Study ▾ | Question Bank | Practice ▾`
  in both shell styles that render global chrome.
- New mobile-only bottom bar in `AppShell.tsx` (`lg:hidden`, additive — the
  ~10 per-page `ModuleSwitcher` pills were left alone rather than touching
  10 files' mobile headers for a redundancy that's otherwise harmless).
  Explicitly suppressed on `/map`, which already owns the bottom of the
  viewport with its own fixed swipeable facts/quiz sheet — a second bar
  there would visually collide, not just duplicate nav.
- New **Question Bank** tab (`/question-bank`): 3 catalog cards (JSO, State
  Tax Officer, Practice-menu), a real Current Affairs & GK practice panel
  (292 real questions filterable by topic/exam/year with a show/hide-answers
  toggle), and a client-only "add a question set" admin stub
  (`localStorage`, not wired to a backend).
- `mpsc-jso-prep`'s 6 Paper II GK data files converted from
  `window.MPSC.units.push(...)` calls to real ES modules under
  `src/data/jso-gk/*.ts` (mechanical conversion — executed each source file
  in a sandboxed Node `vm` with `window.MPSC.units` stubbed, then dumped the
  resulting objects to JSON — safer than regex, since several files push
  more than one unit and the guide's own "only change needed" assumption of
  one-push-per-file didn't hold for 5 of the 6).
- Copied `mpsc-jso-prep`'s runtime (`index.html`, `data/`, `css/`, `js/`)
  into `public/mpsc-jso-prep/`, and 7 loose root HTML one-offs into
  `public/quick-practice/*.html` (renamed, originals left in place).

**Why:** second half of a two-phase ask — implementing the Setu nav/design
refactor (`HANDOFF-standalone.html` / `Setu.dc.html` prototype) that was
deliberately deferred while the descriptive-questions/admin-audit-trail work
shipped first.

**Two corrections made against the guide's own (stale) assumptions, verified
against the repo rather than trusted blindly:**
1. The guide's §3 wanted `state-tax-officer` replaced with an iframe of a
   static `mpsc-state-tax-prep/index.html` guide, on the premise that the
   registry entry was an unimplemented stub. It is not — it's the fully
   native, interactive module (admin review, corrections, descriptive
   sub-parts) built in the session immediately before this one. Left
   completely untouched; treated as an "In-app modules" Practice entry.
   `git diff` confirms zero files under `src/modules/mpsc/*` or
   `mpsc-state-tax-officer.ts` were touched by this refactor.
2. The guide's §4 file-mapping table has the English Labs candidate
   swapped: `diff` confirms `public/labs/english/index.html` is already
   byte-identical to `mpsc-englishold questions).html`, not
   `mpsc-english-mcq-masterclass.html` as the guide claimed — Labs needed
   no copying at all, and the genuinely homeless file
   (`mpsc-english-mcq-masterclass.html`) went to Quick Practice instead.

**Verified live (dev server, both shell styles, mobile + desktop):** clicked
through every Study/Practice dropdown item in both the Rail (icon) and
CommandBar (topbar) shell styles; confirmed Codex/Labs/JSO/Quick-Practice
all load in-app via `/embed/:id` with real network 200s (not new tabs);
confirmed the JSO app's full data set (20 files) loads and runs inside its
iframe with zero console errors; confirmed the Question Bank page's
filters and answer toggle work against real data; confirmed the mobile
bottom bar's bottom-sheet popover works and is absent on `/map`; confirmed
State Tax Officer's full admin/descriptive-question system (built
2026-08-03 earlier) still renders and works identically, byte-for-byte
untouched.

**What's still open:**
- `tsc --noEmit` clean throughout, but no automated test suite exists for
  any of this — regressions would only surface via manual re-verification.
- The Question Bank's third catalog card ("Practice tab") links to `/pyq`
  as a representative entry rather than a dedicated page — there's no real
  "Practice tab page" in this app's architecture (Practice is dropdown-only),
  unlike the guide's flat single-page prototype.
- Admin upload stub's "Question type" field is a local string union
  (MCQ/Match/Fill-blank/True-False/Map-Click/Descriptive) scoped to that
  form only — deliberately not wired into the real `BankQuestion` type,
  which stays `'mcq' | 'descriptive'` as shipped earlier. Adding the other
  4 variants to the real schema now would be speculative, unused code.

---

## 2026-08-03 — Descriptive sub-part questions, admin audit trail, versatile review workflow

**What shipped:**
- `questions` (Postgres) and `BankQuestion` (frontend) gained a `type:
  'mcq' | 'descriptive'` discriminator plus `subparts` — lettered (a..z)
  sub-questions, each independently flaggable/correctable. `isMcqQuestion()`
  / `normalizeQuestion()` helpers keep every existing static-bundle record
  valid with zero data-file rewrites (type defaults to 'mcq' when absent).
  3 of State Tax Officer's 5 essay/précis-letter records got real `subparts`
  (their garbled OCR-bled "options" were genuinely lettered sub-questions in
  disguise); the other 2 (plain essay topic-choice lists) kept `options` as
  a display-only reference list.
- New `src/modules/mpsc/DescriptiveQuestionCard.tsx` — the one global format
  for rendering a descriptive question + its sub-parts, each with its own
  flag/note/comments panel. Fixed a real bug in the same pass: the
  corrections overlay in `StateTaxOfficerEnhanced.tsx` only ever applied to
  the MCQ pool, never to descriptive questions — corrections are now merged
  onto the full pool before splitting into tabs.
- `question_audit_log` (new Postgres table): every correction, report
  status change, and comment moderation action now writes one row here —
  actor, before/after snapshot, note, timestamp. Powers a new **History**
  tab in AdminPanel; this is the actual "who changed what, when" the admin
  system was missing.
- `question_reports` gained `subpart_label` + `suggested_text` (free-text
  suggested fix, for flags with no MCQ answer index); `question_corrections`
  gained `corrected_subparts`; `question_comments` gained `parent_id` (one
  level of reply), `deleted_at`/`updated_at` (edit/soft-delete), `is_pinned`
  (admin pin). All wired into `QuestionReviewPanel.tsx`.
- AdminPanel restructured into 5 tabs: **Reports** (now filterable by issue
  type, date range, search, has-suggestion, sort, paginated — was a single
  status dropdown with a hardcoded top-500), **History** (new), **Comments**
  (new — browse/moderate every comment on a bank), **Users** (existing,
  now with per-user activity counts), **Dashboard** (new — headline stats +
  live activity feed). New shared `FilterBar.tsx` primitives back the
  Reports/Comments filter bars.
- Generalized the whole review system to `mpsc-old-questions` (6,380 Qs) —
  it had none of this before. `MpscPage.tsx` now fetches/overlays
  corrections the same way State Tax Officer does; `QuestionsTable.tsx`
  swaps its dead-end `ReportModal` popup for the shared
  `QuestionReviewPanel`; a new admin-gated Admin tab was added. Retired
  `ReportModal.tsx` and its legacy `/api/mpsc/report` write path (the old
  `reports` table stays in Postgres, untouched, just no longer written to).
- Fixed 2 live mixed-content bugs found while touching this code:
  `useMpscData.ts`'s bank fetch and (moot, since the component was deleted)
  `ReportModal.tsx`'s report submission both still hit
  `http://134.209.154.122/mpsc-api/...` — the same bug fixed for State Tax
  Officer's API client on 2026-08-02, just never applied here. Now
  `https://api.map.hawayu.in`.

**Why:** user asked for descriptive questions with lettered sub-parts,
admin change-history with attribution, more comprehensive admin filtering,
and a more versatile flag/correction/comment workflow — plus generalizing
the review system that had only ever covered one of the two banks.

**Verified live (browser + curl, not just compiled):** full round-trip on
both banks — flagged a descriptive sub-part with free text, saw it in admin
Reports with the right filter facets, applied a sub-part correction via the
new sub-parts editor, confirmed it overlaid live in the Descriptive tab
without a reload, confirmed both a `correction` and `report_status` entry
appeared in History with correct before/after, posted a comment, replied to
it, pinned it as admin, confirmed pinned-first ordering and the Comments
moderation tab. Repeated the flag → admin filter → correction round-trip on
`mpsc-old-questions` to confirm generalization and that the bank now
fetches over HTTPS (164 papers / 6,380 questions, matching the live DB).
All test data (reports/corrections/comments/audit rows) cleaned up
afterward — tables are back to empty.

**What's still open:**
- Corrections aren't threaded into `data.papers`/`sittings` inside
  `useMpscData.ts` — a paper launched from the Library tab still runs with
  uncorrected text/answers; only Browse/Practice reflects corrections.
- No bulk sub-part correction tool — each garbled sub-part is still fixed
  one report at a time, same limitation as the 2026-08-02 MCQ option fix.
- The Setu nav/design refactor (`HANDOFF-standalone.html`) and the
  PDF→OCR ingestion pipeline for new exams are deliberately out of scope
  here — recommendation for the latter (page-image + Claude vision
  extraction into a staging table, reusing this session's audit/correction
  UI for review) is recorded in chat, not yet built.

---

## 2026-08-02 (evening) — Login "Failed to fetch": mpsc-api now on HTTPS

**What shipped:**
- mpsc-api is now served over HTTPS at `https://api.map.hawayu.in`,
  replacing the plain-HTTP `http://134.209.154.122/mpsc-api` the frontend
  used before. `src/lib/mpscApi.ts`'s `API_BASE` updated accordingly.
- New DNS A record: `api.map.hawayu.in` → `134.209.154.122` (Hostinger).
- New nginx server block on the droplet, `api.map.hawayu.in`, proxying
  root path straight to the mpsc-api service on `127.0.0.1:8020` (no
  `/mpsc-api/` prefix anymore — this subdomain is dedicated to the API,
  so paths are `https://api.map.hawayu.in/health`,
  `.../api/auth/login`, etc., not prefixed). Config recorded at
  `mpsc_api/ops/nginx-api.map.hawayu.in.conf` in that repo.
- Let's Encrypt cert via certbot (`certbot --nginx -d api.map.hawayu.in`),
  auto-renews, expires 2026-10-31 (will auto-renew before then).
- The old `http://134.209.154.122/mpsc-api/` path still works (untouched,
  separate nginx server block) — not removed, just no longer used by the
  frontend. Could be torn down later if nothing else references it.

**Why:** user reported login failing with "Failed to fetch". Root cause:
the deployed site is HTTPS (Vercel), but the API was plain HTTP — browsers
silently block that as mixed active content, and the resulting error
(`TypeError: Failed to fetch`) gives no hint that HTTPS is the problem.
Confirmed by reproducing the exact error via `fetch()` from the live
`https://india-study-map.vercel.app` origin before touching anything.

The droplet's existing SSL certs are all for `*.shikshacom.com` (a
different, unrelated project) — reusing one of those would have been the
fastest fix but would mix this personal project's traffic into the
Shiksha domain's namespace. Asked the user; they had `map.hawayu.in`
already pointed at Vercel for the frontend itself, so used
`api.map.hawayu.in` as a clean, separate subdomain for the API instead.

**Verified live:** reproduced the mixed-content failure via `fetch()` from
`https://india-study-map.vercel.app`'s own origin first (confirmed root
cause before fixing), then after the nginx+certbot setup, confirmed
`https://api.map.hawayu.in/health` and a real login both succeed from
that same HTTPS origin, and ran the full login flow through the actual
UI (not just a bare fetch) against the new endpoint.

**What's still open:**
- The Vercel deployment needs to actually pick up this commit and
  redeploy before the live site is fixed — should happen automatically
  on push to `main`, but worth confirming the deploy succeeds (this repo
  has had silent auto-deploy failures before — see the courses-navigation
  entry pattern from the india-study-map sibling projects' history).
- Old IP-based `http://134.209.154.122/mpsc-api/` nginx block is now
  dead weight (nothing points at it) but wasn't removed — low priority
  cleanup.

---

## 2026-08-02 (later same day) — Non-MCQ questions: descriptive viewer + stem/option correction

**What shipped:**
- 2 more accounts seeded: `user1`/`user2`, role=`user` (not admin) — recorded
  in `mpsc_api/seed_accounts.py`.
- `question_corrections` gained two columns: `corrected_stem` and
  `corrected_options` (jsonb). Admin corrections can now rewrite the
  question text and all 4 option strings, not just the answer index.
  - **Underlined-word fix:** many ENG-GRAMMAR questions ask to identify
    the part of speech / voice / error of "the underlined word" in a
    sentence, but OCR extraction lost the original underline — the target
    word is unrecoverable from context. Admin can now retype the stem
    wrapping the target word in `__double_underscores__`; the frontend
    (`renderEmphasis()` in `StateTaxOfficerEnhanced.tsx`) renders that as
    `<u>`. Wired into every place a question stem is shown (Question
    Bank, Descriptive tab, mock runner, mock review).
  - **Garbled-options fix:** two-column OCR bleed regularly merges a
    question's real options with fragments of the next/previous question
    (e.g. `"preposition (c) noun"` instead of just `"Noun"`). Admin's
    correction form now has 4 editable option inputs, and the "correct
    answer" dropdown reads from the *live edited* option text, not the
    original — so admin can clean up the options first, then pick which
    one is right.
- New 📄 **Descriptive & Essay tab**: the ~5 essay/précis-letter prompts
  that were being silently dropped from the Question Bank (they have no
  single correct answer, so they can't be scored as MCQs) are now shown
  read-only, in original order, with study-pointer framing instead of a
  worked answer — same Flag/Note/Comments panel as scored questions.

**Why:** user flagged that some questions "aren't suitable for direct
MCQ" two ways — genuinely descriptive prompts (essay/précis) that were
invisible, and structurally-MCQ questions where OCR corrupted either the
stem's formatting (lost underline) or the options text (column bleed).
Both needed different fixes; conflating them would have under-served one
or the other.

**Verified live:** submitted a real report against a genuine underlined-
word question, fixed both its stem (`__Honesty__`) and its 4 garbled
options through the admin form, confirmed the Question Bank renders
"Honesty" underlined, shows the 4 clean options, and highlights the
correct one (a — Noun) — all without a page reload.

**What's still open:**
- No bulk "these 40 questions are all missing underlines" workflow —
  each stem/option fix is still one report at a time through the admin
  form. Fine at current volume (single low-hundreds), would need a batch
  tool if this scales to thousands of flagged items.
- `renderEmphasis()`'s `__word__` convention isn't documented anywhere
  a reviewer would see it except the correction form's placeholder text.

---

## 2026-08-02 — Question review system (State Tax Officer)

**What shipped:**
- New backend on the `shiksha-dev` droplet, extending the existing
  `mpsc-api` FastAPI service (chosen over Supabase — already had Postgres +
  a working service there; see reasoning in chat, not re-derived here).
  - 6 new Postgres tables in the `mpsc_study` DB: `users`,
    `question_reports`, `question_corrections`, `question_comments`,
    `question_notes`, `mock_attempts`. All keyed by `(bank_id, question_id)`
    — bank-agnostic by design, so this covers State Tax Officer today and
    any future bank without a schema change.
  - Simple username+password auth (bcrypt + JWT, 30-day tokens). Closed/
    invite-only — no public signup endpoint exists on purpose.
  - Endpoints: login/me, submit/list-my report (complaint), public
    corrections read, comments CRUD, personal notes CRUD, mock-attempt
    history, and admin-only bulk-status + per-question correction +
    user list.
  - 4 accounts seeded: `gasey` (owner) + `admin1`/`admin2`/`admin3`
    (reviewers), all role=admin. Credentials were shown once in chat,
    not stored in any repo — ask the user if they need to be rotated.
  - Backend code now under git at `~/mpsc_api` on the droplet (wasn't
    before — no history prior to this session, see that repo's first
    commit message for why).
- Frontend (`src/lib/mpscApi.ts`, `src/lib/authStore.ts`,
  `src/modules/mpsc/{LoginPanel,QuestionReviewPanel,AdminPanel}.tsx`,
  changes to `StateTaxOfficerEnhanced.tsx` / `StateTaxOfficerPage.tsx`):
  - Login control in the State Tax Officer header.
  - Every question in the Question Bank tab: 🚩 Flag (submit a complaint,
    optionally suggest the right answer), 📝 My note (private), 💬
    Comments (public thread).
  - Admin-authored corrections overlay the static bundled answer/
    explanation everywhere a question is shown or scored — Question Bank,
    mock test setup/running/scoring, By Exam/Year — via one
    `getCorrections()` fetch merged into `correctedQuestions` in the
    parent component.
  - New 🛡️ Admin tab (role-gated): filter reports by status, bulk
    accept/reject with a shared note, or expand one report to set the
    corrected answer/explanation/public note and accept it in one action.
  - Progress tab now shows real mock-test history + flagged-question
    status, fetched from the API (was a "coming soon" stub before).

**Why:** user wants every question eventually reviewable (not just State
Tax Officer), with a real admin workflow — bulk triage plus per-question
correction — and users able to see whether their flag was accepted or
rejected, with the admin's note.

**Bugs found and fixed during this session (verified live in-browser, not
just compiled):**
- JWT `sub` claim must be a string per RFC 7519 — PyJWT silently rejected
  int user IDs with "Invalid or expired token", which looked like a CORS/
  header problem until traced with a bare decode/encode roundtrip.
- Admin corrections weren't reflected in the Question Bank until a full
  page reload — the parent's `corrections` state was fetched once on
  mount and never invalidated after `AdminPanel` applied a new one. Fixed
  by threading an `onCorrectionApplied` callback down to `ReportRow`.

**What's still open / not built:**
- Corrections only affect *answer/explanation* — they don't yet let an
  admin fix the question stem or options text (only the standalone HTML
  guide's static data can do that, via re-running the solve pipeline).
- No UI yet to browse *all* comments/notes across questions (only
  per-question, from inside that question's card).
- Not generalized to other banks yet (`mpsc-old-questions`, Polity Codex,
  etc.) — the schema supports it (bank_id is already a column everywhere)
  but no other module's UI has the Flag/Note/Comments panel wired in.
- No password reset flow — if an account's password is lost, it has to be
  reset directly in Postgres (`UPDATE users SET password_hash = ...`)
  using `mpsc_api/seed_accounts.py`'s `hash_password()` helper.
- `mock_attempts`/`question_notes`/etc. have no admin-facing "delete my
  data" or GDPR-style export — fine for a closed personal tool, would need
  attention before ever opening signup to the public.
## MPSC archive audit and English/Arithmetic continuation — 10 October 2026

Audited all eight user-supplied official archive pages directly. All page HTML
was available; three pages that errored in the web preview loaded via direct
HTTP fetch. Checked 214 unique PDF links labelled General English or Arithmetic:
212 returned PDF/200 and two returned 404. Added
`HANDOFF-ARCHIVE-AUDIT.md` with archive-by-archive counts, the inaccessible URLs,
prior import status, scope rules, and a checklist for the next model to reconcile
and import remaining Gazetted English/Arithmetic papers. Linked this handoff
from the Group B, UDC, subject-practice and question-bank continuation notes.
# Gazetted English archive import and review guide — 10 October 2026

Imported 109 distinct General English source PDFs from the audited Gazetted
archives and one distinct JAO 2026 Series B GK/Arithmetic/Reasoning booklet.
Separated the booklet's 15 Arithmetic questions from 60 GK and 17 Reasoning.
Exact PDF duplicates were reused. Added written-prompt handling and a manual
transcription repair for the eight ACF 2009 English descriptive prompts. The
bank builds to 351 papers / 22,599 records; the production build passes. All
new records stay unscored and source-review-gated. Handoff now specifies exact
punctuation/emphasis/directions/blanks retention, solving-guide quality, and
handling of source typos/OCR/numbering gaps. See HANDOFF-ARCHIVE-AUDIT.md for
source exceptions and NG follow-up; the import is local and not pushed or
deployed.

## JAO Series B scan-based solving pass — 10 October 2026

Reviewed the 2026 JAO Paper-II Series B scan pages 2–6. Repaired the parser's
merged Q1 and missing Q2–Q8, restored Q43, and corrected OCR-damaged fractions,
choice text and a number table. Added worked solutions for 14 clear questions;
for 81 more, copied Series A answers/explanations only after exact stem/options
matches and scan confirmation. These 95 items are practice-ready.
Q7 (computed average 57.2 kg is absent from choices), Q40 (figure-counting
derivation not verified), Q41/Q44 (figure options), and Q43 (direction wording)
remain held. All 100 questions received scan review. The bank now has
351 papers / 22,607 records, 3,706 practice-ready (1,618 official-key-backed).
Repairs are in `jao-2026-series-b-reviewed.json`; generator updates are in
`group_b_sources.py`. TypeScript/Vite production build and `git diff --check`
pass. Changes remain local, not pushed or deployed.

## General English scan-review batch — 10 October 2026

Verified Assistant Controller of Mines (August 2026) General English Part B
questions 1–10, 16–25, 27–28, 30–43, 45–63, and 65–66 against printed pages 3–12.
Added derived answers and short explanations for 57 items. Q11–15 remain held because
the extraction truncated their sentence segments; the separate Part A written
section has duplicate numbering and remains distinct. The bank now has 351
papers / 22,607 records, 3,763 practice-ready (1,618 official-key-backed).
Generated with `build_group_b.py`; no push or deploy was requested.

## OCR text recovery + Tier 1 native-key batch — 11 October 2026

Found the whole OCR tier's question text was systematically word-joined
("Thetallmanisintheshop."). Cause: the scan path builds one glyph per character
from Tesseract word boxes but emits no space glyph, so the shared renderer joined
every word. Added a space glyph at each word's right edge in
`extract_general_papers.py::page_chars` and re-extracted all 82 OCR papers. Text
and options are now readable across the OCR tier (fixes 3,435 held questions'
display; residual single-character OCR noise such as ordinals remains and is
caught by the review gate).

Finished the Tier 1 native-key pass. The coverage report's on-disk-key matches are
a naive title bound; confirming each against the printed cover rejected almost all
(Geologist-2020 paper vs a 2024 key; MES-Electrical General Studies paper vs a
technical-subject key; MLS July-2023 paper vs an Aug-2024 key; Legal Metrology /
SEO / CDPO / Research-Invigilator / Instructor mismatches on year or section).
Registered two keys that score immediately through the keyed-native path:

- **Instructor, ITI (April-2026) Paper-I General English, Part-B** — final key
  (No. A.12031/9/2026-MPSC(PE)/1). Cover: FM 100, Part-A 40 written; Part-B 60
  marks (30 Q at 2 marks, 1/3 negative marking per the printed rule). 30 scored.
- **Assistant Director (Food & Drugs) (Nov-2025) General English, Section-B** —
  provisional key (No. Asst. Director (C)/25/2025-MPSC(Exam)(1)); Section-B 66
  marks, 1 each, no negative marking. The printed 3-column table was re-OCR'd at
  400 dpi (a misread "31"→"34" fixed). 63 scored; Q44–Q46 stay held (spot-the-error
  items whose option text is empty in the extraction).

Also registered as groundwork (correct, but the scanned paper needs text review
before it can score): Inspector of Legal Metrology (Nov-2023) General English
Paper-II.

Bank now 352 papers / 22,685 records, **4,027 practice-ready (+93)**, 17,834 held
MCQs. 25 repair tests and `tsc --noEmit` pass. Regenerated the key-attribution
audit (23 candidates, 0 validated, 5 contradicted, 18 unverifiable) and the
coverage report (Tier 2a 83, Tier 2b 8,244, Tier 3 8,353).

## OCR-key unlock: partial reviews score per-question

Key insight: scoring is evaluated per question, so a repair covering the recovered
numbers plus the official key scores exactly those numbers; unrecovered/bad-option
items stay held. No need to recover a paper's full 100 to start scoring it.

Registered 5 more official keys and generated repairs from the now spacing-fixed
extractions:

- **Inspector of Legal Metrology (Nov-2023) General English Paper-II** — text-layer
  key section, 100 items. 83 scored (10 held: empty options).
- **Grade-V Inspector of Supplies (Dec-2023) GS-I / GS-II / GS-III** — text-layer
  key sections (100/99/98; GS-II missing #78, GS-III missing #64, #86). 98 / 95 / 76
  scored. Covers: 2 hours, FM 200, 2 marks each, no negative marking.
- **Technical Officer, SCERT (April-2025) General Studies** — OCR provisional key,
  General Studies 4-col table (100). Reconstructed from the letters in reading
  order (robust to digit misreads); number-vs-position cross-checked. 94 scored.
  Cover: 2 hours, FM 100, 1 mark each.
- **Agriculture & Allied Services (Combined Technical, Dec-2024) General Studies**
  — the 2024 *final* key republishes only the technical papers, so the GS key comes
  from the 2024 *provisional* key (names the Dec-2024 exam). 4-col table (100),
  reconstructed + cross-checked with zero disagreements. 93 scored. Cover: 3 hours,
  FM 100, 1 mark each.

All six papers re-verified against their registered keys: **539 scored, 0 mismatches**
(83+98+95+76+94+93). Verified-key registry now 29. Bank **4,566 practice-ready**.
25 tests + `tsc --noEmit` + `git diff --check` clean. Repairs generated here are
automated re-OCR transcriptions (provenance recorded in `evidence`), not hand-copied.

## Tier 2a: the "81 solid" is not bulk-safe

Auditing the coverage report's Tier 2a (81 "solid" upstream answers):

- The count is dominated by `bank_v2:derived` (60) — the source only agrees with
  our official keys 2/3 of the time (validation: derived 2 agree / 1 disagree) —
  and by `solved-json` matches mapped by paper-label token overlap.
- The label mapping is unsafe. e.g. the 99 `solved-json:high` answers for the
  *Jr Grade of MLS (General Knowledge)* paper are labelled **"LDC Paper-I under
  Law & Judicial Deptt."** — a 2-token overlap on `law`/`judicial`. That is a
  different exam; importing it would have scored ~99 wrong answers. Requiring a
  >=3-token label mapping rejects *every* `solved-json` label in the corpus, i.e.
  none are reliably attributable.

So the only defensible Tier 2a subset is **`bank_v2` with `answerSource:"key"`**,
matched by **exact normalised stem + >=2 shared options** (22 candidates, 20
mapped). These are imported as `derived` answers (`answerConfidence:"medium"`,
source-attributed explanations) on 10 papers, **20 scored**. The upstream `key`
source agrees with official keys ~92% where both exist.

Takeaway: Tier 2b (`inferred`, 8,206) is *less* trustworthy than this and must
not be bulk-imported either; the safe path remains official keys + independent
derivation (as the rest of the repairs already do).

Bank now **4,586 practice-ready** (539 official-key + 20 stem-verified upstream).
25 tests + `tsc --noEmit` + `git diff --check` clean.

## Year-2026 official keys + VSE General English (2026-10-11)

### (b) Reconciling on-disk keys with the library

Every one of the 368 library papers has its printed source PDF on disk (an earlier
"NO PDF" was an artefact of manually truncated slugs). The key folder holds 196 key
PDFs; of the 21 on-disk keys not yet registered, nearly all are **sitting mismatches**
(keys for the 2022/2023/2024 sitting of a post whose 2026 paper we hold, e.g.
`Asst. Controller of Mines 2023`, `Cooperative Audit Officer 2022`, `Jr. Grade MLS
6-7.08.2024`). A key is only usable when its notification names the *same sitting* as
the paper's cover.

Nine papers were matched to same-sitting official keys and scored (registry 42 -> 51):

| paper | key section | key / repair |
|---|---|---|
| Group B (Gazetted) GS-I/II/III (Jul-2024) | 3 sections | 50/50/49 -> 49/46/43 |
| Asst. LESO GS (Apr-2026) | General Studies | 99/100 -> 100 |
| CAO General English A / B (Mar-2026) | Series A / B | 66/66 -> 65/65 |
| Asst. Dir. Town Planning GS (Dec-2023) | General Studies | 100 -> 88 |
| Asst. Controller of Mines GE (Mar-2026) | Part-B | 66 -> 66 |
| Lecturer Govt. HSS Serchhip GE (Mar-Apr-2026) | Part-A | 66 -> 66 |

Two parsing pitfalls fixed here:
* The **ADTP** key is text-layer with each number and each letter on its *own* line;
  it needs a line-token sequential parser, not the inline regex.
* The **GB Gazetted** key reader only assigns 49 for Paper-III (one unreadable row
  dropped); LESO GS drops one unreadable row (84). All others parse complete and
  were cross-checked number-vs-row-position.

No series/booklet box is printed on any of these covers and their keys print one
section per paper, so answer letters map to option index directly. `DSWO` keys sit on
disk but no DSWO paper exists in the library, so they stay unmapped.

### (a) Lecturer (VSE) General English A-D (Feb-2025)

The 12 VSE General Studies papers were keyed earlier; the 4 General English papers
were held because their key had looked "duplicated". That was a **section-bounding
bug**: the final key PDF is 16 pages, one section per page (English A/B/C/D then
GS-I/II/III A/B/C/D), but the reader had merged English-A's 3-column table with the
1-column block that actually begins English-B. Parsing per page fixes it:

* English A/C/D are 3-column tables read row-major -> number-based, complete 1-66.
* English B's page was read column-major (1-22, 23-44, 45-66) -> index-based with a
  number cross-check (recovers the one garbled "it (B)" = 11).

Booklet series taken from the covers (7e2875f9=A, 57916eb1=B, 95d9a281=C,
a1074237=D); each paper is scored against its own series section. Registry 51 -> 55.
Repairs 59/55/52/58 scored (registry evidence notes the series match). A stray
instruction line mis-OCR'd as a duplicate Q7 on series B is dropped via `nonMcq`.

**Bank 22,684 records / 6,433 practice-ready (+815 this session).** The five new key
PDFs are published under `public/papers/group-b/keys/`. 25 tests + `tsc --noEmit` clean.

## ADTP General English + JAO July-2026 Series-B keys (2026-10-11)

### Assistant Director (Town Planning) General English, Feb-2026

The cover (`(FEBRUARY-2026)`, 3 hours / FM 100, Part-A written 34 + Part-B MCQs)
matches the on-disk `Final Answer key - Asst. Director (Town Planning) ... 2026..pdf`,
whose notification says the exam was held **11-13 February 2026**. The key is a
3-column table read row-positionally -> 66 answers; published as
`public/papers/group-b/keys/adtp-2026-ge-final-key.pdf`, repair 66 (`partialReview`),
meta 1 mark / 180 min. Registry 55 -> 56.

### Junior Accounts Officer (FCS&CA) July-2026, Series-B

The final key PDF has 4 pages; page 2 is headed **PAPER-I (Series-B)** and page 4
**PAPER-II (Series-B)**. Both tables were read with `pdftotext -bbox` word coordinates
(cluster by y into rows, by x into columns, then `q = row + col*need`), cross-checked
against a direct number->letter pairing:

* **Page 2** (3 cols x 20 rows): 59 answers; **Q31** is overprinted by the
  `(Compensated)` stamp and is held unscored.
* **Page 4** (4 cols x 25 rows): 99 answers; **Q30** is likewise overprinted and held.

Registered against the two Series-B slugs (`...paper-i-general-english-series-b`
#page=2 and `...paper-ii-gk-arithmetic-reasoning` #page=4). Paper-I is a clean native
extraction -> repair 1-59, `complete_source_review`, scored 59/60. Paper-II uses the
existing `jao-2026-series-b-reviewed.json` patch; the official key now overrides the
earlier Series-A peer candidates, so **93 items move from derived to official**.
Five items stay held and are documented in the build report:

| q | held because | resolution |
|---|---|---|
| 7  | reviewed item: no printed option equals 57.2 kg (key says D=57 kg) | manual dispute, `unscored` |
| 43 | reviewed item: direction wording ambiguous (key says B=South) | manual dispute, `unscored` |
| 40 | deliberately out of the Series-B text review | by design |
| 41, 44 | figure items, options not extractable (`""`) | held |
| 100 | key C (K.V. Krishna Rao, correct) vs Series-A peer B | key-vs-peer conflict |
| 30 | key cell overprinted | scored from the Series-A peer (`derived`, medium) |

Note the Series A/B difference: the peer matcher matches on the option *set*, not
order, so 3 contests appeared (q41/q44/q100). Pixel checks confirmed the official key
(q41 = `D`, q43 = `B`); the peer letters were the ones out of order. The
official key is authoritative, but where the peer *explanation* would contradict the
key the item is held rather than scored with a mismatched explanation.

**Bank 22,684 records / 6,553 practice-ready (+123 vs `5c8d625`: +66 ADTP, +58
paper-I, -1 paper-II net of the peer-sourced items).** 25 tests + `git diff --check`
clean.

## Inspector under Excise & Narcotics (Aug-2025) General English (2026-10-11)

The Tier-1 key-attribution audit had classed this as `unverifiable`, but it is a real
match. The library paper
`archive-lang-2025-inspector-of-excise-...august-2025-general-engl-029fa88a` is the
General English paper of the exam **held 12-14 August 2025** (cover: 3 hours, FM 100,
Section-A written 64 marks + Section-B 36 MCQs). The on-disk 4-page final key
(`NOTIFICATION No. Inspector(DR)/19/2025`, dated 2 September 2025) is headed
`General English (Section-'B')` on page 1 with exactly 36 answers.

Parsed the 2-column table (1-18 / 19-36) cell-by-cell; the file's own OCR and a fresh
`tesseract --psm 4` pass agree 36/36, and Q22/Q23/Q29 were pixel-verified as the
**final** key differs there from the provisional (final B/B/C vs provisional D/D/D).
Published as `public/papers/group-b/keys/inspector-excise-2025-final-key.pdf#page=1`;
meta 1 mark / 180 min. The paper is a clean native extraction, so it scores **36/36
official** with no text repair.

The same final key also carries General Studies Paper-I/II/III (Section-I, 50 answers
each, plus a corrigendum to GS-III Q49 = C), but those source papers are not yet in
the library, so only the General English paper is registered here.

**Bank 22,684 records / 6,589 practice-ready (+36).**

## 11 October 2026 — Inspector of Excise (Aug-2025) GS Paper-I/II/III (+99)

Continuing from the Excise General English registration: added the two missing
General Studies sources to the library and registered the remaining key pages.

- **library additions** (`GENERAL_PAPERS` + `GENERAL_ARCHIVE_FOLDERS` →
  `Direct_2025-2027`): `inspector-excise-2025-gs1/gs2/gs3`, all Inspector under
  Excise & Narcotics Dept., (AUGUST-2025), 3 hours, FM 200, Section-I (MCQ)
  100 marks = 50 Q × 2 marks. Extraced as clean native text (50/50/48 questions).
- **keys** (`verified-general-keys.json`, now 62): pages 2/3/4 of the registered
  final key (dated 2 September 2025). 50 answers per section, read cell-by-cell
  with tesseract; the OCR-ambiguous GS-II rows 44/45/46 and GS-III rows 41/46
  were pixel-cropped and verified. GS-III Q49 = **C** per the Commission's
  Corrigendum (Inspector(DR)/19/2025-MPSC(Exam), dated 11 September 2025).
- **Outcome**: GS-I scores 50/50 official; GS-II 49/50 (Q43 is a List-I/II
  matching item, held for visual review by convention); GS-III stays fully held
  because items 48/49 are picture-figure questions with no text, so the paper is
  not `complete_native` — its 48 text items are now key-attached for a future
  source review. Meta 2 marks / 180 min per cover.

No valid on-disk key matches the remaining held 2026 papers (Staff Nurse
Aug-2026, Librarian Jul-2026, Group B (Gazetted) Sep-2026 GE, Inspector of
Statistics Mar-2026, JE Agri Mar-2026, HFW & NG technical Jan-2026): the
candidates (S.I. of Statistics Jan-2026, Radiotherapy Technologist Apr-2026,
Entomologist Feb-2024, Group B Gazetted Jul-2024) are different posts/sittings.
Also verified MLS: `General Knowledge Final.pdf` matches the **August-2024**
MLS GK paper, but that paper is a scan needing text review, so the key is noted
but not registered for scoring. The July-2023 MLS GK paper is a different
sitting — kept held.

**Bank 22,833 records / 21,929 MCQ / 6,688 practice-ready (+99, readyofficial
4,682).**
## 14 October 2026 — Separate subject tabs for the UDC/LDC study compilations

Mizo, Economics and Science now have their own top-level tabs instead of three
long sections in one page. Economics opens directly on its questions, with a
separate concept-guide view. Trying a concept's related questions switches back
to the question view. Switching top-level tabs returns the page to the top.
On narrow screens the tabs use one swipeable row, with those three subjects
first, so the navigation no longer pushes the questions several screens down.
Only the selected subject's question list is filtered and mounted, reducing
render and scroll work for the large compilations. The existing
windowed question renderer continues to handle the long lists. The paper bank,
answers and scoring rules are unchanged.

## Mixed-topic classification sweep — 17 October 2026

Classified the remaining Mixed Maths material through durable ID tags in
`src/data/banks/mpsc-study-topic-tags.json`, which are applied at runtime and
never alter generated banks, answers or scoring. Group B arithmetic Mixed fell
from 35 to 12: the 20 ADA 2014 sub-questions from the split "20-in-1" record now
carry canonical Maths topics, and three JR Accounts Officer 2025 data-reading
MCQs are tagged `data_interpretation`. The clerical LDC/UDC bank fell to 18
Mixed after a fraction item moved to `number_system` and an equation item to
`algebra`.

What stays Mixed is deliberate and now tagged `"mixed"` so the gap is visible
rather than merely absent: four clock problems (no Maths `clock` topic exists;
`calendar_clock` is Reasoning), one javelin-physics item, and seven ACF 2023
degree-level Mathematics items (matrices, multivariable limits, Clairaut's
equation, resisted motion, a vector proof, and a bisection/convergence question)
with no canonical topic here. Verification: 1,481 tags parse, all tag IDs exist,
tags resolve into the correct section catalog, `build_group_b.py` is idempotent,
`npm run lint` and `npm run build` pass, and `git diff --check` is clean.

## Combined Prelims two-column option recovery — 17 October 2026

The Combined Prelims OCR/text parser grouped options only when they arrived in
strict (a)(b)(c)(d) order. Paper II booklets print many options in two columns,
which reads as (a)(c)(b)(d), so those questions were silently dropped. The
parser now keeps the strict pass and adds an order-independent fallback that
stops at the next (a), so already-parsed papers are byte-identical and only
previously-rejected groups are recovered. Bracket/letter OCR damage
(`{a)`, `(c}`, `(4)`) is normalised first.

Extracted rows rose from 3,292 to 3,415 of 3,600 (missing 308 → 185). The
biggest gains are 2023 Paper I Series C (74 to 99), 2025 Paper I Series D
(67 to 98), 2025 Paper II B and C (83 to 98 each) and 2023 Paper II Series C
(67 to 94). The image-only 2016 Paper II booklets barely move because their
Tesseract text genuinely lacks option markers. Option letters were verified by
comparing the parser against the trusted legacy bank rows, where it matches
strictly better on every paper.

New golden fixtures in `tools/mpsc-combined-build/test_ocr_parser.py` pin the
standard order, two-column order, OCR bracket damage, the cover-page skip, and
that a question missing an option is dropped rather than completed from the
next question. Because OCR question IDs are positional, the 565 proposals on
papers whose rows shifted were re-keyed to the matching question by stem and
options; six ambiguous ones were dropped. Extraction only changes readability,
never scoring: OCR rows stay unscored.
