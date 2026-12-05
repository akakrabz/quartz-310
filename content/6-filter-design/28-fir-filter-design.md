---
title: "Lecture 28 — FIR filter design"
description: "Why FIR filters are designed with linear phase: truncating the ideal low-pass response at n = 0 versus shifting it first; group delay; the four types of symmetric and antisymmetric FIR filters and what each can be; amplitude response; strict linear phase versus generalized linear phase."
tags: [lecture, filter-design]
lecture: 28
---

*Lecture 28 · Wed Nov 11 and Fri Nov 13, 2026 (the two dates on the title slide) · "FIR filter design" · prev: [[6-filter-design/27-practical-filter-design|Lecture 27]] · next: [[6-filter-design/29-window-method-for-fir-filter-design|Lecture 29]] · no recording available*

> [!abstract] In one breath
> - Cutting the ideal sinc at $n=0$ gives a poor magnitude and a non-linear phase; shifting it by $\alpha=\frac{N-1}{2}$ first gives a symmetric filter with linear phase.
> - Four types by symmetry and length. Each is a real amplitude times $e^{-j\alpha\omega}$, with a $j$ for odd symmetry; forced zeros at $0$ or $\pi$ limit what each can be.
> - Strict linear phase: $\angle H_d=-\alpha\omega$. Generalized linear phase: plus constant offsets and $\pi$ jumps. The group delay is $\alpha$ in both.

## What was covered

1. **FIR vs. IIR, issues with ideal filters** (slides 3–4) → [[concepts/linear-phase-fir-filters|shift, then truncate]] §1 · [[concepts/fir-and-iir|FIR and IIR]]
2. **§1 Linear-phase FIR filters motivation:** truncation at $n=0$ (eq. 2, Figure 1, slides 5–6); group delay and the image example (eq. 3, slides 7–10); shifting by $\alpha$ (eq. 4, Figure 2, slides 11–12) → [[concepts/linear-phase-fir-filters|shift, then truncate]] §2–4
3. **§2–2.4 The four types** (eqs. 5–14, slides 13–21) and **Table 1, possible filter structures** (slide 23) → [[concepts/glp-filter-types|the four types]] §1–4
4. **§2.5 Amplitude response and linear phase** (eqs. 15–21, slide 25) → [[concepts/generalized-linear-phase|generalized linear phase]] §1
5. **§3 Linear phase vs. generalized linear phase** (eqs. 22–23, slide 26) → [[concepts/generalized-linear-phase|generalized linear phase]] §2

## Exercises from this lecture

- Slides 14, 16, 18: Type I, II, III examples, worked in ink; slide 20: Type IV, "Try this out!", worked on the site → [[concepts/glp-filter-types|the four types]] §2–3
- Example 1 (slide 22), identify the type of three filters: blank in the completed slides, worked on the site → [[concepts/glp-filter-types|the four types]] §5
- Example 2 (slide 24), choose coefficients for a high-pass filter: ink → [[concepts/glp-filter-types|the four types]] §5
- Example 3 (slide 27), GLP or not, type, linear phase: (a), (b) in ink; (c), (d) worked on the site → [[concepts/generalized-linear-phase|generalized linear phase]] §3

**Practice:** HW12 #1–#3, worked on the [[exams/quiz-3|Quiz 3 review]] · [[exams/midterm-2/practice-exam|practice midterm]] #4 · [[problems/magnitude-phase-and-group-delay|magnitude, phase and group delay]]

## Related
[[6-filter-design/index|Unit 6]] · [[concepts/group-delay|group delay]] · [[concepts/magnitude-and-phase-response|magnitude and phase response]] · [[concepts/ideal-filters|ideal filters]] · [[concepts/index|Concepts]]

### Sources for this page
Snyder, Lecture 28 notes (§1–3, eqs. 1–23, Figures 1–2, Table 1), blank slides and completed slides 1–27 (29 pages), Nov 11 and 13, 2026. No lecture recording.
