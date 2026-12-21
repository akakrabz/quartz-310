---
title: "Final exam overview"
description: "ECE 310 final exam material: the whole course in roughly equal thirds (Midterm 1, Midterm 2 and post-Midterm 2 content: FFT, filter design, multirate). Scope by third, what changed since the midterms, problem types, the multirate unit, and threads that cross the thirds."
tags: [exam, final]
---

*Final exam · three hours · roughly equal emphasis on Midterm 1, Midterm 2 and post-Midterm 2 content · [[exams/final/formula-sheet|formula sheet]] · [[exams/final/practice-final|practice final]] · [[exams/index|Exams]]*

> [!abstract] In one breath
> - **Equal thirds** (§1): Units 1–2 (HW1–4); Units 3–5 up to Lecture 23 (HW5–9); everything after Midterm 2, Lectures 25–32 (HW10–12). The last third has the fewest topics for the same weight, so each of its topics counts most.
> - Computing a circular convolution and the FFT, excluded from Midterm 2, are part of the last third.
> - **Multirate and practical conversion** (§3), Lectures 30–32, came after Quiz 3 and had no homework.
> - The formula boxes for all seven units are on the [[exams/final/formula-sheet|formula sheet]]; a full-length [[exams/final/practice-final|practice final]] (12 problems, 150 points) has folded solutions.

## 1. Scope: three thirds

The final weighted the three parts of the course roughly equally: Midterm 1 content, Midterm 2 content and post-Midterm 2 content. The post-Midterm 2 part (HW10–HW12) has fewer topics than either midterm, so it leans slightly heavier per topic.

| third | lectures | homework | units and guides |
|---|---|---|---|
| **Midterm 1** | 1–11 | [[homework/hw1\|HW1]]–[[homework/hw4\|HW4]] | [[1-signals-and-systems/index\|Unit 1]] signals, systems, convolution · [[2-z-transform/index\|Unit 2]] z-transform, ROC, LCCDE, stability · [[exams/midterm-1/index\|Midterm 1 overview]] · [[exams/midterm-1/cheat-sheet\|cheat sheet]] |
| **Midterm 2** | 13–23 | [[homework/hw5\|HW5]]–[[homework/hw9\|HW9]] | [[3-fourier-analysis/index\|Unit 3]] DTFT, frequency response · [[4-sampling-and-reconstruction/index\|Unit 4]] sampling, D/A · [[5-dft-and-fft/index\|Unit 5]] DFT, spectral analysis, windows · [[exams/midterm-2/index\|Midterm 2 overview]] · [[exams/quiz-2\|Quiz 2]] |
| **after Midterm 2** | 25–32 | [[homework/hw10\|HW10]]–HW12 (HW11 and HW12 worked on the Quiz 3 page) | [[5-dft-and-fft/index\|Unit 5]] FFT, fast convolution · [[6-filter-design/index\|Unit 6]] practical filters, direct forms, GLP FIR filters, window method · [[7-multirate/index\|Unit 7]] multirate, practical A/D and D/A · [[exams/quiz-3\|Quiz 3 review]] |

> [!warning] What changed since the midterms
> - **Computing a circular convolution is in.** Midterm 2 excluded it; fast convolution (Lecture 26, [[homework/hw10|HW10]] #2) is exactly that computation. Past problems that practise it: FA2021 MT2 #6, FA2019 MT2 #1(g)–(h) and #11.
> - **The FFT is in** (Lecture 25, HW10 #1; FA2019 MT2 #1(j), #10).
> - **Not tested:** [[concepts/short-time-fourier-transform|STFT and spectrograms]] (Lecture 24, spectral analysis part 3) and [[concepts/template-matching|template matching]] (Lecture 12).

## 2. Problem types by third

No past final is available, so the first two thirds lean on the midterms' problem types and the last third on the homework and the post-midterm problems of FA2019 and FA2021.

**Midterm 1 third.** Every Midterm 1 had the same skeleton; the counts are out of seven past exams ([[exams/midterm-1/index|Midterm 1 overview]] §3):

| family | past exams | practice final |
|---|---|---|
| True/False → [[exams/midterm-1/true-false-bank\|bank]] | 7/7 | #1(a)–(c) |
| [[problems/classifying-system-properties\|property table]] → [[exams/midterm-1/system-property-bank\|bank]] | 7/7 | #2 |
| [[problems/finite-length-convolution\|finite]] and [[problems/infinite-length-convolution\|infinite]] convolution | 7/7 and 5/7 | #3 |
| [[problems/finding-h-from-input-output-pairs\|finding h]] | 7/7 | — |
| [[problems/z-transform-with-roc\|z-transform with ROC]] · [[problems/all-possible-rocs\|inverse z, all ROCs]] | 6/7 · 7/7 | #4 |
| [[problems/lccde-to-transfer-function-and-response\|LCCDE ↔ H(z)]] · [[problems/unbounded-outputs-and-pole-matching\|pole matching]] | 7/7 · 7/7 | #4, #5 |
| [[problems/parameters-for-stability\|parameters for stability]] · [[problems/two-sided-systems-as-recursions\|two-sided recursions]] | 3/7 · 2/7 | — |

**Midterm 2 third.** Counts out of eight past exams ([[exams/midterm-2/index|Midterm 2 overview]] §3):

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
| [[concepts/downsampling\|downsampling]], [[concepts/decimation\|decimation]] | — | — | Lecture 30 examples · final #12(a)–(b) |
| [[concepts/upsampling\|upsampling]], [[concepts/interpolator\|interpolator]], [[concepts/rate-conversion\|rate conversion]] | — | — | Lecture 31 examples · final #12(c)–(d) |
| [[concepts/zero-order-hold\|zero-order hold]], compensation, [[concepts/sample-and-hold-and-quantization\|quantization]] | HW8 #4(a) (ZOH only) | — | Lecture 32 examples · final #12(e) |

## 3. Multirate (Lectures 30–32)

Quiz 3 stopped at Lecture 29, so [[7-multirate/index|Unit 7]] appears only on the final; its one-card summary is on the unit page. What to be able to do:
- **Sketch a spectrum after $\downarrow D$:** stretch by $D$, divide by $D$, add the $D$ shifted copies. Aliasing unless $\omega_{max}\le\frac\pi D$. For a decimator, cut at $\frac\pi D$ first.
- **Sketch a spectrum after $\uparrow U$:** squeeze by $U$, same height, $U-1$ images. The interpolation filter: cutoff $\frac\pi U$, gain $U$.
- **Design a rate converter:** reduce $\frac UD$; up first; one filter with gain $U$ and cutoff $\min\{\frac\pi U,\frac\pi D\}$; new period $\frac DUT$.
- **Practical D/A:** the zero-order hold's droop ($\frac2\pi$ at $\frac\pi T$) and leftover images; the compensation filter $\frac{1}{\mathrm{sinc}(\Omega T/2)}$; the transition room $\frac{2\pi}{T}-2\Omega_{max}$, and how upsampling before the hold widens it.
- **Quantization in one line:** $2^b$ levels, error at most half a step.

No completed slides were posted for Lecture 32, so the answers to its slide 16 and 18 examples are the site's own (marked so on [[concepts/zero-order-hold|zero-order hold]]). Lectures 30 and 31 carry the instructor's ink.

## 4. Threads that cross the thirds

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

## Related
[[exams/final/formula-sheet|Formula sheet]] · [[exams/final/practice-final|practice final]] · [[exams/midterm-1/index|Midterm 1 overview]] · [[exams/midterm-2/index|Midterm 2 overview]] · [[exams/quiz-3|Quiz 3 review]] · [[7-multirate/index|Unit 7]] · [[problems/index|problem families]] · [[supplements/course-summary|course summary]] · [[exams/index|all exams]]

### Sources for this page
Scope and weights from the lectures (recordings); problem-type counts from the Midterm 1 and Midterm 2 overviews (fifteen past exams); Lectures 25–32 notes and slides; HW10–HW12.
