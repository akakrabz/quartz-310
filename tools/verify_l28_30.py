#!/usr/bin/env python3
"""Recomputes every number, formula and worked example on the Lecture 28-30 pages and on the
Lecture 27 additions of Nov 22 (completed slides). Needs numpy; a few extra cross-checks run
only when scipy is installed.

    python3 -B tools/verify_l28_30.py        # prints each check, ends with ALL OK
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figs_l28_30 as figs  # noqa: E402
from figs_l28_30 import (amplitude, bpf, downsampled_spectrum, freqz, group_delay, hpf_odd, ideal_lpf,  # noqa: E402
                         lowpassed, lpf_to_hpf_even, stopband_peak, transition_band, trapezoid, tri, window,
                         window_lpf)

PI = math.pi
n_checks = 0
rng = np.random.default_rng(310)


def ok(cond, what):
    global n_checks
    n_checks += 1
    print(("ok   " if cond else "FAIL ") + what)
    if not cond:
        sys.exit(1)


def close(a, b, tol=1e-9):
    return np.allclose(a, b, atol=tol, rtol=0)


def dB(x):
    return 20 * math.log10(abs(x))


W = np.linspace(-PI, PI, 2001)                      # test grid for identities in omega
E = lambda a: np.exp(1j * a)


# ================================================================= Lecture 27: completed slides
def lccde(b, c, x):
    y = np.zeros(len(x))
    for n in range(len(x)):
        y[n] = (sum(c[j] * x[n - j] for j in range(len(c)) if n - j >= 0)
                + sum(b[i - 1] * y[n - i] for i in range(1, len(b) + 1) if n - i >= 0))
    return y


x = rng.standard_normal(30)
# slide 12, direct form I as drawn: v[n] = 3x[n] - x[n-1] + 2x[n-2];  y[n] = v[n] + 1*y[n-2] - 2*y[n-3]
v = np.convolve(x, [3, -1, 2])[:30]
y1 = np.zeros(30)
for n in range(30):
    y1[n] = v[n] + (y1[n - 2] if n >= 2 else 0) - 2 * (y1[n - 3] if n >= 3 else 0)
# slide 13, direct form II as drawn: v[n] = x[n] + 1*v[n-2] - 2*v[n-3];  y[n] = 3v[n] - v[n-1] + 2v[n-2]
v2 = np.zeros(30)
for n in range(30):
    v2[n] = x[n] + (v2[n - 2] if n >= 2 else 0) - 2 * (v2[n - 3] if n >= 3 else 0)
y2 = np.convolve(v2, [3, -1, 2])[:30]
ref = lccde([0, 1, -2], [3, -1, 2], x)
ok(np.allclose(y1, ref, rtol=1e-9, atol=1e-6) and np.allclose(y2, ref, rtol=1e-9, atol=1e-6),
   "L27 Example 2 (slides 12-13, ink): both hand-drawn diagrams compute y[n] = y[n-2] - 2y[n-3] + 3x[n] - x[n-1] + 2x[n-2]")
ok((2 + 3, max(2, 3)) == (5, 3), "L27 Example 2: 5 delays drawn in direct form I, 3 in direct form II")
b, c = rng.uniform(-0.4, 0.4, 3), rng.standard_normal(4)
vv = np.zeros(30)
for n in range(30):
    vv[n] = x[n] + sum(b[i - 1] * vv[n - i] for i in (1, 2, 3) if n - i >= 0)
ok(np.allclose(np.convolve(vv, c)[:30], lccde(b, c, x)), "L27 slide 11 (ink): v = x + sum b_i v[n-i], y = sum c_j v[n-j] gives the same H(z)")
ok(close(2 * PI * 60 / 480, PI / 4) and close(PI / 4 - PI / 12, PI / 6) and close(PI / 4 + PI / 12, PI / 3)
   and close(PI / 6 * 480 / (2 * PI), 40) and close(PI / 3 * 480 / (2 * PI), 80),
   "L27 Example 1(b): hum at pi/4; passbands [0, pi/6] and [pi/3, pi] = 0-40 Hz and 80-240 Hz")

# ================================================================= Lecture 28: cut at n = 0 or shift first
naive, shifted = figs.naive_and_shifted()
ok(len(naive) == 25 and close(naive[0], 1 / 3) and close(shifted[12], 1 / 3) and close(shifted, shifted[::-1])
   and not close(naive, naive[::-1]), "N = 25, wc = pi/3: h~[0] = h^[12] = 1/3; the shifted filter is symmetric, the truncated one is not")
Hn0, Hnpi = freqz(naive, 0)[0], freqz(naive, PI)[0]
ok(abs(abs(Hn0) - 0.655) < 1e-3 and abs(dB(Hn0) + 3.67) < 0.01 and abs(abs(Hnpi) - 0.170) < 1e-3 and abs(dB(Hnpi) + 15.37) < 0.01,
   f"cut at n = 0: |H(0)| = {abs(Hn0):.3f} ({dB(Hn0):.1f} dB), |H(pi)| = {abs(Hnpi):.3f} ({dB(Hnpi):.1f} dB)")
wf = np.linspace(0, PI, 20001)
Mn = np.abs(freqz(naive, wf))
ok(abs(Mn.max() - 0.871) < 1e-3 and abs(wf[Mn.argmax()] / PI - 0.311) < 2e-3 and abs(dB(Mn.max()) + 1.2) < 0.01,
   f"cut at n = 0: largest gain {Mn.max():.3f} ({dB(Mn.max()):.1f} dB) at {wf[Mn.argmax()] / PI:.3f} pi")
# why: the causal half = half the two-sided truncation + h[0]/2 delta + an odd part
two_sided = np.concatenate([naive[:0:-1], naive])
Hsym = np.exp(-1j * np.outer(wf[::200], np.arange(-24, 25))) @ two_sided
ok(close(freqz(naive, wf[::200]).real, 0.5 * Hsym.real + naive[0] / 2) and abs(Hn0.real - 2 / 3) < 0.02 and abs(Hnpi.real - 1 / 6) < 0.01,
   "cut at n = 0: Re H = (1/2) two-sided response + h[0]/2, about 1/2 + 1/6 in the passband and 1/6 in the stopband")
gd = group_delay(naive, np.linspace(0.002, PI - 0.002, 600))
wg = np.linspace(0.002, PI - 0.002, 600)
pb = gd[wg < PI / 4]
ok(abs(pb.min()) < 0.05 and abs(pb.max() - 1.3) < 0.05 and abs(gd.min() + 3.2) < 0.1 and abs(gd.max() - 4.2) < 0.1
   and abs(wg[gd.argmax()] - PI / 3) < 0.03,
   f"cut at n = 0: group delay {pb.min():.1f} to {pb.max():.1f} samples below pi/4, {gd.max():.1f} at the cutoff, {gd.min():.1f} just beyond")
As = amplitude(shifted, wf)
ok(close(freqz(shifted, wf) * E(12 * wf), As, 1e-9), "shifted: H(w) e^{j12w} is real, i.e. H = A(w) e^{-j12w}")
sp = stopband_peak(shifted, PI / 3)
ok(abs(dB(sp[0]) + 21.6) < 0.05 and abs(sp[1] / PI - 5 / 12) < 1e-3, f"shifted: largest stopband lobe {dB(sp[0]):.1f} dB at {sp[1] / PI:.3f} pi")
ok(abs(As[0] - 0.955) < 1e-3 and abs(dB(As[0]) + 0.40) < 0.01 and abs(As.max() - 1.099) < 1e-3 and abs(dB(As.max()) - 0.82) < 0.01,
   f"shifted: H(0) = {As[0]:.3f} ({dB(As[0]):.2f} dB), passband maximum {As.max():.3f} (+{dB(As.max()):.2f} dB)")
wt = np.array([0.1, 0.5, 0.9, 1.5, 2.0, 2.9])
ok(close(group_delay(shifted, wt), 12, 1e-5), "shifted: group delay = 12 samples at every test frequency")

h7 = ideal_lpf(PI / 2, np.arange(7) - 3)
ok(close(h7, [-1 / (3 * PI), 0, 1 / PI, 0.5, 1 / PI, 0, -1 / (3 * PI)]) and close(h7.sum(), 0.5 + 4 / (3 * PI)) and abs(h7.sum() - 0.924) < 1e-3
   and close(group_delay(h7, np.array([0.4, 2.0])), 3, 1e-5),
   "7-tap example (wc = pi/2): {-1/3pi, 0, 1/pi, 1/2, 1/pi, 0, -1/3pi}, H(0) = 1/2 + 4/(3pi) = 0.924, group delay 3")
ok(close(12 / 8000, 1.5e-3), "delay of 12 samples at 8 kHz = 1.5 ms")

# ----------------------------------------------------------------- the slides' four examples (slides 14-21)
h1, h2, h3, h4 = [np.array(h, float) for h in ([1, 2, 3, 2, 1], [1, -2, -2, 1], [1, 2, 0, -2, -1], [1, 2, -2, -1])]
ok(close(freqz(h1, W), E(-2 * W) * (3 + 4 * np.cos(W) + 2 * np.cos(2 * W))), "slide 14: H1 = e^{-j2w}(3 + 4cos w + 2cos 2w)")
ok(close(freqz(h2, W), E(-1.5 * W) * (-4 * np.cos(W / 2) + 2 * np.cos(1.5 * W))), "slide 16: H2 = e^{-j3w/2}(-4cos(w/2) + 2cos(3w/2))")
ok(close(freqz(h3, W), 1j * E(-2 * W) * (4 * np.sin(W) + 2 * np.sin(2 * W))), "slide 18: H3 = j e^{-j2w}(4 sin w + 2 sin 2w)")
ok(close(freqz(h4, W), 1j * E(-1.5 * W) * (4 * np.sin(W / 2) + 2 * np.sin(1.5 * W))), "slide 20 ('try this out'): H4 = j e^{-j3w/2}(4 sin(w/2) + 2 sin(3w/2))")
ok(close([freqz(h1, 0)[0], freqz(h1, PI)[0]], [9, 1]) and close([freqz(h2, 0)[0], freqz(h2, PI)[0]], [-2, 0])
   and close([freqz(h3, 0)[0], freqz(h3, PI)[0]], [0, 0]) and close([freqz(h4, 0)[0], abs(freqz(h4, PI)[0])], [0, 2]),
   "values at 0 and pi: h1: 9, 1; h2: -2, 0; h3: 0, 0; h4: 0, magnitude 2")


# ----------------------------------------------------------------- general formulas, eqs. 10, 11, 13, 14
def A_formula(h, typ, w):
    N = len(h)
    a = (N - 1) / 2
    if typ == 1:
        return h[int(a)] + sum(2 * h[int(a) + k] * np.cos(k * w) for k in range(1, (N - 1) // 2 + 1))
    if typ == 2:
        return sum(2 * h[int(a + k - 0.5)] * np.cos((k - 0.5) * w) for k in range(1, N // 2 + 1))
    if typ == 3:
        return sum(-2 * h[int(a) + k] * np.sin(k * w) for k in range(1, (N - 1) // 2 + 1))
    return sum(-2 * h[int(a + k - 0.5)] * np.sin((k - 0.5) * w) for k in range(1, N // 2 + 1))


def random_glp(typ, N):
    half = rng.standard_normal(N // 2)
    sign = 1 if typ in (1, 2) else -1
    mid = [rng.standard_normal()] if typ == 1 else ([0.0] if typ == 3 else [])
    return np.concatenate([half, mid, sign * half[::-1]])


for typ, lengths, eq in ((1, (3, 5, 7, 11), 10), (2, (2, 4, 6, 12), 11), (3, (3, 5, 7, 11), 13), (4, (2, 4, 6, 12), 14)):
    good = True
    for N in lengths:
        h = random_glp(typ, N)
        a = (N - 1) / 2
        A = A_formula(h, typ, W)
        good &= close(freqz(h, W), (1j if typ > 2 else 1) * A * E(-a * W), 1e-9)
    ok(good, f"eq. {eq}: Type {'I II III IV'.split()[typ - 1]} frequency response formula, lengths {lengths}")

# Table 1 (slide 23): forced zeros
for typ, N, z0, zpi in ((1, 7, False, False), (2, 8, False, True), (3, 7, True, True), (4, 8, True, False)):
    hs = [random_glp(typ, N) for _ in range(20)]
    at0 = [abs(h.sum()) for h in hs]
    atpi = [abs((h * (-1.0) ** np.arange(N)).sum()) for h in hs]
    ok((max(at0) < 1e-12) == z0 and (max(atpi) < 1e-12) == zpi and (z0 or min(at0) > 1e-6) and (zpi or min(atpi) > 1e-6),
       f"Table 1: Type {'I II III IV'.split()[typ - 1]}: H(0) {'always 0' if z0 else 'free'}, H(pi) {'always 0' if zpi else 'free'}")
ok(close(freqz(h1, 0)[0], h1.sum()) and close(freqz(h1, PI)[0], (h1 * (-1.0) ** np.arange(5)).sum()),
   "slide 23 (ink): H(0) = sum h[n], H(pi) = sum (-1)^n h[n]")

# phase structure and group delay of the four types (eqs. 15-21)
good = True
for typ, N in ((1, 9), (2, 8), (3, 9), (4, 8)):
    h = random_glp(typ, N)
    a = (N - 1) / 2
    wv = np.linspace(-3, 3, 400)
    A = A_formula(h, typ, wv)
    keep = np.abs(A) > 1e-3
    pred = -a * wv + (PI / 2 if typ > 2 else 0) + np.where(A < 0, PI, 0)
    good &= close(E(np.angle(freqz(h, wv)))[keep], E(pred)[keep], 1e-9)
    good &= close(np.abs(freqz(h, wv)), np.abs(A), 1e-9)
    wq = wv[keep][::40]
    good &= close(group_delay(h, wq), a, 1e-4)
ok(good, "eqs. 15-21: |H| = |A|, phase = -alpha w (+ pi/2 for Types III, IV) (+ pi where A < 0), group delay = (N-1)/2")

# ----------------------------------------------------------------- Example 1 (slide 22, worked on the site)
ha, hb, hc = np.array([2.0, -1, 2]), np.array([1.0, 0, 0, 0, 0, 0, -1]), np.array([-3.0, 2, -2, 3])
ok(close(freqz(ha, W), (4 * np.cos(W) - 1) * E(-W)), "Example 1(a): {2,-1,2} Type I, R = 4cos w - 1, alpha = 1, beta = 0")
ok(close(freqz(hb, W), 2 * np.sin(3 * W) * E(-(3 * W - PI / 2))), "Example 1(b): {1,0,0,0,0,0,-1} Type III, R = 2 sin 3w, alpha = 3, beta = -pi/2")
ok(close(freqz(hc, W), (4 * np.sin(W / 2) - 6 * np.sin(1.5 * W)) * E(-(1.5 * W - PI / 2))),
   "Example 1(c): {-3,2,-2,3} Type IV, R = 4 sin(w/2) - 6 sin(3w/2), alpha = 3/2, beta = -pi/2")
ok(close(ha.sum(), 3) and close(hb.sum(), 0) and close(freqz(hb, PI)[0], 0) and close(hc.sum(), 0) and close((hc * (-1.0) ** np.arange(4)).sum(), -10)
   and close(4 * math.sin(PI / 2) - 6 * math.sin(1.5 * PI), 10), "Example 1 checks: R_a(0) = 3; R_b(0) = R_b(pi) = 0; R_c(0) = 0, R_c(pi) = 10 = |sum (-1)^n h_c[n]|")

# ----------------------------------------------------------------- Example 2 (slide 24, ink)
h = np.array([1.0, 2, -6, 2, 1])
A = amplitude(h, wf)
ok(close(h.sum(), 0) and close(freqz(h, PI)[0], -8) and close(A, -6 + 4 * np.cos(wf) + 2 * np.cos(2 * wf))
   and abs(A.min() + 9) < 1e-6 and abs(wf[A.argmin()] - 2 * PI / 3) < 1e-3,
   "Example 2(a): alpha = -6 gives H(0) = 0, H(pi) = -8; A = -6 + 4cos w + 2cos 2w, extreme value -9 at 2pi/3")
al, be = -0.25, 1.75
h = np.array([be, al, -3, al, be])
ok(close(2 * al + 2 * be, 3) and close(-2 * al + 2 * be, 4) and close(h.sum(), 0) and close(freqz(h, PI)[0], 1),
   "Example 2(b): 2a + 2b = 3, -2a + 2b = 4 -> beta = 7/4, alpha = -1/4; H(0) = 0, H(pi) = 1")
h = np.array([1.25, 0.25, -3, 0.25, 1.25])
ok(close(h.sum(), 0) and close(freqz(h, PI)[0], -1), "Example 2(b), other sign: beta = 5/4, alpha = 1/4 gives H(0) = 0, H(pi) = -1 (also unit gain)")

# ----------------------------------------------------------------- Example 3 (slide 27: (a), (b) ink; (c), (d) site)
ok(close(freqz([2, 0, 0, -2], W), 4 * np.sin(1.5 * W) * E(-(1.5 * W - PI / 2))), "Example 3(a): {2,0,0,-2} Type IV, R = 4 sin(3w/2), alpha = 3/2, beta = -pi/2")
ok(close(freqz([1, 3, 1], W), (3 + 2 * np.cos(W)) * E(-W)) and (3 + 2 * np.cos(W)).min() >= 1,
   "Example 3(b): {1,3,1} Type I, R = 3 + 2cos w >= 1, alpha = 1, beta = 0: strict linear phase")
hc3 = np.array([1.0, 0, -1, 0, -1])
g = group_delay(hc3, np.array([0.0, 1.0, PI / 2]))
ok(not close(hc3, hc3[::-1]) and not close(hc3, -hc3[::-1]) and close(g[0], 6, 1e-4) and abs(g[1] - 1.61) < 0.01 and close(g[2], -2, 1e-4),
   f"Example 3(c): {{1,0,-1,0,-1}} is neither symmetric nor antisymmetric; group delay {g[0]:.1f} at 0, {g[1]:.2f} at w = 1, {g[2]:.1f} at pi/2")
cc = np.cos(W / 2)
ok(close(freqz([3, 1, 1, 3], W), (6 * np.cos(1.5 * W) + 2 * np.cos(W / 2)) * E(-1.5 * W))
   and close(6 * np.cos(1.5 * W) + 2 * np.cos(W / 2), 8 * cc * (3 * cc ** 2 - 2)),
   "Example 3(d): {3,1,1,3} Type II, R = 6cos(3w/2) + 2cos(w/2) = 8c(3c^2 - 2), c = cos(w/2), alpha = 3/2, beta = 0")
wz = 2 * math.acos(math.sqrt(2 / 3))
ok(abs(wz / PI - 0.3918) < 1e-4 and close(6 * math.cos(1.5 * wz) + 2 * math.cos(wz / 2), 0), f"Example 3(d): R changes sign at w = {wz / PI:.4f} pi: GLP, not strict linear phase")
Hq = freqz([3, 1, 1, 3], PI / 2)[0]
ok(close(Hq, 2 + 2j) and close(abs(Hq), 2 * math.sqrt(2)) and close(np.angle(Hq), PI / 4) and close(-1.5 * PI / 2 + PI, PI / 4),
   "phase-plot practice: {3,1,1,3}: H(pi/2) = 2 + 2j = 2 sqrt2 e^{j pi/4}; phase -3pi/4 + pi = pi/4")
hp3 = np.array([1.0, -3, 3, -1])
ok(close(freqz(hp3, W), -8 * np.sin(W / 2) ** 3 * 1j * E(-1.5 * W)) and close(abs(freqz(hp3, PI)[0]), 8) and close(hp3.sum(), 0)
   and close(-6 * np.sin(W / 2) + 2 * np.sin(1.5 * W), -8 * np.sin(W / 2) ** 3),
   "practice: {1,-3,3,-1} Type IV, R = 2 sin(3w/2) - 6 sin(w/2) = -8 sin^3(w/2); H(0) = 0, |H(pi)| = 8")
h6 = np.array([1.0, 2, 1, -1, -2, -1])
A6 = 8 * np.cos(W / 2) ** 2 * np.sin(1.5 * W)
ok(close(freqz(h6, W), 1j * E(-2.5 * W) * A6) and close(h6, -h6[::-1]) and np.all(A6[(W > 0.01) & (W < 2 * PI / 3 - 0.01)] > 0)
   and np.all(A6[(W > 2 * PI / 3 + 0.01) & (W < PI - 0.01)] < 0) and close(np.convolve([1, 2, 1], [1, 0, 0, -1]), h6),
   "phase-plot practice: {1,2,1,-1,-2,-1} Type IV, A = 8cos^2(w/2) sin(3w/2): phase pi/2 - 5w/2, one sign change at 2pi/3, N = 6")
hq2 = np.array([-1.0, 2, 2, -1])
ok(close(freqz(hq2, W), (4 * np.cos(W / 2) - 2 * np.cos(1.5 * W)) * E(-1.5 * W)) and close(freqz(hq2, 0)[0], 2) and close(freqz(hq2, PI)[0], 0),
   "practice: {-1,2,2,-1} Type II, R = 4cos(w/2) - 2cos(3w/2); H(0) = 2, H(pi) = 0")

# ================================================================= Lecture 29: windows and the window method
N = 25
n = np.arange(N)
ok(all(close(window(k, N), window(k, N)[::-1]) and close(window(k, N)[12], 1) for k in ("rectangular", "bartlett", "hann", "hamming", "blackman")),
   "all five windows are symmetric and equal 1 at the centre n = 12 (N = 25)")
ok(close(window("hamming", N)[[0, -1]], 0.08) and close(window("hann", N)[[0, -1]], 0) and close(window("bartlett", N)[[0, -1]], 0)
   and close(window("blackman", N)[[0, -1]], 0, 1e-12) and close(0.42 - 0.5 + 0.08, 0),
   "end samples: Hamming 0.08; Hann, Bartlett and Blackman 0")
ok(close(window("bartlett", N), 1 - np.abs(n - 12) / 12), "Bartlett (eq. 4) = 1 - |n - 12|/12 for N = 25")

# inverse DTFT of the ideal responses, by numerical integration (midpoint rule)
wi = (np.arange(200000) + 0.5) / 200000 * 2 * PI - PI
for wc in (PI / 3, 0.37 * PI):
    m = np.arange(-9, 10)
    lp_num = np.array([np.mean((np.abs(wi) <= wc) * np.exp(1j * wi * k)) for k in m]).real
    hp_num = np.array([np.mean((np.abs(wi) > wc) * np.exp(1j * wi * k)) for k in m]).real
    ok(close(lp_num, ideal_lpf(wc, m), 2e-5) and close(hp_num, (m == 0) - ideal_lpf(wc, m), 2e-5),
       f"inverse DTFT (wc = {wc / PI:.2f} pi): low-pass sin(wc n)/(pi n); high-pass delta[n] - sin(wc n)/(pi n)")
m = np.arange(-40, 41)
ok(close(np.sin(PI * m[m != 0]) / (PI * m[m != 0]), 0), "sin(pi n)/(pi n) = 0 for every integer n != 0 (and 1 at n = 0): it is delta[n]")

# Figure 1 of Lecture 29 / window-method page: N = 25, wc = pi/3
wc = PI / 3
res = {}
for key in ("rectangular", "hann", "hamming", "blackman"):
    h = window_lpf(wc, N, key)
    sp = stopband_peak(h, wc)
    wp, ws = transition_band(h, wc)
    res[key] = (dB(sp[0]), (ws - wp) / PI)
ok(abs(res["rectangular"][0] + 21.6) < 0.05 and abs(res["hann"][0] + 44.0) < 0.05 and abs(res["hamming"][0] + 52.8) < 0.05
   and abs(res["blackman"][0] + 75.4) < 0.05, "largest stopband lobe, N = 25: rectangular -21.6, Hann -44.0, Hamming -52.8, Blackman -75.4 dB")
ok(abs(res["rectangular"][1] - 0.078) < 1e-3 and abs(res["hann"][1] - 0.260) < 1e-3 and abs(res["hamming"][1] - 0.276) < 1e-3
   and abs(res["blackman"][1] - 0.504) < 1e-3, "transition width (1 - delta to delta), N = 25: 0.078 pi, 0.260 pi, 0.276 pi, 0.504 pi")
hb_ = window_lpf(wc, N, "bartlett")
ok(stopband_peak(hb_, wc) is None and abs(dB(freqz(hb_, PI / 2)[0]) + 27.2) < 0.05 and abs(dB(freqz(hb_, PI)[0]) + 36.3) < 0.05
   and np.all(np.diff(np.abs(freqz(hb_, np.linspace(wc, PI, 4000)))) < 1e-9),
   "Bartlett, N = 25: no nulls, the gain falls steadily: -27.2 dB at pi/2, -36.3 dB at pi")
ok(res["rectangular"][1] < res["hann"][1] < res["hamming"][1] and res["rectangular"][0] > -27.2 > res["hann"][0] > res["hamming"][0],
   "ordering as in the notes: rectangular narrowest and weakest; Hamming widest and strongest of the four; Bartlett and Hann between")
for key, l25, l101 in (("rectangular", -21.6, -21.1), ("hamming", -52.8, -53.3)):
    h101 = window_lpf(wc, 101, key)
    a25, a101 = dB(stopband_peak(window_lpf(wc, 25, key), wc)[0]), dB(stopband_peak(h101, wc)[0])
    t25 = np.diff(transition_band(window_lpf(wc, 25, key), wc))[0]
    t101 = np.diff(transition_band(h101, wc))[0]
    ok(abs(a25 - l25) < 0.05 and abs(a101 - l101) < 0.05 and 3.9 < t25 / t101 < 4.4,
       f"{key}: N = 25 -> 101: stopband lobe {a25:.1f} -> {a101:.1f} dB, transition {t25 / PI:.3f} pi -> {t101 / PI:.3f} pi (ratio {t25 / t101:.1f})")
# the windows' own spectra (N = 64): main lobe and highest side lobe
G = 1 << 16
wg = np.arange(G + 1) * PI / G
side = {}
for key in ("rectangular", "bartlett", "hann", "hamming", "blackman"):
    Wd = np.abs(np.fft.rfft(window(key, 64), 2 * G))
    Wd /= Wd[0]
    d = np.diff(Wd)
    k = (np.where((d[1:] > 0) & (d[:-1] <= 0))[0] + 1)[0]
    side[key] = (wg[k] * 64 / PI, 20 * math.log10(Wd[k:].max()))
ok(abs(side["rectangular"][0] - 2) < 0.01 and abs(side["rectangular"][1] + 13.3) < 0.1 and abs(side["hamming"][1] + 42.5) < 0.2
   and 4.0 <= side["hamming"][0] < 4.2, "window spectra, N = 64: rectangular null at 2pi/N, side lobe -13 dB; Hamming null near 4pi/N, -42 dB")
ok(abs(side["bartlett"][1] + 26.5) < 0.2 and abs(side["hann"][1] + 31.5) < 0.2 and abs(side["blackman"][1] + 58.1) < 0.2
   and 3.9 < side["bartlett"][0] < 4.1 and 4.0 < side["hann"][0] < 4.1 and 6.0 < side["blackman"][0] < 6.2,
   "window spectra, N = 64: Bartlett -27 dB, Hann -31 dB (nulls near 4pi/N); Blackman -58 dB (null near 6pi/N)")
ok(close(window_lpf(wc, N, "rectangular"), shifted), "window method with the rectangular window = Lecture 28's shifted and cut filter")
ok(close(window_lpf(wc, N, "hann")[[0, -1]], 0) and close(window_lpf(wc, N, "bartlett")[[0, -1]], 0),
   "Hann and Bartlett designs: first and last coefficients are 0")

# the nine-coefficient example and the quick check of the window-method page
g9 = ideal_lpf(PI / 2, np.arange(9) - 4)
w9 = window("hamming", 9)
h9 = g9 * w9
ok(close(g9, [0, -1 / (3 * PI), 0, 1 / PI, 0.5, 1 / PI, 0, -1 / (3 * PI), 0]) and close(w9[:5], [0.08, 0.2147, 0.54, 0.8653, 1], 5e-5)
   and close(h9, [0, -0.0228, 0, 0.2754, 0.5, 0.2754, 0, -0.0228, 0], 5e-5), "9-tap example: g, Hamming w and h = g w as tabulated")
ok(abs(g9.sum() - 0.924) < 1e-3 and abs(h9.sum() - 1.005) < 1e-3 and abs(abs(freqz(g9, PI)[0]) - 0.076) < 1e-3 and abs(abs(freqz(h9, PI)[0]) - 0.005) < 1e-3,
   "9-tap example: H(0) = 0.924 (rectangular), 1.005 (Hamming); |H(pi)| = 0.076, 0.005")
gains = [abs(freqz(window_lpf(wc, N, k_), wc)[0]) for k_ in ("rectangular", "bartlett", "hann", "hamming", "blackman")]
ok(min(gains) > 0.49 and max(gains) < 0.501, f"gain at wc itself is about 1/2 for all five windows ({min(gains):.3f} to {max(gains):.3f})")
ok(abs((res["rectangular"][0] - res["hamming"][0]) - 31.2) < 0.1 and abs(res["hamming"][1] / res["rectangular"][1] - 3.5) < 0.1,
   "rectangular -> Hamming: 31 dB more stopband attenuation, transition band 3.5 times wider")
t101 = np.diff(transition_band(window_lpf(wc, 101, "hamming"), wc))[0] / PI
t101r = np.diff(transition_band(window_lpf(wc, 101, "rectangular"), wc))[0] / PI
ok(abs(t101 - 0.067) < 1e-3 and abs(t101r - 0.018) < 1e-3 and abs(0.276 / 0.07 - 4) < 0.1, "N = 101: transition 0.067 pi (Hamming), 0.018 pi (rectangular); 0.276/0.07 is about 4")

# ----------------------------------------------------------------- Example 1 (slide 9): length-31 high-pass
for wc_, name in ((PI / 3, "hamming"), (PI / 2, "rectangular"), (0.7 * PI, "hann")):
    hp = hpf_odd(wc_, 31, name)
    lp = window_lpf(wc_, 31, name)
    ok(close(hp, hp[::-1]) and close(hp[15], (1 - wc_ / PI)) and close(amplitude(hp, wf[::50]), 1 - amplitude(lp, wf[::50])),
       f"Example 1: N = 31, wc = {wc_ / PI:.2f} pi, {name}: symmetric (Type I), h[15] = 1 - wc/pi, amplitude = 1 - low-pass amplitude")
hp = hpf_odd(PI / 3, 31, "hamming")
ok(abs(freqz(hp, 0)[0].real + 0.0022) < 1e-4 and abs(abs(freqz(hp, PI)[0]) - 0.9991) < 1e-4 and abs(abs(freqz(hp, PI / 3)[0]) - 0.5004) < 1e-4
   and close(hp[15], 2 / 3), "figure hpf-from-lpf (wc = pi/3, Hamming): H(0) = -0.002, |H(pi)| = 0.999, |H(wc)| = 0.500, h[15] = 2/3")
m = np.arange(-40, 41)
for wc_ in (PI / 3, 0.37 * PI, 2 * PI / 3):
    ok(close((-1.0) ** np.abs(m) * ideal_lpf(PI - wc_, m), (m == 0) - ideal_lpf(wc_, m)),
       f"(-1)^n d_lpf[n] with cutoff pi - wc equals delta[n] - d_lpf[n] with cutoff wc (wc = {wc_ / PI:.2f} pi)")
# even length
lp, hp = lpf_to_hpf_even(2 * PI / 3, 30, "hamming")
ok(close(lp, lp[::-1]) and close(hp, -hp[::-1]) and abs(freqz(hp, 0)[0]) < 1e-12 and abs(abs(freqz(hp, PI)[0]) - 1.0027) < 1e-4
   and abs(abs(freqz(hp, 2 * PI / 3)[0]) - 0.499) < 1e-3 and close(np.abs(freqz(hp, wf[::100])), np.abs(freqz(lp, PI - wf[::100]))),
   "N = 30: Type II low-pass (cutoff pi/3) times (-1)^n is Type IV: H(0) = 0, |H(pi)| = 1.003, |H(2pi/3)| = 0.50, |H_hp(w)| = |H_lp(pi - w)|")
a = 14.5
nn = np.arange(30)
literal = (np.sin(PI * (nn - a)) - np.sin(2 * PI / 3 * (nn - a))) / (PI * (nn - a))
ok(close(literal, literal[::-1]) and abs(freqz(literal, PI)[0]) < 1e-12 and close(np.cos(PI * (nn - a)), 0, 1e-12),
   "N = 30: the half-sample-shifted 'delta - low-pass' stays Type II (H(pi) = 0), and cos(pi(n - 14.5)) = 0 for every n")

# ----------------------------------------------------------------- band-pass (slide 11) and Example 2 (slide 13)
m = np.arange(-30, 31)
for wl, wu in ((PI / 4, PI / 2), (0.3 * PI, 0.8 * PI)):
    lhs = 2 * np.cos((wl + wu) / 2 * m) * ideal_lpf((wu - wl) / 2, m)
    ok(close(lhs, ideal_lpf(wu, m) - ideal_lpf(wl, m)), f"2cos(w0 n) d_lpf[n] (cutoff (wu - wl)/2) = [sin(wu n) - sin(wl n)]/(pi n) for [{wl / PI:.2f} pi, {wu / PI:.2f} pi]")
h = bpf(PI / 4, PI / 2, 25, "rectangular")
mm = np.arange(25) - 12
sinc = lambda x_: np.where(x_ == 0, 1.0, np.sin(x_) / np.where(x_ == 0, 1, x_))
ok(close(h, 0.25 * np.cos(3 * PI / 8 * mm) * sinc(PI / 8 * mm)) and close(h, h[::-1]) and close((PI / 4 + PI / 2) / 2, 3 * PI / 8)
   and close((PI / 2 - PI / 4) / 2, PI / 8), "Example 2: w0 = 3pi/8, wc = pi/8, h[n] = (1/4)cos(3pi(n-12)/8) sinc(pi(n-12)/8), symmetric")
ok(close(h[12:17], [0.25, 0.0932, -0.1592, -0.1811, 0.0], 5e-5) and close(h[17:20], [0.1087, 0.0531, -0.0133], 5e-5),
   "Example 2: h[12..19] = 0.25, 0.0932, -0.1592, -0.1811, 0, 0.1087, 0.0531, -0.0133")
Hb = lambda w_: freqz(h, w_)[0]
ok(abs(abs(Hb(3 * PI / 8)) - 1.023) < 1e-3 and abs(Hb(0).real + 0.089) < 1e-3 and abs(Hb(PI).real - 0.037) < 1e-3
   and abs(abs(Hb(PI / 4)) - 0.550) < 1e-3 and abs(abs(Hb(PI / 2)) - 0.526) < 1e-3,
   "Example 2, rectangular window: |H(3pi/8)| = 1.023, H(0) = -0.089, H(pi) = 0.037, band edges 0.550 and 0.526")
hh = bpf(PI / 4, PI / 2, 25, "hamming")
Hh = lambda w_: freqz(hh, w_)[0]
ok(abs(abs(Hh(3 * PI / 8)) - 0.981) < 1e-3 and abs(Hh(0).real + 0.0033) < 1e-4 and abs(Hh(PI).real - 0.0025) < 1e-4
   and abs(abs(Hh(PI / 4)) - 0.502) < 1e-3 and abs(abs(Hh(PI / 2)) - 0.500) < 1e-3,
   "Example 2, Hamming window: |H(3pi/8)| = 0.981, H(0) = -0.003, H(pi) = 0.003, band edges 0.502 and 0.500")
half = np.cos(3 * PI / 8 * mm) * ideal_lpf(PI / 8, mm)
ok(abs(abs(freqz(half, 3 * PI / 8)[0]) - 0.511) < 1e-3, "without the factor 2 the passband gain is one half (0.511 here)")
# shifting the cosine with the sinc
bad = 2 * np.cos(0.3 * PI * np.arange(25)) * ideal_lpf(PI / 8, mm)
ok(not close(bad, bad[::-1]) and not close(bad, -bad[::-1]), "an unshifted cos(w0 n) on the shifted low-pass: not symmetric (w0 = 0.3 pi, N = 25)")
bad2 = 2 * np.cos(3 * PI / 8 * np.arange(25)) * ideal_lpf(PI / 8, mm)
ok(close(bad2, -bad2[::-1]) and close(3 / 8 * 12, 4.5), "in Example 2 the unshifted cosine happens to give an antisymmetric filter (w0 alpha = 9pi/2): a different filter")
# band-stop and the three options of slide 12
delta = (mm == 0) * 1.0
bs = delta - hh
ok(abs(freqz(bs, 0)[0].real - 1.0033) < 1e-4 and abs(freqz(bs, PI)[0].real - 0.9975) < 1e-4 and abs(abs(freqz(bs, 3 * PI / 8)[0]) - 0.019) < 1e-3
   and close(bs, bs[::-1]), "band-stop = delta[n-12] - band-pass (Hamming): H(0) = 1.003, H(pi) = 0.998, |H(3pi/8)| = 0.019, Type I")
opt3 = ideal_lpf(PI / 4, mm) + (delta - ideal_lpf(PI / 2, mm))
ok(close(opt3, delta - h), "slide 12: option 3 (low-pass at wl + high-pass at wu) = option 1 (delta - band-pass)")
mod = (-1.0) ** np.arange(25) * h
ok(abs(abs(freqz(mod, 5 * PI / 8)[0]) - 1.023) < 1e-3 and abs(freqz(mod, 3 * PI / 8)[0]) < 0.02 and abs(freqz(mod, 0)[0]) < 0.05
   and abs(freqz(mod, PI)[0]) < 0.1 and close(np.abs(freqz(mod, wf[::100])), np.abs(freqz(h, PI - wf[::100]))),
   "slide 12, option 2 read literally: (-1)^n times the band-pass is the band-pass mirrored to [pi/2, 3pi/4], not a band-stop")

# practice: length-31 band-stop removing 0.3 pi .. 0.7 pi
m31 = np.arange(31) - 15
bs31 = ((m31 == 0) - 2 * np.cos(PI / 2 * m31) * ideal_lpf(0.2 * PI, m31)) * window("hamming", 31)
ok(close(bs31[15], 0.6) and close(bs31, bs31[::-1]) and abs(abs(freqz(bs31, 0)[0]) - 1.000) < 5e-4 and abs(abs(freqz(bs31, PI)[0]) - 1.000) < 5e-4
   and abs(abs(freqz(bs31, PI / 2)[0]) - 0.002) < 5e-4 and abs(abs(freqz(bs31, 0.3 * PI)[0]) - 0.50) < 5e-3,
   "practice band-stop (N = 31, 0.3pi-0.7pi, Hamming): h[15] = 0.6, gain 1.000 at 0 and pi, 0.002 at pi/2, 0.50 at 0.3 pi")

# ================================================================= Lecture 30: downsampling and decimation
x8 = np.arange(1, 9)
ok(list(x8[::2]) == [1, 3, 5, 7] and list(x8[::3]) == [1, 4, 7], "slide 6: {1,...,8}: D = 2 -> {1,3,5,7}; D = 3 -> {1,4,7}")
ok(5 * 1000 == 5000 and 5000 // 5 == 1000 and close(5 * 1e-3, 1 / 200), "slide 7: 5 s at 1 kHz = 5000 samples; D = 5 -> 1000 samples, T_D = 5 ms, 200 Hz")
k = np.arange(40)
T = 1 / 100
xk = np.cos(40 * PI * k * T)
ok(close(xk, np.cos(2 * PI * k / 5)) and close(xk[::2], np.cos(4 * PI * k[:20] / 5)) and close(xk[::3], np.cos(6 * PI * k[:14] / 5))
   and close(xk[::3], np.cos(4 * PI * k[:14] / 5)), "Example 1: x[n] = cos(2pi n/5), y[n] = cos(4pi n/5), z[n] = cos(6pi n/5) = cos(4pi n/5)")
ok(close((4 * PI / 5) / (2 * T), 40 * PI) and close((4 * PI / 5) / (3 * T), 80 * PI / 3) and close(80 * PI / 3 / (2 * PI), 40 / 3)
   and 1 / (2 * T) == 50 and close(1 / (3 * T), 100 / 3) and 50 > 40 > 100 / 3,
   "Example 1: D/A at 2T gives cos(40 pi t); at 3T gives cos(80 pi t/3), 13.3 Hz; rates 50 Hz > 40 Hz (Nyquist rate) > 33.3 Hz")
ok(close(np.cos(80 * PI / 3 * 3 * T * k), np.cos(4 * PI * k / 5)) and close(np.cos(40 * PI * 3 * T * k), np.cos(4 * PI * k / 5)),
   "Example 1(c): both cos(40 pi t) and cos(80 pi t/3) pass through the kept samples z[n]")


# sinc interpolation of y[n] at T_D = 2T and of z[n] at 3T (ideal D/A, long record)
def ideal_da(samples, TD, t):
    kk = np.arange(len(samples)) - len(samples) // 2
    return np.array([np.sum(samples * np.sinc((tt - kk * TD) / TD)) for tt in t])


kk = np.arange(-4000, 4001)
tt = np.array([0.0031, 0.0102, 0.0177, 0.0263])
ya = ideal_da(np.cos(4 * PI * kk / 5), 2 * T, tt)
za = ideal_da(np.cos(4 * PI * kk / 5), 3 * T, tt)
ok(close(ya, np.cos(40 * PI * tt), 2e-3) and close(za, np.cos(80 * PI / 3 * tt), 2e-3) and not close(za, np.cos(40 * PI * tt), 0.1),
   "Example 1: sinc interpolation rebuilds cos(40 pi t) from y[n] and cos(80 pi t/3) from z[n]")
ok(close(ideal_da(np.cos(4 * PI * kk / 5), T, tt), np.cos(80 * PI * tt), 2e-3), "a D/A left at the original T would play y[n] as cos(80 pi t), 40 Hz: twice too fast")

# eq. 8 on random finite sequences
good = True
for D in (2, 3, 5):
    xs = rng.standard_normal(41)
    ys = xs[::D]
    wv = np.linspace(-PI, PI, 37)
    rhs = sum(freqz(xs, (wv - 2 * PI * kq) / D) for kq in range(D)) / D
    good &= close(freqz(ys, wv), rhs, 1e-9)
ok(good, "eq. 8: DTFT of x[Dn] = (1/D) sum_{k=0}^{D-1} X_d((w - 2 pi k)/D), random x, D = 2, 3, 5")
# Figure 1 (D = 2, triangle with edge pi/3)
t3 = lambda u: tri(u, PI / 3)
wv = np.linspace(-PI + 1e-6, PI - 1e-6, 2001)
ok(close(downsampled_spectrum(t3, wv, 2), 0.5 * tri(wv, 2 * PI / 3)) and 4 * PI / 3 > PI,
   "Figure 1: D = 2 turns the triangle (edge pi/3, height 1) into edge 2pi/3, height 1/2; D = 4 would need 4pi/3 > pi")
y4 = downsampled_spectrum(t3, wv, 4)
ok(not close(y4, 0.25 * tri(wv, 4 * PI / 3), 1e-3) and abs(y4[0] - 0.125) < 1e-3 and abs(y4[1000] - 0.25) < 1e-6,
   "D = 4 on the same triangle: copies overlap (aliasing); the sum is 0.25 at w = 0 and 2 x 0.0625 = 0.125 at pi")
ok(close(2 * PI * 1000 / 96000, PI / 48) and 96000 / (2 * 1000) == 48 and 90 / 30 == 3, "slide 3: 1 kHz at 96 kHz is pi/48, oversampled 48 times; slide 4: 90 Hz / 30 Hz = 3")
ok(64 % 30 != 0 and 72 % 30 != 0 and 1024 % 30 != 0 and 72 % 64 != 0 and 1024 % 72 != 0 and 1024 == 16 * 64,
   "slide 4: 30 Hz divides none of 64, 72, 1024 Hz; 64 does not divide 72; only 1024 = 16 x 64 fits")
# Example 2 (slides 13-15, worked on the site)
z3 = lowpassed(trapezoid, PI / 3)
ok(close(trapezoid(np.array([0, PI / 4, PI / 3, PI / 2])), [1, 1, 2 / 3, 0]) and close(z3(np.array([PI / 3 - 1e-9, PI / 3 + 1e-6])), [2 / 3, 0], 1e-6),
   "Example 2(a): X_d = 1 up to pi/4, 2/3 at pi/3, 0 from pi/2; Z_d = X_d for |w| <= pi/3, 0 beyond")
y3 = downsampled_spectrum(z3, wv, 3)
expect = np.where(np.abs(wv) <= 3 * PI / 4, 1 / 3, (3 * PI / 2 - np.abs(wv)) / (3 * PI / 4) / 3)
ok(close(y3, expect, 1e-6) and abs(y3[0] - 2 / 9) < 1e-5 and close(y3, z3(wv / 3) / 3, 1e-9),
   "Example 2(b): Y_d = (1/3) Z_d(w/3): 1/3 for |w| <= 3pi/4, falling to 2/9 at pi; no overlap")
ya3 = downsampled_spectrum(trapezoid, wv, 3)
aw = np.abs(wv)
expect = np.where(aw <= PI / 2, 1 / 3, np.where(aw <= 3 * PI / 4, (1 + (aw - PI / 2) / (3 * PI / 4)) / 3, 4 / 9))
ok(close(ya3, expect, 1e-6) and 3 * PI / 2 > PI, "Example 2, no filter, D = 3: edge at 3pi/2 > pi; sum = 1/3 up to pi/2, rising to 4/9 at 3pi/4, 4/9 to pi")
y2_ = downsampled_spectrum(lowpassed(trapezoid, PI / 2), wv, 2)
expect = np.where(aw <= PI / 2, 0.5, (PI - aw) / (PI / 2) / 2)
ok(close(y2_, expect, 1e-6) and close(lowpassed(trapezoid, PI / 2)(wv), trapezoid(wv)),
   "Example 2(c): D = 2: Z_d = X_d; Y_d = 1/2 for |w| <= pi/2, falling to 0 at pi")
# Figure 3 of the notes (D = 5, triangle with edge pi/2), ideal filter
t2 = lambda u: tri(u, PI / 2)
z5 = lowpassed(t2, PI / 5)
y5 = downsampled_spectrum(z5, wv, 5)
y5a = downsampled_spectrum(t2, wv, 5)
ok(close(t2(np.array([PI / 5])), [0.6]) and abs(y5[1000] - 0.2) < 1e-6 and abs(y5[0] - 0.12) < 1e-5 and close(y5, z5(wv / 5) / 5),
   "D = 5: the filter cuts the triangle at height 0.6; output 0.2 at w = 0 falling to 0.12 at pi")
ok(abs(y5a.max() - 0.28) < 1e-6 and abs(y5a.min() - 0.24) < 1e-6 and abs(y5a[1000] - 0.28) < 1e-6 and abs(y5a[0] - 0.24) < 1e-5,
   "D = 5 without the filter: overlapping copies sum to between 0.24 (at pi) and 0.28 (at 0)")
ok(close(y5a.mean(), 0.25, 1e-3) and close(0.5 * 5 * PI * 0.2 / (2 * PI), 0.25), "D = 5 without the filter: mean level = triangle area / 2pi = 0.25")
# not time-invariant, but linear
xa = rng.standard_normal(20)
xb = rng.standard_normal(20)
ok(close((2 * xa + 3 * xb)[::2], 2 * xa[::2] + 3 * xb[::2]) and not close(np.concatenate([[0], xa])[::2][:9], np.concatenate([[0], xa[::2]])[:9]),
   "downsampling is linear but not time-invariant: delaying x by 1 does not delay x[2n] by 1")
# practice numbers on the pages
ok(math.floor(PI / (0.3 * PI)) == 3 and 0.3 * 3 < 1 < 0.3 * 4, "practice: highest frequency 0.3 pi -> largest D without aliasing is 3")
ok(48000 / 6 == 8000 and close(PI / 6 * 48000 / (2 * PI), 4000), "practice: 48 kHz decimated by 6 -> 8 kHz; cutoff pi/6 is 4 kHz")
ok(close(2 * PI * 5000 / 48000, 5 * PI / 24) and 5 * PI / 24 > PI / 6 and close(6 * 5 * PI / 24, 5 * PI / 4) and close(2 * PI - 5 * PI / 4, 3 * PI / 4)
   and close(3 * PI / 4 * 8000 / (2 * PI), 3000) and close(6 * PI / 8, 3 * PI / 4),
   "practice: 5 kHz at 48 kHz is 5pi/24 > pi/6; unfiltered it lands on 5pi/4 = 3pi/4, i.e. 3 kHz at 8 kHz; the 3 kHz tone stays at 3 kHz")
ok(close(2 * PI * 3000 / 48000, PI / 8) and math.floor(PI / (PI / 8)) == 8 and 48000 / 8 == 6000 and 6000 == 2 * 3000,
   "practice: 3 kHz band at 48 kHz is pi/8 -> D up to 8, new rate 6 kHz = the Nyquist rate")

# ================================================================= optional cross-checks with scipy
try:
    from scipy import signal
except Exception:                                    # scipy is optional
    signal = None
if signal is not None:
    ok(close(signal.firwin(25, 1 / 3, window="boxcar", scale=False), window_lpf(PI / 3, 25, "rectangular"))
       and close(signal.firwin(25, 1 / 3, window="hamming", scale=False), window_lpf(PI / 3, 25, "hamming")),
       "scipy.signal.firwin (boxcar, hamming; unscaled) = the window-method low-pass filters")
    ok(all(close(signal.get_window(a_, 25, fftbins=False), window(b_, 25), 1e-12) for a_, b_ in
           (("hann", "hann"), ("hamming", "hamming"), ("bartlett", "bartlett"), ("blackman", "blackman"))),
       "scipy windows (symmetric) = the Lecture 29 formulas")
    wq, gdq = signal.group_delay((shifted, [1.0]), w=np.array([0.2, 0.7, 2.5]))
    ok(close(gdq, 12, 1e-6), "scipy.signal.group_delay of the shifted filter = 12")
    ok(close(signal.firwin(25, [0.25, 0.5], window="boxcar", pass_zero=False, scale=False), bpf(PI / 4, PI / 2, 25, "rectangular")),
       "scipy.signal.firwin band-pass [pi/4, pi/2] (boxcar, unscaled) = Example 2")
    ok(close(signal.firwin(31, 1 / 3, window="hamming", pass_zero=False, scale=False), hpf_odd(PI / 3, 31, "hamming")),
       "scipy.signal.firwin high-pass (N = 31, Hamming, unscaled) = delta - low-pass")
    extra = " (scipy cross-checks included)"
else:
    extra = " (scipy not installed: 5 optional cross-checks skipped)"

# the figure generator runs and every figure is one line
names = []
for fn in figs.FIGS:
    name, html = fn()
    names.append(name)
    ok("\n" not in html.rstrip("\n") and html.startswith('<figure class="ece-fig">') and html.rstrip().endswith("</figure>"), f"figure {name}: one <figure> line")
ok(len(names) == len(set(names)) == 16, "16 figures with distinct names")

print(f"\nALL OK ({n_checks} checks){extra}")
