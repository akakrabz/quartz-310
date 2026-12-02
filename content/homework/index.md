---
title: "Homework"
description: "ECE 310 homework sets HW1–HW12: due dates, lectures, topics, exam skills and walkthroughs (HW7 on the Quiz 2 page; HW11 and HW12 on the Quiz 3 page)."
tags: [homework]
---

*Homework HW1–HW12 · HW1–HW4: [[1-signals-and-systems/index|Unit 1]], [[2-z-transform/index|Unit 2]] · HW5–HW6: [[3-fourier-analysis/index|Unit 3]] · HW7: [[exams/quiz-2|Quiz 2 page]] · HW8: [[4-sampling-and-reconstruction/index|Unit 4]] · HW9–HW10: [[5-dft-and-fft/index|Unit 5]] · HW11–HW12: [[6-filter-design/index|Unit 6]], worked on the [[exams/quiz-3|Quiz 3 page]] · Midterm 1 = HW1–HW4, [[exams/midterm-2/index|Midterm 2]] = HW5–HW9, after Midterm 2 = HW10–HW13 · [[exams/index|Exams]]*

Solve on paper, then open the folded solution. Each problem's **On the exam** line names past problems that reuse the idea.

## The sets

| set | due (2026) | lectures | topics | walkthrough |
|---|---|---|---|---|
| HW1 | Fri Sep 4 | [[1-signals-and-systems/01-digital-signals\|L1]]–[[1-signals-and-systems/03-system-properties\|L3]] | stem plots; reversal, shift, decimation; $\delta$/step forms; roots of $z^4 = \pm 1$; system properties | [[homework/hw1\|HW1]] |
| HW2 | Fri Sep 11 | [[1-signals-and-systems/03-system-properties\|L3]]–[[1-signals-and-systems/05-difference-equations-and-block-diagrams\|L5]] | linearity, time invariance; output from step response; $h$ from one pair; five convolutions | [[homework/hw2\|HW2]] |
| HW3 | Fri Sep 18 | [[2-z-transform/06-the-z-transform\|L6]]–[[2-z-transform/09-transfer-functions\|L9]] | z-transforms with ROC; properties; inverse for a given ROC; right-sided $H(z)$ | [[homework/hw3\|HW3]] |
| HW4 | Fri Sep 25 | [[2-z-transform/08-inverse-z-transform\|L8]]–[[2-z-transform/11-bibo-stability-and-causality\|L11]] | all ROCs; stability ⇔ $\sum\lvert h\rvert<\infty$; unbounded outputs; causal $h$; cascade; LCCDE → $H$, $h$, output | [[homework/hw4\|HW4]] |
| HW5 | Sun Oct 4 | [[3-fourier-analysis/13-fourier-analysis-and-the-dtft\|L13]]–[[3-fourier-analysis/14-dtft-properties\|L14]] | DTFTs from the definition; $X_d(0)$, $X_d(\pi)$, $\int X_d$, $\int\lvert X_d\rvert^2$ from a plot | [[homework/hw5\|HW5]] |
| HW6 | Fri Oct 9 | [[3-fourier-analysis/13-fourier-analysis-and-the-dtft\|L13]]–[[3-fourier-analysis/16-magnitude-and-phase-response\|L16]] | CTFT pairs; $x^*[n]$, $x^*[-n]$; inverse DTFTs; DTFT vs z-transform; accumulator; $x[n]+x[n-10]$; $\omega e^{j\sin\omega}$ | [[homework/hw6\|HW6]] |
| HW7 | Fri Oct 16 | [[3-fourier-analysis/15-frequency-response\|L15]]–[[4-sampling-and-reconstruction/18-ideal-digital-to-analog-conversion\|L18]] | magnitude and phase; sinusoid response; sampled spectrum; A/D → $H_d$ → D/A | [[exams/quiz-2\|Quiz 2 page]] |
| HW8 | Fri Oct 23 | [[4-sampling-and-reconstruction/17-ideal-analog-to-digital-conversion\|L17]]–[[4-sampling-and-reconstruction/19-aliasing\|L19]] | aliased sinusoids; choosing $T$; sampled spectra, $T_{\max}$; zero-order hold and ideal D/A; largest $T$ or bandwidth for A/D → $H_d$ → D/A | [[homework/hw8\|HW8]] |
| HW9 | Fri Oct 30 | [[5-dft-and-fft/20-discrete-fourier-transform\|L20]]–[[5-dft-and-fft/23-spectral-analysis-and-window-functions\|L23]] | circular shift from stem plots; DFT shifted by $N/2$; zero padding 18 → 30; cosines from $\lvert X[k]\rvert$; piano notes from a 256-point DFT | [[homework/hw9\|HW9]] |
| HW10 | Sun Nov 8 | [[5-dft-and-fft/25-fast-fourier-transform\|L25]]–[[5-dft-and-fft/26-fast-convolution-via-the-dft\|L26]] | branch weights in a 16-point FFT diagram; linear against circular convolution; zeros to pad for DFT- and FFT-based convolution | [[homework/hw10\|HW10]] |
| HW11 | Fri Nov 13 | [[6-filter-design/27-practical-filter-design\|L27]] | filter type and band edges from a scenario; FIR or IIR from $H(z)$; direct form I and II; a direct form II diagram → $H(z)$ | [[homework/hw11\|HW11]] (method) · answers: [[exams/quiz-3\|Quiz 3 page]] |
| HW12 | Fri Nov 20 | [[6-filter-design/28-fir-filter-design\|L28]]–[[6-filter-design/29-window-method-for-fir-filter-design\|L29]] | GLP or not, with $R(\omega)$, $M$, $\alpha$ and linear phase; reading a phase plot; the four $R(\omega)$ formulas; window method with the rectangular and the Hamming window; truncation as the least-squares choice | [[exams/quiz-3\|Quiz 3 page]] |

## Homework × exam families

| family | past MT1 | homework |
|---|---|---|
| [[exams/midterm-1/true-false-bank\|True/False]] | 7/7 | HW1 #4; HW2 #2, #3; HW4 #2 |
| [[problems/classifying-system-properties\|Property table]] | 7/7 | HW1 #5, #6; HW2 #1, #2 |
| [[problems/finite-length-convolution\|Finite convolution]] | 7/7 | HW1 #2; HW2 #5(a)–(c) |
| [[problems/infinite-length-convolution\|Infinite convolution]] | 5/7 | HW2 #5(b), (d), (e) |
| [[problems/finding-h-from-input-output-pairs\|Finding h]] | 7/7 | HW2 #3, #4; HW4 #4 |
| [[problems/z-transform-with-roc\|z-transform with ROC]] | 6/7 | HW1 #3; HW3 #1, #2 |
| [[problems/all-possible-rocs\|Inverse z / all ROCs]] | 7/7 | HW3 #3; HW4 #1 |
| [[problems/lccde-to-transfer-function-and-response\|LCCDE ↔ H(z)]] | 7/7 | HW3 #4; HW4 #6 |
| [[problems/unbounded-outputs-and-pole-matching\|Pole matching]] | 7/7 | HW4 #3, #5 |
| [[problems/parameters-for-stability\|Parameters for stability]] | 3/7 | none (closest HW4 #3) |
| [[problems/two-sided-systems-as-recursions\|Two-sided recursions]] | 2/7 | none |
| [[problems/dtft-and-inverse-dtft\|DTFTs and inverse DTFTs]] | MT2 | HW5 #1, #2; HW6 #2–#5 |
| [[problems/lti-response-to-sinusoids\|Response to sinusoids]] | MT2 | HW6 #6(b), #7; HW7 #2 |
| [[problems/magnitude-phase-and-group-delay\|Magnitude, phase, group delay]] | MT2 | HW6 #6(a); HW7 #1 |
| [[problems/sampling-and-the-nyquist-rate\|Sampling]] · [[problems/digital-filtering-of-analog-signals\|A/D → filter → D/A]] | MT2 | HW7 #3, #4; HW8 #1–#6 |
| [[problems/circular-convolution-and-dft-properties\|DFT properties]] | MT2 | HW9 #1, #2 |
| [[problems/dft-values-and-zero-padding\|DFT values and zero padding]] | MT2 | HW9 #3 |
| [[problems/dft-spectral-analysis\|DFT spectral analysis]] | MT2 | HW9 #4, #5 |

### Sources for this page
ECE 310 Fall 2026 HW1–HW12 and official solutions for HW1–HW10 (HW6 key posted Oct 16, HW8 key v1.1, HW9 and HW10 keys v1.0); slide-deck lecture dates.
