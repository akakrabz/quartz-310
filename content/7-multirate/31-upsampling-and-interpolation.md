---
title: "Lecture 31 — Upsampling and interpolation"
description: "Upsampling by U in the time domain (U − 1 zeros after each sample) and in the frequency domain (Y_d(ω) = X_d(Uω)); the interpolation filter with cutoff π/U and gain U, and the interpolator; rate conversion by a non-integer factor U/D: interpolate, one low-pass filter, decimate."
tags: [lecture, multirate]
lecture: 31
---

*Lecture 31 · Mon Nov 30, 2026 · "Upsampling and interpolation" · prev: [[7-multirate/30-downsampling-and-decimation|Lecture 30]] · next: [[7-multirate/32-practical-sampling-and-reconstruction|Lecture 32]] · the notes call it the end of the course's discussion of digital rate conversion · completed slides, no recording*

> [!abstract] In one breath
> - Upsampling by $U$ inserts $U-1$ zeros after every sample: rate $Uf_s$, spectrum $Y_d(\omega)=X_d(U\omega)$, squeezed by $U$, with $U-1$ images in $[-\pi,\pi]$.
> - An interpolation filter, low-pass with cutoff $\frac\pi U$ and gain $U$, after the upsampler removes the images and fills in the zeros.
> - Rate $\frac UD$: upsample by $U$, one low-pass filter with gain $U$ and cutoff $\min\{\frac\pi U,\frac\pi D\}$, downsample by $D$. Interpolate first.

## What was covered

1. **§1.1 Upsampling and the time-domain** (eqs. 1–7, slides 3–4) → [[concepts/upsampling|upsampling]] §1
2. **§1.2 Upsampling and the frequency-domain** (eqs. 8–12, Figure 1, slides 5–6) → [[concepts/upsampling|upsampling]] §2
3. **§1.3 Interpolation filter and the interpolator** (eq. 13, Figures 2–4, slides 8–11) → [[concepts/interpolator|interpolator]] §1–2
4. **§2 Rate conversion by a non-integer factor** (Figure 5, slides 12–13) and why the interpolator goes first → [[concepts/rate-conversion|rate conversion by U/D]] §1–2

## Exercises from this lecture

All with the instructor's ink:
- Slide 3, $\{1,2,3,4\}$ upsampled by 2 and by 3; slide 4, the sampling rate after upsampling by 5 → [[concepts/upsampling|upsampling]] §1
- Example 1 (slide 7), $X_d(2\omega)$ and $X_d(3\omega)$ for a dome on $\pm\frac\pi2$ → [[concepts/upsampling|upsampling]] §3
- Example 2 (slides 14–15), $\uparrow2$, $H(\omega)$, $\downarrow5$, then $\downarrow3$: sampling period, filter and four spectra → [[concepts/rate-conversion|rate conversion by U/D]] §3

**Practice:** the quick checks and practice problems on the three topic pages · no homework on this lecture among the course files on Dec 5

## Related
[[7-multirate/index|Unit 7]] · [[concepts/downsampling|downsampling]] · [[concepts/decimation|decimation]] · [[concepts/ideal-reconstruction|ideal reconstruction]] · [[concepts/index|Concepts]]

### Sources for this page
Snyder, Lecture 31 notes (§1–2, eqs. 1–13, Figures 1–5), blank slides and completed slides 1–15 (18 pages), Nov 30, 2026. No lecture recording.
