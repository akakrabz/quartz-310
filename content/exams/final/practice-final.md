---
title: "Practice final (Fall 2026 scope)"
description: "A new full-length practice final for ECE 310 in the style of the past midterms: 12 problems, 150 points, 3 hours, one third each for Midterm 1 content, Midterm 2 content and post-Midterm 2 content (FFT, filter design, multirate), with folded solutions."
tags: [exam, final, practice]
---

*Practice exam, new problems written for this site (no past final was in the course files) · 12 problems, 150 points · 3 hours · the real exam: Tue Dec 15, 2026, 1:30–4:30 pm · [[exams/final/index|final review guide]] · [[exams/final/formula-sheet|formula sheet]] · [[exams/index|Exams]]*

> [!abstract] How to use it
> - Sit it in one go: 3 hours, closed book, no calculator. Bring only what the final allows: three handwritten double-sided sheets (announced Dec 6). The course website's own practice exams, with solutions, come first; this set is an extra. Every number works by hand. Pace: a little over a minute per point, with 20 minutes left to check.
> - The weights follow the announcement of Nov 9: 50 points of Midterm 1 content, 50 of Midterm 2 content, 50 of post-Midterm 2 content. The table at the end adds up each third.
> - Grade with the folded solutions. A True/False item earns its 2 points only with a correct reason; elsewhere give partial credit per step. Each solution ends with the topic pages to repair from.
> - All answers here are this site's own, recomputed in `tools/verify_final.py`. The problem style follows the past midterms; the real final may look different: in the Midterm 2 review the instructor hoped to make the longer final "a bit more engaging" (Nov 2).

## Map of the exam

| # | pts | third | what it asks | topic pages |
|---|---|---|---|---|
| 1 | 18 | all | nine True/False with one-line reasons, three per third | mixed |
| 2 | 10 | MT1 | five systems: linear, time-invariant, causal, stable | [[problems/classifying-system-properties\|property table]] |
| 3 | 10 | MT1 | a finite and an infinite convolution | [[concepts/convolution\|convolution]] |
| 4 | 14 | MT1 | LCCDE → $H(z)$; poles and zeros; the three ROCs; PFE and $h[n]$ | [[concepts/region-of-convergence\|ROC]] · [[concepts/partial-fraction-expansion\|PFE]] |
| 5 | 10 | MT1 | bounded and unbounded outputs; eigenfunctions | [[problems/unbounded-outputs-and-pole-matching\|pole matching]] |
| 6 | 14 | MT2 | frequency response of an FIR filter: $e^{-jM\omega}R(\omega)$, sinusoids, an inverse DTFT | [[concepts/frequency-response\|frequency response]] |
| 7 | 14 | MT2 | sampling a triangle; A/D → digital filter → D/A; largest $T$ | [[concepts/digital-processing-of-analog-signals\|A/D → filter → D/A]] |
| 8 | 16 | MT2 | DFT values and properties; zero padding; reading a DFT; resolution | [[concepts/dft-properties\|DFT properties]] · [[concepts/spectral-analysis\|spectral analysis]] |
| 9 | 12 | post | branch weights in an FFT diagram; FFT cost; linear vs circular convolution; padding | [[concepts/butterfly-diagram\|butterflies]] · [[concepts/fast-convolution\|fast convolution]] |
| 10 | 10 | post | a scenario → filter specification; FIR or IIR; direct form II | [[concepts/filter-specifications\|specifications]] · [[concepts/direct-form-structures\|direct forms]] |
| 11 | 10 | post | GLP type and amplitude; window-method coefficients; high-pass from low-pass | [[concepts/glp-filter-types\|GLP types]] · [[concepts/window-method\|window method]] |
| 12 | 12 | post | downsampling, decimation, upsampling; rate conversion; zero-order hold | [[7-multirate/index\|Unit 7]] |

## Problem 1 · True/False with reasons (18 pts)

> [!question] Problem 1
> Mark each statement **True** or **False** and justify it in one line. *2 points each: 1 for the answer, 1 for the reason.*
>
> (a) The system $y[n]=x[n]+x[-n]$ is time-invariant.
>
> (b) The LTI system with $H(z)=\dfrac{1}{1-2z^{-1}}$ and ROC $\lvert z\rvert\lt2$ is stable but not causal.
>
> (c) $u[n]*u[n]=n\,u[n]$.
>
> (d) Appending zeros to a length-$N$ signal before taking its DFT makes it possible to separate two sinusoids whose frequencies are closer than the main-lobe width.
>
> (e) $x_a(t)=\cos(2\pi\cdot700\,t)$ is sampled at $f_s=1$ kHz and rebuilt by an ideal D/A converter at the same rate. The output is $\cos(2\pi\cdot300\,t)$.
>
> (f) If $x[n]$ is real, $X_d(\omega)$ is real for every $\omega$.
>
> (g) A 1024-point radix-2 FFT needs about 100 times fewer multiply-adds than evaluating the DFT sum directly.
>
> (h) A symmetric FIR filter of even length can be designed to be a high-pass filter.
>
> (i) To reduce the sampling rate by 3 without aliasing, follow the downsampler by an ideal low-pass filter with cutoff $\frac\pi3$.

> [!success]- Solution 1
> (a) **False.** Delay the input by $n_0$: the output is $x[n-n_0]+x[-n-n_0]$, while $y[n-n_0]=x[n-n_0]+x[-n+n_0]$. The reversed term moves the wrong way.
>
> (b) **True.** The ROC $\lvert z\rvert\lt2$ is the inside of the pole, so $h[n]=-2^nu[-n-1]$: left-sided, hence not causal. The ROC contains the unit circle, so it is stable ($\sum\lvert h\rvert=\sum_{m\ge1}2^{-m}=1$).
>
> (c) **False.** $u*u=\sum_{k=0}^{n}1=(n+1)\,u[n]$.
>
> (d) **False.** Zero padding samples the same DTFT more densely; the main lobes keep their width $\frac{4\pi}{N}$. Only a longer record helps.
>
> (e) **True.** $700$ Hz is above $\frac{f_s}{2}=500$ Hz, and $700-1000=-300$ Hz: the samples are those of $\cos(2\pi\cdot300\,t)$, the frequency the ideal D/A returns.
>
> (f) **False.** $x[n]=\delta[n-1]$ has $X_d(\omega)=e^{-j\omega}$. A real signal gives $X_d(-\omega)=X_d^*(\omega)$; real and **even** gives a real $X_d$.
>
> (g) **True.** $\frac{N^2}{N\log_2N}=\frac{1024}{10}=102.4$.
>
> (h) **False.** Type II (symmetric, even length) has $H_d(\pi)=\sum_n(-1)^nh[n]=0$ for every choice of coefficients: low-pass or band-pass only.
>
> (i) **False.** The aliasing happens in the downsampler. The anti-aliasing filter must come **before** it ([[concepts/decimation|decimation]]).
>
> Repair: (a)–(c) [[exams/midterm-1/true-false-bank|MT1 T/F bank]] · (d)–(f) [[exams/midterm-2/true-false-bank|MT2 T/F bank]] · (g)–(i) [[exams/quiz-3|Quiz 3]] True/False and [[7-multirate/index|Unit 7]].

## Problem 2 · System properties (10 pts)

> [!question] Problem 2
> For each system, decide whether it is linear, time-invariant, causal and BIBO stable. *½ point per entry.*
>
> (a) $y[n]=3x[n-2]+1$ $\quad$ (b) $y[n]=n\,x[n]$ $\quad$ (c) $y[n]=x[2n]$ $\quad$ (d) $y[n]=\sum_{k=-\infty}^{n}x[k]$ $\quad$ (e) $y[n]=x[n]\,x[n-1]$

> [!success]- Solution 2
> | system | linear | time-invariant | causal | stable | reason for each "no" |
> |---|---|---|---|---|---|
> | (a) $3x[n-2]+1$ | N | Y | Y | Y | the $+1$: zero input gives 1 |
> | (b) $n\,x[n]$ | Y | N | Y | N | $n$ outside the brackets; $x=1$ gives $y=n$ |
> | (c) $x[2n]$ | Y | N | N | Y | index warp; $y[1]=x[2]$ is a future sample |
> | (d) running sum | Y | Y | Y | N | $x=u[n]$ gives $y=(n+1)u[n]$ |
> | (e) $x[n]\,x[n-1]$ | N | Y | Y | Y | doubling $x$ quadruples $y$ |
>
> Repair: [[problems/classifying-system-properties|classifying system properties]] · [[exams/midterm-1/system-property-bank|property bank]].

## Problem 3 · Convolution (10 pts)

> [!question] Problem 3
> (a) *(5 pts)* $x[n]=\{1,\ \underset{\uparrow}{2},\ -1\}$ (the arrow marks $n=0$) and $h[n]=\{\underset{\uparrow}{3},\ 0,\ 1\}$. Find $y[n]=x[n]*h[n]$ and say where it starts.
>
> (b) *(4 pts)* Find $\left(\frac12\right)^nu[n]*\left(\frac13\right)^nu[n]$ in closed form.
>
> (c) *(1 pt)* Using (a), what is $x[n-2]*h[n+1]$?

> [!success]- Solution 3
> (a) The support starts at $-1+0=-1$ and has length $3+3-1=5$:
> $$
> y[n]=\{3,\ \underset{\uparrow}{6},\ -2,\ 2,\ -1\},\qquad y[-1]=3,\ y[0]=6,\ y[1]=-2,\ y[2]=2,\ y[3]=-1.
> $$
> For example $y[1]=x[1]h[0]+x[0]h[1]+x[-1]h[2]=-3+0+1=-2$. Checks: $\sum y=8=\big(\sum x\big)\big(\sum h\big)=2\cdot4$, and the alternating sums agree.
>
> (b) With $a=\frac12$, $b=\frac13$: $\dfrac{a^{n+1}-b^{n+1}}{a-b}u[n]=6\left[\left(\tfrac12\right)^{n+1}-\left(\tfrac13\right)^{n+1}\right]u[n]=\left[3\left(\tfrac12\right)^n-2\left(\tfrac13\right)^n\right]u[n]$. Check at $n=0$: $3-2=1=a^0b^0$.
>
> (c) Shifts add: $x[n-2]*h[n+1]=y[n-2+1]=y[n-1]$, nonzero for $0\le n\le4$.
>
> Repair: [[problems/finite-length-convolution|finite-length convolution]] · [[problems/infinite-length-convolution|infinite-length convolution]].

## Problem 4 · z-transform, ROC and partial fractions (14 pts)

> [!question] Problem 4
> An LTI system satisfies $y[n]=\frac52\,y[n-1]-y[n-2]+x[n]+x[n-1]$.
>
> (a) *(3 pts)* Find $H(z)$ and its poles and zeros.
>
> (b) *(4 pts)* List every possible ROC. Which one gives a causal system, which a stable one? Is any choice both?
>
> (c) *(7 pts)* Expand $H(z)$ in partial fractions and give $h[n]$ for the causal choice and for the stable choice.

> [!success]- Solution 4
> (a) $Y(z)\left(1-\frac52z^{-1}+z^{-2}\right)=X(z)\left(1+z^{-1}\right)$, and $1-\frac52z^{-1}+z^{-2}=\left(1-\frac12z^{-1}\right)\left(1-2z^{-1}\right)$:
> $$
> H(z)=\frac{1+z^{-1}}{\left(1-\frac12z^{-1}\right)\left(1-2z^{-1}\right)}=\frac{z(z+1)}{\left(z-\frac12\right)(z-2)}.
> $$
> Poles at $\frac12$ and $2$; zeros at $0$ and $-1$.
>
> (b) $\lvert z\rvert\lt\frac12$ (left-sided), $\frac12\lt\lvert z\rvert\lt2$ (two-sided), $\lvert z\rvert\gt2$ (right-sided). Causal: $\lvert z\rvert\gt2$. Stable: $\frac12\lt\lvert z\rvert\lt2$, the only ring that contains the unit circle. None is both: causal needs the outside of the pole at 2, which excludes the unit circle.
>
> (c) Cover-up: $A=\dfrac{1+z^{-1}}{1-2z^{-1}}\Big\rvert_{z^{-1}=2}=\dfrac{3}{-3}=-1$ and $B=\dfrac{1+z^{-1}}{1-\frac12z^{-1}}\Big\rvert_{z^{-1}=\frac12}=\dfrac{3/2}{3/4}=2$ (check: $A+B=1=H(\infty)$):
> $$
> H(z)=\frac{-1}{1-\frac12z^{-1}}+\frac{2}{1-2z^{-1}}.
> $$
> - Causal ($\lvert z\rvert\gt2$): both terms right-sided, $h[n]=-\left(\frac12\right)^nu[n]+2\cdot2^nu[n]$.
> - Stable ($\frac12\lt\lvert z\rvert\lt2$): the pole at $\frac12$ is inside the ring (right-sided), the pole at 2 outside (left-sided): $h[n]=-\left(\frac12\right)^nu[n]-2\cdot2^nu[-n-1]$.
>
> Repair: [[problems/z-transform-with-roc|z-transform with ROC]] · [[problems/all-possible-rocs|all possible ROCs]] · [[problems/lccde-to-transfer-function-and-response|LCCDE ↔ H(z)]].

## Problem 5 · Bounded and unbounded outputs (10 pts)

> [!question] Problem 5
> Same system as Problem 4.
>
> (a) *(4 pts)* The causal system receives $x[n]=\delta[n]-2\delta[n-1]$. Find $y[n]$. Is it bounded, although the system is unstable? Why?
>
> (b) *(4 pts)* The stable system receives $x[n]=1$ for all $n$, then $x[n]=(-1)^n$ for all $n$. Find both outputs.
>
> (c) *(2 pts)* The causal system receives $x[n]=(-1)^nu[n]$. Is the output bounded?

> [!success]- Solution 5
> (a) $X(z)=1-2z^{-1}$ cancels the pole at 2: $Y(z)=\dfrac{1+z^{-1}}{1-\frac12z^{-1}}$, so $y[n]=\left(\frac12\right)^nu[n]+\left(\frac12\right)^{n-1}u[n-1]$. Bounded (largest value $y[1]=1.5$): the input never excites the unstable mode $2^n$.
>
> (b) Eigenfunctions: $z_0^n\mapsto H(z_0)\,z_0^n$ for $z_0$ in the ROC, and $z_0=\pm1$ lie in $\frac12\lt\lvert z\rvert\lt2$.
> - $x=1$: $H(1)=\dfrac{2}{\frac12\cdot(-1)}=-4$, so $y[n]=-4$.
> - $x=(-1)^n$: $H(-1)=0$ (the zero at $-1$), so $y[n]=0$.
>
> (c) **No.** $X(z)=\dfrac{1}{1+z^{-1}}$ cancels the zero at $-1$, but the pole at 2 stays: $Y(z)=\dfrac{1}{\left(1-\frac12z^{-1}\right)\left(1-2z^{-1}\right)}$ and $y[n]=-\frac13\left(\frac12\right)^nu[n]+\frac43\,2^nu[n]$, which grows.
>
> Repair: [[problems/unbounded-outputs-and-pole-matching|unbounded outputs and pole matching]] · [[concepts/eigenfunctions-of-lti-systems|eigenfunctions]].

## Problem 6 · An FIR filter in frequency (14 pts)

> [!question] Problem 6
> $h[n]=\{\underset{\uparrow}{1},\ 1,\ 1\}$.
>
> (a) *(3 pts)* Write $H_d(\omega)=e^{-jM\omega}R(\omega)$ with $R(\omega)$ real.
>
> (b) *(4 pts)* Give $\lvert H_d(\omega)\rvert$ and $\angle H_d(\omega)$ for $0\le\omega\le\pi$, and the group delay.
>
> (c) *(4 pts)* Find the output for $x[n]=3+2\cos\left(\frac\pi2n\right)+\cos\left(\frac{2\pi}{3}n+\frac\pi4\right)+(-1)^n$, all $n$.
>
> (d) *(3 pts)* Find $x[n]$ with $X_d(\omega)=e^{-j2\omega}$ for $\lvert\omega\rvert\le\frac\pi4$ and $0$ for $\frac\pi4\lt\lvert\omega\rvert\le\pi$. Give $x[2]$, $x[4]$ and $x[6]$.

> [!success]- Solution 6
> (a) $H_d(\omega)=1+e^{-j\omega}+e^{-j2\omega}=e^{-j\omega}\left(e^{j\omega}+1+e^{-j\omega}\right)=e^{-j\omega}\left(1+2\cos\omega\right)$: $M=1$, $R(\omega)=1+2\cos\omega$.
>
> (b) $\lvert H_d(\omega)\rvert=\lvert1+2\cos\omega\rvert$: 3 at $0$, 0 at $\frac{2\pi}{3}$, 1 at $\pi$. $R$ is positive on $[0,\frac{2\pi}{3})$ and negative on $(\frac{2\pi}{3},\pi]$:
> $$
> \angle H_d(\omega)=\begin{cases}-\omega,&0\le\omega\lt\frac{2\pi}{3}\\ \pi-\omega,&\frac{2\pi}{3}\lt\omega\le\pi\end{cases}
> $$
> a jump of $\pi$ at $\frac{2\pi}{3}$, value 0 at $\pi$. Group delay: 1 sample wherever it is defined.
>
> (c) $H_d(0)=3$, $H_d(\frac\pi2)=e^{-j\pi/2}=-j$, $H_d(\frac{2\pi}{3})=0$, $H_d(\pi)=e^{-j\pi}(1-2)=1$. With a real $h$:
> $$
> y[n]=9+2\cos\left(\tfrac\pi2n-\tfrac\pi2\right)+0+(-1)^n=9+2\sin\left(\tfrac\pi2n\right)+(-1)^n.
> $$
> (d) An ideal low-pass delayed by 2: $x[n]=\dfrac{\sin\left(\frac\pi4(n-2)\right)}{\pi(n-2)}$. $x[2]=\frac{\omega_c}{\pi}=\frac14$, $x[4]=\frac{\sin(\pi/2)}{2\pi}=\frac{1}{2\pi}$, $x[6]=\frac{\sin\pi}{4\pi}=0$.
>
> Repair: [[problems/magnitude-phase-and-group-delay|magnitude, phase and group delay]] · [[problems/lti-response-to-sinusoids|response to sinusoids]] · [[problems/dtft-and-inverse-dtft|DTFT and inverse DTFT]].

## Problem 7 · Sampling and a digital filter between converters (14 pts)

> [!question] Problem 7
> $x_a(t)$ has $X_a$ a triangle of height 1 that is zero for $\lvert f\rvert\ge400$ Hz.
>
> (a) *(2 pts)* What is the Nyquist rate?
>
> (b) *(4 pts)* $x_a$ is sampled at $f_s=1$ kHz. Sketch $X_d(\omega)$ for $-3\pi\le\omega\le3\pi$ with heights and band edges.
>
> (c) *(4 pts)* $x[n]$ goes through an ideal digital high-pass filter, $H_d(\omega)=1$ for $\frac\pi2\lt\lvert\omega\rvert\le\pi$ and 0 otherwise, then an ideal D/A converter at 1 kHz. Sketch $Y_a$.
>
> (d) *(4 pts)* Replace the high-pass filter by an ideal low-pass filter with cutoff $\frac\pi2$ and let the sampling period $T$ (the same in the A/D and the D/A) be free. What is the largest $T$ for which $y_a(t)$ is exactly $x_a(t)$ passed through an ideal analog low-pass filter? What is that filter's cutoff in hertz at this $T$?

> [!success]- Solution 7
> (a) $2\cdot400=800$ Hz.
>
> (b) Band edges at $\pm2\pi\cdot\frac{400}{1000}=\pm0.8\pi$, height $\frac1T=1000$, copies every $2\pi$. The copy at $2\pi$ starts at $1.2\pi\gt\pi$: no overlap.
>
> (c) The filter keeps $0.5\pi\lt\lvert\omega\rvert\le0.8\pi$ of the central copy. The D/A maps $\omega$ to $f=\frac{\omega}{2\pi T}$ and multiplies by $T$: $Y_a(f)=X_a(f)$ for $250\lt\lvert f\rvert\le400$ Hz, 0 elsewhere. An analog high-pass at 250 Hz.
>
> <figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 236" width="680" height="236" role="img" aria-label="spectra for practice-final problem 7: the analog triangle, the sampled spectrum with the digital high-pass filter, and the analog output" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px"><defs><marker id="ah-pf-sampling" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><line x1="44.0" y1="172.0" x2="230.0" y2="172.0" stroke="currentColor" stroke-width="1" opacity="0.9" stroke-linecap="round"/><line x1="137.0" y1="172.0" x2="137.0" y2="58.0" stroke="currentColor" stroke-width="1" opacity="0.5" stroke-linecap="round"/><line x1="62.6" y1="172.0" x2="62.6" y2="176.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="62.6" y="187.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">−400</text><line x1="137.0" y1="172.0" x2="137.0" y2="176.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="137.0" y="187.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">0</text><line x1="211.4" y1="172.0" x2="211.4" y2="176.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="211.4" y="187.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">400</text><text x="137.0" y="50.0" text-anchor="middle" fill="currentColor" style="font-size:12px;font-weight:600;">(a) X<tspan dy="3" style="font-size:9px">a</tspan><tspan dy="-3"></tspan> against f (Hz)</text><path d="M44.0,172.0 L62.6,172.0 L137.0,82.4 L211.4,172.0 L230.0,172.0 L230.0,172.0 L44.0,172.0 Z" fill="var(--accent)" stroke="none" stroke-width="0" stroke-linejoin="round" fill-opacity="0.14"/><path d="M44.0,172.0 L62.6,172.0 L137.0,82.4 L211.4,172.0 L230.0,172.0" fill="none" stroke="var(--accent)" stroke-width="1.9" stroke-linejoin="round"/><text x="39.0" y="86.4" text-anchor="end" fill="var(--muted)" style="font-size:10px;">1</text><line x1="260.0" y1="172.0" x2="446.0" y2="172.0" stroke="currentColor" stroke-width="1" opacity="0.9" stroke-linecap="round"/><line x1="353.0" y1="172.0" x2="353.0" y2="58.0" stroke="currentColor" stroke-width="1" opacity="0.5" stroke-linecap="round"/><line x1="291.0" y1="172.0" x2="291.0" y2="176.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="291.0" y="187.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">−2π</text><line x1="328.2" y1="172.0" x2="328.2" y2="176.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="353.0" y1="172.0" x2="353.0" y2="176.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="353.0" y="187.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">0</text><line x1="377.8" y1="172.0" x2="377.8" y2="176.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="377.8" y="187.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">0.8π</text><line x1="415.0" y1="172.0" x2="415.0" y2="176.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="415.0" y="187.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">2π</text><text x="353.0" y="50.0" text-anchor="middle" fill="currentColor" style="font-size:12px;font-weight:600;">(b) X<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">(ω)</tspan>, T = 1 ms</text><rect x="322.0" y="71.6" width="15.5" height="100.4" fill="var(--hi)" fill-opacity="0.13" stroke="none"/><rect x="368.5" y="71.6" width="15.5" height="100.4" fill="var(--hi)" fill-opacity="0.13" stroke="none"/><path d="M260.0,172.0 L266.2,172.0 L291.0,82.4 L315.8,172.0 L328.2,172.0 L353.0,82.4 L377.8,172.0 L390.2,172.0 L415.0,82.4 L439.8,172.0 L446.0,172.0 L446.0,172.0 L260.0,172.0 Z" fill="var(--accent)" stroke="none" stroke-width="0" stroke-linejoin="round" fill-opacity="0.14"/><path d="M260.0,172.0 L266.2,172.0 L291.0,82.4 L315.8,172.0 L328.2,172.0 L353.0,82.4 L377.8,172.0 L390.2,172.0 L415.0,82.4 L439.8,172.0 L446.0,172.0" fill="none" stroke="var(--accent)" stroke-width="1.9" stroke-linejoin="round"/><line x1="322.0" y1="60.0" x2="322.0" y2="172.0" stroke="var(--muted)" stroke-width="0.6" stroke-dasharray="3 3" opacity="0.8" stroke-linecap="round"/><line x1="384.0" y1="60.0" x2="384.0" y2="172.0" stroke="var(--muted)" stroke-width="0.6" stroke-dasharray="3 3" opacity="0.8" stroke-linecap="round"/><text x="255.0" y="86.4" text-anchor="end" fill="var(--muted)" style="font-size:10px;">1000</text><text x="376.2" y="66.3" text-anchor="middle" fill="var(--hi)" style="font-size:11px;">H<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">(ω)</tspan></text><line x1="476.0" y1="172.0" x2="662.0" y2="172.0" stroke="currentColor" stroke-width="1" opacity="0.9" stroke-linecap="round"/><line x1="569.0" y1="172.0" x2="569.0" y2="58.0" stroke="currentColor" stroke-width="1" opacity="0.5" stroke-linecap="round"/><line x1="494.6" y1="172.0" x2="494.6" y2="176.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="522.5" y1="172.0" x2="522.5" y2="176.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="569.0" y1="172.0" x2="569.0" y2="176.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="569.0" y="187.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">0</text><line x1="615.5" y1="172.0" x2="615.5" y2="176.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="615.5" y="187.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">250</text><line x1="643.4" y1="172.0" x2="643.4" y2="176.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="643.4" y="187.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">400</text><text x="569.0" y="50.0" text-anchor="middle" fill="currentColor" style="font-size:12px;font-weight:600;">(c) Y<tspan dy="3" style="font-size:9px">a</tspan><tspan dy="-3"></tspan> against f (Hz)</text><path d="M476.0,172.0 L494.6,172.0 L522.3,138.6 L522.5,172.0 L615.5,172.0 L615.7,138.6 L643.4,172.0 L662.0,172.0 L662.0,172.0 L476.0,172.0 Z" fill="var(--accent)" stroke="none" stroke-width="0" stroke-linejoin="round" fill-opacity="0.14"/><path d="M476.0,172.0 L494.6,172.0 L522.3,138.6 L522.5,172.0 L615.5,172.0 L615.7,138.6 L643.4,172.0 L662.0,172.0" fill="none" stroke="var(--accent)" stroke-width="1.9" stroke-linejoin="round"/><text x="471.0" y="86.4" text-anchor="end" fill="var(--muted)" style="font-size:10px;">1</text><text x="340.0" y="222.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">(b): shaded = passband of the digital high-pass, π/2 &lt; |ω| ≤ π; dotted lines at ±π</text></svg><figcaption><strong>Problem 7(b)–(c), solution sketch.</strong> (a) The triangle X<sub>a</sub>, height 1, band edge 400 Hz. (b) Sampling at 1 kHz puts its edges at ±2π·400/1000 = ±0.8π, with copies every 2π and height 1/T = 1000; the copy at 2π starts at 1.2π, so nothing overlaps. The digital high-pass keeps π/2 &lt; |ω| ≤ π. (c) The ideal D/A maps ω back to f = ω/(2πT) and multiplies by T: the two outer pieces of the triangle, 250 Hz &lt; |f| ≤ 400 Hz, at height 1.</figcaption></figure>
>
> (d) Aliasing may happen, but not inside the passband $\lvert\omega\rvert\le\frac\pi2$. The copy centred at $2\pi$ starts at $2\pi-2\pi\cdot400\,T$; it must start at or above $\frac\pi2$:
> $$
> 2\pi-800\pi T\ge\frac\pi2\iff T\le\frac{3}{1600}\text{ s}=1.875\text{ ms}.
> $$
> At this $T$ the cutoff is $\frac{\omega_c}{2\pi T}=\frac{1}{4T}\approx133.3$ Hz. Sampling is below the Nyquist rate (533 Hz), and still nothing aliases into what the filter keeps.
>
> Repair: [[problems/sampling-and-the-nyquist-rate|sampling and the Nyquist rate]] · [[problems/digital-filtering-of-analog-signals|digital filtering of analog signals]].

## Problem 8 · DFT values, properties and spectral analysis (16 pts)

> [!question] Problem 8
> $x[n]=\{\underset{\uparrow}{2},\ 1,\ 0,\ 1\}$, $N=4$.
>
> (a) *(3 pts)* Compute $X[k]$.
>
> (b) *(2 pts)* Find the 4-point DFT of $x[\langle n-1\rangle_4]$.
>
> (c) *(2 pts)* Find the 4-point DFT of $(-1)^nx[n]$.
>
> (d) *(3 pts)* $x$ is padded with four zeros. Find $X_8[2]$ and $X_8[1]$ of the 8-point DFT.
>
> (e) *(3 pts)* A different signal $s[n]=A_1\cos(2\pi f_1n/f_s)+A_2\cos(2\pi f_2n/f_s)$, $0\lt f_1\lt f_2\lt4$ kHz, is sampled at $f_s=8$ kHz. Its 32-point DFT has $\lvert S[k]\rvert=0$ except $\lvert S[4]\rvert=\lvert S[28]\rvert=32$ and $\lvert S[12]\rvert=\lvert S[20]\rvert=8$. Find $f_1$, $f_2$, $A_1$, $A_2$.
>
> (f) *(3 pts)* Two tones at 1000 Hz and 1100 Hz, $f_s=8$ kHz. What is the smallest $N$ for full-lobe separation with a rectangular window? For half-lobe separation? For full-lobe separation with a Hamming window?

> [!success]- Solution 8
> (a) $X[k]=2+e^{-j\pi k/2}+e^{-j3\pi k/2}=2+2\cos\left(\frac{\pi k}{2}\right)$: $X=\{4,\ 2,\ 0,\ 2\}$. Real and even, as a real, circularly even $x$ requires.
>
> (b) Circular shift: $e^{-j2\pi k/4}X[k]=(-j)^kX[k]=\{4,\ -2j,\ 0,\ 2j\}$.
>
> (c) $(-1)^n=e^{j2\pi\cdot2n/4}$ shifts the spectrum by 2: $X[\langle k-2\rangle_4]=\{0,\ 2,\ 4,\ 2\}$.
>
> (d) $X_8[k]=X_d\left(\frac{2\pi k}{8}\right)$ with $X_d(\omega)=2+e^{-j\omega}+e^{-j3\omega}$. $X_8[2]=X_d(\frac\pi2)=X[1]=2$. $X_8[1]=X_d(\frac\pi4)=2+e^{-j\pi/4}+e^{-j3\pi/4}=2-j\sqrt2$. The 4-point DFT was real only because $e^{-j3\omega}=e^{j\omega}$ at multiples of $\frac\pi2$; between them $X_d$ is complex.
>
> (e) Bin $k$ is $\frac{kf_s}{N}=250k$ Hz: $f_1=1000$ Hz, $f_2=3000$ Hz (bins 28 and 20 are their mirror images). On-bin cosines give two peaks of height $\frac{NA}{2}=16A$: $A_1=2$, $A_2=\frac12$.
>
> (f) Full lobe: $N\gt\frac{2f_s}{\Delta f}=160$, so $N=161$. Half lobe: $N\gt80$, so $N=81$. Hamming (main lobe $\frac{8\pi}{N}$) full lobe: $N\gt320$, so $N=321$.
>
> Repair: [[problems/dft-values-and-zero-padding|DFT values and zero padding]] · [[problems/circular-convolution-and-dft-properties|DFT properties]] · [[problems/dft-spectral-analysis|DFT spectral analysis]].

## Problem 9 · FFT and fast convolution (12 pts)

> [!question] Problem 9
> (a) *(4 pts)* The figure is part of a 16-point radix-2 decimation-in-time FFT. Give the branch weights: $a$ (row 14 of the left column to row 10), $b$ (along row 5, left to middle), $c$ (row 13 of the middle column to row 5), $d$ (row 2 of the middle column to row 10).
>
> <figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 404" width="660" height="404" role="img" aria-label="part of a 16-point decimation-in-time FFT with four unknown branch weights a to d" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px"><defs><marker id="ah-pf-butterfly" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><text x="170.0" y="22.0" text-anchor="middle" fill="var(--muted)" style="font-size:12px;font-weight:600;">length-4 DFTs</text><rect x="159.0" y="37.0" width="22.0" height="81.0" fill="var(--accent)" rx="8" fill-opacity="0.1" stroke="none"/><rect x="159.0" y="121.0" width="22.0" height="81.0" fill="var(--accent)" rx="8" fill-opacity="0.1" stroke="none"/><rect x="159.0" y="205.0" width="22.0" height="81.0" fill="var(--accent)" rx="8" fill-opacity="0.1" stroke="none"/><rect x="159.0" y="289.0" width="22.0" height="81.0" fill="var(--accent)" rx="8" fill-opacity="0.1" stroke="none"/><text x="330.0" y="22.0" text-anchor="middle" fill="var(--muted)" style="font-size:12px;font-weight:600;">length-8 DFTs</text><rect x="319.0" y="37.0" width="22.0" height="165.0" fill="var(--accent)" rx="8" fill-opacity="0.1" stroke="none"/><rect x="319.0" y="205.0" width="22.0" height="165.0" fill="var(--accent)" rx="8" fill-opacity="0.1" stroke="none"/><text x="490.0" y="22.0" text-anchor="middle" fill="var(--muted)" style="font-size:12px;font-weight:600;">length-16 DFT</text><rect x="479.0" y="37.0" width="22.0" height="333.0" fill="var(--accent)" rx="8" fill-opacity="0.1" stroke="none"/><line x1="170.0" y1="67.0" x2="325.0" y2="67.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><line x1="170.0" y1="67.0" x2="325.0" y2="149.8" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><line x1="170.0" y1="151.0" x2="325.0" y2="68.2" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><line x1="170.0" y1="151.0" x2="325.0" y2="151.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><line x1="170.0" y1="256.0" x2="325.0" y2="256.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><line x1="170.0" y1="256.0" x2="325.0" y2="338.8" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><line x1="170.0" y1="340.0" x2="325.0" y2="257.2" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><line x1="170.0" y1="340.0" x2="325.0" y2="340.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><line x1="330.0" y1="88.0" x2="485.0" y2="88.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><line x1="330.0" y1="88.0" x2="485.0" y2="254.8" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><line x1="330.0" y1="256.0" x2="485.0" y2="89.2" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><line x1="330.0" y1="256.0" x2="485.0" y2="256.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><line x1="330.0" y1="151.0" x2="485.0" y2="151.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><line x1="330.0" y1="151.0" x2="485.0" y2="317.8" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><line x1="330.0" y1="319.0" x2="485.0" y2="152.2" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><line x1="330.0" y1="319.0" x2="485.0" y2="319.0" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah-pf-butterfly)" stroke-linecap="round"/><circle cx="170.0" cy="46.0" r="2.6" fill="currentColor"/><text x="149.0" y="50.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">k = 0</text><circle cx="170.0" cy="67.0" r="2.6" fill="currentColor"/><text x="149.0" y="71.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">1</text><circle cx="170.0" cy="88.0" r="2.6" fill="currentColor"/><text x="149.0" y="92.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">2</text><circle cx="170.0" cy="109.0" r="2.6" fill="currentColor"/><text x="149.0" y="113.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">3</text><circle cx="170.0" cy="130.0" r="2.6" fill="currentColor"/><text x="149.0" y="134.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">0</text><circle cx="170.0" cy="151.0" r="2.6" fill="currentColor"/><text x="149.0" y="155.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">1</text><circle cx="170.0" cy="172.0" r="2.6" fill="currentColor"/><text x="149.0" y="176.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">2</text><circle cx="170.0" cy="193.0" r="2.6" fill="currentColor"/><text x="149.0" y="197.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">3</text><circle cx="170.0" cy="214.0" r="2.6" fill="currentColor"/><text x="149.0" y="218.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">0</text><circle cx="170.0" cy="235.0" r="2.6" fill="currentColor"/><text x="149.0" y="239.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">1</text><circle cx="170.0" cy="256.0" r="2.6" fill="currentColor"/><text x="149.0" y="260.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">2</text><circle cx="170.0" cy="277.0" r="2.6" fill="currentColor"/><text x="149.0" y="281.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">3</text><circle cx="170.0" cy="298.0" r="2.6" fill="currentColor"/><text x="149.0" y="302.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">0</text><circle cx="170.0" cy="319.0" r="2.6" fill="currentColor"/><text x="149.0" y="323.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">1</text><circle cx="170.0" cy="340.0" r="2.6" fill="currentColor"/><text x="149.0" y="344.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">2</text><circle cx="170.0" cy="361.0" r="2.6" fill="currentColor"/><text x="149.0" y="365.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">3</text><circle cx="330.0" cy="46.0" r="2.6" fill="currentColor"/><text x="309.0" y="50.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">k = 0</text><circle cx="330.0" cy="67.0" r="2.6" fill="currentColor"/><text x="309.0" y="71.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">1</text><circle cx="330.0" cy="88.0" r="2.6" fill="currentColor"/><text x="309.0" y="92.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">2</text><circle cx="330.0" cy="109.0" r="2.6" fill="currentColor"/><text x="309.0" y="113.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">3</text><circle cx="330.0" cy="130.0" r="2.6" fill="currentColor"/><text x="309.0" y="134.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">4</text><circle cx="330.0" cy="151.0" r="2.6" fill="currentColor"/><text x="309.0" y="155.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">5</text><circle cx="330.0" cy="172.0" r="2.6" fill="currentColor"/><text x="309.0" y="176.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">6</text><circle cx="330.0" cy="193.0" r="2.6" fill="currentColor"/><text x="309.0" y="197.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">7</text><circle cx="330.0" cy="214.0" r="2.6" fill="currentColor"/><text x="309.0" y="218.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">0</text><circle cx="330.0" cy="235.0" r="2.6" fill="currentColor"/><text x="309.0" y="239.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">1</text><circle cx="330.0" cy="256.0" r="2.6" fill="currentColor"/><text x="309.0" y="260.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">2</text><circle cx="330.0" cy="277.0" r="2.6" fill="currentColor"/><text x="309.0" y="281.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">3</text><circle cx="330.0" cy="298.0" r="2.6" fill="currentColor"/><text x="309.0" y="302.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">4</text><circle cx="330.0" cy="319.0" r="2.6" fill="currentColor"/><text x="309.0" y="323.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">5</text><circle cx="330.0" cy="340.0" r="2.6" fill="currentColor"/><text x="309.0" y="344.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">6</text><circle cx="330.0" cy="361.0" r="2.6" fill="currentColor"/><text x="309.0" y="365.0" text-anchor="end" fill="var(--muted)" style="font-size:10px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">7</text><circle cx="490.0" cy="46.0" r="2.6" fill="currentColor"/><text x="504.0" y="50.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">k = 0</text><circle cx="490.0" cy="67.0" r="2.6" fill="currentColor"/><text x="504.0" y="71.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">1</text><circle cx="490.0" cy="88.0" r="2.6" fill="currentColor"/><text x="504.0" y="92.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">2</text><circle cx="490.0" cy="109.0" r="2.6" fill="currentColor"/><text x="504.0" y="113.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">3</text><circle cx="490.0" cy="130.0" r="2.6" fill="currentColor"/><text x="504.0" y="134.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">4</text><circle cx="490.0" cy="151.0" r="2.6" fill="currentColor"/><text x="504.0" y="155.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">5</text><circle cx="490.0" cy="172.0" r="2.6" fill="currentColor"/><text x="504.0" y="176.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">6</text><circle cx="490.0" cy="193.0" r="2.6" fill="currentColor"/><text x="504.0" y="197.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">7</text><circle cx="490.0" cy="214.0" r="2.6" fill="currentColor"/><text x="504.0" y="218.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">8</text><circle cx="490.0" cy="235.0" r="2.6" fill="currentColor"/><text x="504.0" y="239.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">9</text><circle cx="490.0" cy="256.0" r="2.6" fill="currentColor"/><text x="504.0" y="260.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">10</text><circle cx="490.0" cy="277.0" r="2.6" fill="currentColor"/><text x="504.0" y="281.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">11</text><circle cx="490.0" cy="298.0" r="2.6" fill="currentColor"/><text x="504.0" y="302.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">12</text><circle cx="490.0" cy="319.0" r="2.6" fill="currentColor"/><text x="504.0" y="323.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">13</text><circle cx="490.0" cy="340.0" r="2.6" fill="currentColor"/><text x="504.0" y="344.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">14</text><circle cx="490.0" cy="361.0" r="2.6" fill="currentColor"/><text x="504.0" y="365.0" text-anchor="start" fill="var(--muted)" style="font-size:10px;">15</text><text x="286.4" y="292.8" text-anchor="middle" fill="var(--accent2)" style="font-size:16px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;font-weight:600;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">a</text><text x="250.0" y="144.0" text-anchor="middle" fill="var(--accent2)" style="font-size:16px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;font-weight:600;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">b</text><text x="351.2" y="284.0" text-anchor="middle" fill="var(--accent2)" style="font-size:16px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;font-weight:600;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">c</text><text x="369.2" y="114.6" text-anchor="middle" fill="var(--accent2)" style="font-size:16px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;font-weight:600;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">d</text><text x="330.0" y="396.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">the shaded groups are the separate DFTs held in each column; k counts inside a group</text></svg><figcaption><strong>Problem 9(a): part of a 16-point radix-2 DIT FFT.</strong> Four butterflies are drawn, two in each of the last two stages. Rows are numbered 0 to 15 from the top; the small numbers are the index k inside each shaded group.</figcaption></figure>
>
> (b) *(2 pts)* How many multiply-adds does a 4096-point DFT need by the sum, and how many by a radix-2 FFT?
>
> (c) *(3 pts)* $x[n]=\{\underset{\uparrow}{1},\ 2,\ 3,\ 1\}$, $h[n]=\{\underset{\uparrow}{1},\ -1,\ 2\}$. Find $x*h$, the 4-point circular convolution (what $\text{IDFT}\{X[k]H[k]\}$ gives with 4-point DFTs), and the smallest DFT length that gives $x*h$.
>
> (d) *(3 pts)* Sequences of lengths 300 and 213 are convolved with a radix-2 FFT. How many zeros go on each?

> [!success]- Solution 9
> (a) Left stage: rails 4 rows apart, so it merges to length 8; $k$ is counted inside groups of eight rows. Right stage: rails 8 apart, length 16.
>
> | | branch | weight |
> |---|---|---|
> | $a$ | lower (14) → upper (10), $k=10-8=2$ | $W_8^2=-j$ |
> | $b$ | lower → lower on row 5, $k=1$ | $-W_8^1=e^{j3\pi/4}$ |
> | $c$ | lower (13) → upper (5), $k=5$ | $W_{16}^5=e^{-j5\pi/8}$ |
> | $d$ | upper (2) → lower (10) | $1$ |
>
> (b) $4096^2=16\,777\,216$ against $4096\log_24096=4096\cdot12=49\,152$, about 341 times fewer.
>
> (c) $x*h=\{\underset{\uparrow}{1},\ 1,\ 3,\ 2,\ 5,\ 2\}$ (check: sums $7\cdot2=14$). Wrap the last two onto the first two: $\{\underset{\uparrow}{6},\ 3,\ 3,\ 2\}$. Smallest length $4+3-1=6$.
>
> (d) $300+213-1=512=2^9$, already a power of 2: 212 zeros on the first, 299 on the second.
>
> Repair: [[concepts/butterfly-diagram|butterfly diagrams]] · [[concepts/fast-fourier-transform|FFT]] · [[concepts/fast-convolution|fast convolution]] · [[homework/hw10|HW10]].

## Problem 10 · Practical filters (10 pts)

> [!question] Problem 10
> (a) *(3 pts)* A recording is sampled at 12 kHz. The wanted content is below 2 kHz; interference lies above 3 kHz. Which filter type? Give passband, stopband and transition bandwidth in $0\le\omega\le\pi$ for the widest possible transition band.
>
> (b) *(3 pts)* FIR or IIR? (i) $H(z)=\dfrac{1-z^{-3}}{1-z^{-1}}$ $\quad$ (ii) $H(z)=\dfrac{1+\frac12z^{-1}}{1-\frac14z^{-2}}$
>
> (c) *(4 pts)* $y[n]=\frac12y[n-1]-\frac14y[n-2]+2x[n]-x[n-2]$. Find $H(z)$ and draw the direct form II diagram. How many delays do direct forms I and II need?

> [!success]- Solution 10
> (a) **Low-pass.** $\omega=\frac{2\pi f}{12000}$: $2\text{ kHz}\to\frac\pi3$, $3\text{ kHz}\to\frac\pi2$. Passband $0\le\omega\le\frac\pi3$, stopband $\frac\pi2\le\omega\le\pi$, transition bandwidth $\frac\pi6$.
>
> (b) (i) **FIR:** $1-z^{-3}=(1-z^{-1})(1+z^{-1}+z^{-2})$, so $H=1+z^{-1}+z^{-2}$. (ii) **IIR:** $1-\frac14z^{-2}=(1-\frac12z^{-1})(1+\frac12z^{-1})$, so $H=\dfrac{1}{1-\frac12z^{-1}}$ and $h=\left(\frac12\right)^nu[n]$. Cancelling a factor is not the same as cancelling every pole.
>
> (c) $H(z)=\dfrac{2-z^{-2}}{1-\frac12z^{-1}+\frac14z^{-2}}$ (poles at $\lvert z\rvert=\frac12$). Direct form I: $2+2=4$ delays; direct form II: $\max(2,2)=2$.
>
> <figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 214" width="420" height="214" role="img" aria-label="direct form II flow graph of y[n] = y[n-1]/2 - y[n-2]/4 + 2x[n] - x[n-2]" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px"><defs><marker id="ah-pf-df2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><line x1="94.0" y1="52.0" x2="140.0" y2="52.0" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><text x="90.0" y="57.0" text-anchor="end" fill="currentColor" style="font-size:15px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">x[n]</text><line x1="140.0" y1="52.0" x2="210.0" y2="52.0" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><path d="M180.0,52.0 L170.0,55.8 L170.0,48.2 Z" fill="currentColor"/><text x="175.0" y="43.0" text-anchor="middle" fill="currentColor" style="font-size:13px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">1</text><line x1="210.0" y1="52.0" x2="280.0" y2="52.0" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><path d="M250.0,52.0 L240.0,55.8 L240.0,48.2 Z" fill="currentColor"/><text x="245.0" y="43.0" text-anchor="middle" fill="currentColor" style="font-size:13px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">2</text><line x1="280.0" y1="52.0" x2="320.0" y2="52.0" stroke="currentColor" stroke-width="1.6" marker-end="url(#ah-pf-df2)" stroke-linecap="round"/><text x="326.0" y="57.0" text-anchor="start" fill="currentColor" style="font-size:15px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">y[n]</text><text x="210.0" y="40.0" text-anchor="middle" fill="var(--accent2)" style="font-size:13px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">v[n]</text><line x1="210.0" y1="52.0" x2="210.0" y2="108.0" stroke="var(--accent2)" stroke-width="1.6" stroke-linecap="round"/><path d="M210.0,85.0 L206.2,75.0 L213.8,75.0 Z" fill="var(--accent2)"/><text x="219.0" y="84.0" text-anchor="start" fill="var(--accent2)" style="font-size:13px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">z<tspan dy="-5" style="font-size:9px">−1</tspan></text><line x1="210.0" y1="108.0" x2="140.0" y2="108.0" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><path d="M170.0,108.0 L180.0,104.2 L180.0,111.8 Z" fill="currentColor"/><text x="175.0" y="99.0" text-anchor="middle" fill="currentColor" style="font-size:13px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">1/2</text><circle cx="140.0" cy="108.0" r="3.0" fill="currentColor"/><line x1="140.0" y1="108.0" x2="140.0" y2="52.0" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><path d="M140.0,75.0 L143.8,85.0 L136.2,85.0 Z" fill="currentColor"/><line x1="280.0" y1="108.0" x2="280.0" y2="52.0" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><path d="M280.0,75.0 L283.8,85.0 L276.2,85.0 Z" fill="currentColor"/><circle cx="210.0" cy="108.0" r="3.0" fill="var(--accent2)"/><line x1="210.0" y1="108.0" x2="210.0" y2="164.0" stroke="var(--accent2)" stroke-width="1.6" stroke-linecap="round"/><path d="M210.0,141.0 L206.2,131.0 L213.8,131.0 Z" fill="var(--accent2)"/><text x="219.0" y="140.0" text-anchor="start" fill="var(--accent2)" style="font-size:13px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">z<tspan dy="-5" style="font-size:9px">−1</tspan></text><line x1="210.0" y1="164.0" x2="140.0" y2="164.0" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><path d="M170.0,164.0 L180.0,160.2 L180.0,167.8 Z" fill="currentColor"/><text x="175.0" y="155.0" text-anchor="middle" fill="currentColor" style="font-size:13px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">−1/4</text><circle cx="140.0" cy="164.0" r="3.0" fill="currentColor"/><line x1="140.0" y1="164.0" x2="140.0" y2="108.0" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><path d="M140.0,131.0 L143.8,141.0 L136.2,141.0 Z" fill="currentColor"/><line x1="210.0" y1="164.0" x2="280.0" y2="164.0" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><path d="M250.0,164.0 L240.0,167.8 L240.0,160.2 Z" fill="currentColor"/><text x="245.0" y="155.0" text-anchor="middle" fill="currentColor" style="font-size:13px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">−1</text><circle cx="280.0" cy="164.0" r="3.0" fill="currentColor"/><line x1="280.0" y1="164.0" x2="280.0" y2="108.0" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><path d="M280.0,131.0 L283.8,141.0 L276.2,141.0 Z" fill="currentColor"/><circle cx="210.0" cy="164.0" r="3.0" fill="var(--accent2)"/><circle cx="140.0" cy="52.0" r="3.0" fill="currentColor"/><circle cx="280.0" cy="52.0" r="3.0" fill="currentColor"/><circle cx="210.0" cy="52.0" r="3.0" fill="var(--accent2)"/></svg><figcaption><strong>Problem 10(c), solution: direct form II.</strong> Feedback gains ½ and −¼ on the left, output gains 2 (top branch) and −1 (second delay) on the right; c<sub>1</sub> = 0 removes a branch, not the delay. Two delays.</figcaption></figure>
>
> Repair: [[concepts/filter-specifications|filter specifications]] · [[concepts/fir-and-iir|FIR and IIR]] · [[concepts/direct-form-structures|direct forms]] · HW11 worked on the [[exams/quiz-3|Quiz 3 page]].

## Problem 11 · Linear phase and the window method (10 pts)

> [!question] Problem 11
> (a) *(4 pts)* $h[n]=\{\underset{\uparrow}{1},\ -2,\ 0,\ 2,\ -1\}$. Is it GLP? If so, give its type, $R(\omega)$, $M$ and $\alpha$ in $H_d(\omega)=R(\omega)e^{j(\alpha-M\omega)}$. Can it be a low-pass filter?
>
> (b) *(3 pts)* Design a length-9 low-pass filter with cutoff $\frac\pi4$ by the window method with a rectangular window. Give $h[4]$, $h[3]$, $h[2]$ and $h[0]$. With a Hamming window, what is $h[3]$?
>
> (c) *(1 pt)* Turn the rectangular design of (b) into a high-pass filter with the same cutoff. What is its middle coefficient?
>
> (d) *(2 pts)* The rectangular design's stopband is not strong enough. Should you make the filter longer or change the window? What does that cost?

> [!success]- Solution 11
> (a) Antisymmetric, $h[n]=-h[4-n]$, odd length: **Type III**, GLP.
> $$
> H_d(\omega)=e^{-j2\omega}\left(e^{j2\omega}-e^{-j2\omega}-2\left(e^{j\omega}-e^{-j\omega}\right)\right)=\left(2\sin2\omega-4\sin\omega\right)e^{j\left(\frac\pi2-2\omega\right)}.
> $$
> $R(\omega)=2\sin2\omega-4\sin\omega$, $M=2$, $\alpha=\frac\pi2$. Not low-pass: Type III has $H_d(0)=H_d(\pi)=0$ (band-pass only).
>
> (b) $g[n]=\dfrac{\sin\left(\frac\pi4(n-4)\right)}{\pi(n-4)}$: $h[4]=\frac14$, $h[3]=h[5]=\frac{\sqrt2}{2\pi}\approx0.2251$, $h[2]=h[6]=\frac{1}{2\pi}\approx0.1592$, $h[0]=h[8]=\frac{\sin(-\pi)}{-4\pi}=0$. Hamming: $w[3]=0.54-0.46\cos\frac{3\pi}{4}\approx0.8653$, so $h[3]\approx0.1948$.
>
> (c) $\delta[n-4]-h_{lpf}[n]$: middle coefficient $1-\frac14=\frac34$, the others change sign.
>
> (d) **Change the window** (Hamming: about $-53$ dB against $-21$ dB). A longer filter only narrows the transition band. The price of the Hamming window is a transition band about twice as wide for the same length.
>
> Repair: [[concepts/glp-filter-types|the four types]] · [[concepts/window-method|window method]] · [[concepts/filter-transformations|filter transformations]] · HW12 worked on the [[exams/quiz-3|Quiz 3 page]].

## Problem 12 · Multirate and practical D/A (12 pts)

> [!question] Problem 12
> On $-\pi\le\omega\le\pi$, $X_d(\omega)$ is a triangle of height 1 with edges at $\pm\frac\pi2$ (repeated every $2\pi$).
>
> (a) *(2 pts)* Sketch the DTFT of $y[n]=x[2n]$. Is there aliasing?
>
> (b) *(3 pts)* $w[n]$ is $x[n]$ decimated by 3 (ideal anti-aliasing filter, then $\downarrow3$). Sketch $W_d(\omega)$ and give its values at $0$ and $\pm\pi$. What would go wrong without the filter?
>
> (c) *(2 pts)* $v[n]$ is $x[n]$ upsampled by 2 (one zero inserted after each sample). Sketch $V_d(\omega)$. Which filter turns $v$ into the interpolated signal?
>
> (d) *(2 pts)* $x$ was recorded at 8 kHz and must be played at 12 kHz. Draw the rate converter (factors, filter gain, cutoff). What is the new sampling period?
>
> (e) *(3 pts)* A signal bandlimited to 4 kHz is sampled at its Nyquist rate, 8 kHz, and played through a zero-order hold D/A. How much transition band does the compensation filter get (in Hz) at 8 kHz, and if the samples are first upsampled by 4 (hold at 32 kHz)? In both cases, what is $\frac{\lvert G_{zoh}\rvert}{T}$ at 4 kHz?

> [!success]- Solution 12
> (a) $Y_d(\omega)=\frac12\left[X_d\left(\frac\omega2\right)+X_d\left(\frac{\omega-2\pi}{2}\right)\right]$: a triangle of height $\frac12$ with edges at $\pm\pi$. Neighbouring copies just touch at $\pm\pi$, so there is **no aliasing** ($\omega_{max}=\frac\pi2=\frac\pi D$, exactly the limit).
>
> (b) The filter keeps $\lvert\omega\rvert\le\frac\pi3$, where the triangle has fallen to $1-\frac{\pi/3}{\pi/2}=\frac13$. Downsampling stretches that by 3 and divides by 3: $W_d(\omega)=\frac13X_d\left(\frac\omega3\right)$ on $[-\pi,\pi]$, so $W_d(0)=\frac13$ and $W_d(\pm\pi)=\frac19$, with jumps at $\pm\pi$. Without the filter the copies, stretched to $\pm\frac{3\pi}{2}$, overlap for $\frac\pi2\lt\lvert\omega\rvert\le\pi$: aliasing (at $\pi$ the sum is $\frac29$ instead of $\frac19$).
>
> (c) $V_d(\omega)=X_d(2\omega)$: a triangle of height 1 with edges at $\pm\frac\pi4$, and an image around $\pm\pi$ that starts at $\pm\frac{3\pi}{4}$. An ideal low-pass filter with cutoff $\frac\pi2$ and gain 2 removes the image and restores the values.
>
> <figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 372" width="680" height="372" role="img" aria-label="spectra for practice-final problem 12: the original triangle, downsampled by 2, decimated by 3, and upsampled by 2" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px"><defs><marker id="ah-pf-multirate" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><line x1="44.0" y1="152.0" x2="312.0" y2="152.0" stroke="currentColor" stroke-width="1" opacity="0.9" stroke-linecap="round"/><line x1="178.0" y1="152.0" x2="178.0" y2="46.0" stroke="currentColor" stroke-width="1" opacity="0.5" stroke-linecap="round"/><line x1="44.0" y1="152.0" x2="44.0" y2="156.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="44.0" y="167.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">−π</text><line x1="111.0" y1="152.0" x2="111.0" y2="156.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="111.0" y="167.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">−π/2</text><line x1="178.0" y1="152.0" x2="178.0" y2="156.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="178.0" y="167.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">0</text><line x1="245.0" y1="152.0" x2="245.0" y2="156.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="245.0" y="167.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">π/2</text><line x1="312.0" y1="152.0" x2="312.0" y2="156.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="312.0" y="167.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">π</text><text x="178.0" y="38.0" text-anchor="middle" fill="currentColor" style="font-size:12px;font-weight:600;">X<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">(ω)</tspan> (given)</text><line x1="44.0" y1="63.9" x2="312.0" y2="63.9" stroke="var(--muted)" stroke-width="0.6" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><path d="M44.1,152.0 L110.9,152.0 L177.9,64.0 L178.1,64.0 L245.1,152.0 L311.9,152.0 L311.9,152.0 L44.1,152.0 Z" fill="var(--accent)" stroke="none" stroke-width="0" stroke-linejoin="round" fill-opacity="0.14"/><path d="M44.1,152.0 L110.9,152.0 L177.9,64.0 L178.1,64.0 L245.1,152.0 L311.9,152.0" fill="none" stroke="var(--accent)" stroke-width="1.9" stroke-linejoin="round"/><text x="39.0" y="67.9" text-anchor="end" fill="var(--muted)" style="font-size:10px;">1</text><line x1="372.0" y1="152.0" x2="640.0" y2="152.0" stroke="currentColor" stroke-width="1" opacity="0.9" stroke-linecap="round"/><line x1="506.0" y1="152.0" x2="506.0" y2="46.0" stroke="currentColor" stroke-width="1" opacity="0.5" stroke-linecap="round"/><line x1="372.0" y1="152.0" x2="372.0" y2="156.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="372.0" y="167.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">−π</text><line x1="439.0" y1="152.0" x2="439.0" y2="156.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="439.0" y="167.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">−π/2</text><line x1="506.0" y1="152.0" x2="506.0" y2="156.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="506.0" y="167.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">0</text><line x1="573.0" y1="152.0" x2="573.0" y2="156.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="573.0" y="167.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">π/2</text><line x1="640.0" y1="152.0" x2="640.0" y2="156.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="640.0" y="167.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">π</text><text x="506.0" y="38.0" text-anchor="middle" fill="currentColor" style="font-size:12px;font-weight:600;">(a) x[2n]: Y<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">(ω)</tspan></text><line x1="372.0" y1="107.9" x2="640.0" y2="107.9" stroke="var(--muted)" stroke-width="0.6" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><path d="M372.1,152.0 L505.9,108.0 L639.9,152.0 L639.9,152.0 L372.1,152.0 Z" fill="var(--accent)" stroke="none" stroke-width="0" stroke-linejoin="round" fill-opacity="0.14"/><path d="M372.1,152.0 L505.9,108.0 L639.9,152.0" fill="none" stroke="var(--accent)" stroke-width="1.9" stroke-linejoin="round"/><text x="367.0" y="111.9" text-anchor="end" fill="var(--muted)" style="font-size:10px;">½</text><line x1="44.0" y1="326.0" x2="312.0" y2="326.0" stroke="currentColor" stroke-width="1" opacity="0.9" stroke-linecap="round"/><line x1="178.0" y1="326.0" x2="178.0" y2="220.0" stroke="currentColor" stroke-width="1" opacity="0.5" stroke-linecap="round"/><line x1="44.0" y1="326.0" x2="44.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="44.0" y="341.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">−π</text><line x1="111.0" y1="326.0" x2="111.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="111.0" y="341.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">−π/2</text><line x1="178.0" y1="326.0" x2="178.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="178.0" y="341.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">0</text><line x1="245.0" y1="326.0" x2="245.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="245.0" y="341.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">π/2</text><line x1="312.0" y1="326.0" x2="312.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="312.0" y="341.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">π</text><text x="178.0" y="212.0" text-anchor="middle" fill="currentColor" style="font-size:12px;font-weight:600;">(b) decimator, D = 3: W<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">(ω)</tspan></text><line x1="44.0" y1="296.6" x2="312.0" y2="296.6" stroke="var(--muted)" stroke-width="0.6" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><path d="M44.1,316.2 L177.9,296.6 L311.9,316.2 L311.9,326.0 L44.1,326.0 Z" fill="var(--accent)" stroke="none" stroke-width="0" stroke-linejoin="round" fill-opacity="0.14"/><path d="M44.1,316.2 L177.9,296.6 L311.9,316.2" fill="none" stroke="var(--accent)" stroke-width="1.9" stroke-linejoin="round"/><text x="39.0" y="300.6" text-anchor="end" fill="var(--muted)" style="font-size:10px;">⅓</text><line x1="372.0" y1="326.0" x2="640.0" y2="326.0" stroke="currentColor" stroke-width="1" opacity="0.9" stroke-linecap="round"/><line x1="506.0" y1="326.0" x2="506.0" y2="220.0" stroke="currentColor" stroke-width="1" opacity="0.5" stroke-linecap="round"/><line x1="372.0" y1="326.0" x2="372.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="372.0" y="341.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">−π</text><line x1="405.5" y1="326.0" x2="405.5" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="405.5" y="341.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">−3π/4</text><line x1="472.5" y1="326.0" x2="472.5" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="472.5" y="341.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">−π/4</text><line x1="539.5" y1="326.0" x2="539.5" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="539.5" y="341.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">π/4</text><line x1="606.5" y1="326.0" x2="606.5" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="606.5" y="341.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">3π/4</text><line x1="640.0" y1="326.0" x2="640.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="640.0" y="341.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">π</text><text x="506.0" y="212.0" text-anchor="middle" fill="currentColor" style="font-size:12px;font-weight:600;">(c) upsampled by 2: V<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">(ω)</tspan></text><line x1="372.0" y1="237.9" x2="640.0" y2="237.9" stroke="var(--muted)" stroke-width="0.6" stroke-dasharray="3 3" opacity="0.6" stroke-linecap="round"/><path d="M372.1,238.1 L405.6,326.0 L472.4,326.0 L505.9,238.1 L506.1,238.1 L539.6,326.0 L606.4,326.0 L639.9,238.1 L639.9,326.0 L372.1,326.0 Z" fill="var(--accent)" stroke="none" stroke-width="0" stroke-linejoin="round" fill-opacity="0.14"/><path d="M372.1,238.1 L405.6,326.0 L472.4,326.0 L505.9,238.1 L506.1,238.1 L539.6,326.0 L606.4,326.0 L639.9,238.1" fill="none" stroke="var(--accent)" stroke-width="1.9" stroke-linejoin="round"/><text x="367.0" y="241.9" text-anchor="end" fill="var(--muted)" style="font-size:10px;">1</text><text x="317.0" y="320.2" text-anchor="start" fill="var(--muted)" style="font-size:10px;">1/9</text><text x="340.0" y="364.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">all panels: −π ≤ ω ≤ π, one period</text></svg><figcaption><strong>Problem 12(a)–(c), solution sketches.</strong> (a) Downsampling by 2 stretches the triangle to ±π and halves its height; neighbouring copies just touch at ±π, so there is no aliasing. (b) The anti-aliasing filter (cutoff π/3) cuts the triangle where it has fallen to ⅓; downsampling by 3 stretches that piece to ±π and divides by 3: height ⅓ at 0, 1/9 at ±π. (c) Upsampling by 2 squeezes the axis: the triangle ends at ±π/4 and an image appears around ±π (from 3π/4 on). The interpolation filter (cutoff π/2, gain 2) removes the image.</figcaption></figure>
>
> (d) $\frac{12}{8}=\frac32$: $\uparrow3$ → ideal low-pass, gain 3, cutoff $\min\left\{\frac\pi3,\frac\pi2\right\}=\frac\pi3$ → $\downarrow2$. New period $\frac23T$, that is $\frac{1}{12000}$ s.
>
> (e) At 8 kHz: the next copy starts at $8-4=4$ kHz, where the wanted band ends: **no transition band** (only an ideal filter would do). Upsampled by 4: copies every 32 kHz, the next one starts at 28 kHz, so **24 kHz** of transition band, $8\,\text{kHz}\cdot(4-1)$. Droop at 4 kHz: $\mathrm{sinc}\left(\frac{\Omega T}{2}\right)=\mathrm{sinc}\left(\frac\pi2\right)=\frac2\pi\approx0.64$ at 8 kHz, but $\mathrm{sinc}\left(\frac\pi8\right)\approx0.97$ at 32 kHz.
>
> Repair: [[concepts/downsampling|downsampling]] · [[concepts/decimation|decimation]] · [[concepts/upsampling|upsampling]] · [[concepts/interpolator|interpolator]] · [[concepts/rate-conversion|rate conversion]] · [[concepts/zero-order-hold|zero-order hold]].

## Grading

| third | problems | points | your score |
|---|---|---|---|
| Midterm 1 content | #1(a)–(c), #2, #3, #4, #5 | 6 + 10 + 10 + 14 + 10 = 50 | |
| Midterm 2 content | #1(d)–(f), #6, #7, #8 | 6 + 14 + 14 + 16 = 50 | |
| after Midterm 2 | #1(g)–(i), #9, #10, #11, #12 | 6 + 12 + 10 + 10 + 12 = 50 | |
| total | | 150 | |

A third under about two-thirds of its points: go back to that third's guide before the next timed run ([[exams/midterm-1/index|Midterm 1]], [[exams/midterm-2/index|Midterm 2]], [[exams/quiz-3|Quiz 3]] and [[7-multirate/index|Unit 7]]), then its newest past exam ([[exams/midterm-1/past-exams/fall-2025|FA2025 MT1]], [[exams/midterm-2/past-exams/fall-2025|FA2025 MT2]]).

## Related
[[exams/final/index|Final review guide]] · [[exams/final/formula-sheet|formula sheet]] · [[exams/midterm-2/practice-exam|practice Midterm 2]] · [[exams/quiz-3|Quiz 3 review]] · [[problems/index|problem families]] · [[concepts/index|topic pages]] · [[exams/index|all exams]]

### Sources for this page
New problems in the format of the fifteen past midterms (FA2019–FA2025) and of HW10–HW12; weights from the announcement of Nov 9, 2026 (lecture recording); scope from the Lecture 1–32 notes and slides. Every answer is this site's own, checked in `tools/verify_final.py`; figures from `tools/figs_final.py`.
