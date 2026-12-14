---
title: "Final exam review guide · Tue Dec 15, 1:30–4:30 pm"
description: "ECE 310 final, Tue Dec 15, 2026, 1:30–4:30 pm, in 100 Noyes Laboratory or 2079 Natural History Building by NetID, three handwritten double-sided sheets of notes: roughly equal emphasis on Midterm 1, Midterm 2 and post-Midterm 2 content (FFT, filter design, multirate). Logistics, scope by third, problem types, what is new since Quiz 3, a plan for Dec 6–15 around the CS 374 and ECE 329 finals, and a sheet checklist."
tags: [exam, final]
---

*Final exam · **Tue Dec 15, 2026, 1:30–4:30 pm** · 100 Noyes Laboratory (NetIDs aa–lz) or 2079 Natural History Building (ma–zz) · three handwritten double-sided sheets · roughly equal emphasis on Midterm 1, Midterm 2 and post-Midterm 2 content (announced Nov 9, confirmed Dec 6) · [[exams/final/formula-sheet|formula sheet]] · [[exams/final/practice-final|practice final]] · [[exams/index|Exams]]*

> [!abstract] In one breath
> - **Tue Dec 15, 1:30–4:30 pm**, 100 Noyes Laboratory (NetIDs aa–lz) or 2079 Natural History Building (ma–zz). ECE 329's final is at 8 am the same day.
> - **Three** handwritten, double-sided 8.5 × 11 in sheets; the midterms allowed one. The announcement says nothing about calculators; the midterms allowed none.
> - The course website has **several practice exams with solutions**, which beat this site's practice final for timed runs; see §1.
> - **Equal thirds** (§2): Units 1–2 (HW1–4); Units 3–5 up to Lecture 23 (HW5–9); everything after Midterm 2, Lectures 25–32 (HW10–13). The last third has the fewest topics for the same weight, so each of its topics counts most.
> - **New since Quiz 3** (§4): multirate and practical conversion, Lectures 30–32. No homework on these lectures was among the course files on Dec 5.
> - **Plan** (§6): short daily sessions until the CS 374 final on Dec 11, the [[exams/final/practice-final|practice final]] timed on Sat Dec 12, repair on Sunday, then ECE 329 first.

## 1. Logistics

| | Fall 2026 final | source |
|---|---|---|
| when | Tue Dec 15, 2026, **1:30–4:30 pm** | announcement, Sun Dec 6 |
| where | **100 Noyes Laboratory**: NetIDs aa–lz · **2079 Natural History Building**: NetIDs ma–zz | announcement |
| conflict exam | Tue Dec 15, 7:00–10:00 pm, ECEB 2013, only with approval: fill out the [conflict form](https://forms.gle/Pr7k4asyCX4snmwj8) (also on the course website) by **Sun Dec 13, 3:00 pm** | announcement |
| notes | **three** sheets of 8.5 × 11 in handwritten notes, double-sided (the midterms allowed one) | announcement |
| calculator | not mentioned in the announcement; Midterms 1 and 2 allowed none | [[exams/midterm-2/index\|Midterm 2 guide]] §2 |
| scope | "roughly equal emphasis on Midterm 1, Midterm 2, and post-Midterm 2 content", the same split as the thirds announced in lecture | announcement; lecture, Mon Nov 9 |
| length | three hours: "those three hours for the final" | Midterm 2 review lecture, Mon Nov 2 |
| style | the instructor hoped to make the longer final "a bit more engaging" than the midterms | Mon Nov 2 |
| same day | ECE 329 final, Tue Dec 15, 8:00 am | your exam schedule |

> [!important] The course's own review material comes first
> - **Practice exams with solutions** are on the course website, "several" of them. Use them for the timed runs in §6. This site's [[exams/final/practice-final|practice final]] is an extra set written here, not an official one.
> - **"Conceptual Review Materials"**: a summary of the course learning objectives, with slides, in the Section E (3pm section) Box folder. Read it alongside the scope tables in §2.
>
> Neither was in the course files on Dec 6. Copy them into the course folder and they can be worked through here the way the midterm exams were.

## 2. Scope: three thirds

Announced in lecture on Mon Nov 9: "the final exam is expected to be one-third midterm one content, one third midterm two content, one third post midterm two content." The post-Midterm 2 part is HW10–HW13, with fewer topics than either midterm: "there is a slight lean towards the post midterm two content."

| third | lectures | homework | units and guides |
|---|---|---|---|
| **Midterm 1** | 1–11 | [[homework/hw1\|HW1]]–[[homework/hw4\|HW4]] | [[1-signals-and-systems/index\|Unit 1]] signals, systems, convolution · [[2-z-transform/index\|Unit 2]] z-transform, ROC, LCCDE, stability · [[exams/midterm-1/index\|Midterm 1 guide]] · [[exams/midterm-1/cheat-sheet\|cheat sheet]] |
| **Midterm 2** | 13–23 | [[homework/hw5\|HW5]]–[[homework/hw9\|HW9]] | [[3-fourier-analysis/index\|Unit 3]] DTFT, frequency response · [[4-sampling-and-reconstruction/index\|Unit 4]] sampling, D/A · [[5-dft-and-fft/index\|Unit 5]] DFT, spectral analysis, windows · [[exams/midterm-2/index\|Midterm 2 guide]] · [[exams/quiz-2\|Quiz 2]] |
| **after Midterm 2** | 25 (Oct 28 – Nov 6) to 32 (Dec 2, 4) | [[homework/hw10\|HW10]]–HW13 (HW11 and HW12 worked on the Quiz 3 page; HW13 not posted by Dec 5) | [[5-dft-and-fft/index\|Unit 5]] FFT, fast convolution · [[6-filter-design/index\|Unit 6]] practical filters, direct forms, GLP FIR filters, window method · [[7-multirate/index\|Unit 7]] multirate, practical A/D and D/A · [[exams/quiz-3\|Quiz 3 review]] |

> [!warning] What changed since the midterms
> - **Computing a circular convolution is back in.** Midterm 2 excluded it; fast convolution (Lecture 26, [[homework/hw10|HW10]] #2) is exactly that computation. The past problems the Midterm 2 guide struck out now count: FA2021 MT2 #6, FA2019 MT2 #1(g)–(h) and #11.
> - **The FFT is in** (Lecture 25, HW10 #1; FA2019 MT2 #1(j), #10).
> - **Still not tested:** [[concepts/short-time-fourier-transform|STFT and spectrograms]] (Lecture 24: spectral analysis part 3, "not material that we can technically test you on", Oct 21) and [[concepts/template-matching|template matching]] (Lecture 12).

## 3. Problem types by third

No past final was in the course files, so the first two thirds lean on the midterms' problem types and the last third on the homework and the post-midterm problems of FA2019 and FA2021.

**Midterm 1 third.** Every Midterm 1 had the same skeleton; the counts are out of seven past exams ([[exams/midterm-1/index|Midterm 1 guide]] §3):

| family | past exams | practice final |
|---|---|---|
| True/False → [[exams/midterm-1/true-false-bank\|bank]] | 7/7 | #1(a)–(c) |
| [[problems/classifying-system-properties\|property table]] → [[exams/midterm-1/system-property-bank\|bank]] | 7/7 | #2 |
| [[problems/finite-length-convolution\|finite]] and [[problems/infinite-length-convolution\|infinite]] convolution | 7/7 and 5/7 | #3 |
| [[problems/finding-h-from-input-output-pairs\|finding h]] | 7/7 | — |
| [[problems/z-transform-with-roc\|z-transform with ROC]] · [[problems/all-possible-rocs\|inverse z, all ROCs]] | 6/7 · 7/7 | #4 |
| [[problems/lccde-to-transfer-function-and-response\|LCCDE ↔ H(z)]] · [[problems/unbounded-outputs-and-pole-matching\|pole matching]] | 7/7 · 7/7 | #4, #5 |
| [[problems/parameters-for-stability\|parameters for stability]] · [[problems/two-sided-systems-as-recursions\|two-sided recursions]] | 3/7 · 2/7 | — |

**Midterm 2 third.** Counts out of eight past exams ([[exams/midterm-2/index|Midterm 2 guide]] §3):

| family | past exams | practice final |
|---|---|---|
| True/False → [[exams/midterm-2/true-false-bank\|bank]] | 8/8 | #1(d)–(f) |
| [[problems/dtft-and-inverse-dtft\|DTFT and inverse DTFT]] | 8/8 | #6(d) |
| [[problems/lti-response-to-sinusoids\|response to sinusoids]] · [[problems/magnitude-phase-and-group-delay\|magnitude, phase, group delay]] | 6/8 · 6/8 | #6(a)–(c) |
| [[problems/sampling-and-the-nyquist-rate\|sampling, Nyquist, aliasing]] · [[problems/digital-filtering-of-analog-signals\|A/D → filter → D/A]] | 7/8 · 7/8 | #1(e), #7 |
| [[problems/dft-values-and-zero-padding\|DFT values and zero padding]] · [[problems/circular-convolution-and-dft-properties\|DFT properties]] | 8/8 · 8/8 | #8(a)–(d) |
| [[problems/dft-spectral-analysis\|DFT spectral analysis]] | 7/8 | #8(e)–(f) |

**After Midterm 2.** The homework is the closest template:

| skill | homework | past-exam problems | practice on this site |
|---|---|---|---|
| [[concepts/butterfly-diagram\|branch weights]], [[concepts/fast-fourier-transform\|FFT cost]] | HW10 #1 | FA2019 MT2 #1(j), #10 | Quiz 3 #1–#3 · final #9(a)–(b) |
| linear vs circular, padding ([[concepts/fast-convolution\|fast convolution]]) | HW10 #2–#3 | FA2019 MT2 #1(g)–(h), #11 · FA2021 MT2 #6 | Quiz 3 #4–#5 · final #9(c)–(d) |
| scenario → [[concepts/filter-specifications\|filter specification]] | HW11 #1 | — | Quiz 3 #6 · final #10(a) |
| [[concepts/fir-and-iir\|FIR or IIR]] | HW11 #2 | the Midterm 1 pole families | Quiz 3 #7 · final #10(b) |
| [[concepts/direct-form-structures\|direct form I and II]] | HW11 #3–#4 | — | Quiz 3 #8–#9 · final #10(c) |
| [[concepts/glp-filter-types\|GLP type]], amplitude, linear phase, [[concepts/generalized-linear-phase\|phase plots]] | HW12 #1–#3 | the Midterm 2 magnitude-and-phase family | Quiz 3 #10–#11 · final #11(a) |
| [[concepts/window-method\|window method]], [[concepts/filter-transformations\|high-pass and band-pass]] | HW12 #4–#5 | — | Quiz 3 #12–#13 · final #11(b)–(d) |
| [[concepts/downsampling\|downsampling]], [[concepts/decimation\|decimation]] | HW13 not posted | — | Lecture 30 examples · final #12(a)–(b) |
| [[concepts/upsampling\|upsampling]], [[concepts/interpolator\|interpolator]], [[concepts/rate-conversion\|rate conversion]] | HW13 not posted | — | Lecture 31 examples · final #12(c)–(d) |
| [[concepts/zero-order-hold\|zero-order hold]], compensation, [[concepts/sample-and-hold-and-quantization\|quantization]] | HW8 #4(a) (ZOH only) | — | Lecture 32 examples · final #12(e) |

## 4. New since Quiz 3: multirate (Lectures 30–32)

Quiz 3 stopped at Lecture 29. Everything in [[7-multirate/index|Unit 7]] is new for this exam, and its one-card summary is on the unit page. What to be able to do:
- **Sketch a spectrum after $\downarrow D$:** stretch by $D$, divide by $D$, add the $D$ shifted copies. Aliasing unless $\omega_{max}\le\frac\pi D$. For a decimator, cut at $\frac\pi D$ first.
- **Sketch a spectrum after $\uparrow U$:** squeeze by $U$, same height, $U-1$ images. The interpolation filter: cutoff $\frac\pi U$, gain $U$.
- **Design a rate converter:** reduce $\frac UD$; up first; one filter with gain $U$ and cutoff $\min\{\frac\pi U,\frac\pi D\}$; new period $\frac DUT$.
- **Practical D/A:** the zero-order hold's droop ($\frac2\pi$ at $\frac\pi T$) and leftover images; the compensation filter $\frac{1}{\mathrm{sinc}(\Omega T/2)}$; the transition room $\frac{2\pi}{T}-2\Omega_{max}$, and how upsampling before the hold widens it.
- **Quantization in one line:** $2^b$ levels, error at most half a step.

The completed slides for Lecture 32 were not posted when its pages were written, so the answers to its slide 16 and 18 examples are the site's own (marked so on [[concepts/zero-order-hold|zero-order hold]]). Lectures 30 and 31 carry the instructor's ink.

## 5. Threads that cross the thirds

A final can join topics that sat on different exams. These pairs share one idea:

| earlier | later | the shared idea |
|---|---|---|
| sampling, copies every $2\pi$ (Lecture 17) | downsampling (Lecture 30) | stretching the axis and adding shifted copies; aliasing when they overlap |
| ideal D/A, sinc interpolation (Lecture 18) | interpolator (Lecture 31), zero-order hold (Lecture 32) | the ideal low-pass that keeps one copy; the hold is its cheap, imperfect version |
| ideal low-pass pair $\frac{\sin\omega_cn}{\pi n}$ (Lecture 14) | window method (Lecture 29) | the same sinc, shifted by $\frac{N-1}{2}$ and windowed |
| windows for spectral analysis (Lecture 23) | window method (Lecture 29) | main lobe ↔ resolution or transition band; side lobes ↔ leakage or stopband |
| $e^{-jM\omega}R(\omega)$, jumps of $\pi$ (Lecture 16) | GLP filters (Lecture 28) | real amplitude, linear phase, sign changes as jumps |
| poles, ROC, stability (Lectures 6–10) | FIR or IIR, direct forms (Lecture 27) | cancel first, then look for a finite non-zero pole |
| circular convolution as a DFT property (Lecture 21) | fast convolution (Lecture 26) | pad to $N+L-1$ so the wrap-around lands on zeros |

## 6. Plan, Sun Dec 6 – Tue Dec 15

CS 374's final is Fri Dec 11 at 8:00 am and ECE 329's is Tue Dec 15 at 8:00 am, five and a half hours before this one. The plan keeps ECE 310 to about an hour a day until the CS 374 exam, then gives it the weekend. Each topic session: formula box → recipe on the topic page → past problems closed book → repair the misses.

| day | ECE 310 work | links |
|---|---|---|
| **Sun Dec 6** | Unit 7, the newest material: the unit card, then each topic page's key box and quick check; Lecture 30 and 31 examples cold (about 1½ h) | [[7-multirate/index\|Unit 7]] · [[exams/final/formula-sheet\|formula sheet]] §7 |
| **Mon Dec 7** | The rest of the last third: the Quiz 3 boxes; redo the Quiz 3 practice problems you missed or skipped (1 h) | [[exams/quiz-3\|Quiz 3 review]] · [[homework/hw10\|HW10]] |
| **Tue Dec 8** | Midterm 1 third: cheat sheet; 20 minutes of the property and T/F banks; the FA2025 MT1 problems you would lose points on (1 h) | [[exams/midterm-1/cheat-sheet\|cheat sheet]] · [[exams/midterm-1/past-exams/fall-2025\|FA2025 MT1]] |
| **Wed Dec 9** | Midterm 2 third: the three formula boxes; the T/F bank; the practice-midterm problems you missed in November (1 h) | [[exams/midterm-2/index\|Midterm 2 guide]] §6–§8 · [[exams/midterm-2/practice-exam\|practice midterm]] |
| **Thu Dec 10** | CS 374 only | — |
| **Fri Dec 11** | CS 374 final, 8:00 am. Evening: draft the three sheets from the formula sheet, one per third (1 h) | [[exams/final/formula-sheet\|formula sheet]] |
| **Sat Dec 12** | **One of the course's practice exams, timed, 3 hours**, with your three sheets and no calculator; grade with its solutions. This site's [[exams/final/practice-final\|practice final]] is an extra if time allows | course website; grading table at the end of the site's practice final |
| **Sun Dec 13** | Repair: tag each lost point with its family; one past-exam problem per weak family (§3 tables). Split the day with ECE 329 (2 h for ECE 310) | [[problems/index\|problem families]] |
| **Mon Dec 14** | Mostly ECE 329 (it comes first). ECE 310: finish the three sheets; reread the Unit 7 card and the trap callouts (1 h) | [[exams/final/formula-sheet\|formula sheet]] |
| **Tue Dec 15** | ECE 329 at 8:00 am. Lunch. Then 30 minutes with your sheets and the Unit 7 card, no new problems. ECE 310 at 1:30 pm: Noyes 100 (aa–lz) or Natural History 2079 (ma–zz) | — |

## 7. Sheet checklist: three double-sided sheets

> [!tip] What to put on them
> One sheet per third is a natural split: sheet 1 for Units 1–2, sheet 2 for Units 3–5, sheet 3 for the FFT, filters and multirate, plus the values and your own mistakes. Three sheets leave room for a worked example per problem type, not just formulas.
>
> - [ ] Units 1–2: property tests, convolution rules, the z-pairs with their ROCs, ROC ⇔ causality and stability, the PFE cover-up ([[exams/final/formula-sheet|formula sheet]] §1).
> - [ ] Unit 3: DTFT pairs and properties, free values, Parseval, sinusoids through real and complex $h$, $e^{-jM\omega}R(\omega)$ (§2).
> - [ ] Unit 4: $\omega=\Omega T$, copies scaled $\frac1T$, Nyquist, alias reduction, ideal D/A, cutoff $\frac{\omega_c}{T}$ (§3).
> - [ ] Unit 5: DFT ↔ DTFT samples, bins in Hz, the property table, periodic sinc, two-bin cosine, lobe separation, window numbers (§4).
> - [ ] FFT: twiddle facts, merging equations, the four branch weights; fast convolution: pad to $N+L-1$ (§5).
> - [ ] Filters: hertz to rad/sample, dB values, FIR/IIR test, direct forms, the GLP type table and phase-plot reading, the window method and the two transformations (§6). Watch the $\alpha$/$M$ letters.
> - [ ] Multirate: the $\downarrow D$ and $\uparrow U$ spectra, decimator and interpolator filters, rate conversion, ZOH, compensation, transition room (§7).
> - [ ] Values without a calculator (§8) and your own repeated mistakes from the practice final.

## Related
[[exams/final/formula-sheet|Formula sheet]] · [[exams/final/practice-final|practice final]] · [[exams/midterm-1/index|Midterm 1 guide]] · [[exams/midterm-2/index|Midterm 2 guide]] · [[exams/quiz-3|Quiz 3 review]] · [[7-multirate/index|Unit 7]] · [[problems/index|problem families]] · [[supplements/course-summary|course summary]] · [[exams/index|all exams]]

### Sources for this page
Final date and time from your exam schedule; length from the Midterm 2 review lecture (Nov 2, recording); scope and weights from the lecture of Nov 9 (recording); the Lecture 24 exclusion from the lecture of Oct 21 (recording); problem-type counts from the Midterm 1 and Midterm 2 guides (fifteen past exams); Lectures 25–32 notes and slides; HW10–HW12 (no HW13 and no HW11 or HW12 keys among the course files on Dec 5).
