import { useEffect, useMemo, useState } from 'react';

const EXAM_DATE = new Date('2027-01-28T00:00:00');
const STORAGE_KEY = 'ism.jso-prep-plan.completed.v1';

interface PaperRow {
  paper: string;
  content: string;
  marks: number;
  time: string;
  scope: string;
}

interface ScheduleDay {
  dayNumber: number;
  dateLabel: string;
  isoDate: string;
  phase: string;
  focus: string;
  action: string;
  practice: string;
  output: string;
  examDay?: boolean;
}

const PAPERS: PaperRow[] = [
  {
    paper: 'Paper I',
    content:
      'General English: précis 10, letter 10, comprehension 10, essay 10 (40m written); Parts of Speech 20, Usage & Vocabulary 20, Sentence Formation 20 (60m MCQ).',
    marks: 100,
    time: '3 h',
    scope: 'Common',
  },
  {
    paper: 'Paper II',
    content:
      'General Knowledge: Current Events 12, History 12, Geography 12, Polity 12, Economy 12, Environment 12, General Science 12, Mizo Culture & Heritage 16.',
    marks: 100,
    time: '2 h',
    scope: 'Common',
  },
  {
    paper: 'Paper III',
    content:
      'Part A General Science 100m: Physics 34, Chemistry 36, Biology or Mathematics 30. Part B General Forensic 100m: 10 topics × 10 marks.',
    marks: 200,
    time: '2 h',
    scope: 'Common',
  },
  {
    paper: 'Paper IV',
    content:
      'Cyber Forensic specialist paper: Unit I Computer Fundamentals/OS/File Systems 40m; Unit II DBMS & SQLite 40m; Unit III Digital Forensics 40m; Unit IV Multimedia Forensics 40m; Unit V Mobile Forensics 40m.',
    marks: 200,
    time: '2 h',
    scope: 'Division',
  },
  { paper: 'Interview', content: 'Personal Interview', marks: 75, time: '—', scope: '—' },
];

const PAPER_IV_UNITS = [
  {
    id: 'Unit I',
    title: 'Computer Fundamentals, OS & File Systems',
    focus:
      'Number systems, binary/hex, endianness, CPU memory, process/scheduling, OS basics, FAT/NTFS/ext4, inodes, MFT, slack, unallocated, paging/swap.',
    drills: 'Bit conversions, file-structure diagrams, partition/MFT/inode reasoning, slack/unallocated recovery questions.',
  },
  {
    id: 'Unit II',
    title: 'Database Management Systems & SQLite',
    focus:
      'Relational model, keys, normalization, SQL queries, joins, indexing, transactions/ACID, SQLite file format, WAL, free pages, journaling, recovery.',
    drills: 'Write SELECT/JOIN/GROUP BY, find deleted SQLite records, reason about WAL/free pages, indexing tradeoffs.',
  },
  {
    id: 'Unit III',
    title: 'Digital Forensics & Computer Forensics',
    focus:
      'Chain of custody, acquisition, hashing, imaging, write blocking, volatile data, RAM/pagefile, logs, timelines, timestomping, carving, recovery, anti-forensics.',
    drills: 'Order of volatility, preserve evidence, carve files, build timeline, identify anti-forensic traces.',
  },
  {
    id: 'Unit IV',
    title: 'Multimedia Forensics — Image, Video & Audio',
    focus:
      'Metadata, EXIF, steganography, image formats, pixel/bit depth, ELA/double-JPEG, PRNU, video GOP/frames, audio sampling, Nyquist, FFT/DCT, ENF/formants.',
    drills: 'Compare JPEG vs PNG, read EXIF, detect tampering, sample-rate/Nyquist math, GOP/frame-type questions.',
  },
  {
    id: 'Unit V',
    title: 'Mobile Forensics — Android, iOS, SIM, JTAG/Chip-off',
    focus:
      'Android file structure, msgstore.db/mmssms.db, WAL, plists, iOS backups, SIM, AFU/BFU, JTAG, chip-off, extraction, acquisition, recovery.',
    drills: 'Find Android SMS DBs, read plist keys, compare AFU/BFU, extraction-method tradeoffs, SIM vs phone evidence.',
  },
];

const PAPER_III_FORENSIC_TOPICS = [
  'Forensic Chemistry',
  'Fingerprints',
  'Ballistics',
  'Questioned Documents',
  'DNA & Serology',
  'Toxicology',
  'Forensic Photography',
  'Cyber Forensic',
  'Crime Scene Investigation',
  'Forensic Law',
];

const scheduleTemplate = [
  {
    phase: 'Baseline & exam map',
    focus: 'Official advertisement, syllabus, marks, exam pattern, current status.',
    action: 'Verify the exam date, venue, eligibility, negative marking, and syllabus from official MPSC sources; inventory what you already know.',
    practice: 'Take a short baseline mixed MCQ test; list weak areas.',
    output: 'A realistic daily time budget and a weak-topic list.',
  },
  {
    phase: 'Paper IV — Unit I',
    focus: 'Computer Fundamentals, OS & File Systems.',
    action: 'Study number systems, endianness, CPU/memory, process/scheduling, file systems, slack, unallocated, inodes/MFT.',
    practice: 'Answer Paper IV Unit I MCQs; redo every wrong item.',
    output: 'A one-page file-system map plus an error list.',
  },
  {
    phase: 'Paper IV — Unit II',
    focus: 'DBMS & SQLite.',
    action: 'Study keys, normalization, SQL, joins, indexing, transactions, SQLite format, WAL, free pages, recovery.',
    practice: 'Write SQL queries; answer SQLite forensic MCQs.',
    output: 'A SQL/SQLite cheat sheet with recovery notes.',
  },
  {
    phase: 'Paper IV — Unit III',
    focus: 'Digital Forensics & Computer Forensics.',
    action: 'Study chain of custody, acquisition, hashing, write blocking, volatility, RAM, logs, timelines, carving, timestomping.',
    practice: 'Answer forensic process MCQs; build a tiny timeline.',
    output: 'A forensic workflow checklist and evidence log.',
  },
  {
    phase: 'Paper IV — Unit IV',
    focus: 'Multimedia Forensics.',
    action: 'Study image/audio/video formats, metadata, EXIF, steganography, ELA, PRNU, GOP, Nyquist, FFT/DCT, ENF.',
    practice: 'Answer multimedia forensic MCQs; calculate sample rates.',
    output: 'A multimedia-format cheat sheet.',
  },
  {
    phase: 'Paper IV — Unit V',
    focus: 'Mobile Forensics.',
    action: 'Study Android, iOS, SIM, AFU/BFU, JTAG, chip-off, extraction, app databases, WAL, plists.',
    practice: 'Answer mobile forensic MCQs; locate evidence paths.',
    output: 'A mobile-evidence map and extraction checklist.',
  },
  {
    phase: 'Paper III Part B',
    focus: 'General Forensic — the other 90 marks matter too.',
    action: 'Cover Chemistry, Fingerprints, Ballistics, Documents, DNA, Toxicology, Photography, Cyber Forensic, Crime Scene, Law.',
    practice: 'Do Paper III Part B mixed MCQs; make 10 one-page topic notes.',
    output: 'A 10-topic forensic checklist.',
  },
  {
    phase: 'Paper III Part A',
    focus: 'General Science — Physics, Chemistry, Biology/Mathematics.',
    action: 'Revise core concepts and numericals; choose Biology or Mathematics based on your strongest score.',
    practice: 'Do past-paper Paper III Part A MCQs; mark numerical traps.',
    output: 'A numerical formula sheet and chapter error list.',
  },
  {
    phase: 'Paper I & II',
    focus: 'English, GK, Mizo Culture & Heritage.',
    action: 'Do not starve the 200 common marks. Revise grammar, essay/précis/letter, current affairs, history, polity, economy, environment, science, Mizo.',
    practice: 'Answer mixed Paper I/II MCQs; write one essay and one précis.',
    output: 'A GK revision list and English error notebook.',
  },
  {
    phase: 'Full revision',
    focus: 'Paper IV recovery and cyber-forensic consolidation.',
    action: 'Re-read error lists; redo all wrong Paper IV questions; explain concepts aloud.',
    practice: 'A timed Paper IV section test.',
    output: 'A clean Paper IV error sheet.',
  },
];

function startOfDay(date: Date): Date {
  return new Date(date.getFullYear(), date.getMonth(), date.getDate());
}

function addDays(date: Date, days: number): Date {
  const next = new Date(date);
  next.setDate(next.getDate() + days);
  return next;
}

function daysBetween(a: Date, b: Date): number {
  return Math.round((startOfDay(b).getTime() - startOfDay(a).getTime()) / 86_400_000);
}

function isoDate(date: Date): string {
  const y = date.getFullYear();
  const m = String(date.getMonth() + 1).padStart(2, '0');
  const d = String(date.getDate()).padStart(2, '0');
  return `${y}-${m}-${d}`;
}

function dateLabel(date: Date): string {
  return date.toLocaleDateString('en-IN', { weekday: 'short', day: '2-digit', month: 'short', year: 'numeric' });
}

function scheduleForDay(dayNumber: number, total: number, date: Date): Omit<ScheduleDay, 'dayNumber' | 'dateLabel' | 'isoDate'> {
  if (dayNumber > total - 7) {
    const revision = [
      {
        phase: 'Final revision week',
        focus: 'Full mocks and weakness repair.',
        action: 'Sit timed full/section mocks; mark wrong answers; re-read concise notes; avoid starting new syllabus.',
        practice: 'One timed test; one review session; one rest/recall session.',
        output: 'A final "what I still don’t know" list; no new cramming.',
      },
      {
        phase: 'Final revision week',
        focus: 'Paper IV error replay.',
        action: 'Redo every wrong Paper IV question from the whole bank; explain why the wrong options are wrong.',
        practice: 'Paper IV timed replay.',
        output: 'A clean Paper IV error sheet.',
      },
      {
        phase: 'Final revision week',
        focus: 'Paper III + common papers.',
        action: 'Light recall for Paper III Part A/B and Paper I/II; revise Mizo, current affairs, grammar, formulas.',
        practice: 'Mixed recall quiz; no long reading.',
        output: 'A final one-pager per paper.',
      },
      {
        phase: 'Final revision week',
        focus: 'Exam eve / rest.',
        action: 'Review checklist, admit card, ID, venue, travel, sleep early.',
        practice: 'No heavy practice; short sanity check only.',
        output: 'Everything ready for exam day.',
      },
    ];
    if (dayNumber === total) return revision[3];
    const idx = (total - dayNumber) % 4;
    return revision[idx];
  }

  // Spread the syllabus once across the non-revision days instead of cycling
  // back to "baseline" after the first ten days.
  const syllabusDays = Math.max(1, total - 7);
  const templateIndex = Math.min(
    scheduleTemplate.length - 1,
    Math.floor(((dayNumber - 1) / syllabusDays) * scheduleTemplate.length),
  );
  const template = scheduleTemplate[templateIndex];
  const iso = isoDate(date);
  return { ...template, output: `${template.output} (${iso})` };
}

function buildSchedule(start: Date, exam: Date): ScheduleDay[] {
  const endPrep = addDays(exam, -1);
  const total = Math.max(1, daysBetween(start, endPrep));
  const days: ScheduleDay[] = [];

  for (let i = 0; i < total; i++) {
    const date = addDays(start, i);
    const dayNumber = i + 1;
    days.push({
      dayNumber,
      dateLabel: dateLabel(date),
      isoDate: isoDate(date),
      ...scheduleForDay(dayNumber, total, date),
    });
  }

  days.push({
    dayNumber: total + 1,
    dateLabel: dateLabel(exam),
    isoDate: isoDate(exam),
    phase: 'Exam day',
    focus: 'JSO Cyber Forensic exam.',
    action: 'Sleep well, arrive early, read instructions, attempt questions you know, manage negative marking, review answers with time.',
    practice: 'No studying after the last revision session.',
    output: 'Attempt the exam calmly.',
    examDay: true,
  });

  return days;
}

function readCompleted(): Record<string, boolean> {
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (!raw) return {};
    const parsed = JSON.parse(raw) as Record<string, boolean>;
    return parsed && typeof parsed === 'object' ? parsed : {};
  } catch {
    return {};
  }
}

export function JsoPrepPlan() {
  const [today] = useState(() => startOfDay(new Date()));
  const [completed, setCompleted] = useState<Record<string, boolean>>(() => readCompleted());
  const [persistError, setPersistError] = useState(false);

  const schedule = useMemo(() => buildSchedule(today, EXAM_DATE), [today]);
  const daysRemaining = Math.max(0, daysBetween(today, EXAM_DATE));
  const prepDays = schedule.filter((d) => !d.examDay);
  const completedCount = prepDays.filter((d) => completed[d.isoDate]).length;
  const progressPct = prepDays.length === 0 ? 0 : Math.round((completedCount / prepDays.length) * 100);

  useEffect(() => {
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(completed));
      setPersistError(false);
    } catch {
      setPersistError(true);
    }
  }, [completed]);

  function toggleDay(iso: string) {
    setCompleted((prev) => ({ ...prev, [iso]: !prev[iso] }));
  }

  function clearCompleted() {
    setCompleted({});
  }

  return (
    <div className="h-full overflow-y-auto scroll-panel" style={{ background: 'var(--bg-app)', color: 'var(--text-primary)' }}>
      <div className="max-w-5xl mx-auto px-5 sm:px-8 py-7 flex flex-col gap-6">
        <header className="flex flex-col gap-2">
          <div className="font-mono text-[10px] uppercase tracking-wider" style={{ color: 'var(--accent)' }}>
            MPSC JSO · Cyber Forensic · Full Preparation Guide
          </div>
          <h1 className="text-2xl font-semibold tracking-tight">Day-by-day completion plan to 28 Jan 2027</h1>
          <p className="text-sm max-w-3xl" style={{ color: 'var(--text-secondary)' }}>
            Built from today ({dateLabel(today)}). Your stated exam date is <b>28 Jan 2027</b>; verify the exact date,
            venue, eligibility, negative marking, and syllabus in the official MPSC advertisement before relying on it.
          </p>
          <div className="flex flex-wrap gap-2" aria-live="polite">
            <span className="text-xs px-2.5 py-1 rounded-md" style={{ background: 'var(--bg-panel-elev)', border: '1px solid var(--border)' }}>
              {daysRemaining} days until exam day
            </span>
            <span className="text-xs px-2.5 py-1 rounded-md" style={{ background: 'var(--bg-panel-elev)', border: '1px solid var(--border)' }}>
              {schedule.length} dated rows below
            </span>
            <span className="text-xs px-2.5 py-1 rounded-md" style={{ background: 'var(--bg-panel-elev)', border: '1px solid var(--border)' }}>
              {progressPct}% marked done
            </span>
          </div>
          <div className="h-2 rounded-full overflow-hidden" style={{ background: 'var(--bg-panel-elev)', maxWidth: 520 }}>
            <div className="h-full" style={{ width: `${progressPct}%`, background: 'var(--accent)' }} />
          </div>
          <div className="flex items-center gap-2">
            <p className="text-xs" style={{ color: 'var(--text-muted)' }}>
              {completedCount} of {prepDays.length} preparation days marked complete. Saved on this device.
            </p>
            <button
              type="button"
              onClick={clearCompleted}
              disabled={completedCount === 0}
              className="ml-auto px-2.5 py-1 rounded-md text-xs font-medium disabled:opacity-50"
              style={{ border: '1px solid var(--border)', color: 'var(--text-secondary)' }}
            >
              Reset progress
            </button>
          </div>
          {persistError && <p className="text-xs" style={{ color: 'var(--danger, #c00)' }}>Progress could not be saved on this device.</p>}
        </header>

        <section className="surface rounded-xl p-5">
          <h2 className="text-lg font-semibold mb-3">Exam structure</h2>
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="text-left" style={{ color: 'var(--text-muted)' }}>
                  <th className="py-2 pr-3">Paper</th>
                  <th className="py-2 pr-3">Content & weight</th>
                  <th className="py-2 pr-3">Marks</th>
                  <th className="py-2 pr-3">Time</th>
                  <th className="py-2 pr-3">Scope</th>
                </tr>
              </thead>
              <tbody>
                {PAPERS.map((p) => (
                  <tr key={p.paper} style={{ borderTop: '1px solid var(--border)' }}>
                    <td className="py-2 pr-3 font-medium whitespace-nowrap">{p.paper}</td>
                    <td className="py-2 pr-3" style={{ color: 'var(--text-secondary)' }}>{p.content}</td>
                    <td className="py-2 pr-3 whitespace-nowrap">{p.marks}</td>
                    <td className="py-2 pr-3 whitespace-nowrap">{p.time}</td>
                    <td className="py-2 pr-3 whitespace-nowrap">{p.scope}</td>
                  </tr>
                ))}
                <tr style={{ borderTop: '2px solid var(--border)' }}>
                  <td className="py-2 pr-3 font-semibold">Total</td>
                  <td className="py-2 pr-3">600 written + 75 interview</td>
                  <td className="py-2 pr-3 font-semibold">675</td>
                  <td className="py-2 pr-3">—</td>
                  <td className="py-2 pr-3">—</td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>

        <section className="surface rounded-xl p-5">
          <h2 className="text-lg font-semibold mb-3">Paper IV Cyber Forensic — the highest-weight specialist block</h2>
          <div className="flex flex-col gap-3">
            {PAPER_IV_UNITS.map((u) => (
              <div key={u.id} className="rounded-lg p-3" style={{ background: 'var(--bg-panel-elev)', border: '1px solid var(--border)' }}>
                <h3 className="text-sm font-semibold">{u.id} · {u.title} · 40 marks</h3>
                <p className="text-xs mt-1" style={{ color: 'var(--text-secondary)' }}>{u.focus}</p>
                <p className="text-xs mt-1"><b>Practice:</b> {u.drills}</p>
              </div>
            ))}
          </div>
        </section>

        <section className="surface rounded-xl p-5">
          <h2 className="text-lg font-semibold mb-3">Paper III Part B — General Forensic 100 marks</h2>
          <p className="text-sm mb-2" style={{ color: 'var(--text-secondary)' }}>Do not neglect these just because Paper IV is your specialist paper. 10 topics × 10 marks.</p>
          <div className="flex flex-wrap gap-1.5">
            {PAPER_III_FORENSIC_TOPICS.map((t) => (
              <span key={t} className="text-xs px-2.5 py-1 rounded-md" style={{ background: 'var(--bg-panel-elev)', border: '1px solid var(--border)' }}>{t}</span>
            ))}
          </div>
        </section>

        <section className="surface rounded-xl p-5">
          <h2 className="text-lg font-semibold mb-3">Daily completion system</h2>
          <ol className="text-sm list-decimal pl-5 flex flex-col gap-1.5" style={{ color: 'var(--text-secondary)' }}>
            <li>15–30 min recall first: formulas, file formats, SQL, law, English rules.</li>
            <li>Study one focused block from the day’s row; take short notes only on tricky concepts.</li>
            <li>Practice MCQs with a timer; choose answers; then reveal and explain every wrong option.</li>
            <li>Add wrong items to an error sheet; redo them after 2–3 days and again in the final week.</li>
            <li>End with a 5-minute output: one cheat-sheet line, one SQL query, one forensic checklist, or one cleaned error list.</li>
            <li>Mark the day complete only after practice + review + output.</li>
          </ol>
          <p className="text-xs mt-3" style={{ color: 'var(--text-muted)' }}>
            Negative marking matters. Prefer calibrated answering over guessing. Confirm exact negative-marking rules from official notices.
          </p>
        </section>

        <section className="surface rounded-xl p-5">
          <h2 className="text-lg font-semibold mb-3">Weekly rhythm</h2>
          <ul className="text-sm list-disc pl-5 flex flex-col gap-1.5" style={{ color: 'var(--text-secondary)' }}>
            <li><b>Weekly mock:</b> one timed mixed test; score by paper and topic.</li>
            <li><b>Weekly repair:</b> redo every wrong question; re-read the relevant notes.</li>
            <li><b>Weekly output:</b> update cheat sheets, formula list, SQL/SQLite notes, forensic checklists, Mizo/English notebook.</li>
            <li><b>Rest:</b> protect sleep; use light recall instead of marathon study.</li>
          </ul>
        </section>

        <section className="surface rounded-xl p-5">
          <h2 className="text-lg font-semibold mb-3">Full syllabus completion checklist</h2>
          <div className="grid gap-3 md:grid-cols-2 text-sm">
            <div className="rounded-lg p-3" style={{ background: 'var(--bg-panel-elev)' }}>
              <h3 className="font-semibold mb-1">Paper I — English</h3>
              <ul className="list-disc pl-5 flex flex-col gap-1" style={{ color: 'var(--text-secondary)' }}>
                <li>Précis, letter, comprehension, essay practice</li>
                <li>Parts of speech, usage, vocabulary, sentence formation MCQs</li>
                <li>Keep an error notebook</li>
              </ul>
            </div>
            <div className="rounded-lg p-3" style={{ background: 'var(--bg-panel-elev)' }}>
              <h3 className="font-semibold mb-1">Paper II — GK</h3>
              <ul className="list-disc pl-5 flex flex-col gap-1" style={{ color: 'var(--text-secondary)' }}>
                <li>Current events; history; geography; polity; economy</li>
                <li>Environment; general science</li>
                <li>Mizo Culture & Heritage — 16 marks</li>
              </ul>
            </div>
            <div className="rounded-lg p-3" style={{ background: 'var(--bg-panel-elev)' }}>
              <h3 className="font-semibold mb-1">Paper III Part A — Science</h3>
              <ul className="list-disc pl-5 flex flex-col gap-1" style={{ color: 'var(--text-secondary)' }}>
                <li>Physics 34; Chemistry 36; Biology or Mathematics 30</li>
                <li>Core concepts + numericals; formula sheet</li>
                <li>Past-paper MCQs; identify traps</li>
              </ul>
            </div>
            <div className="rounded-lg p-3" style={{ background: 'var(--bg-panel-elev)' }}>
              <h3 className="font-semibold mb-1">Paper III Part B — Forensic</h3>
              <ul className="list-disc pl-5 flex flex-col gap-1" style={{ color: 'var(--text-secondary)' }}>
                {PAPER_III_FORENSIC_TOPICS.map((t) => <li key={t}>{t}</li>)}
              </ul>
            </div>
          </div>
        </section>

        <section className="surface rounded-xl p-5">
          <h2 className="text-lg font-semibold mb-3">In-app practice tools</h2>
          <div className="flex flex-wrap gap-2 text-sm">
            <a className="px-3 py-1.5 rounded-lg" target="_blank" rel="noreferrer" style={{ background: 'var(--bg-panel-elev)', border: '1px solid var(--border)' }} href="/mpsc-jso-prep/index.html">Full Prep Workbench</a>
            <a className="px-3 py-1.5 rounded-lg" target="_blank" rel="noreferrer" style={{ background: 'var(--bg-panel-elev)', border: '1px solid var(--border)' }} href="/mpsc-jso-prep/index.html?mode=guide">Concept Guide</a>
            <a className="px-3 py-1.5 rounded-lg" target="_blank" rel="noreferrer" style={{ background: 'var(--bg-panel-elev)', border: '1px solid var(--border)' }} href="/mpsc-jso-prep/index.html?mode=qbank">Final MCQ Practice</a>
            <a className="px-3 py-1.5 rounded-lg" target="_blank" rel="noreferrer" style={{ background: 'var(--bg-panel-elev)', border: '1px solid var(--border)' }} href="/mpsc-jso-prep/maths-focus-guide.html">Maths Focus</a>
            <a className="px-3 py-1.5 rounded-lg" target="_blank" rel="noreferrer" style={{ background: 'var(--bg-panel-elev)', border: '1px solid var(--border)' }} href="/mpsc-jso-prep/science-study-guide.html">Science Guide</a>
            <a className="px-3 py-1.5 rounded-lg" target="_blank" rel="noreferrer" style={{ background: 'var(--bg-panel-elev)', border: '1px solid var(--border)' }} href="/mpsc-jso-p4-bank/index.html">P4 Real Bank</a>
          </div>
        </section>

        <section>
          <div className="flex items-end justify-between gap-3 mb-3">
            <div>
              <h2 className="text-lg font-semibold">Day-by-day schedule</h2>
              <p className="text-xs" style={{ color: 'var(--text-muted)' }}>Check a day only after practice + review + output. Saved on this device.</p>
            </div>
          </div>
          <div className="overflow-x-auto rounded-xl" style={{ border: '1px solid var(--border)' }}>
            <table className="w-full text-sm">
              <caption className="sr-only">Day-by-day JSO preparation schedule</caption>
              <thead>
                <tr className="text-left" style={{ background: 'var(--bg-panel-elev)', color: 'var(--text-muted)' }}>
                  <th className="p-2.5">Day</th>
                  <th className="p-2.5">Date</th>
                  <th className="p-2.5">Phase</th>
                  <th className="p-2.5">Focus</th>
                  <th className="p-2.5">Action</th>
                  <th className="p-2.5">Practice</th>
                  <th className="p-2.5">Output</th>
                  <th className="p-2.5">Done</th>
                </tr>
              </thead>
              <tbody>
                {schedule.map((d) => (
                  <tr key={d.isoDate} style={{ borderTop: '1px solid var(--border)', background: d.examDay ? 'var(--accent-soft)' : undefined }}>
                    <td className="p-2.5 whitespace-nowrap font-mono text-xs">Day {d.dayNumber}</td>
                    <td className="p-2.5 whitespace-nowrap text-xs">{d.dateLabel}</td>
                    <td className="p-2.5 text-xs" style={{ color: 'var(--text-secondary)' }}>{d.phase}</td>
                    <td className="p-2.5 text-xs">{d.focus}</td>
                    <td className="p-2.5 text-xs" style={{ color: 'var(--text-secondary)' }}>{d.action}</td>
                    <td className="p-2.5 text-xs" style={{ color: 'var(--text-secondary)' }}>{d.practice}</td>
                    <td className="p-2.5 text-xs" style={{ color: 'var(--text-secondary)' }}>{d.output}</td>
                    <td className="p-2.5">
                      {d.examDay ? (
                        <span className="text-xs font-semibold">EXAM</span>
                      ) : (
                        <input
                          type="checkbox"
                          aria-label={`Mark day ${d.dayNumber} complete`}
                          checked={Boolean(completed[d.isoDate])}
                          onChange={() => toggleDay(d.isoDate)}
                        />
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>

        <section className="surface rounded-xl p-5 text-sm" style={{ color: 'var(--text-secondary)' }}>
          <h2 className="text-base font-semibold mb-2" style={{ color: 'var(--text-primary)' }}>Exam-day checklist</h2>
          <ul className="list-disc pl-5 flex flex-col gap-1">
            <li>Sleep early; arrive early; carry admit card and required ID.</li>
            <li>Read instructions; confirm negative marking; attempt known questions first.</li>
            <li>Leave time to review answers; avoid last-minute cramming.</li>
          </ul>
          <p className="text-xs mt-3" style={{ color: 'var(--text-muted)' }}>
            This plan is a study aid, not an official advertisement. Confirm all exam rules and syllabus from official MPSC sources.
          </p>
        </section>
      </div>
    </div>
  );
}

export default JsoPrepPlan;
