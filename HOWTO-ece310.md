# ECE 310 notes site — how to build, preview, and host

This folder is a **Quartz 5** site (`quartz.config.yaml`, `quartz.ts`, `content/`, `quartz/static/demos/`, `quartz/styles/custom.scss`).
The site is **archived** (Fall 2026, Lectures 1–32 complete). The notes are plain Markdown with Obsidian-style wikilinks and callouts,
so the `content/` folder also opens directly as an Obsidian vault (the concept map `.canvas` and the problem-family `.base` open there too).

## 1. Build and preview

Requirements: Node ≥ 22, npm ≥ 10.9.

```bash
npm ci                        # install dependencies (once per clone)
npm run install-plugins       # regenerates .quartz/plugins/index.ts
npx quartz build --serve      # http://localhost:8080  (rebuilds on save)
```

`npx quartz build` alone writes the static site to `public/`.
If the build fails with `Could not resolve "./.quartz/plugins"`, run `npm run install-plugins`.
Besides the 329 setup, this site uses two plugins: `@quartz-community/canvas-page` (renders the `.canvas` concept map) and
`@quartz-community/bases-page` (renders the `.base` table).

## 2. Before hosting

`configuration.baseUrl` in `quartz.config.yaml` is `notes.vops.ch/310` (host plus any sub-path, no protocol, no trailing slash).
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
port **8310** with the `try_files` rule above. Point the reverse proxy for the site at port 8310 (the compose file's comment names
`quartz-310.vops.ch`). Any later `git push` is picked up within `SYNC_INTERVAL`.

External requests at page load: Google Fonts (theme fonts), jsdelivr (KaTeX CSS) and cdnjs (Mermaid, only on the few pages with a
Mermaid diagram). The demos and drills are fully self-contained.

## 4. Writing conventions

- The site is organised by **topic**. The primary pages are the concept pages in `content/concepts/` (one per idea, hub
  `concepts/index.md`, concept map `concepts/concept-map.canvas`): frontmatter `title`, `description`, `tags` (`concept` first),
  `aliases`; then an italic header line (lectures with dates, homework, family), an `abstract` callout ("In one breath"),
  numbered `## 1. …` sections with `key` callouts for the notes' definitions and equations (lecture and equation numbers in
  the callout title), the worked examples as `question` + folded `success` callouts, the figures (≤ 3), folded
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
  `problems/exam-problem-families.base` reads them), past exams and practice in `content/exams/` (by exam: `midterm-1/`, `midterm-2/`, `final/`, plus the two quiz reviews; hub: `exams/index.md`), homework walkthroughs in `content/homework/`, demo pages in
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
- Lectures without a recording (13, 28–32) have no `lecture` callout; their pages quote the notes and the handwriting on the completed slides ("ink"). Answers not taken from the ink are titled `Answer (worked here: …)`; answers copied from it `Answer (instructor's ink)`. Slips in the course materials are on `0-toolkit/05-errata`.

## 5. What's here

- **Home** (`content/index.md`): the course map by topic, the conventions table and the callout legend.
- **71 concept pages** (`concepts/`, hub `concepts/index.md`): the primary content. Concept map of Units 1–2: `concepts/concept-map.canvas`.
- **Lectures 1–32** as thin pointer pages in seven units: signals and systems (L1–5), the z-transform (L6–11), Fourier analysis (L12–16),
  sampling and reconstruction (L17–19), the DFT and FFT (L20–26), filter design (L27–29), multirate and practical conversion (L30–32).
- **18 problem families** (`problems/`), listed in a table by the Bases plugin (`problems/exam-problem-families.base`).
- **Exams and practice** (`exams/`): Midterm 1 (overview, cheat sheet, T/F and system-property banks, 7 past exams), Midterm 2 (overview,
  practice midterm, T/F bank, 8 past exams), the Quiz 2 and Quiz 3 reviews, and the final (overview, formula sheet, practice final).
- **Homework walkthroughs** HW1–HW6 and HW8–HW11 (HW7 is worked on `exams/quiz-2.md`, HW11's and HW12's answers on `exams/quiz-3.md`).
- A **toolkit** (complex numbers, geometric series, signal transformations, factoring, errata in the course materials) and
  **supplements** (Singer–Munson reading guide, notation, course summary, transform tables, demo notebooks).
- **Interactive**: convolution explorer, pole-zero and ROC explorer, difference-equation simulator, frequency-response explorer,
  sampling explorer, Python demos and randomized practice drills (`quartz/static/demos/`).
