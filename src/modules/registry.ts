// ============================================
// MODULE REGISTRY
//
// Jabreeze is a shell of modules. The map is one module;
// PYQ practice is another; the Polity Codex static guide
// is a third. Adding a future page (mock tests, flashcards,
// current affairs, notes…) = one entry here + one lazy
// component (or a static file in /public).
//
// kind:
//  - 'route'  → an in-app React page, code-split via lazy()
//  - 'static' → a standalone HTML file served from /public,
//               opened in-app via /embed/:id (see EmbedPage.tsx) —
//               never target="_blank", it has its own chrome but
//               stays inside this shell.
//
// category/subgroup drive the Study ▾ / Practice ▾ nav dropdowns
// (ModuleGroupMenu) and the mobile ModuleSwitcher pill. Study is a
// flat list; Practice is grouped by subgroup, in this fixed order:
// In-app modules, Exam guides, Labs, Quick practice (one-offs).
// ============================================

export type ModuleCategory = 'Study' | 'Practice';
export type PracticeSubgroup = 'In-app modules' | 'Exam guides' | 'Labs' | 'Quick practice (one-offs)';

export interface AppModule {
  id: string;
  title: string;
  /** Switcher menu group. */
  category: ModuleCategory;
  /** Practice-only sub-grouping — ignored for Study items. */
  subgroup?: PracticeSubgroup;
  /** One-liner for the switcher menu. */
  tagline: string;
  /** Emoji glyph for the switcher. */
  glyph: string;
  kind: 'route' | 'static';
  /** Route path ('/pyq') or static href ('/codex/index.html'). */
  path: string;
  /** Optional question count shown on the /library card badge. */
  questionCount?: number;
  /** Optional ISO date shown on the /library card ("Dec 2026"). */
  added?: string;
  /** Grey out + "soon" badge without removing from the menu. */
  comingSoon?: boolean;
  /** Hide from every module listing unless the viewer is privileged.
   *  See lib/access.ts — this is obscurity, not security: the content
   *  still ships in the JS bundle. */
  adminOnly?: boolean;
}

export const modules: AppModule[] = [
  // ---- Study (pinned first): Sanfoundry MCQ bank ----
  {
    id: 'sanfoundry-jso',
    title: 'Sanfoundry MCQs — JSO',
    category: 'Study',
    tagline: '56,949 Sanfoundry MCQs by syllabus section & topic page — unattempted/wrong filters, bookmarks, coverage checklist',
    glyph: '🧠',
    kind: 'static',
    path: '/sanfoundry-jso-mcq-test.html',
    questionCount: 56949,
  },
  {
    id: 'jso-oldpqyq',
    title: 'JSO-oldpqyq',
    category: 'Study',
    tagline: '3,386 real Cyber & General Forensic PYQs (32 exams · 19 subjects, incl. UGC NET & Programmer) — unattempted / wrong / bookmarked filters & timed exam',
    glyph: '🕵️',
    kind: 'static',
    path: '/jso-oldpyq-mcq-test.html',
    questionCount: 3386,
    added: '2026-12-30',
  },
  {
    id: 'jso-paper3-pyq',
    title: 'JSO Paper III — PYQ Test Bank',
    category: 'Study',
    tagline: '1,086 Paper III MCQs in 3 source tiers: 59 JSO 2016 + 446 Group A/B MPSC PYQs + 581 other-agency PYQs (key provenance shown)',
    glyph: '🧪',
    kind: 'static',
    path: '/jso-paper3-pyq-mcq-test.html',
    questionCount: 1086,
    added: '2027-01-01',
  },
  {
    id: 'sanfoundry-io-technical',
    title: 'Sanfoundry MCQs — IO Technical',
    category: 'Study',
    tagline: '20,009 verified MCQs · Technical Papers I–III, all 12 units — attempted / unattempted / wrong tracking, bookmarks, reset & export',
    glyph: '💻',
    kind: 'static',
    path: '/sanfoundry-informatics-officer-technical-mcq-test.html',
    questionCount: 20009,
    added: '2026-12-22',
  },
  {
    id: 'sanfoundry-io-fast',
    title: 'Sanfoundry IO — Fast Sprint',
    category: 'Study',
    tagline: '540 high-yield verified MCQs · all 12 technical units — 10/25/50 timed sprints, instant answers, wrong-only retry & progress reset',
    glyph: '⚡',
    kind: 'static',
    path: '/sanfoundry-informatics-officer-fast-mcq-test.html',
    questionCount: 540,
    added: '2026-12-22',
  },
  {
    id: 'sanfoundry-io-full',
    title: 'Sanfoundry MCQs — Informatics Officer',
    category: 'Study',
    tagline: '27,682 verified MCQs · 5 papers, 23 units — paper / unit / source filters, attempt tracking, bookmarks & reset',
    glyph: '🧠',
    kind: 'static',
    path: '/sanfoundry-informatics-officer-mcq-test.html',
    questionCount: 27682,
    added: '2026-12-22',
  },
  // ---- Study ----
  {
    id: 'map',
    title: 'Study Map',
    category: 'Study',
    tagline: 'Interactive chapters — geography, history, polity',
    glyph: '🗺️',
    kind: 'route',
    path: '/map',
  },
  {
    id: 'chronicle',
    title: 'Chronicle Timeline',
    category: 'Study',
    tagline: 'Master timeline — history & polity, Indus Valley to today',
    glyph: '⏳',
    kind: 'route',
    path: '/timeline',
  },
  {
    id: 'mindmaps',
    title: 'Mind Maps',
    category: 'Study',
    tagline: 'Topics as collapsible trees — click through to the map',
    glyph: '🧠',
    kind: 'route',
    path: '/mindmaps',
  },
  {
    id: 'dbms-normalization',
    title: 'DBMS Normalization',
    category: 'Study',
    tagline: '1NF to 5NF master guide — keys, FDs, worked exam problems, real-world example gallery',
    glyph: '🗃️',
    kind: 'static',
    path: '/dbms-normalization/index.html',
  },
  {
    id: 'revision',
    title: 'Quick Revision',
    category: 'Study',
    tagline: 'Instagram notes as guides, quizzes, SRS flashcards, timeline, PDF book',
    glyph: '⚡',
    kind: 'route',
    path: '/revision',
  },
  {
    id: 'codex',
    title: 'Polity Codex',
    category: 'Study',
    tagline: 'Full polity study guide — notes, mock test, flashcards',
    glyph: '📜',
    kind: 'static',
    path: '/codex/index.html',
  },
  {
    id: 'study-mindset',
    title: 'The Comfort Trap',
    category: 'Study',
    tagline: 'Why confusion feels unbearable, and how to sit with it',
    glyph: '🧭',
    kind: 'static',
    path: '/study-mindset/index.html',
  },
  {
    id: 'mindset',
    title: 'Return to Peace',
    category: 'Study',
    tagline: 'Daily reset, a 2-minute Sit-With-It practice, your confusion map',
    glyph: '🌿',
    kind: 'route',
    path: '/mindset',
  },
  {
    id: 'nihongo-lab',
    title: 'Nihongo Lab',
    category: 'Study',
    tagline: 'Personal Japanese study desk — grammar course, kanji, SRS, games',
    glyph: '🈂️',
    kind: 'static',
    path: '/nihongo-lab/index.html',
  },

  // ---- Practice: In-app modules ----
  {
    id: 'it-exams',
    title: 'IT & Technical Exams',
    category: 'Practice',
    subgroup: 'In-app modules',
    tagline: 'JSO, Informatics Officer, System Analyst & System Manager compiled in one workspace',
    glyph: '💻',
    kind: 'route',
    path: '/it-exams',
  },
  {
    id: 'ncert-history',
    title: 'NCERT History MCQs',
    category: 'Practice',
    subgroup: 'In-app modules',
    tagline: 'Classes 8–12 · chapter practice with textbook sources',
    glyph: '📚',
    kind: 'route',
    path: '/ncert-history',
  },
  {
    id: 'udc-ldc',
    title: 'UDC / LDC / Group B',
    category: 'Practice',
    subgroup: 'In-app modules',
    tagline: 'General papers from clerical and non-gazetted Group B exams',
    glyph: '🗂️',
    kind: 'route',
    path: '/udc-ldc',
  },
  {
    id: 'zzr-mock-2026',
    title: 'Zawlbuk Zirna Run Mock',
    category: 'Practice',
    subgroup: 'In-app modules',
    tagline: '2026 Assistant Grade & UDC mock · two papers with keys and explanations',
    glyph: '📝',
    kind: 'route',
    path: '/zzr-mock-2026',
  },
  {
    id: 'mpsc-combined-prelims',
    title: 'MPSC Combined Prelims',
    category: 'Practice',
    subgroup: 'In-app modules',
    tagline: 'Mizoram Civil Services past papers · final keys and practice',
    glyph: '📋',
    kind: 'route',
    path: '/mpsc-combined-prelims',
  },
  {
    id: 'pyq',
    title: 'PYQ Practice',
    category: 'Practice',
    subgroup: 'In-app modules',
    tagline: 'Question banks — filter by subject, topic, difficulty',
    glyph: '📝',
    kind: 'route',
    path: '/pyq',
  },
  {
    id: 'flashcards',
    title: 'Flashcards',
    category: 'Practice',
    subgroup: 'In-app modules',
    tagline: 'Rapid recall — flip, mark Known or Review',
    glyph: '🃏',
    kind: 'route',
    path: '/flashcards',
  },
  {
    id: 'arena',
    title: 'Gauntlet Run',
    category: 'Practice',
    subgroup: 'In-app modules',
    tagline: 'Dodge runner — MCQ gates, revives & upgrades earned by knowledge',
    glyph: '🏃',
    kind: 'route',
    path: '/arena',
  },
  {
    id: 'mpsc',
    title: 'MPSC Old Questions',
    category: 'Practice',
    subgroup: 'In-app modules',
    tagline: 'Real Mizoram PSC papers — browse by exam/year, take timed MCQ tests',
    glyph: '🏛️',
    kind: 'route',
    path: '/mpsc',
  },
  {
    id: 'state-tax-officer',
    title: 'State Tax Officer',
    category: 'Practice',
    subgroup: 'In-app modules',
    tagline: 'Group B Gazetted — primers, question bank, full mock tests',
    glyph: '🎯',
    kind: 'route',
    path: '/state-tax-officer',
  },
  {
    id: 'ca',
    title: 'Current Affairs',
    category: 'Practice',
    subgroup: 'In-app modules',
    tagline: 'Daily MCQ quiz — summary, key facts, topic breakdown',
    glyph: '📰',
    kind: 'route',
    path: '/current-affairs',
  },

  // ---- Practice: Exam guides ----
  {
    id: 'jso',
    title: 'MPSC JSO — Cyber Forensic',
    category: 'Practice',
    subgroup: 'Exam guides',
    tagline: '53 units, 245 concept sections, 2250 questions — Concept Guide, Question Bank, Visual Lab, Custom Test & Review',
    glyph: '🕵️',
    kind: 'static',
    path: '/mpsc-jso-prep/index.html',
  },
  {
    id: 'jso-p4-bank',
    title: 'JSO Paper IV — Real & 5-Unit Question Bank',
    category: 'Practice',
    subgroup: 'Exam guides',
    tagline: '380 Paper IV questions (305 real MPSC/MUDAL past questions + 75 Units III–V syllabus drills) — Bank / Practice / Mock / Review',
    glyph: '🗄️',
    kind: 'static',
    path: '/mpsc-jso-p4-bank/index.html',
  },
  {
    id: 'system-analyst',
    title: 'MPSC System Analyst',
    category: 'Practice',
    subgroup: 'Exam guides',
    tagline: '962 concepts, 1369 questions — Concept guide, Technical I revision guide, Daily and Mock tests',
    glyph: '🖥️',
    kind: 'static',
    path: '/mpsc-system-analyst/index.html',
  },
  {
    id: 'informatics-officer',
    title: 'MPSC Informatics Officer',
    category: 'Practice',
    subgroup: 'Exam guides',
    tagline: '2026 ICT syllabus · 5 papers, study guide, past papers and MCQ drills',
    glyph: '💻',
    kind: 'static',
    path: '/mpsc-informatics-officer/index.html',
  },
  {
    id: 'system-manager',
    title: 'MUDAL System Manager',
    category: 'Practice',
    subgroup: 'Exam guides',
    tagline: '298 concepts, 843 questions, 38 calc drills — Study, Daily test, Calc Lab, Mock test',
    glyph: '🗂️',
    kind: 'static',
    path: '/mpsc-system-manager/index.html',
  },
  {
    id: 'interview',
    title: 'MUDAL Interview Prep',
    category: 'Practice',
    subgroup: 'Exam guides',
    tagline: 'Likely questions — org, technical syllabus, local affairs, scenarios',
    glyph: '🎤',
    kind: 'route',
    path: '/interview',
    // Personal content (employment history, family, self-assessment).
    adminOnly: true,
  },
  {
    id: 'practice-hub-2',
    title: 'MPSC Practice Hub 2',
    category: 'Practice',
    subgroup: 'Exam guides',
    tagline: '327 solved questions from 4 past papers — Browse by paper, drill only what you got wrong, timed mocks',
    glyph: '📝',
    kind: 'static',
    path: '/mpsc-practice-hub-2/index.html',
  },
  {
    id: 'mpsc-group-c-study',
    title: 'MPSC Group-C Study Deck',
    category: 'Practice',
    subgroup: 'Exam guides',
    tagline: 'Old-question study deck — browse, quiz, and focus your revision by topic',
    glyph: '📚',
    kind: 'static',
    path: '/mpsc-group-c-study.html',
  },
  // ---- Offline study packs (self-contained HTML, no network needed) ----
  // Built from the user's own source folders: the seven "MIZO COMBINED
  // PRELIMS" decks (ST Zote), the LUSHAI TUTORIAL / ZZR LUANGCHHUAK
  // current-affairs material and the Mizo subject notes. Each is one
  // tabbed file so nothing needs scrolling — see public/<dir>/index.html.
  {
    id: 'mizo-prelims-study',
    title: 'Mizo Prelims Study Pack',
    category: 'Practice',
    subgroup: 'Exam guides',
    tagline: '329 questions · 120-entry timeline, 273 facts, glossary, material-culture gallery',
    glyph: '📖',
    kind: 'static',
    path: '/mizo-prelims-study/index.html',
  },
  {
    id: 'current-affairs-study',
    title: 'Current Affairs Study Pack',
    category: 'Practice',
    subgroup: 'Exam guides',
    tagline: '529 questions · topic notes, quick revision, MPSC job notices, mock tests',
    glyph: '🗂️',
    kind: 'static',
    path: '/current-affairs-study/index.html',
  },
  {
    id: 'mizo-subject-study',
    title: 'Mizo Subject Notes',
    category: 'Practice',
    subgroup: 'Exam guides',
    tagline: '155 questions · Mizo society, culture, polity, land and security notes',
    glyph: '🏞️',
    kind: 'static',
    path: '/mizo-subject-study/index.html',
  },

  // ---- Practice: Labs ----
  {
    id: 'lab-maths',
    title: 'Aptitude Hub',
    category: 'Practice',
    subgroup: 'Labs',
    tagline: 'Maths & reasoning — MPSC 2025-pattern questions',
    glyph: '🔢',
    kind: 'static',
    path: '/labs/maths/index.html',
  },
  {
    id: 'jso-maths',
    title: 'JSO Maths Focus',
    category: 'Practice',
    subgroup: 'Labs',
    tagline: 'Paper III Unit III — 30 marks: sets, permutations, statistics & probability, with mock',
    glyph: '📐',
    kind: 'static',
    path: '/mpsc-jso-prep/maths-focus-guide.html',
  },
  {
    id: 'lab-english',
    title: 'General English',
    category: 'Practice',
    subgroup: 'Labs',
    tagline: 'MCQ masterclass — MPSC old questions',
    glyph: '🔤',
    kind: 'static',
    path: '/labs/english/index.html',
  },
  {
    id: 'lab-paper2',
    title: 'Paper-II Lab',
    category: 'Practice',
    subgroup: 'Labs',
    tagline: 'Arithmetic & reasoning drills',
    glyph: '🧮',
    kind: 'static',
    path: '/labs/paper2/index.html',
  },

  // ---- Practice: Quick practice (one-offs) ----
  {
    id: 'essay',
    title: 'Essay Practice',
    category: 'Practice',
    subgroup: 'Quick practice (one-offs)',
    tagline: 'Descriptive writing bank',
    glyph: '✍️',
    kind: 'static',
    path: '/quick-practice/essay.html',
  },
  {
    id: 'jao-gk',
    title: 'JAO Paper 2 — GK',
    category: 'Practice',
    subgroup: 'Quick practice (one-offs)',
    tagline: 'General knowledge drill',
    glyph: '📘',
    kind: 'static',
    path: '/quick-practice/jao-paper2-gk.html',
  },
  {
    id: 'may-2026-ca',
    title: 'May 2026 Current Affairs',
    category: 'Practice',
    subgroup: 'Quick practice (one-offs)',
    tagline: 'One-liners',
    glyph: '🗓️',
    kind: 'static',
    path: '/quick-practice/may-2026-current-affairs.html',
  },
  {
    id: 'mizoram-ca',
    title: 'Mizoram Current Affairs Quiz',
    category: 'Practice',
    subgroup: 'Quick practice (one-offs)',
    tagline: 'May 2026 quiz',
    glyph: '📰',
    kind: 'static',
    path: '/quick-practice/mizoram-current-affairs-quiz.html',
  },
  {
    id: 'eng-mcq-masterclass',
    title: 'English MCQ Masterclass',
    category: 'Practice',
    subgroup: 'Quick practice (one-offs)',
    tagline: 'MCQ drill set',
    glyph: '🔤',
    kind: 'static',
    path: '/quick-practice/mpsc-english-mcq-masterclass.html',
  },
  {
    id: 'mpsc-practice-qs',
    title: 'MPSC Practice Questions',
    category: 'Practice',
    subgroup: 'Quick practice (one-offs)',
    tagline: 'Mixed practice',
    glyph: '📄',
    kind: 'static',
    path: '/quick-practice/mpsc-practice-questions.html',
  },
  {
    id: 'tenses-voice',
    title: 'Tenses & Voice',
    category: 'Practice',
    subgroup: 'Quick practice (one-offs)',
    tagline: 'Grammar drill',
    glyph: '🔤',
    kind: 'static',
    path: '/quick-practice/tenses-and-voice.html',
  },
  {
    id: 'mpsc-mcq-practice-hub',
    title: 'MPSC MCQ Practice Hub',
    category: 'Practice',
    subgroup: 'Quick practice (one-offs)',
    tagline: 'Mixed MCQ practice',
    glyph: '📄',
    kind: 'static',
    path: '/quick-practice/mpsc-mcq-practice-hub.html',
  },
  {
    id: 'quick-revision',
    title: 'Quick Revision',
    category: 'Practice',
    subgroup: 'Quick practice (one-offs)',
    tagline: 'August 2026 papers · reveal or mock',
    glyph: '⚡',
    kind: 'static',
    path: '/quick-practice/quick-revision/index.html',
  },
  {
    id: 'instagram-indian-history-mcq',
    title: 'Indian History Instagram MCQs',
    category: 'Practice',
    subgroup: 'Quick practice (one-offs)',
    tagline: '30 modern Indian history questions with explanations',
    glyph: '📜',
    kind: 'static',
    path: '/instagram-materials/indian-history-mcq.html',
  },
];
