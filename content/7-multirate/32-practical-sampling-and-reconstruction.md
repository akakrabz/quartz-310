---
title: "Lecture 32 — Practical sampling and reconstruction of analog signals"
description: "Practical A/D: sample-and-hold and quantization. Practical D/A: why sinc interpolation cannot be built, the zero-order hold and its droop and images, the analog compensation filter, the transition bandwidth it is allowed, and upsampling before the hold to widen it to 2π(U − 1)/T."
tags: [lecture, sampling, reconstruction]
lecture: 32
---

*Lecture 32 · Wed Dec 2 and Fri Dec 4, 2026 (the two dates on the title slide) · "Practical sampling and reconstruction of analog signals" · prev: [[7-multirate/31-upsampling-and-interpolation|Lecture 31]] · the last content lecture of the course · written from the notes and the blank slides: no completed slides, no recording*

> [!abstract] In one breath
> - A/D in practice: a sample-and-hold circuit samples, and quantization rounds each value to a level (ignored in this course).
> - D/A in practice: sincs are non-causal and unstable, so each sample is held for $T$, the zero-order hold. It droops and leaves images; an analog compensation filter $\frac{1}{\mathrm{sinc}(\Omega T/2)}$ on $\lvert\Omega\rvert\lt\frac\pi T$ repairs both.
> - That filter needs a transition band, and there is room only between copies: $\frac{2\pi}{T}(1-\frac1k)$ at $k$ times the Nyquist rate, $\frac{2\pi}{T}(U-1)$ after upsampling by $U$ before the hold.

## What was covered

1. **§1 Practical analog-to-digital conversion:** sample-and-hold (Figure 1, slides 3–4) and quantization (slide 5) → [[concepts/sample-and-hold-and-quantization|sample-and-hold and quantization]]
2. **§2 Practical digital-to-analog conversion:** the two issues with sinc interpolation (eq. 2, slides 6–8) → [[concepts/zero-order-hold|zero-order hold]] §1
3. **§2.1 Zero-order hold DAC** (eqs. 3–6, Figure 2, slides 9–11) → [[concepts/zero-order-hold|zero-order hold]] §2
4. **The compensation or reconstruction filter** (eq. 7, Figures 3–4, slides 12–15) → [[concepts/zero-order-hold|zero-order hold]] §3
5. **§3 Upsampled D/A** and the transition bandwidth (slides 15–18) → [[concepts/zero-order-hold|zero-order hold]] §4

## Exercises from this lecture

None had the instructor's ink on Dec 5; both are worked on the site and marked as such.
- Slide 16, the compensation filter's maximum transition bandwidth at the Nyquist rate, at twice it, at $k$ times it → [[concepts/zero-order-hold|zero-order hold]] §4
- Slide 18, the same after upsampling by 2, by 3, by $U$ before ZOH D/A → [[concepts/zero-order-hold|zero-order hold]] §4

**Practice:** the quick check on [[concepts/sample-and-hold-and-quantization|sample-and-hold and quantization]] · earlier zero-order-hold problems: [[homework/hw8|HW8]] #4, [[exams/midterm-2/past-exams/fall-2019|FA2019 MT2]] #8(a)

## Related
[[7-multirate/index|Unit 7]] · [[concepts/ideal-reconstruction|ideal reconstruction]] · [[concepts/sampling|sampling]] · [[concepts/upsampling|upsampling]] · [[concepts/interpolator|interpolator]] · [[concepts/index|Concepts]]

### Sources for this page
Snyder, Lecture 32 notes (§1–3, eqs. 1–7, Figures 1–4) and blank slides 1–18 (24 pages), Dec 2 and 4, 2026. No completed slides and no lecture recording were available on Dec 5.
