---
title: "Unit 6 · Filter design"
description: "Lectures 27–29: ideal filters and why they are unattainable, filter specifications, direct forms; linear-phase FIR filters and their four types; the window method and how to get high-pass, band-pass and band-stop filters from a low-pass design. Lecture 30 (downsampling and decimation), the start of the multirate part, is filed here too."
tags: [filter-design]
---

*Unit 6 · Lectures 27 (Mon Nov 9) to 29 (Mon Nov 16), plus Lecture 30 (Nov 18 and 20) · prev: [[5-dft-and-fft/index|Unit 5]] · on Nov 9 the instructor planned Lectures 27–29 for filter design, then a last unit on multirate signal processing; Lecture 30 opens that unit and is kept in this folder for now · all of it is after Midterm 2*

- So far "filter" meant any LTI system we happened to analyse. Now the direction is reversed: given what should pass and what should be removed, **design** the system.
- The ideal answer, a box in frequency, is a sinc in time: endless, two-sided, not summable. Every real filter is an approximation, and the unit's vocabulary (ripple, attenuation, transition band) measures how good the approximation is.
- The approximation this course builds is a **linear-phase FIR filter**: the ideal response shifted by $\frac{N-1}{2}$, multiplied by a window. Its coefficients are symmetric, so every frequency is delayed by the same $\frac{N-1}{2}$ samples.
- Whatever is designed ends up as an [[concepts/lccde|LCCDE]], [[concepts/fir-and-iir|FIR or IIR]], and is wired as a direct form.

## Topics

| topic | one line |
|---|---|
| [[concepts/ideal-filters\|Ideal filters]] | low-pass, high-pass, band-pass, band-stop; $h_{lpf}[n]=\frac{\sin(\omega_cn)}{\pi n}$: infinite, non-causal, unstable; $h_{hpf}=\delta[n]-h_{lpf}[n]$ |
| [[concepts/filter-specifications\|Filter specifications]] | passband ripple, stopband attenuation ($-20$ dB $=\frac1{10}$, $-40$ dB $=\frac1{100}$), transition bandwidth $\lvert\omega_p-\omega_s\rvert$; scenario → type and edges with $\omega=\frac{2\pi f}{f_s}$ |
| [[concepts/direct-form-structures\|Direct form I and II]] | flow graphs of $y[n]=\sum b_iy[n-i]+\sum c_jx[n-j]$; I: $K+M-1$ delays; II: one shared delay line, $\max(K,M-1)$ delays |
| [[concepts/linear-phase-fir-filters\|Linear-phase FIR filters: shift, then truncate]] | the sinc cut at $n=0$: gain about $\frac23$, bent phase; shifted by $\alpha=\frac{N-1}{2}$ and then cut: symmetric, linear phase, group delay $\alpha$ |
| [[concepts/glp-filter-types\|The four types (Type I–IV)]] | even or odd symmetry, odd or even length; $H_d=A(\omega)e^{-j\alpha\omega}$ or $A(\omega)\,j\,e^{-j\alpha\omega}$; forced zeros at $0$ or $\pi$ decide low-pass, high-pass, band-pass, band-stop |
| [[concepts/generalized-linear-phase\|Amplitude response and generalized linear phase]] | $\lvert H_d\rvert=\lvert A_d\rvert$, $\angle H_d=\Psi+\angle A_d$; strict linear phase $-\alpha\omega$ vs. GLP $-\alpha\omega+\beta(\omega)$ |
| [[concepts/window-method\|Window method]] | $d[n]\to g[n]=d[n-\alpha]\to h[n]=g[n]w[n]$; rectangular: narrow transition, $-21$ dB; Hamming: $-53$ dB, wider transition; $N$ narrows the transition only |
| [[concepts/filter-transformations\|High-pass, band-pass, band-stop from a low-pass]] | $\delta[n]-d_{lpf}[n]$ (odd $N$) or $(-1)^n\tilde d_{lpf}[n]$; $2\cos(\omega_0n)\,d_{lpf}[n]$; $\delta[n]-d_{bpf}[n]$ |
| [[concepts/window-functions\|Window functions]] (Unit 5) | rectangular and Hamming from spectral analysis; §7 adds Bartlett, Hann, Blackman |
| [[concepts/group-delay\|Group delay]] (Unit 3) | $\tau_{gd}=-\frac{d\angle H_d}{d\omega}$; linear phase = the same delay for every frequency |
| [[concepts/fir-and-iir\|FIR and IIR]] (Unit 1) | the two families every design falls into; FIR: no feedback, always stable |
| [[concepts/block-diagram\|Block diagram]] (Unit 1) | Lecture 5's delay, gain and adder blocks; direct form I in box notation |

**Digital rate conversion (Lecture 30, start of the multirate part):**

| topic | one line |
|---|---|
| [[concepts/downsampling\|Downsampling]] | $y[n]=x[Dn]$; rate $\frac{f_s}{D}$; $Y_d(\omega)=\frac1D\sum_{k=0}^{D-1}X_d\big(\frac{\omega-2\pi k}{D}\big)$: stretch by $D$, height $\frac1D$; no aliasing iff $\omega_{max}\le\frac\pi D$ |
| [[concepts/decimation\|Decimation]] | anti-aliasing low-pass with cutoff $\frac\pi D$ **before** the downsampler; output $\frac1DX_d(\frac\omega D)$ on $[-\pi,\pi]$ |

## Lectures

| # | page | one line |
|---|---|---|
| 27 | [[6-filter-design/27-practical-filter-design\|Practical filter design]] | Mon Nov 9: ideal filters and their three problems; specifications of a practical filter; choosing a filter for a scenario; direct form I and II (direct form II and Example 2: announced for Nov 11, in ink in the completed slides) |
| 28 | [[6-filter-design/28-fir-filter-design\|FIR filter design]] | Nov 11 and 13: why linear phase; truncating vs. shifting the sinc; Types I–IV; amplitude response; linear phase vs. generalized linear phase |
| 29 | [[6-filter-design/29-window-method-for-fir-filter-design\|Window method for FIR filter design]] | Mon Nov 16: three steps; five windows and their tradeoff; high-pass, band-pass and band-stop from a low-pass design |
| 30 | [[6-filter-design/30-downsampling-and-decimation\|Downsampling and decimation]] | Nov 18 and 20: digital rate conversion; $x[Dn]$ in time and in frequency; anti-aliasing filter and decimator (from the notes and blank slides) |

> [!key] The unit on one card
> - **Ideal low-pass:** $H_{lpf}(\omega)=1$ for $\lvert\omega\rvert\le\omega_c$, else 0 ↔ $h_{lpf}[n]=\frac{\sin(\omega_cn)}{\pi n}=\frac{\omega_c}{\pi}\mathrm{sinc}(\omega_cn)$. Infinite with no LCCDE, non-causal, not BIBO stable.
> - **Specifications:** passband ripple, stopband attenuation (highest stopband gain, in dB: $20\log_{10}\lvert H_d\rvert$), transition bandwidth $\lvert\omega_p-\omega_s\rvert$. Narrower transition ⇔ weaker attenuation.
> - **Scenario → filter:** $\omega=\Omega T=\frac{2\pi f}{f_s}$; passband edge on what you keep, stopband edge on what you remove.
> - **Direct forms** of $H(z)=\frac{\sum c_jz^{-j}}{1-\sum b_iz^{-i}}$: I uses a delay line on $x$ and one on $y$; II uses one line on $v[n]$ with $v[n]=x[n]+\sum b_iv[n-i]$, $y[n]=\sum c_jv[n-j]$.
> - **Linear-phase FIR:** $h[n]=\pm h[N-1-n]$, $\alpha=\frac{N-1}{2}$. Types: I (even symmetry, odd $N$), II (even, even; $H_d(\pi)=0$), III (odd, odd; $H_d(0)=H_d(\pi)=0$), IV (odd, even; $H_d(0)=0$). $H_d(\omega)=R(\omega)e^{-j(\alpha\omega+\beta)}$ with $\beta=0$ or $-\frac\pi2$; group delay $\alpha$.
> - **Strict vs. generalized linear phase:** $\angle H_d=-\alpha\omega$ exactly, vs. $-\alpha\omega+\beta(\omega)$ with a $\frac\pi2$ offset (Types III, IV) and $\pi$ jumps where the amplitude changes sign.
> - **Window method:** $h[n]=d[n-\alpha]\,w[n]$, $0\le n\le N-1$. Low-pass: $d[n]=\frac{\sin(\omega_cn)}{\pi n}$. Rectangular: narrowest transition, about $-21$ dB; Hamming $0.54-0.46\cos\frac{2\pi n}{N-1}$: about $-53$ dB. Larger $N$: narrower transition, same attenuation.
> - **From a low-pass:** high-pass $\delta[n]-d_{lpf}[n]$ ($N$ odd) or $(-1)^n\tilde d_{lpf}[n]$ with cutoff $\pi-\omega_c$; band-pass $2\cos(\omega_0n)\,d_{lpf}[n]$, $\omega_0=\frac{\omega_u+\omega_l}{2}$, $\omega_c=\frac{\omega_u-\omega_l}{2}$; band-stop $\delta[n]-d_{bpf}[n]$ ($N$ odd).
> - **Downsampling:** $y[n]=x[Dn]$ ↔ $Y_d(\omega)=\frac1D\sum_{k=0}^{D-1}X_d\big(\frac{\omega-2\pi k}{D}\big)$. **Decimator:** low-pass with cutoff $\frac\pi D$, then $\downarrow D$.

> [!exam] Final exam
> Announced Nov 9: the final is expected to be one third Midterm 1 content, one third Midterm 2 content and one third post-Midterm 2 content, which is HW10–HW13: the FFT and fast convolution ([[5-dft-and-fft/index|Unit 5]]), this unit and multirate. Practice so far: [[homework/hw11|HW11]] (Lecture 27) and HW12 (Lectures 28–29: generalized linear phase, window method). Both are worked, with a practice quiz, on the [[exams/quiz-3|Quiz 3 review]].

## Related
[[5-dft-and-fft/index|Unit 5]] · [[concepts/frequency-response|frequency response]] · [[concepts/magnitude-and-phase-response|magnitude and phase response]] · [[concepts/sampling|sampling]] · [[concepts/aliasing|aliasing]] · [[concepts/index|Concepts]] · [[exams/index|Exams]]

### Sources for this page
Snyder, ECE 310 Lecture 27–30 notes and slides (Nov 9–20, 2026; completed slides for Lectures 27–29, blank slides for Lecture 30); lecture recording Nov 9 (condensed); no recordings were available for Nov 11–20.
