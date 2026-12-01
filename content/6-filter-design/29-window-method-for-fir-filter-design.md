---
title: "Lecture 29 — Window method for FIR filter design"
description: "The window method in three steps (ideal response, shift, window); rectangular, Bartlett, Hann, Hamming and Blackman windows and the tradeoff between transition bandwidth and stopband attenuation; high-pass, band-pass and band-stop filters made from a low-pass design."
tags: [lecture, filter-design]
lecture: 29
---

*Lecture 29 · Mon Nov 16, 2026 · "Window method for FIR filter design" · prev: [[6-filter-design/28-fir-filter-design|Lecture 28]] · next: [[6-filter-design/30-downsampling-and-decimation|Lecture 30]] · no recording available*

> [!abstract] In one breath
> - Window method: $d[n]$ from the inverse DTFT of the ideal response, $g[n]=d[n-\alpha]$, $h[n]=g[n]w[n]$.
> - The window trades transition bandwidth against stopband attenuation; a longer filter only narrows the transition band.
> - High-pass $=\delta[n]-$ low-pass (odd $N$) or $(-1)^n$ times a low-pass with cutoff $\pi-\omega_c$; band-pass $=2\cos(\omega_0n)\,\times$ low-pass; band-stop $=\delta[n]-$ band-pass.

## What was covered

1. **§1 Window method:** the three steps and the low-pass case (eq. 1, slides 3–4) → [[concepts/window-method|window method]] §1
2. **Window functions:** rectangular, Hamming, Bartlett, Hann, Blackman (eqs. 2–6, slide 5) → [[concepts/window-method|window method]] §2 · [[concepts/window-functions|window functions]] §7
3. **Choice of window and the tradeoff** (Figure 1, slides 6–8, with ink on slide 8) → [[concepts/window-method|window method]] §3–4
4. **§2.1 Low-pass filters** (eqs. 7–13) → [[concepts/window-method|window method]] §1, §5
5. **§2.2 High-pass filters:** by the integral, by $1-D_{lpf}$, by modulation for even length (eqs. 14–24, slides 9–10) → [[concepts/filter-transformations|from a low-pass design]] §1–3
6. **§2.3 Band-pass filters** (eqs. 25–29, slide 11) → [[concepts/filter-transformations|from a low-pass design]] §4
7. **§2.4 Band-stop filters** and the three options in ink (eqs. 30–33, slide 12) → [[concepts/filter-transformations|from a low-pass design]] §6

## Exercises from this lecture

- Example 1 (slide 9), length-31 high-pass filter by the window method: ink → [[concepts/filter-transformations|from a low-pass design]] §1
- Example 2 (slide 13), length-25 band-pass filter for $\frac\pi4\le\lvert\omega\rvert\le\frac\pi2$: ink → [[concepts/filter-transformations|from a low-pass design]] §5

**Practice:** HW12 #4–#5 (was due Fri Nov 20; no page on this site) · the worked examples and quick checks on the two topic pages

## Related
[[6-filter-design/index|Unit 6]] · [[concepts/window-functions|window functions]] · [[concepts/glp-filter-types|the four types]] · [[concepts/filter-specifications|filter specifications]] · [[concepts/index|Concepts]]

### Sources for this page
Snyder, Lecture 29 notes (§1–2.4, eqs. 1–33, Figure 1), blank slides and completed slides 1–13 (15 pages), Nov 16, 2026. No lecture recording.
