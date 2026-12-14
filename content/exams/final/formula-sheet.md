---
title: "Final exam formula sheet · all seven units"
description: "ECE 310 final (Tue Dec 15, 2026): the formulas of the whole course on one page, one box per unit — signals, systems and z-transforms; DTFT and frequency response; sampling; DFT and spectral analysis; FFT and fast convolution; filter design; multirate and practical conversion."
tags: [exam, final, formula-sheet]
---

*Final exam · reference page · the boxes of the [[exams/midterm-1/cheat-sheet|Midterm 1 cheat sheet]], the [[exams/midterm-2/index|Midterm 2 review]] and the [[exams/quiz-3|Quiz 3 review]], plus Unit 7 · the final allows three handwritten double-sided sheets: build them from these boxes · [[exams/final/index|final review guide]] · [[exams/final/practice-final|practice final]]*

> [!abstract] How to use this page
> - Both midterms allowed one handwritten two-sided 8.5 × 11 in sheet and no calculator. If the final allows a sheet, copy by hand what you would not rederive in a minute; the boxes are a menu, not a quota.
> - Each box keeps the links to its topic pages. The longer versions are the [[exams/midterm-1/cheat-sheet|Midterm 1 cheat sheet]] (Units 1–2) and the [[supplements/transform-tables|transform tables]].
> - The announced weights are thirds: Units 1–2, Units 3–5 up to Lecture 23, and everything after Midterm 2 (§5–§7 below). The post-Midterm-2 boxes are longer because that third has new material only once.

## 1. Units 1–2 · signals, systems, convolution, z-transform (Midterm 1 third)

> [!key] Formulas — Units 1–2
> | | formula |
> |---|---|
> | signals | $\delta[n]=u[n]-u[n-1]$; $\;x[n]\delta[n-n_0]=x[n_0]\delta[n-n_0]$; $\;x[n]=\sum_kx[k]\,\delta[n-k]$; $\;u[n-a]\,u[b-n]$ = ones on $a\le n\le b$ |
> | geometric sums | $\sum_{n=0}^{N-1}a^n=\frac{1-a^N}{1-a}$ ($a\ne1$), $\;\sum_{n=0}^{\infty}a^n=\frac{1}{1-a}$ ($\lvert a\rvert\lt1$), $\;\sum_{k=0}^{N-1}e^{j2\pi km/N}=N$ if $N$ divides $m$, else $0$ |
> | [[concepts/linearity\|linear]] · [[concepts/time-invariance\|time-invariant]] | superposition; fails with an added constant or a nonlinear function of $x$ · compare $y[n-n_0]$ with $T\{x[n-n_0]\}$; fails with $n$ outside the brackets or a warped index ($x[2n]$, $x[-n]$) |
> | [[concepts/causality\|causal]] · [[concepts/bibo-stability\|stable]] | no future input, for every $n$ (test warps at negative **and** positive $n$) · bounded in, bounded out; fails with growing coefficients, running sums, $1/x$ |
> | LTI | $y=x*h$; causal $\iff h[n]=0$ for $n\lt0$; stable $\iff\sum_n\lvert h[n]\rvert\lt\infty\iff$ ROC contains $\lvert z\rvert=1$; FIR $\Rightarrow$ stable; $z_0^n\mapsto H(z_0)\,z_0^n$ |
> | [[concepts/convolution\|convolution]] | $y[n]=\sum_kx[k]\,h[n-k]$; supports $[N_1,N_2]$, $[M_1,M_2]\to[N_1+M_1,N_2+M_2]$, length $L_x+L_h-1$; checks $\sum y=\sum x\sum h$, $\sum(-1)^ny=\big(\sum(-1)^nx\big)\big(\sum(-1)^nh\big)$ |
> | exponentials | $a^nu[n]*b^nu[n]=\frac{a^{n+1}-b^{n+1}}{a-b}u[n]$ ($a\ne b$), $\;a^nu[n]*a^nu[n]=(n+1)a^nu[n]$, $\;u*u=(n+1)u[n]$ |
> | [[concepts/z-transform-pairs\|z-pairs]] | $\delta[n-k]\leftrightarrow z^{-k}$; $\;a^nu[n]\leftrightarrow\frac{1}{1-az^{-1}}$, $\lvert z\rvert\gt\lvert a\rvert$; $\;-a^nu[-n-1]\leftrightarrow\frac{1}{1-az^{-1}}$, $\lvert z\rvert\lt\lvert a\rvert$; $\;na^nu[n]\leftrightarrow\frac{az^{-1}}{(1-az^{-1})^2}$, $\lvert z\rvert\gt\lvert a\rvert$ |
> | [[concepts/z-transform-properties\|z-properties]] | $x[n-k]\leftrightarrow z^{-k}X(z)$; $\;a^nx[n]\leftrightarrow X(z/a)$ (ROC scaled by $\lvert a\rvert$); $\;nx[n]\leftrightarrow-z\frac{dX}{dz}$; $\;x[-n]\leftrightarrow X(1/z)$; $\;x*h\leftrightarrow XH$ (ROC at least the overlap) |
> | [[concepts/region-of-convergence\|ROC]] | never contains a pole; right-sided: outside the outermost pole; left-sided: inside the innermost; two-sided: a ring; causal $\iff$ outside the outermost pole, $\infty$ included |
> | [[concepts/lccde\|LCCDE]] ⇄ $H(z)$ | $y[n]+\sum_{k\ge1}a_ky[n-k]=\sum_{k\ge0}b_kx[n-k]\iff H(z)=\frac{\sum b_kz^{-k}}{1+\sum a_kz^{-k}}$; in Lecture 5's form $y[n]=\sum b_iy[n-i]+\dots$ the denominator is $1-\sum b_iz^{-i}$ |
> | [[concepts/partial-fraction-expansion\|PFE]] | proper first (long division); $\frac{A_k}{1-p_kz^{-1}}$ with $A_k=(1-p_kz^{-1})H(z)\big\rvert_{z=p_k}$; each term's ROC (inside or outside its pole) from the overall ROC |
> | [[problems/unbounded-outputs-and-pole-matching\|unbounded outputs]] | an unstable causal system gives a bounded output for a bounded input whose $X(z)$ has a zero on every unstable pole; $h=u[n]$ is bounded but not stable |

## 2. Unit 3 · DTFT and frequency response (Midterm 2 third)

> [!key] Formulas — Unit 3
> | | formula |
> |---|---|
> | [[concepts/dtft\|DTFT]] and inverse | $X_d(\omega)=\sum_{n=-\infty}^{\infty}x[n]\,e^{-j\omega n}$, $\quad x[n]=\frac{1}{2\pi}\int_{-\pi}^{\pi}X_d(\omega)\,e^{j\omega n}\,d\omega$ |
> | existence | $2\pi$-periodic; exists if $\sum_n\lvert x[n]\rvert\lt \infty$; $X_d(\omega)=X(e^{j\omega})$ needs the unit circle in the ROC ($2^nu[n]$: none; $u[n]\leftrightarrow\frac{1}{1-e^{-j\omega}}+\pi\delta(\omega)$) |
> | free values | $X_d(0)=\sum_n x[n]$, $\quad X_d(\pi)=\sum_n(-1)^n\,x[n]$, $\quad\int_{-\pi}^{\pi}X_d(\omega)\,d\omega=2\pi\,x[0]$ |
> | Parseval | $\sum_n\lvert x[n]\rvert^2=\frac{1}{2\pi}\int_{-\pi}^{\pi}\lvert X_d(\omega)\rvert^2\,d\omega$ |
> | finite [[concepts/dtft-pairs\|pairs]] | $\delta[n-k]\leftrightarrow e^{-j\omega k}$, $\quad u[n]-u[n-L]\leftrightarrow e^{-j\omega(L-1)/2}\,\frac{\sin(L\omega/2)}{\sin(\omega/2)}$ ($L$ odd, centred at $n=0$: no exponential) |
> | exponentials, $\lvert a\rvert\lt 1$ | $a^nu[n]\leftrightarrow\frac{1}{1-ae^{-j\omega}}$, $\quad n\,a^nu[n]\leftrightarrow\frac{ae^{-j\omega}}{(1-ae^{-j\omega})^2}$ |
> | ideal low-pass | $\frac{\sin(\omega_cn)}{\pi n}$ ($\frac{\omega_c}{\pi}$ at $n=0$) $\leftrightarrow$ $1$ for $\lvert\omega\rvert\le\omega_c$, $0$ for $\omega_c\lt \lvert\omega\rvert\le\pi$ |
> | impulses (one period) | $1\leftrightarrow2\pi\delta(\omega)$, $\quad e^{j\omega_0n}\leftrightarrow2\pi\delta(\omega-\omega_0)$, $\quad\cos(\omega_0n)\leftrightarrow\pi[\delta(\omega-\omega_0)+\delta(\omega+\omega_0)]$, $\quad\sin(\omega_0n)\leftrightarrow-j\pi[\delta(\omega-\omega_0)-\delta(\omega+\omega_0)]$ |
> | shift, modulation ([[concepts/dtft-properties\|properties]]) | $x[n-k]\leftrightarrow e^{-j\omega k}X_d(\omega)$, $\quad e^{j\omega_0n}x[n]\leftrightarrow X_d(\omega-\omega_0)$, $\quad x[n]\cos(\omega_0n)\leftrightarrow\frac12X_d(\omega-\omega_0)+\frac12X_d(\omega+\omega_0)$ |
> | reversal, conjugation | $x[-n]\leftrightarrow X_d(-\omega)$, $\quad x^*[n]\leftrightarrow X_d^*(-\omega)$, $\quad x$ real $\Leftrightarrow X_d(-\omega)=X_d^*(\omega)$ |
> | $n\,x[n]$, convolution, window | $n\,x[n]\leftrightarrow+j\,\frac{dX_d(\omega)}{d\omega}$ (L14 prints $-j$: erratum), $\quad x[n]*h[n]\leftrightarrow X_d(\omega)H_d(\omega)$, $\quad x[n]w[n]\leftrightarrow\frac{1}{2\pi}\int_{-\pi}^{\pi}X_d(\theta)\,W_d(\omega-\theta)\,d\theta$ |
> | [[concepts/frequency-response\|frequency response]] | $H_d(\omega)=\sum_n h[n]\,e^{-j\omega n}$; inputs on all $n$: $e^{j\omega_0n}\mapsto H_d(\omega_0)\,e^{j\omega_0n}$, $\quad c\mapsto H_d(0)\,c$, $\quad(-1)^n\mapsto H_d(\pi)\,(-1)^n$ |
> | real $h$ | check $H_d(-\omega)=H_d^*(\omega)$; $A\cos(\omega_0n+\theta)\mapsto A\lvert H_d(\omega_0)\rvert\cos\big(\omega_0n+\theta+\angle H_d(\omega_0)\big)$ |
> | complex $h$ | $\cos(\omega_0n+\theta)\mapsto\frac12H_d(\omega_0)\,e^{j(\omega_0n+\theta)}+\frac12H_d(-\omega_0)\,e^{-j(\omega_0n+\theta)}$ |
> | [[concepts/magnitude-and-phase-response\|magnitude and phase]] | $H_d(\omega)=e^{-jM\omega}R(\omega)$, $R$ real ($M$ = centre of symmetric taps; antisymmetric: $j\,e^{-jM\omega}R(\omega)$, add $\frac{\pi}{2}$): $\lvert H_d\rvert=\lvert R\rvert$, $\;\angle H_d=-M\omega$, $\pm\pi$ where $R\lt 0$, wrapped into $[-\pi,\pi]$ |
> | [[concepts/group-delay\|group delay]] | $\tau_{gd}(\omega)=-\frac{d\angle H_d(\omega)}{d\omega}$ between jumps; linear phase $-M\omega$ gives $\tau_{gd}=M$ |

## 3. Unit 4 · sampling and reconstruction (Midterm 2 third)

> [!key] Formulas — Unit 4
> | | formula |
> |---|---|
> | [[concepts/sampling\|sampling]] | $x[n]=x_a(nT)$, $f_s=\frac1T$; $X_d(\omega)=\frac1T\sum_{n}X_a\!\left(\frac{\omega-2\pi n}{T}\right)$: copies every $2\pi$, scaled $\frac1T$; $\omega=\Omega T$; $f$ Hz lands at $\omega=2\pi f/f_s$ |
> | [[concepts/nyquist-criterion\|Nyquist]] | $X_a(\Omega)=0$ for $\lvert\Omega\rvert\gt2\pi B$: no overlap $\iff f_s\gt2B\iff T\lt\frac{1}{2B}$ |
> | [[concepts/aliasing\|aliasing]] | $\cos(\Omega_0t)\to\cos(\Omega_0Tn)$; reduce $\Omega_0T$ mod $2\pi$ into $(-\pi,\pi]$; the D/A returns the $f_0-kf_s$ closest to $0$ (sine: sign matters) |
> | [[concepts/ideal-reconstruction\|ideal D/A]] | $x_a(t)=\sum_nx[n]\,\mathrm{sinc}\!\left(\frac{\pi(t-nT)}{T}\right)$, $\mathrm{sinc}(t)=\frac{\sin t}{t}$; $Y_a(\Omega)=T\,Y_d(\Omega T)$ for $\lvert\Omega\rvert\le\frac{\pi}{T}$, $0$ outside |
> | ZOH ([[homework/hw8\|HW8]] #4(a); its spectrum: §7) | $x_a(t)=\sum_nx[n]\,p(t-nT)$, $p(t)=1$ for $0\le t\lt T$, else $0$: each sample held for $T$, a staircase |
> | [[concepts/digital-processing-of-analog-signals\|A/D → filter → D/A]] | digital cutoff $\omega_c$ ↔ analog $\omega_c/T$; no aliasing into the passband ⇒ $H_a(\Omega)=H_d(\Omega T)$ on $\lvert\Omega\rvert\lt\frac{\pi}{T}$ |

## 4. Unit 5 · DFT and spectral analysis (Midterm 2 third; the FFT is in §5)

> [!key] Formulas — Unit 5
> | | formula |
> |---|---|
> | [[concepts/dft\|DFT]] and inverse | $X[k]=\sum_{n=0}^{N-1}x[n]\,e^{-j\frac{2\pi k}{N}n}$, $\quad x[n]=\frac1N\sum_{k=0}^{N-1}X[k]\,e^{j\frac{2\pi k}{N}n}$, $\quad 0\le n,k\le N-1$; $N$-periodic in $n$ and $k$ |
> | evaluates the DTFT | $X[k]=X_d\!\left(\frac{2\pi k}{N}\right)$; bin $k$ ↔ $\omega_k=\frac{2\pi k}{N}$ ↔ $f_k=\frac{k\,f_s}{N}$ Hz (plus aliases $f_k+mf_s$); $X[0]=\sum_nx[n]$, $X[\frac N2]=\sum_n(-1)^nx[n]$ |
> | [[concepts/zero-padding\|zero padding]] | $L$ zeros appended: $\tilde X[k]=X_d\!\left(\frac{2\pi k}{N+L}\right)$ — the same DTFT, evaluated more densely; no new information, no better separation |
> | [[concepts/circular-shift-and-reversal\|shift, modulation]] | $x[\langle n-m\rangle_N]\leftrightarrow e^{-j\frac{2\pi km}{N}}X[k]$, $\quad e^{j\frac{2\pi ln}{N}}x[n]\leftrightarrow X[\langle k-l\rangle_N]$, $\quad\langle n\rangle_N$ = remainder of $n/N$ |
> | reversal, conjugation ([[concepts/dft-properties\|properties]]) | $x[\langle -n\rangle_N]\leftrightarrow X[\langle -k\rangle_N]$, $\quad x^*[n]\leftrightarrow X^*[\langle -k\rangle_N]$; real $x\Leftrightarrow X[\langle -k\rangle_N]=X^*[k]$; Parseval $\sum_n\lvert x[n]\rvert^2=\frac1N\sum_k\lvert X[k]\rvert^2$ |
> | [[concepts/circular-convolution\|circular convolution]] (not computed on MT2; computed in HW10, so in the final's last third) | $x[n]\circledast h[n]=\sum_{m=0}^{N-1}x[m]\,h[\langle n-m\rangle_N]\leftrightarrow X[k]H[k]$; equals $x*h$ when $N\ge N_1+N_2-1$ (pad both) |
> | [[concepts/periodic-sinc\|periodic sinc]] | $C(\omega)=e^{-j\omega(N-1)/2}\,\dfrac{\sin(N\omega/2)}{\sin(\omega/2)}$, $C(0)=N$; zeros at $\omega=\frac{2\pi k}{N}$, $k\ne0$; main lobe width $\frac{4\pi}{N}$ |
> | finite cosine ([[concepts/spectral-leakage\|leakage]]) | $x[n]=A\cos(\omega_0n)$, $0\le n\le N-1$: $X_d(\omega)=\frac A2C(\omega-\omega_0)+\frac A2C(\omega+\omega_0)$, $X[k]=X_d(\frac{2\pi k}{N})$. If $\omega_0=\frac{2\pi k_0}{N}$: two bins of height $\frac{NA}{2}$ at $k_0$ and $N-k_0$; otherwise leakage into every bin |
> | [[concepts/frequency-resolution\|lobe separation]] | full-lobe $\omega_2-\omega_1\gt\frac{4\pi}{N}\iff N\gt\frac{4\pi}{\Delta\omega}$; half-lobe $N\gt\frac{2\pi}{\Delta\omega}$; with $\Delta\omega=2\pi\,\Delta f/f_s$: $N\gt\frac{2f_s}{\Delta f}$ (full), $\frac{f_s}{\Delta f}$ (half). Zero padding does not help; a longer record does |
> | [[concepts/window-functions\|windows]] | $x[n]w[n]\leftrightarrow\frac{1}{2\pi}X_d*W_d$ (not an LTI system). Rectangular $u[n]-u[n-N]$: main lobe $\frac{4\pi}{N}$, first side lobe $-13$ dB. Hamming $0.54-0.46\cos\!\left(\frac{2\pi n}{N-1}\right)$: main lobe $\frac{8\pi}{N}$, side lobes $-42$ dB. Trade-off: narrow main lobe vs low side lobes |

## 5. FFT and fast convolution (post-Midterm 2: Lectures 25–26, HW10)

> [!key] FFT (Lecture 25)
> | | formula |
> |---|---|
> | twiddle factor | $W_N^k=e^{-j\frac{2\pi k}{N}}$, $\quad W_N^{k+N/2}=-W_N^k$, $\quad W_N^{2k}=W_{N/2}^k$, $\quad W_4^1=W_8^2=W_{16}^4=-j$ |
> | split | $A[k]$ = DFT of the even-index samples, $B[k]$ = DFT of the odd-index samples, each of length $\frac N2$ |
> | merge | $X[k]=A[k]+W_N^kB[k]$, $\quad X\big[k+\frac N2\big]=A[k]-W_N^kB[k]$, $\quad0\le k\le\frac N2-1$ |
> | length 2 | $\{a,\ b\}\ \to\ \{a+b,\ a-b\}$ |
> | length 4 | $X[0]=A[0]+B[0]$, $\;X[1]=A[1]-jB[1]$, $\;X[2]=A[0]-B[0]$, $\;X[3]=A[1]+jB[1]$ |
> | butterfly that merges to length $L$ | upper → upper: $1$ · upper → lower: $1$ · lower → upper: $W_L^k$ · lower → lower: $-W_L^k$ |
> | reading a diagram | the two rails of a butterfly are $\frac L2$ rows apart; $k$ is counted from 0 inside each group of $L$ rows |
> | cost | DFT sum: $N^2$ multiply-adds. Radix-2 FFT: $\log_2N$ stages of $\frac N2$ butterflies, $N\log_2N$ in all. $N$ must be a power of 2 |

> [!key] Linear convolution with DFTs (Lecture 26)
> | | formula |
> |---|---|
> | length | $x$ of length $N$, $h$ of length $L$: $y=x*h$ has length $N+L-1$ |
> | product of $M$-point DFTs | $\text{IDFT}\{X[k]H[k]\}$ is the $M$-point circular convolution, which is $x*h$ wrapped: $\sum_ry[n+rM]$ for $0\le n\le M-1$ |
> | no wrapping | $M\ge N+L-1$: append $M-N$ zeros to $x$ and $M-L$ zeros to $h$ |
> | radix-2 FFT | $M$ = the smallest power of 2 with $M\ge N+L-1$ |
> | zeros in front | allowed: with $p$ zeros before $x$ and $q$ before $h$ the result is $x*h$ rotated right by $p+q$ samples (mod $M$); rotate it back |
> | check | $\sum_ny[n]=\big(\sum_nx[n]\big)\big(\sum_nh[n]\big)$, for the linear and for the wrapped result |

## 6. Filter design (post-Midterm 2: Lectures 27–29, HW11–HW12)

> [!key] Practical filters (Lectures 27, 5 and 9)
> | | formula |
> |---|---|
> | hertz → rad/sample | $\omega=\frac{2\pi f}{f_s}$; $\ 0\le f\le\frac{f_s}{2}$ becomes $0\le\omega\le\pi$ |
> | band edges | passband edge = edge of what is kept; stopband edge = edge of what is removed; transition bandwidth $=\lvert\omega_p-\omega_s\rvert$. "Largest possible transition band" = use the whole gap |
> | decibels | $20\log_{10}\lvert H_d\rvert$: $\;-6$ dB ≈ $\frac12$, $\;-20$ dB $=\frac1{10}$, $\;-40$ dB $=\frac1{100}$, $\;-60$ dB $=\frac1{1000}$ |
> | FIR or IIR | cancel the common factors of $H(z)$. A pole left with $0\lt\lvert p\rvert\lt\infty$: IIR. None left: FIR. Feedback in the equation decides nothing |
> | LCCDE ↔ $H(z)$ | $y[n]=\sum_{i\ge1}b_i\,y[n-i]+\sum_{j\ge0}c_j\,x[n-j]\ \Longleftrightarrow\ H(z)=\dfrac{\sum_jc_jz^{-j}}{1-\sum_ib_iz^{-i}}$ |
> | direct form I | $v[n]=\sum_jc_jx[n-j]$, then $y[n]=v[n]+\sum_ib_iy[n-i]$. Delays: (deepest $x$ delay) + (deepest $y$ delay) |
> | direct form II | $v[n]=x[n]+\sum_ib_iv[n-i]$, then $y[n]=\sum_jc_jv[n-j]$. Delays: the larger of the two |

> [!key] GLP FIR filters (Lecture 28, in the letters of HW12)
> | | formula |
> |---|---|
> | GLP | $H_d(\omega)=R(\omega)\,e^{j(\alpha-M\omega)}$ with $R(\omega)$ real. Group delay: $M=\frac{N-1}{2}$ samples |
> | test for real $h[n]$, $0\le n\le N-1$ | symmetric, $h[n]=h[N-1-n]$: GLP with $\alpha=0$. Antisymmetric, $h[n]=-h[N-1-n]$: GLP with $\alpha=\frac\pi2$. Neither: not GLP |
> | finding $R(\omega)$ | factor $e^{-jM\omega}$ out of $H_d(\omega)$ and pair $h[n]$ with $h[N-1-n]$: $\;e^{j\theta}+e^{-j\theta}=2\cos\theta$, $\;e^{j\theta}-e^{-j\theta}=2j\sin\theta$, $\;j=e^{j\pi/2}$ |
> | what comes out | symmetric: $R(\omega)=h[M]+2\sum_nh[n]\cos\big(\omega(M-n)\big)$. Antisymmetric: $R(\omega)=2\sum_nh[n]\sin\big(\omega(M-n)\big)$. The sums run over the first half of the samples; the term $h[M]$ exists only for odd $N$ |
> | linear phase | GLP **and** $R(\omega)$ keeps one sign for $-\pi\lt\omega\lt\pi$. An antisymmetric filter never has it ($\alpha\ne0$, and $R$ is odd) |
> | $H_d(0)$, $H_d(\pi)$ | $H_d(0)=\sum_nh[n]$, $\quad H_d(\pi)=\sum_n(-1)^nh[n]$ |
>
> | type | symmetry | length $N$ | forced zeros | can be |
> |---|---|---|---|---|
> | I | symmetric | odd | none | low-pass, high-pass, band-pass, band-stop |
> | II | symmetric | even | $\omega=\pi$ | low-pass, band-pass |
> | III | antisymmetric | odd | $\omega=0$ and $\omega=\pi$ (and $h[M]=0$) | band-pass |
> | IV | antisymmetric | even | $\omega=0$ | high-pass, band-pass |
>
> | on a phase plot | means |
> |---|---|
> | slope of the straight pieces | $-M$, so $N=2M+1$ |
> | value just to the right of $\omega=0$ | $0$ (or $\pm\pi$): symmetric. $\pm\frac\pi2$: antisymmetric |
> | a jump of $\pi$ | $R(\omega)$ changes sign there, so $H_d=0$ at that frequency |
> | a jump of $2\pi$ | the drawing wraps from $-\pi$ back to $\pi$. Nothing happens to the filter |

> [!key] Window method (Lecture 29)
> | | formula |
> |---|---|
> | low-pass, cutoff $\omega_c$, length $N$ | $h[n]=\dfrac{\sin\big(\omega_c(n-\frac{N-1}{2})\big)}{\pi\big(n-\frac{N-1}{2}\big)}\;w[n]$ for $0\le n\le N-1$. For odd $N$ the middle sample is $\frac{\omega_c}{\pi}$ |
> | rectangular | $w[n]=1$ |
> | Hann | $w[n]=\frac12-\frac12\cos\frac{2\pi n}{N-1}$ |
> | Hamming | $w[n]=0.54-0.46\cos\frac{2\pi n}{N-1}$: $0.08$ at both ends, $1$ in the middle |
> | what the window decides | main-lobe width → transition bandwidth; side-lobe height → stopband attenuation. Rectangular: narrowest transition band, largest stopband lobe about $-21$ dB. Hamming: main lobe twice as wide, about $-53$ dB |
> | what $N$ decides | the transition bandwidth, in proportion to $\frac1N$. Not the stopband attenuation |
> | least squares | plain truncation (the rectangular window) minimises $\frac1{2\pi}\int_{-\pi}^{\pi}\lvert H_{ideal}(\omega)-\hat H_d(\omega)\rvert^2d\omega$ (HW12 #5) |
> | high-pass, odd $N$ | $h_{hpf}[n]=\delta\big[n-\frac{N-1}{2}\big]-h_{lpf}[n]$, same cutoff |
> | band-pass, $\omega_l$ to $\omega_u$ | $h_{bpf}[n]=2\cos\big(\omega_0(n-\frac{N-1}{2})\big)\,h_{lpf}[n]$ with $\omega_0=\frac{\omega_u+\omega_l}{2}$ and a low-pass cutoff of $\frac{\omega_u-\omega_l}{2}$ |

> [!trap] The same letters mean different things in the lectures and in HW12
> | quantity | Lectures 28–29 | HW12 |
> |---|---|---|
> | the delay $\frac{N-1}{2}$ | $\alpha$ | $M$ |
> | the constant phase offset | the factor $j$ of Types III and IV | $\alpha$, equal to $0$ or $\frac\pi2$ |
> | the real amplitude | $A_d(\omega)$ | $R(\omega)$ |
> | $M$ | in Lecture 27, the number of input coefficients $c_0,\dots,c_{M-1}$ | the delay |
>
> Same filters, same answers. This page uses the HW12 letters for GLP questions and writes $\frac{N-1}{2}$ out in the window method. On the quiz, use the letters of the question in front of you.

## 7. Multirate and practical conversion (post-Midterm 2: Lectures 30–32)

> [!key] Formulas — Unit 7
> | | formula |
> |---|---|
> | [[concepts/downsampling\|downsampling]] by $D$ | $y[n]=x[Dn]$, rate $\frac{f_s}{D}$, period $DT$; $\;Y_d(\omega)=\frac1D\sum_{k=0}^{D-1}X_d\!\left(\frac{\omega-2\pi k}{D}\right)$: stretch by $D$, height $\frac1D$; no aliasing $\iff\omega_{max}\le\frac\pi D$ |
> | [[concepts/decimation\|decimator]] | ideal low-pass, gain 1, cutoff $\frac\pi D$, **then** $\downarrow D$: output $\frac1DX_d\!\left(\frac\omega D\right)$ restricted to the part of $X_d$ inside $\lvert\omega\rvert\le\frac\pi D$ |
> | [[concepts/upsampling\|upsampling]] by $U$ | $y[n]=x[\frac nU]$ for $n=0,\pm U,\pm2U,\dots$, else $0$; rate $Uf_s$, period $\frac TU$; $\;Y_d(\omega)=X_d(U\omega)$: squeeze by $U$, same height, $U-1$ images in $[-\pi,\pi]$ |
> | [[concepts/interpolator\|interpolator]] | $\uparrow U$, **then** ideal low-pass with gain $U$ and cutoff $\frac\pi U$; $h_U[n]=\frac{\sin(\pi n/U)}{\pi n/U}$; the output keeps $z[mU]=x[m]$ |
> | [[concepts/rate-conversion\|rate conversion]] by $\frac UD$ | $\uparrow U$ → one low-pass, gain $U$, cutoff $\min\{\frac\pi U,\frac\pi D\}$ → $\downarrow D$; interpolate first; new period $\frac DUT$ |
> | [[concepts/sample-and-hold-and-quantization\|quantization]] | $b$ bits: $2^b$ levels; step $\Delta=\frac{V}{2^b}$ over a range of width $V$; error at most $\frac\Delta2$ |
> | [[concepts/zero-order-hold\|zero-order hold]] | $g_{zoh}(t)=1$ on $[0,T]$; $\;G_{zoh}(\Omega)=T\,e^{-j\Omega T/2}\,\mathrm{sinc}\!\left(\frac{\Omega T}{2}\right)$, $\mathrm{sinc}(x)=\frac{\sin x}{x}$: droop to $\frac{2}{\pi}T$ at $\frac\pi T$, images not removed, delay $\frac T2$ |
> | compensation filter | $H_r(\Omega)=\dfrac{1}{\mathrm{sinc}(\Omega T/2)}$ for $\lvert\Omega\rvert\lt\frac\pi T$, $0$ outside |
> | transition room | $\frac{2\pi}{T}-2\Omega_{max}$ (rad/s); at $k$ times the Nyquist rate $\frac{2\pi}{T}\left(1-\frac1k\right)$; Nyquist-rate samples upsampled by $U$ before the hold: $\frac{2\pi}{T}(U-1)$ |

> [!trap] Multirate traps
> - The anti-aliasing filter goes **before** the downsampler; the interpolation filter goes **after** the upsampler. Filtering after a downsampler cannot undo aliasing.
> - Downsampling divides the height by $D$; upsampling keeps the height, and the interpolation filter's gain $U$ restores the time-domain values.
> - In rate conversion, upsample first: downsampling first throws away samples before the filter can protect them ([[concepts/rate-conversion|rate conversion]] §2).
> - $\omega$ in rad/sample changes meaning when the rate changes: the same analog frequency sits at $\Omega T$ before and at $\Omega DT$ after downsampling.

## 8. Numbers you may need without a calculator

| | values |
|---|---|
| angles | $\cos\frac\pi6=\frac{\sqrt3}{2}$, $\cos\frac\pi4=\frac{\sqrt2}{2}$, $\cos\frac\pi3=\frac12$; $\;e^{\pm j\pi/2}=\pm j$, $e^{j\pi}=-1$ |
| twiddle factors | $W_4^1=W_8^2=W_{16}^4=-j$; $\;W_8^1=\frac{1-j}{\sqrt2}$, $W_8^3=\frac{-1-j}{\sqrt2}$; $\;W_N^{k+N/2}=-W_N^k$ |
| decibels | $20\log_{10}$: $\frac12\approx-6$ dB, $\frac1{10}=-20$ dB, $\frac1{100}=-40$ dB |
| windows | rectangular: main lobe $\frac{4\pi}{N}$, side lobes about $-13$ dB (window) and $-21$ dB (filter stopband); Hamming: $\frac{8\pi}{N}$, about $-42$ dB and $-53$ dB |
| FFT cost | $N^2$ against $N\log_2N$: 256 vs 64 at $N=16$; $1\,048\,576$ vs $10\,240$ at $N=1024$ |

## Related
[[exams/final/index|Final review guide]] · [[exams/final/practice-final|practice final]] · [[exams/midterm-1/cheat-sheet|Midterm 1 cheat sheet]] · [[exams/midterm-2/index|Midterm 2 review]] · [[exams/quiz-3|Quiz 3 review]] · [[7-multirate/index|Unit 7]] · [[supplements/transform-tables|transform tables]] · [[supplements/course-summary|course summary]] · [[0-toolkit/05-errata|errata]] · [[exams/index|all exams]]

### Sources for this page
The formula boxes of the Midterm 1 cheat sheet, the Midterm 2 review guide (§6–§8) and the Quiz 3 review, copied with their links; Unit 7 from the Lecture 30–32 notes and slides (Snyder) as written up on the Unit 7 pages; the numbers in §7 and §8 recomputed in `tools/verify_final.py`.
