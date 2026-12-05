---
title: "Unit 7 · Multirate and practical conversion"
description: "Lectures 30–32: digital rate conversion (downsampling and the decimator, upsampling and the interpolator, rate conversion by U/D) and practical A/D and D/A conversion (sample-and-hold, quantization, the zero-order hold, the compensation filter, upsampled D/A). The last unit of the course."
tags: [multirate, sampling]
---

*Unit 7 · Lectures 30 (Nov 18 and 20) to 32 (Dec 2 and 4) · prev: [[6-filter-design/index|Unit 6]] · Lecture 32 is the last content lecture · all of it is after Midterm 2*

- Unit 4 moved between analog and digital at one fixed rate. This unit changes the rate **without going back to analog**: keep every $D$-th sample, or insert $U-1$ zeros and fill them in.
- Both operations rescale the spectrum, so both need a low-pass filter: before downsampling against aliasing, after upsampling against images.
- The last lecture returns to the analog world with practical converters: a sample-and-hold circuit and quantization going in, a zero-order hold and an analog compensation filter coming out. Upsampling before the hold is what makes that analog filter buildable.

## Topics

| topic | one line |
|---|---|
| [[concepts/downsampling\|Downsampling]] | $y[n]=x[Dn]$; rate $\frac{f_s}{D}$; $Y_d(\omega)=\frac1D\sum_{k=0}^{D-1}X_d\big(\frac{\omega-2\pi k}{D}\big)$: stretch by $D$, height $\frac1D$; no aliasing iff $\omega_{max}\le\frac\pi D$ |
| [[concepts/decimation\|Decimation]] | anti-aliasing low-pass with cutoff $\frac\pi D$ **before** the downsampler; output $\frac1DX_d(\frac\omega D)$ on $[-\pi,\pi]$ |
| [[concepts/upsampling\|Upsampling]] | $U-1$ zeros after each sample; rate $Uf_s$; $Y_d(\omega)=X_d(U\omega)$: squeezed by $U$, same height, $U-1$ images |
| [[concepts/interpolator\|Interpolation filter and interpolator]] | low-pass with cutoff $\frac\pi U$ and gain $U$ **after** the upsampler; $h_U[n]=\frac{\sin(\pi n/U)}{\pi n/U}$, $z[mU]=x[m]$ |
| [[concepts/rate-conversion\|Rate conversion by U/D]] | $\uparrow U$, one low-pass with gain $U$ and cutoff $\min\{\frac\pi U,\frac\pi D\}$, $\downarrow D$; interpolate first; period $\frac DUT$ |
| [[concepts/sample-and-hold-and-quantization\|Sample-and-hold and quantization]] | practical A/D: a switch and a capacitor sample; values are rounded to $2^b$ levels, error $\le\frac\Delta2$ |
| [[concepts/zero-order-hold\|Zero-order hold, compensation filter, upsampled D/A]] | $G_{zoh}=Te^{-j\Omega T/2}\mathrm{sinc}(\frac{\Omega T}{2})$: droop and images; $H_r=\frac1{\mathrm{sinc}(\Omega T/2)}$ on $\lvert\Omega\rvert\lt\frac\pi T$; transition room $\frac{2\pi}{T}(U-1)$ |
| [[concepts/sampling\|Sampling]] (Unit 4) | the ideal A/D converter these lectures build on |
| [[concepts/ideal-reconstruction\|Ideal reconstruction]] (Unit 4) | sinc interpolation: what the zero-order hold replaces and the interpolator imitates |

## Lectures

| # | page | one line |
|---|---|---|
| 30 | [[7-multirate/30-downsampling-and-decimation\|Downsampling and decimation]] | Nov 18 and 20: why change a rate; $x[Dn]$ in time and in frequency; anti-aliasing filter and decimator |
| 31 | [[7-multirate/31-upsampling-and-interpolation\|Upsampling and interpolation]] | Mon Nov 30: zeros between samples, $X_d(U\omega)$; interpolation filter and interpolator; rate conversion by $\frac UD$ |
| 32 | [[7-multirate/32-practical-sampling-and-reconstruction\|Practical sampling and reconstruction]] | Dec 2 and 4: sample-and-hold, quantization; zero-order hold, compensation filter, transition bandwidth, upsampled D/A (from the notes and blank slides) |

> [!key] The unit on one card
> - **Downsampling by $D$:** $y[n]=x[Dn]$, $f_s\to\frac{f_s}{D}$; $Y_d(\omega)=\frac1D\sum_{k=0}^{D-1}X_d\big(\frac{\omega-2\pi k}{D}\big)$. Aliasing unless $\omega_{max}\le\frac\pi D$.
> - **Decimator:** low-pass, gain 1, cutoff $\frac\pi D$, **then** $\downarrow D$.
> - **Upsampling by $U$:** $y[n]=x[\frac nU]$ for $n=0,U,2U,\dots$, else 0; $f_s\to Uf_s$, $T\to\frac TU$; $Y_d(\omega)=X_d(U\omega)$.
> - **Interpolator:** $\uparrow U$, **then** low-pass with gain $U$ and cutoff $\frac\pi U$.
> - **Rate $\frac UD$:** $\uparrow U$ → low-pass, gain $U$, cutoff $\min\{\frac\pi U,\frac\pi D\}$ → $\downarrow D$. New period $\frac DUT$.
> - **Zero-order hold:** $g_{zoh}(t)=1$ on $[0,T]$, $G_{zoh}(\Omega)=Te^{-j\Omega T/2}\,\mathrm{sinc}(\frac{\Omega T}{2})$; droop $\frac2\pi$ at $\frac\pi T$.
> - **Compensation filter:** $H_r(\Omega)=\frac{1}{\mathrm{sinc}(\Omega T/2)}$ for $\lvert\Omega\rvert\lt\frac\pi T$, else 0; output delayed by $\frac T2$.
> - **Transition bandwidth:** $\frac{2\pi}{T}-2\Omega_{max}$; at $k$ times the Nyquist rate $\frac{2\pi}{T}(1-\frac1k)$; Nyquist-rate samples upsampled by $U$: $\frac{2\pi}{T}(U-1)$.

> [!exam] Final exam
> Announced Nov 9: the final is expected to be one third Midterm 1 content, one third Midterm 2 content and one third post-Midterm 2 content, which is HW10–HW13 and includes multirate. No homework on Lectures 30–32 was among the course files on Dec 5. Practice: the worked examples and quick checks on the seven topic pages; the analog side: [[problems/sampling-and-the-nyquist-rate|sampling and the Nyquist rate]], [[problems/digital-filtering-of-analog-signals|digital filtering of analog signals]].

## Related
[[6-filter-design/index|Unit 6]] · [[4-sampling-and-reconstruction/index|Unit 4]] · [[concepts/aliasing|aliasing]] · [[concepts/ideal-filters|ideal filters]] · [[concepts/window-method|window method]] · [[concepts/index|Concepts]] · [[exams/index|Exams]]

### Sources for this page
Snyder, ECE 310 Lecture 30–32 notes and slides (Nov 18 – Dec 4, 2026; completed slides for Lectures 30 and 31, blank slides for Lecture 32). No lecture recordings were available for these dates.
