---
title: "Lecture 30 — Downsampling and decimation"
description: "Digital rate conversion: why it is needed; downsampling y[n] = x[Dn] in the time domain and its implicit sampling rate; the spectrum after downsampling; aliasing; the anti-aliasing filter with cutoff π/D and the decimator."
tags: [lecture, multirate]
lecture: 30
---

*Lecture 30 · Wed Nov 18 and Fri Nov 20, 2026 (the two dates on the title slide) · "Downsampling and decimation" · prev: [[6-filter-design/29-window-method-for-fir-filter-design|Lecture 29]] · next: [[7-multirate/31-upsampling-and-interpolation|Lecture 31]] · first lecture on digital rate conversion · completed slides (posted Dec 3), no recording*

> [!abstract] In one breath
> - $y[n]=x[Dn]$ keeps every $D$-th sample; the sampling rate that belongs to the samples drops to $\frac{f_s}{D}$.
> - $Y_d(\omega)=\frac1D\sum_{k=0}^{D-1}X_d\!\big(\frac{\omega-2\pi k}{D}\big)$: each copy stretched by $D$ about its centre, height divided by $D$.
> - Content above $\frac\pi D$ aliases. A decimator removes it first with a low-pass filter of cutoff $\frac\pi D$.

## What was covered

1. **§1 Digital rate conversion:** three groups of reasons (slides 3–5) → [[concepts/downsampling|downsampling]] §1
2. **§2.1 Downsampling and the time-domain** (eqs. 1–7, slides 6–7) → [[concepts/downsampling|downsampling]] §2
3. **§2.2 Downsampling and the frequency-domain** (eq. 8, Figure 1, slides 9–10) → [[concepts/downsampling|downsampling]] §4–5
4. **§2.3 Anti-aliasing filter** (eq. 9, slide 11) → [[concepts/decimation|decimation]] §1
5. **The decimator** (Figure 2, slide 12) and the notes' $D=5$ example (Figure 3) → [[concepts/decimation|decimation]] §2, §4

## Exercises from this lecture

All with the instructor's ink (completed slides, posted Dec 3); the answers the site had worked out on Nov 22 agree with it.
- Slide 6, $\{1,\dots,8\}$ downsampled by 2 and by 3 → [[concepts/downsampling|downsampling]] §2
- Example 1 (slide 8), $\cos(40\pi t)$ sampled at $T=\frac{1}{100}$ s, then $x[2n]$ and $x[3n]$ and the recovered signals → [[concepts/downsampling|downsampling]] §3
- Slide 10, a spectrum of triangles downsampled by 3, built term by term → [[concepts/downsampling|downsampling]] §4
- Example 2 (slides 13–15), a decimator with $D=3$ and $D=2$: sketch $Z_d(\omega)$ and $Y_d(\omega)$ → [[concepts/decimation|decimation]] §3

**Practice:** the quick checks on the two topic pages · background: [[problems/sampling-and-the-nyquist-rate|sampling and the Nyquist rate]]

## Related
[[7-multirate/index|Unit 7]] (this lecture opens it) · [[6-filter-design/index|Unit 6]] · [[concepts/sampling|sampling]] · [[concepts/aliasing|aliasing]] · [[concepts/nyquist-criterion|Nyquist criterion]] · [[concepts/index|Concepts]]

### Sources for this page
Snyder, Lecture 30 notes (§1–2.3, eqs. 1–9, Figures 1–3), blank slides (21 pages) and completed slides 1–15 (25 pages, posted Dec 3), Nov 18 and 20, 2026. No lecture recording.
