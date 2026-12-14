# ECE 310 notes site — how to build, preview, and host

This folder is a **Quartz 5** site (`quartz.config.yaml`, `quartz.ts`, `content/`, `quartz/static/demos/`, `quartz/styles/custom.scss`),
built the same way as the ECE 329 site. The notes are plain Markdown with Obsidian-style wikilinks and callouts, so the `content/`
folder also opens directly as an Obsidian vault (the concept map `.canvas` and the problem-family `.base` open there too).

## 1. Build and preview

Requirements: Node ≥ 22, npm ≥ 10.9. `node_modules/` is already installed in this folder (it came with the 329 copy and
contains every plugin this site uses), so no internet is needed for a build.

```bash
cd "~/Nextcloud/Notes/ECE 310/quartz"
npm run install-plugins       # regenerates .quartz/plugins/index.ts — needed once, because this site adds two plugins (see §6)
npx quartz build --serve      # http://localhost:8080  (rebuilds on save)
```

`npx quartz build` alone writes the static site to `public/`. On a fresh clone run `npm ci` first.
If the build fails with `Could not resolve "./.quartz/plugins"`, run `npm run install-plugins`.

## 2. Before hosting

`configuration.baseUrl` in `quartz.config.yaml` is `quartz-310.vops.ch` (host plus any sub-path, no protocol, no trailing slash).
It only affects the sitemap and social-preview URLs. If the site lives under a sub-path (e.g. `example.com/ece310/`),
build with `npx quartz build --baseDir /ece310`.

## 3. Hosting: the one rule your server needs

Quartz emits `page.html` files but links to them **without** the extension (`/concepts/convolution`), and folders are served with
a trailing slash. Your web server must try `$uri`, then `$uri.html`, then `$uri/`:

```nginx
location / {
    try_files $uri $uri.html $uri/ =404;
}
error_page 404 /404.html;
```

Caddy: `try_files {path} {path}.html {path}/ =404`. Opening `public/index.html` from disk (file://) does not work — search, graph,
page previews and the interactive demos load over HTTP.

### Docker / Portainer

`docker-compose.yml` is the same self-contained stack as for 329, pointed at this site: a `builder` container clones
`https://github.com/akakrabz/quartz-310`, checks it every 5 minutes and rebuilds whenever `master` moves; nginx serves the result on
port **8310** with the `try_files` rule above. Point the reverse proxy for `quartz-310.vops.ch` at port 8310.
Publishing a change is `git push`; the site follows within `SYNC_INTERVAL`.

External requests at page load: Google Fonts (theme fonts), jsdelivr (KaTeX CSS) and cdnjs (Mermaid, only on the few pages with a
Mermaid diagram). The demos and drills are fully self-contained.

## 4. Writing conventions (so new pages match)

- The site is organised by **topic**. The primary pages are the concept pages in `content/concepts/` (one per idea, hub
  `concepts/index.md`, concept map `concepts/concept-map.canvas`): frontmatter `title`, `description`, `tags` (`concept` first),
  `aliases`; then an italic header line (lectures with dates, homework, family), an `abstract` callout ("In one breath"),
  numbered `## 1. …` sections with `key` callouts for the notes' definitions and equations (lecture and equation numbers in
  the callout title), the worked examples as `question` + folded `success` callouts, the verified figures (≤ 3), folded
  `derivation` callouts, a `recipe` where there is one, at most one `trap` and one `exam` callout, a **Where it appears**
  line, `## Related` and `### Sources for this page`.
- One thin pointer page per lecture in `content/<unit>/NN-slug.md`, in the unit folders `1-signals-and-systems/`, `2-z-transform/`,
  `3-fourier-analysis/`, `4-sampling-and-reconstruction/`, `5-dft-and-fft/`, `6-filter-design/` and `7-multirate/` (each with an `index.md` listing the unit's
  topics first, then its lectures); frontmatter `title`, `description`, `tags`, `lecture`. A lecture page (≤ ~220 words) has the
  header line, an `abstract`, one `lecture` callout (≤ 70 words, not counted: how the professor framed the lecture and what he
  said to focus on), **What was covered** (the notes' sections, each pointing to its concept page), **Exercises from
  this lecture** (each example and where it is worked), a **Practice** line and `## Related`; no key callouts, figures,
  worked answers or exam callouts — those live on the concept pages.
- Problem families in `content/problems/` (frontmatter also `family_frequency`, `typical_points`, `lectures` — the Bases table
  `problems/exam-problem-families.base` reads them), past exams in `content/exams/midterm-1/past-exams/` and
  `content/exams/midterm-2/past-exams/` (hub: `exams/index.md`), homework walkthroughs in `content/homework/`, demo pages in
  `content/demos/` (the drills page is `demos/practice-drills.md`).
- Link with full paths: `[[concepts/region-of-convergence|ROC]]`. Inside tables escape the pipe: `[[page\|text]]`.
- Math: `$…$` inline, `$$…$$` on its own lines (every line prefixed with `> ` inside a callout). Use `\lvert z\rvert` instead of `|z|`
  inside tables. No custom macros. Sequences mark $n = 0$ with `\underset{\uparrow}{…}`; transforms are written in powers of $z^{-1}$
  with the ROC; LCCDEs use Lecture 9's form $y[n] + \sum a_k y[n-k] = \sum b_k x[n-k]$ (the same `b, a` as `scipy.signal.lfilter`).
  Unit 3 writes the DTFT $X_d(\omega)$ and the frequency response $H_d(\omega)$, with $\omega$ in radians per sample plotted on
  $[-\pi,\pi]$, the phase as a principal angle in $[-\pi,\pi]$ and the magnitude never negative; continuous-time transforms are
  $X_c(\Omega)$ or $X_a(\Omega)$, as the exams write them.
- Callouts: the Obsidian types plus this site's `key`, `recipe`, `trap`, `exam`, `intuition`, `derivation`, `lecture` (styled in
  `quartz/styles/custom.scss`). Worked answers go in folded `> [!success]-` callouts so pages work for self-testing.
  A `lecture` callout (title `In lecture — L16, Oct 7`) carries what the professor said in class, condensed from the lecture
  recording and lightly edited (grammar, dropped fillers; his phrasing and analogies kept); usually ≤ 2 per concept page (3 at most),
  ≤ 120 words each, never a substitute for the notes' equation (it sits right after the `key` callout it explains).
  Exam material is one layer: on a concept page, one `exam` callout near the end (≤ 40 words plus a list of linked exam
  problems, no solutions); citations name term, exam and problem (`FA2024 MT2 #4`) and link the exam page.
- Figures: inline `<figure class="ece-fig">…SVG…</figure>` with **no blank lines inside** and **a blank line after**; strokes use
  `currentColor` and the CSS variables `--accent`, `--accent2`, `--hi`, `--muted` so they follow dark mode.
- Demos: standalone HTML in `quartz/static/demos/<name>/index.html`, embedded with `<iframe src="/static/demos/<name>/">` inside
  `<div class="ece-demo">`.
- Python snippets are real: each was run and its output pasted underneath.
- Pages with `draft: true` in the frontmatter (e.g. a homework walkthrough before its due date) are left out of the build by the
  `remove-draft` filter, so published pages must not link to them. To hold a walkthrough back until its due date, wrap each
  link to it and each labelled answer on a published page in a comment marker `%%hw6:<base64 of the text>%%<shown now>%%/hw6%%`
  (Obsidian `%%…%%` comments are stripped by the build) and release with `python3 tools/hw6_release.py` (`--dry-run` to preview),
  which restores the text, updates the hub wording and removes the draft flag. HW6 was released this way on Oct 9/10; the script
  is the pattern for HW7 onward (rename the marker and the edit list).
- A lecture without a recording (13, 28–32) gets no `lecture` callout, and nothing on its pages is attributed to what was said in
  class: quote the notes and the handwriting on the completed slides ("ink") instead, and say so in the Sources line.
- A slide example that has no instructor's ink (a blank slide, "try this out", "left as an exercise", or a lecture whose completed
  slides are not posted yet) is worked on the concept page, checked in the build's verify script, and its folded answer is titled
  `Answer (worked here: …)`; answers copied from the ink are titled `Answer (instructor's ink)`. When the ink arrives, compare,
  retitle, and put any slip on `0-toolkit/05-errata`.

## 5. Checking a page without building

`python3 tools/check.py content path/to/katex.min.js` validates every wikilink, embed and heading anchor (`.canvas`/`.base` files count
as targets) and compiles every equation with KaTeX in strict mode. Run it before every push; every build has passed it (build 1: 90 pages,
2,827 links, 12,321 equations).

## 6. What's here (build 13, Dec 6, 2026 — Lectures 1–32, organised by topic, with the lecture recordings folded in)

- **Build 13 (Dec 6): the final's announcement.** The course announced the final on Dec 6 (the student pasted it): Tue Dec 15, 1:30–4:30 pm; 100 Noyes Laboratory for NetIDs aa–lz, 2079 Natural History Building for ma–zz; a conflict exam the same evening 7:00–10:00 pm in ECEB 2013 for approved requests (form by Sun Dec 13, 3:00 pm); three handwritten double-sided 8.5 × 11 in sheets; roughly equal emphasis on Midterm 1, Midterm 2 and post-Midterm 2 content; practice exams with solutions on the course website; "Conceptual Review Materials" (learning objectives and slides) in the Section E Box folder. `exams/final/index.md` (title, description, meta line, abstract, §1 table and a box on the course's own material, §6 plan rows, §7 sheet split), the exams hub and the home page now say so. Not in the course files on Dec 6, so not used yet: the course's practice exams and the conceptual review folder; the calculator rule (not in the announcement). `check.py` passes.
- **Build 12 (Dec 5): final-exam review.** New folder `content/exams/final/` for the final (Tue Dec 15, 2026, 1:30 pm, the date and
  time from the user's exam schedule): `index.md` (review guide: logistics, scope by third with the Nov 9 announcement, problem
  types per third with counts from the Midterm 1 and Midterm 2 guides and a table of post-Midterm 2 skills × homework × past
  problems, what is new since Quiz 3, threads across thirds, a plan for Dec 6–15 around the CS 374 final on Dec 11 and the ECE 329
  final at 8 am on Dec 15, a sheet checklist), `formula-sheet.md` (one box per unit: a new compact Units 1–2 box, the Midterm 2
  boxes §6–§8 and the Quiz 3 boxes copied with their links, a new Unit 7 box, numbers without a calculator) and
  `practice-final.md` (12 new problems, 150 points, 3 hours, 50 points per third; all answers the site's own).
  **Facts used and their sources:** three hours ("those three hours for the final", recording of the Nov 2 Midterm 2 review); the
  thirds (recording of Nov 9); the instructor hoping to make the final "a bit more engaging" (Nov 2); circular-convolution
  computation and the FFT now in scope (HW10). **Not in the course files on Dec 5:** room, conflict exam, allowed notes and
  calculator (the pages say "see the course page" and give the midterms' rules for comparison), HW13, HW11/HW12 keys, any past
  final or practice final. When the course announces any of these, update the logistics table and the header line of
  `exams/final/index.md`, and add a worked page for a posted practice final in the style of the past-exam pages.
  **Figures:** 4 from `tools/figs_final.py` (`python3 -B tools/figs_final.py OUTDIR [PAGE.md]` replaces `<!-- fig:NAME -->`
  markers in place; imports `figs_l24_27.py`, `figs_l28_30.py`, `figs_l31_32.py`), each rendered and looked at.
  **Checks:** `python3 -B tools/verify_final.py` recomputes every answer of the practice final and the numbers of the formula
  sheet's §7–§8 (102 checks, numpy only, ends with ALL OK); `tools/check.py` passes on 192 pages (5,708 links and anchors,
  23,480 KaTeX expressions). `npx quartz build` was not run. New tag: `final`.
  **Updated:** exams hub (description, header, the "Final exam" section now links the three pages), home page (Exams list).
- **Build 11 (Dec 5): Lectures 30–32 complete, new Unit 7.** Sources, all read page by page (the handwriting as images):
  `lecture/Lecture 30/ECE_310_Complete_Slides_Lecture_30.pdf` (25 pages, posted Dec 3); Lecture 31 notes (4 pages), blank and
  completed slides (18 pages); Lecture 32 notes (5 pages) and blank slides (24 pages; no completed slides yet). No recordings;
  no HW13 and no HW11/HW12 keys in `homework/` on Dec 5. Lecture 32 is the last content lecture.
  **New unit folder `content/7-multirate/`** (index and Lectures 30–32). Lecture 30 was moved there from `6-filter-design/` with
  `mv` (the old path no longer exists and every link was changed; `quartz.ts` needs nothing, the Explorer sorts by name). Unit 6
  now covers Lectures 27–29.
  **Lecture 30 against its ink:** slides 6, 7, 8 (Example 1), 10 and 13–15 (Example 2) agree with what the site had worked out on
  Nov 22. Those answers are retitled `Answer (instructor's ink, written out)`; slide 10's example (D = 3, triangles with edges
  ±π/4) is new on `downsampling`, with a figure; the slide-14 erratum notes the ink's correction; the `decimation-example2`
  caption in `figs_l28_30.py` (and on the page) now says ink. Still the site's own: the camera and radar answer of slide 4.
  **Five new concept pages:** `upsampling`, `interpolator`, `rate-conversion` (Lecture 31), `sample-and-hold-and-quantization`,
  `zero-order-hold` (Lecture 32). Aliases moved to avoid clashes: "rate conversion" from `downsampling` to `rate-conversion`,
  "zero-order hold" and "ZOH" from `ideal-reconstruction` to `zero-order-hold` (whose §5 now points on). Lecture pages 31 and 32;
  updated: Unit 6 index, home page, concepts index (71 pages), exams hub (final, post-midterm third), errata (four rows, one
  "read carefully" note), the Quiz 3 link to Lecture 30, the practice lines of Lectures 28 and 29 (HW12 is on the Quiz 3 page).
  **Figures:** 14 new ones from `tools/figs_l31_32.py` (`python3 -B tools/figs_l31_32.py OUTDIR [PAGE.md ...]` writes them and
  replaces the `<!-- fig:NAME -->` marker lines of the pages given; it imports `figs_l24_27.py` and `figs_l28_30.py`), each
  rendered with the light palette and looked at. The domes of Lecture 31's examples are drawn as half-ellipses: the slides give
  no formula, so only edges and centre heights are the lecture's.
  **Checks:** `python3 -B tools/verify_l31_32.py` (93 checks, numpy only: eq. 12 on random sequences, a time-domain
  interpolator and an up-3, filter, down-5 chain built from long windowed sincs, the ZOH transform by numerical integration,
  every number on the new pages, the ink of Lectures 30 and 31); `verify_l28_30.py`, `verify_l24_27.py` and `verify_quiz3.py`
  still pass; `tools/check.py` passes on all 189 pages (5,484 links and anchors, 22,616 KaTeX expressions). `npx quartz build`
  was not run.
  **Worked here, not the instructor's ink:** Lecture 32 slides 16 and 18 (the notes give 16(b) and the formula of 18(c), and
  they agree), and every quick check and practice problem on the new pages. Lecture 31 has ink for all of its examples.
  **To revisit when `ECE_310_Complete_Slides_Lecture_32.pdf` appears:** compare `zero-order-hold` §4 with the ink of slides 16
  and 18, retitle the two answers, update the Lecture 32 page's Exercises list and Sources line, add slips to the errata. If
  HW13 appears (the final's post-midterm third is HW10–HW13), give it a page and link it from Unit 7.
- **Build 10 (Dec 1): Quiz 3 review.** New page `content/exams/quiz-3.md` for the announced Quiz 3 (HW10–HW12, Lectures 25–29),
  built like `exams/quiz-2.md`: the announcement quoted, a lecture table, a formula sheet in five boxes (FFT, convolution with
  DFTs, practical filters, GLP FIR filters, window method) plus a box on the clash of letters between Lectures 27–29 and HW12
  ($\alpha$ and $M$), HW10 in brief (official key), HW11 and HW12 worked, and a practice quiz of 13 new problems and 12 True/False
  checks. There is no "What was actually asked" section yet: add one after the quiz, as on the Quiz 2 page. The announcement gave
  no date, length or allowed materials; the page says "see the course page".
  **The HW11 and HW12 answers are this site's own** (titled `Answer (worked here: no official key yet)`): no `HW11_SOL` or
  `HW12_SOL` was in `Notes/ECE 310/homework/` on Dec 1. When keys appear, compare, retitle the answers and fix the Sources line.
  Three readings to re-check then: HW12 #2(c) (the page gives the symmetry answer, (i) and (ii), first, and then a stricter (i)
  with its reason); HW12 #2(a), where "type-1/type-2" is read as an older two-type naming (the 2019 notes in `suppliment/` speak of
  an "antisymmetric design with Type 2 generalized linear phase"); and the jump at $5\pi/6$ in the HW12 #2 plot, which the handout
  does not label and which follows from the slope.
  **Figures:** 7 from `tools/figs_quiz3.py` (`python3 -B tools/figs_quiz3.py OUTDIR [PAGE.md]`; with a page argument it replaces
  the marker lines `<!-- fig:NAME -->` of that page in place; it imports the drawing helpers from `figs_l24_27.py`, so keep both
  files). The two phase plots are computed from actual filters. Each figure was rendered (light palette) and looked at.
  **Checks:** `python3 -B tools/verify_quiz3.py` recomputes every number on the page (159 checks, numpy only, ends with ALL OK);
  `tools/check.py` passes on all 181 pages (5,310 links and anchors, 21,961 KaTeX expressions). `npx quartz build` was not run.
  New tag: `quiz-3`.
  **Updated:** exams hub, home page, homework index (new HW12 row; HW11 and HW12 point to the Quiz 3 page), `homework/hw11.md` (the
  "open homework" notice became a pointer to the answers; the page keeps the methods), the Unit 5 and Unit 6 indexes, and the
  `exam` callouts of `window-method`, `glp-filter-types`, `generalized-linear-phase`, `direct-form-structures`,
  `filter-specifications`. HW11's answers and HW12 have no walkthrough page of their own: they live on the quiz page, as HW7 does
  on `quiz-2.md`.
- **Build 9 (Nov 22): the completed Lecture 27 slides, Lectures 28–30.** Sources, all read page by page (the handwritten pages as
  images): `lecture/Lecture 27/ECE_310_Complete_Slides_Lecture_27.pdf` (14 pages); for Lectures 28 and 29 the typeset notes, the
  blank slides and the completed slides (29 and 15 pages); for Lecture 30 the notes (4 pages) and the blank slides (21 pages):
  its completed slides were not posted yet. No recording was available after Nov 9, so the new pages have no `lecture` callouts.
  **Lecture 27:** direct form II (slide 11) and Example 2 (slides 12–13) now carry the instructor's ink; it agrees with what the
  site had (same equations, same branches and gains; the caption of `df-example2` in `tools/figs_l24_27.py` says so). Example 1(b)
  is still blank in the completed slides and stays marked as this site's answer.
  **Seven new concept pages:** `linear-phase-fir-filters`, `glp-filter-types`, `generalized-linear-phase` (Lecture 28),
  `window-method`, `filter-transformations` (Lecture 29), `downsampling`, `decimation` (Lecture 30). Extended: `window-functions`
  (§7: Bartlett, Hann, Blackman), `ideal-filters`, `filter-specifications`, `direct-form-structures`, `group-delay` (its alias
  "generalized linear phase" now belongs to the new page), `fir-and-iir`, `aliasing`, `sampling`, `magnitude-and-phase-response`.
  **Lecture pages** 28–30 in `6-filter-design/`; the Unit 6 index, home page, concepts index, exams hub and errata are updated.
  Lecture 30 opens the multirate part of the course and is filed in `6-filter-design/` for now: when the next multirate lecture
  arrives, decide whether to move it (with `downsampling`, `decimation` and the tag `multirate`) into a new unit folder.
  **Figures:** 16 new ones from `tools/figs_l28_30.py` (`python3 -B tools/figs_l28_30.py OUTDIR`; it imports the drawing class from
  `figs_l24_27.py`, so keep both files); each was rendered with the light and the dark palette and looked at.
  **Checks:** `python3 -B tools/verify_l28_30.py` recomputes every number, formula and worked example on the new and changed pages,
  including every result copied from the ink (130 checks with numpy, 135 when scipy is installed; ends with ALL OK);
  `tools/verify_l24_27.py` still passes (78 checks); `tools/check.py` passes on all 180 pages (5,260 links and anchors, 21,187 KaTeX
  expressions). `npx quartz build` was not run in this build (the checkout used had no `node_modules/`). New topic tag: `multirate`.
  Slips found in the Lecture 28–30 materials are on `0-toolkit/05-errata` (six rows, five "read carefully" notes).
  **Worked here, not the instructor's ink:** Lecture 27 Example 1(b); Lecture 28: the Type IV example (slide 20), Example 1 (slide 22),
  Example 3(c)–(d); Lecture 30: everything (slide 6, the camera and radar question of slide 4, Example 1, Example 2, the plotting
  recipe for slide 10).
  **To revisit when `ECE_310_Complete_Slides_Lecture_30.pdf` appears:** compare `downsampling` §2–4 and `decimation` §3 with the ink
  (in particular Example 1: the page reads "recovered signal" as D/A conversion at the reduced rate, period $DT$; Example 2: the
  sketches of $Z_d$ and $Y_d$ for $D=3$ and $D=2$), retitle the answers, update the lecture page's "Exercises" list and its Sources
  line, and add slips to the errata. The same for Lecture 28's Example 1 and Lecture 27's Example 1(b) if solutions are posted, and for
  the three band-stop "options to consider" on Lecture 29's slide 12, which the ink lists without a verdict.
  **Not done:** no page for HW12 (`homework/hw11.md` and the homework index are untouched), no problem family, drill or demo for
  Unit 6, no `lecture` callouts for Lectures 28–30.

- **Build 8 (Nov 10): Lectures 24–27, HW10, HW11.** Seven new concept pages: `short-time-fourier-transform` (Lecture 24, bonus, not
  tested), `fast-fourier-transform`, `butterfly-diagram`, `fast-convolution` (Lectures 25–26) and, for the new unit folder
  `6-filter-design/`, `ideal-filters`, `filter-specifications`, `direct-form-structures` (Lecture 27); lecture pages 24–27; a Unit 6 index;
  `homework/hw10.md` against the official key (v1.0); `homework/hw11.md` as a study guide without answers (open until Fri Nov 13: replace
  it with a walkthrough once the key is posted). Recordings used: Oct 28, Oct 30, Nov 6, the makeup recording posted Nov 6 and Nov 9
  (the Nov 2 recording is the Midterm 2 review). Direct form II and Lecture 27's Example 2 were scheduled for the Nov 11 lecture and are
  written from the notes and slides alone; Example 1(b)'s posted solution was not available either. The 14 new figures come from
  `tools/figs_l24_27.py` (`python3 -B tools/figs_l24_27.py OUTDIR` writes one `<name>.html` per figure for the `<!-- fig:name -->`
  markers), and every number on the new pages is recomputed by `python3 -B tools/verify_l24_27.py` (78 checks, numpy only, ends with
  ALL OK). `tools/check.py` passes on all 170 pages (5,011 links and anchors, 19,875 KaTeX expressions) and `npx quartz build` runs
  clean. New topic tags: `fft`, `filter-design`. Slips found in the Lecture 24–27 materials are on `0-toolkit/05-errata`; the final-exam
  announcement of Nov 9 (thirds: Midterm 1, Midterm 2, post-Midterm 2 = HW10–HW13) is on `exams/index` and the home page.
  The HW9 walkthrough was compared with the official key v1.0, posted after build 7: every answer agrees.

- **The lecture-recording layer (build 7, Nov 1).** Twelve recordings (Oct 2–30: L14–L23 plus the Oct 28/30 wrap-up and FFT start) were
  transcribed, digested and folded into the Midterm 2 pages as `lecture` callouts: 60 of them on 21 concept pages (≤ 3 each) and on the
  ten lecture pages L14–L23 (one each), two worked examples he did aloud (circular shift of {1,3,5,7,9}; leakage of cos(πn/5) at
  N = 50/51/55/60), spoken warnings as trap bullets, his exam remarks in the pages' exam callouts and in the review guide's §5
  ("What was said in lecture about the exam"), and the lecture dates corrected (L14 Sep 25 + Oct 2, L15 Oct 5, L18 Oct 12 + 14,
  L19 Oct 14 + 16, L21 Oct 19 guest lecture by Prof. Kamalabadi, L22 Oct 21 + 23, L23 Oct 23 + 26, demos Oct 28). Every callout was
  checked against the transcript by a separate reviewer; every new number recomputed. No recording exists for L13.

- **Home**: a learning hub — how to learn with the site (topic page → lecture pages as pointers → folded questions → problem
  families → homework → drills and demos → past exams as self-tests), the course map by topic (each unit's concept pages,
  with its lectures as a secondary line), the conventions table and the callout legend.
- **52 concept pages** (`concepts/`, hub `concepts/index.md`) are the primary content: each absorbed from its lectures the notes'
  definitions and key equations, the worked examples (folded answers), the verified SVG figures, derivations and recipes, and
  carries the exam layer (one `trap`, one `exam` callout). Build 6 added ten: periodic signals, digital processing of analog
  signals, zero padding, circular shift and reversal, DFT properties, periodic sinc, spectral leakage, spectral analysis,
  frequency resolution, window functions. The **concept map** of Units 1–2 is `concepts/concept-map.canvas`.
- **Lectures 1–23** as thin pointer pages in five units, each with an overview page listing topics first: signals and systems
  (L1–5), the z-transform and LTI systems (L6–11), Fourier analysis and frequency response (L12–16, `3-fourier-analysis/`),
  sampling and reconstruction (L17–19, `4-sampling-and-reconstruction/`) and the DFT and spectral analysis (L20–23: the DFT,
  DFT properties, spectral analysis, window functions; `5-dft-and-fft/`). Each lecture page lists what was covered, section by
  section, pointing to the concept pages, and where each of its examples is worked. Lecture 23 is the last Midterm 2 content.
- **18 problem families** — 10 from the past Midterm 1 exams, 8 from the past Midterm 2 exams (build 6 added DFT values and zero
  padding, circular convolution and DFT properties, DFT spectral analysis) — each with a recipe, traps, every past instance and
  fresh practice problems with folded solutions, listed in a live table by the Bases plugin (`problems/exam-problem-families.base`).
- **Exams** (`exams/index.md`, the self-test layer). Midterm 1: a review guide (scope, format, frequency of every problem type, a plan
  for the last day, top traps, the review-lecture problems), a cheat sheet, a true/false bank (43 statements), a system-property bank
  (46 systems) and 7 past exams (FA2025 … FA2019). Midterm 2 (Units 3–5, Lectures 13–23, HW5–HW9; Wed Nov 4, 2026, 7–9 pm): a review guide
  (scope with homework per unit and an on/not-on box — computing circular convolution is not tested — format, problem types by
  family, a day-by-day plan Oct 30–Nov 4, a sheet checklist and formula boxes for Units 3, 4 and 5), a practice midterm
  (`exams/midterm-2/practice-exam.md`), a true/false bank (all 49 statements of the eight exams) and 8 past exams (FA2019 … FA2025;
  FA2025, Do & Snyder, added Nov 1 with hand-written SVG figures and a numerically reconstructed #8), typed with folded solutions.
  Quiz 2 (`exams/quiz-2.md`, Oct 2026): a review page for HW5–HW7 / Lectures 13–18 with a formula box, HW7 worked against the
  official key, a one-section summary of Lecture 18 (ideal D/A) and a practice quiz; numbers in `verify/Q2_numbers.py`, figures in `verify/Q2_figs.py`.
  Quiz 3 (`exams/quiz-3.md`, Dec 2026): the same kind of page for HW10–HW12 / Lectures 25–29 (Build 10 below); numbers in
  `tools/verify_quiz3.py`, figures in `tools/figs_quiz3.py`.
  Final (`exams/final/`, Dec 2026): review guide, formula sheet for all seven units and a practice final (Build 12 below);
  numbers in `tools/verify_final.py`, figures in `tools/figs_final.py`.
- **Homework walkthroughs** HW1–HW6, HW8 and HW9 (HW7 is worked on `exams/quiz-2.md`, HW11 and HW12 on `exams/quiz-3.md`). HW9's page is `draft: true` until its Oct 30, 11:59 pm due date; run `python3 tools/hw9_release.py` after that (`--dry-run` to preview) to publish it and restore its links.
- A **toolkit** (complex numbers, geometric series, signal transformations, factoring and long division, errata in the course
  materials) and **supplements** (Singer–Munson notes reading guide, notation, course summary, transform tables, the demo notebooks).
- **Interactive**: convolution explorer, pole-zero & ROC explorer, difference-equation simulator, frequency-response explorer, sampling explorer, Python
  demos, and autograded randomized **practice drills** (TheorieLearn-style: fresh variants, hints after a wrong answer, worked
  solutions, exam scoring).
- Plugins added to the 329 setup: `@quartz-community/canvas-page` (renders the `.canvas` concept map) and
  `@quartz-community/bases-page` (renders the `.base` table). Both ship in `node_modules/`; run `npm run install-plugins` once.

Every number on the site is recomputed in Python (numpy/scipy) by verification scripts kept outside the repository: about 2,700
scripted checks plus 47,000 randomized checks of the drill generators in build 1, with more for every Unit 3 page in build 2. Slips
found in the official materials are listed on `0-toolkit/05-errata`.
