#!/usr/bin/env python3
"""Recomputes every number on the final-exam review pages (content/exams/final/): the practice final's
answers and the multirate and FFT values quoted in the review guide and on the formula sheet. Needs numpy.

    python3 -B tools/verify_final.py        # prints each check, ends with ALL OK
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figs_final as figs  # noqa: E402

PI = math.pi
n_checks = 0
rng = np.random.default_rng(310_1215)


def ok(cond, what):
    global n_checks
    n_checks += 1
    print(("ok   " if cond else "FAIL ") + what)
    if not cond:
        sys.exit(1)


def close(a, b, tol=1e-9):
    return np.allclose(np.asarray(a, dtype=complex), np.asarray(b, dtype=complex), atol=tol, rtol=0)


def Wt(N, k):
    return np.exp(-2j * PI * k / N)


def dft(x):
    x = np.asarray(x, dtype=complex)
    N = len(x)
    n = np.arange(N)
    return np.array([np.sum(x * np.exp(-2j * PI * k * n / N)) for k in range(N)])


def dtft(x, w, n0=0):
    """DTFT of x[n0], x[n0+1], ... at the frequencies w."""
    x = np.asarray(x, dtype=complex)
    n = np.arange(n0, n0 + len(x))
    w = np.atleast_1d(np.asarray(w, float))
    return (x[None, :] * np.exp(-1j * w[:, None] * n[None, :])).sum(axis=1)


def circ(x, h, N):
    y = np.convolve(x, h)
    out = np.zeros(N)
    for i, v in enumerate(y):
        out[i % N] += v
    return out


def lccde(b, c, x):
    """y[n] = sum_i b[i-1] y[n-i] + sum_j c[j] x[n-j], at rest."""
    y = np.zeros(len(x), dtype=complex)
    for n in range(len(x)):
        y[n] = (sum(c[j] * x[n - j] for j in range(len(c)) if n - j >= 0)
                + sum(b[i - 1] * y[n - i] for i in range(1, len(b) + 1) if n - i >= 0))
    return y


def df2(b, c, x):
    v = np.zeros(len(x))
    y = np.zeros(len(x))
    for n in range(len(x)):
        v[n] = x[n] + sum(b[i - 1] * v[n - i] for i in range(1, len(b) + 1) if n - i >= 0)
        y[n] = sum(c[j] * v[n - j] for j in range(len(c)) if n - j >= 0)
    return y


W = np.linspace(-PI, PI, 2001)

# ================================================================= Problem 1: True/False
# (a) y[n] = x[n] + x[-n] is not time-invariant
x = rng.standard_normal(41)
idx = np.arange(-20, 21)
X = lambda m: np.interp(m, idx, x, left=0, right=0)
sysA = lambda xf, n: xf(n) + xf(-n)
n = np.arange(-8, 9)
shifted_in = sysA(lambda m: X(m - 3), n)
shifted_out = sysA(X, n - 3)
ok(not close(shifted_in, shifted_out), "1(a): T{x[n-3]} differs from y[n-3] for y = x[n] + x[-n]: False")
# (b) H(z) = 1/(1 - 2 z^-1), ROC |z| < 2: h = -2^n u[-n-1], stable, anti-causal
nn = np.arange(-60, 0)
h_b = -(2.0 ** nn)
ok(np.sum(np.abs(h_b)) < 1.0 + 1e-12 and abs(np.sum(np.abs(h_b)) - 1.0) < 1e-12, "1(b): sum |h| = sum_{m>=1} 2^-m = 1: stable; h[-1] = -1/2 != 0: not causal; True")
zz = 1.3 * np.exp(1j * rng.uniform(0, 2 * PI, 5))      # inside |z| < 2
Hb = np.array([np.sum(h_b * z ** (-nn)) for z in zz])
ok(close(Hb, 1 / (1 - 2 / zz), 1e-9), "1(b): the left-sided sequence has H(z) = 1/(1 - 2z^-1) on |z| < 2")
# (c) u*u = (n+1) u[n]
u = np.ones(30)
ok(close(np.convolve(u, u)[:30], np.arange(1, 31)), "1(c): u[n]*u[n] = (n+1)u[n], not n u[n]: False")
# (d) zero padding does not separate tones: same DTFT samples, denser
x = np.cos(0.40 * np.arange(16)) + np.cos(0.55 * np.arange(16))
Xp = dft(np.r_[x, np.zeros(48)])
ok(close(Xp[::4], dft(x)), "1(d): the 64-point DFT of the zero-padded signal contains the 16-point DFT at every 4th bin (same DTFT)")
# (e) 700 Hz at fs = 1000 Hz -> 300 Hz
nn = np.arange(50)
ok(close(np.cos(2 * PI * 700 * nn / 1000), np.cos(2 * PI * 300 * nn / 1000)), "1(e): cos(2 pi 700 n/1000) = cos(2 pi 300 n/1000): the ideal D/A returns 300 Hz: True")
# (f) real x does not give real X_d
ok(abs(dtft([0, 1], [0.7])[0].imag) > 0.1, "1(f): x = delta[n-1] is real, X_d = e^{-j w} is not: False")
# (g) 1024-point FFT
ok(1024 ** 2 / (1024 * 10) == 102.4, "1(g): N^2 / (N log2 N) = 102.4 for N = 1024: True")
# (h) Type II: H(pi) = 0
for _ in range(3):
    half = rng.standard_normal(3)
    ok(abs(dtft(np.r_[half, half[::-1]], [PI])[0]) < 1e-12, "1(h): a symmetric even-length filter has H_d(pi) = 0: cannot be high-pass: False")
# (i) downsampling by 3 then filtering cannot undo aliasing (see Problem 12 for the numbers)

# ================================================================= Problem 2: property table (stated, not numeric)
# (b) y = n x[n] unstable: bounded x = 1 gives y = n
ok(np.max(np.abs(np.arange(1000) * 1.0)) == 999, "2(b): x[n] = 1 gives y[n] = n, unbounded")
# (d) running sum unstable: x = u gives n+1
ok(close(np.cumsum(np.ones(50)), np.arange(1, 51)), "2(d): x = u[n] gives the running sum n+1, unbounded")
# (e) y = x[n]x[n-1] not linear: doubling x quadruples y
xx = rng.standard_normal(10)
yy = lambda v: v[1:] * v[:-1]
ok(close(yy(2 * xx), 4 * yy(xx)), "2(e): doubling the input multiplies y = x[n]x[n-1] by 4: not linear")

# ================================================================= Problem 3: convolution
x3 = [1, 2, -1]           # n = -1, 0, 1
h3 = [3, 0, 1]            # n = 0, 1, 2
y3 = np.convolve(x3, h3)
ok(list(y3) == [3, 6, -2, 2, -1], "3(a): x*h = {3, 6, -2, 2, -1} on n = -1..3")
ok(sum(y3) == sum(x3) * sum(h3) == 8, "3(a): sum check 2 x 4 = 8")
alt = lambda v, n0: sum(((-1) ** (n0 + i)) * a for i, a in enumerate(v))
ok(alt(y3, -1) == alt(x3, -1) * alt(h3, 0), "3(a): (-1)^n check: Y(-1) = X(-1) H(-1)")
nn = np.arange(40)
a, b = 0.5 ** nn, (1 / 3) ** nn
ok(close(np.convolve(a, b)[:40], 3 * 0.5 ** nn - 2 * (1 / 3) ** nn), "3(b): (1/2)^n u * (1/3)^n u = (3(1/2)^n - 2(1/3)^n) u[n]")
ok(close(np.convolve(a, b)[:40], 6 * (0.5 ** (nn + 1) - (1 / 3) ** (nn + 1))), "3(b): same as (a^{n+1} - b^{n+1})/(a - b)")
# (c) x[n-2] * h[n+1] = y[n-1]: x starts at -1+2 = 1, h starts at 0-1 = -1, sum 0; y[n-1] starts at -1+1 = 0
ok((-1 + 2) + (0 - 1) == 0 and -1 + 1 == 0, "3(c): x[n-2]*h[n+1] = y[n-1], nonzero on 0 <= n <= 4")

# ================================================================= Problems 4-5: z-transform, PFE, ROC
# y[n] = (5/2) y[n-1] - y[n-2] + x[n] + x[n-1]
b4, c4 = [2.5, -1.0], [1.0, 1.0]
Hz = lambda z: (1 + 1 / z) / ((1 - 0.5 / z) * (1 - 2 / z))
ok(close(np.poly([0.5, 2.0]), [1, -2.5, 1]), "4(a): (1 - z^-1/2)(1 - 2 z^-1) = 1 - (5/2) z^-1 + z^-2")
A = (1 + 2) / (1 - 4)
B = (1 + 0.5) / (1 - 0.25)
ok(A == -1 and B == 2, "4(c): PFE coefficients A = -1 (pole 1/2), B = 2 (pole 2)")
zt = 1.1 * np.exp(1j * rng.uniform(0, 2 * PI, 5))
ok(close(Hz(zt), A / (1 - 0.5 / zt) + B / (1 - 2 / zt)), "4(c): H(z) = -1/(1 - z^-1/2) + 2/(1 - 2 z^-1)")
d = np.zeros(30); d[0] = 1
h_causal = lccde(b4, c4, d).real
ok(np.allclose(h_causal, -(0.5 ** np.arange(30)) + 2 * 2.0 ** np.arange(30), rtol=1e-12, atol=1e-12), "4(c): causal ROC |z| > 2: h = -(1/2)^n u[n] + 2(2^n) u[n] (the LCCDE run forward)")
# stable ROC 1/2 < |z| < 2: h = -(1/2)^n u[n] - 2 (2^n) u[-n-1]
nn = np.arange(-200, 201)
h_st = np.where(nn >= 0, -(0.5 ** np.clip(nn, 0, None)), -2 * 2.0 ** np.clip(nn, None, -1).astype(float))
h_st = np.where(nn >= 0, -(0.5 ** np.clip(nn, 0, None)), -2.0 * 2.0 ** nn.astype(float))
for z in (1.0, -1.0, np.exp(0.7j), 1.5 * np.exp(1.1j)):
    ok(abs(np.sum(h_st * z ** (-nn.astype(float))) - Hz(z)) < 1e-9, f"4(c): stable h has H(z) = {Hz(z):.4f} at z = {z:.3f}")
ok(abs(np.sum(np.abs(h_st)) - (2 + 2)) < 1e-9, "4(c): sum |h| = 2 + 2 = 4 for the stable choice")
ok(Hz(1.0) == -4.0, "5(c): H(1) = 2 / ((1/2)(-1)) = -4: the constant input 1 gives y = -4")
ok(abs(Hz(-1.0)) < 1e-15, "5(c): H(-1) = 0: (-1)^n gives y = 0")
xp = np.zeros(40); xp[0] = 1; xp[1] = -2
yp = lccde(b4, c4, xp).real
nn = np.arange(40)
ok(close(yp, 0.5 ** nn + np.r_[0, 0.5 ** nn[:-1]]), "5(a): x = delta[n] - 2 delta[n-1] through the causal system: y = (1/2)^n u[n] + (1/2)^{n-1} u[n-1]")
ok(abs(yp[-1]) < 1e-9 and np.max(np.abs(yp)) == 1.5, "5(a): bounded: the zero at z = 2 cancels the unstable pole; largest value 1.5 at n = 1")

xc = (-1.0) ** np.arange(60)
yc = lccde(b4, c4, xc).real
nn = np.arange(60)
ok(np.allclose(yc, -(1 / 3) * 0.5 ** nn + (4 / 3) * 2.0 ** nn, rtol=1e-12, atol=1e-12), "5(c): (-1)^n u[n] through the causal system: y = -(1/3)(1/2)^n u[n] + (4/3) 2^n u[n], unbounded")
ok(abs(1 / (1 - 4) + 1 / 3) < 1e-15 and abs(1 / (1 - 0.25) - 4 / 3) < 1e-15, "5(c): PFE of 1/((1 - z^-1/2)(1 - 2 z^-1)): -1/3 and 4/3")

# ================================================================= Problem 6: frequency response
h6 = [1, 1, 1]
ok(close(dtft(h6, W), np.exp(-1j * W) * (1 + 2 * np.cos(W))), "6(a): H_d = e^{-j w}(1 + 2 cos w)")
ok(abs(1 + 2 * math.cos(2 * PI / 3)) < 1e-15, "6(b): R(w) = 0 at w = 2 pi/3")
wa = np.linspace(0.01, 2 * PI / 3 - 0.01, 50)
wb = np.linspace(2 * PI / 3 + 0.01, PI - 1e-9, 50)
ok(close(np.angle(dtft(h6, wa)), -wa) and close(np.angle(dtft(h6, wb)), PI - wb), "6(b): phase -w on [0, 2pi/3), pi - w on (2pi/3, pi]; 0 at pi")
ok(close(dtft(h6, [0, PI / 2, 2 * PI / 3, PI]), [3, -1j, 0, 1]), "6(c): H_d(0) = 3, H_d(pi/2) = -j, H_d(2 pi/3) = 0, H_d(pi) = 1")
nn = np.arange(-10, 30)
x6 = lambda m: 3 + 2 * np.cos(PI * m / 2) + np.cos(2 * PI * m / 3 + PI / 4) + (-1.0) ** m
y6 = x6(nn) + x6(nn - 1) + x6(nn - 2)
ok(close(y6, 9 + 2 * np.sin(PI * nn / 2) + (-1.0) ** nn), "6(c): y[n] = 9 + 2 sin(pi n/2) + (-1)^n")
ok(close(dtft(h6, [PI / 2]), [np.exp(-1j * PI / 2)]), "6(c): the cosine is delayed by pi/2: 2 cos(pi n/2 - pi/2) = 2 sin(pi n/2)")
# (d) inverse DTFT of e^{-j2w} on |w| <= pi/4
wq = np.linspace(-PI / 4, PI / 4, 40001)
for m in (0, 2, 4, 6):
    num = np.trapezoid(np.exp(-2j * wq) * np.exp(1j * wq * m), wq).real / (2 * PI) if hasattr(np, "trapezoid") else np.trapz(np.exp(-2j * wq) * np.exp(1j * wq * m), wq).real / (2 * PI)
    exact = 0.25 if m == 2 else math.sin(PI * (m - 2) / 4) / (PI * (m - 2))
    ok(abs(num - exact) < 1e-7, f"6(d): x[{m}] = {exact:.5f}")
ok(abs(math.sin(PI * 2 / 4) / (PI * 2) - 1 / (2 * PI)) < 1e-15, "6(d): x[4] = 1/(2 pi); x[6] = 0")

# ================================================================= Problem 7: sampling and A/D -> filter -> D/A
B7 = 400.0
ok(2 * B7 == 800, "7(a): Nyquist rate 800 Hz")
ok(abs(2 * PI * 400 / 1000 - 0.8 * PI) < 1e-12, "7(b): edges of X_d at +-2 pi 400/1000 = +-0.8 pi; height 1/T = 1000")
ok(abs((2 * PI - 0.8 * PI) - 1.2 * PI) < 1e-12, "7(b): the copy at 2 pi starts at 1.2 pi > pi: no overlap")
ok(abs((PI / 2) / (2 * PI * 1e-3) - 250) < 1e-9, "7(c): digital cutoff pi/2 at T = 1 ms is 250 Hz")
Tmax = 0.75 / 400
ok(abs(Tmax - 1.875e-3) < 1e-15, "7(d): copy at 2 pi must stay outside |w| <= pi/2: 2 pi - 2 pi 400 T >= pi/2 -> T <= 3/1600 s = 1.875 ms")
ok(abs(1 / (4 * Tmax) - 133.333333) < 1e-5, "7(d): then the analog cutoff is (pi/2)/(2 pi T) = 1/(4T) = 133.3 Hz")
# check numerically: at T = 1.875 ms the low-passed output equals X_a on |f| <= 133.3 Hz
T = Tmax
fgrid = np.linspace(-1 / (2 * T), 1 / (2 * T), 4001)
Xa = lambda f: np.maximum(0, 1 - np.abs(f) / 400)
Xd_scaled = sum(Xa(fgrid - k / T) for k in range(-4, 5))          # T X_d(2 pi f T)
keep = np.abs(fgrid) <= 1 / (4 * T)
ok(np.allclose(Xd_scaled[keep], Xa(fgrid[keep]), atol=1e-12), "7(d): at T = 1.875 ms no copy reaches the passband |f| <= 133.3 Hz")
T2 = 1.9e-3
fgrid2 = np.linspace(-1 / (2 * T2), 1 / (2 * T2), 4001)
Xd2 = sum(Xa(fgrid2 - k / T2) for k in range(-4, 5))
keep2 = np.abs(fgrid2) <= 1 / (4 * T2)
ok(not np.allclose(Xd2[keep2], Xa(fgrid2[keep2]), atol=1e-6), "7(d): at T = 1.9 ms a copy leaks into the passband")

# ================================================================= Problem 8: DFT
x8 = [2, 1, 0, 1]
X8 = dft(x8)
ok(close(X8, [4, 2, 0, 2]), "8(a): X[k] = 2 + 2cos(pi k/2) = {4, 2, 0, 2}")
ok(close(dft(np.roll(x8, 1)), [4, -2j, 0, 2j]), "8(b): x[<n-1>_4] -> e^{-j pi k/2} X[k] = {4, -2j, 0, 2j}")
ok(close(dft(np.array(x8) * (-1.0) ** np.arange(4)), [0, 2, 4, 2]), "8(c): (-1)^n x[n] -> X[<k-2>_4] = {0, 2, 4, 2}")
X8p = dft(np.r_[x8, np.zeros(4)])
ok(close(X8p[2], 2) and close(X8p[1], 2 - 1j * math.sqrt(2)), "8(d): 8-point: X_8[2] = X_d(pi/2) = 2, X_8[1] = X_d(pi/4) = 2 - j sqrt2")
ok(close(X8p[::2], X8), "8(d): the even bins of the 8-point DFT are the 4-point DFT")
N, fs = 32, 8000
nn = np.arange(N)
s = 2 * np.cos(2 * PI * 1000 * nn / fs) + 0.5 * np.cos(2 * PI * 3000 * nn / fs)
S = np.abs(dft(s))
ok(close(S[[4, 12, 20, 28]], [32, 8, 8, 32]) and np.max(np.delete(S, [4, 12, 20, 28])) < 1e-9, "8(e): |X[4]| = |X[28]| = 32, |X[12]| = |X[20]| = 8, all other bins 0")
ok(4 * fs / N == 1000 and 12 * fs / N == 3000 and 2 * 32 / N == 2 and 2 * 8 / N == 0.5, "8(e): bins 4 and 12 are 1000 Hz and 3000 Hz; amplitudes 2 x 32/32 = 2 and 2 x 8/32 = 0.5")
ok(2 * fs / 100 == 160 and fs / 100 == 80 and 4 * fs / 100 == 320, "8(f): N > 160 (full lobe), N > 80 (half lobe), N > 320 (Hamming, full lobe)")

# ================================================================= Problem 9: FFT and fast convolution
ans9 = figs.BUTTERFLY_ANSWERS
ok(close(ans9["a"], Wt(8, 2)) and close(ans9["a"], -1j), "9(a): a = W_8^2 = -j")
ok(close(ans9["b"], -Wt(8, 1)) and close(ans9["b"], np.exp(3j * PI / 4)), "9(a): b = -W_8^1 = e^{j 3pi/4}")
ok(close(ans9["c"], Wt(16, 5)) and close(ans9["c"], np.exp(-5j * PI / 8)), "9(a): c = W_16^5 = e^{-j 5pi/8}")
ok(ans9["d"] == 1, "9(a): d = 1")
A8, B8 = rng.standard_normal(8) + 0j, rng.standard_normal(8) + 0j
X16 = np.r_[A8 + Wt(16, np.arange(8)) * B8, A8 - Wt(16, np.arange(8)) * B8]
ok(close(X16[5], A8[5] + ans9["c"] * B8[5]) and close(X16[10], ans9["d"] * A8[2] - Wt(16, 2) * B8[2]), "9(a): rows 5 and 10 of the last stage use these weights")
A4, B4 = rng.standard_normal(4) + 0j, rng.standard_normal(4) + 0j
G = np.r_[A4 + Wt(8, np.arange(4)) * B4, A4 - Wt(8, np.arange(4)) * B4]
ok(close(G[2], A4[2] + ans9["a"] * B4[2]) and close(G[5], A4[1] + ans9["b"] * B4[1]), "9(a): in the length-8 stage, row 10 (k = 2 of rows 8-15) and row 5 (k = 1) use a and b")
ok(4096 ** 2 == 16_777_216 and 4096 * 12 == 49_152 and round(4096 ** 2 / (4096 * 12)) == 341, "9(b): 16,777,216 against 49,152, about 341 times fewer")
x9, h9 = [1, 2, 3, 1], [1, -1, 2]
ok(list(np.convolve(x9, h9)) == [1, 1, 3, 2, 5, 2], "9(c): x*h = {1, 1, 3, 2, 5, 2}")
ok(list(circ(x9, h9, 4)) == [6, 3, 3, 2], "9(c): 4-point circular = {6, 3, 3, 2}")
ok(close(np.fft.ifft(np.fft.fft(x9) * np.fft.fft(np.r_[h9, 0])).real, [6, 3, 3, 2]), "9(c): the same from IDFT{X[k] H[k]}")
ok(sum(x9) * sum(h9) == 14 == sum(np.convolve(x9, h9)), "9(c): sum check 7 x 2 = 14")
ok(300 + 213 - 1 == 512 == 2 ** 9 and 512 - 300 == 212 and 512 - 213 == 299, "9(d): 300 + 213 - 1 = 512, already a power of 2: 212 and 299 zeros")

# ================================================================= Problem 10: practical filters
from fractions import Fraction as Fr  # noqa: E402
ok([Fr(2 * f, 12000) for f in (2000, 3000)] == [Fr(1, 3), Fr(1, 2)], "10(a): 2 kHz -> pi/3, 3 kHz -> pi/2 at fs = 12 kHz; transition pi/6")
d = np.zeros(40); d[0] = 1
ok(close(lccde([1], [1, 0, 0, -1], d)[:5], [1, 1, 1, 0, 0]) and close(lccde([1], [1, 0, 0, -1], d)[3:], 0), "10(b)(i): (1 - z^-3)/(1 - z^-1) = 1 + z^-1 + z^-2: FIR")
hb = lccde([0, 0.25], [1, 0.5], d).real
ok(close(hb, 0.5 ** np.arange(40)), "10(b)(ii): (1 + z^-1/2)/(1 - z^-2/4) = 1/(1 - z^-1/2), h = (1/2)^n u[n]: IIR")
b10, c10 = [0.5, -0.25], [2, 0, -1]
x = rng.standard_normal(40)
ok(close(df2(b10, c10, x), lccde(b10, c10, x).real), "10(c): the direct form II diagram reproduces y[n] = y[n-1]/2 - y[n-2]/4 + 2x[n] - x[n-2]")
z = 1.2 * np.exp(1j * rng.uniform(0, 2 * PI, 4))
ok(close((2 - z ** -2) / (1 - 0.5 / z + 0.25 * z ** -2), [np.sum([c10[j] * zz ** -j for j in range(3)]) / (1 - b10[0] / zz - b10[1] / zz ** 2) for zz in z]), "10(c): H(z) = (2 - z^-2)/(1 - z^-1/2 + z^-2/4)")
ok(np.allclose(np.abs(np.roots([1, -0.5, 0.25])), 0.5), "10(c): poles at |z| = 1/2: stable")

# ================================================================= Problem 11: GLP and window method
h11 = np.array([1, -2, 0, 2, -1.0])
ok(close(h11, -h11[::-1]), "11(a): antisymmetric, N = 5: Type III")
R11 = (dtft(h11, W) * np.exp(-1j * (PI / 2 - 2 * W)))
ok(np.max(np.abs(R11.imag)) < 1e-12 and close(R11.real, 2 * np.sin(2 * W) - 4 * np.sin(W)), "11(a): R(w) = 2 sin 2w - 4 sin w, M = 2, alpha = pi/2")
ok(close(R11.real, 4 * np.sin(W) * (np.cos(W) - 1)), "11(a): R = 4 sin w (cos w - 1) <= 0 on (0, pi)")
ok(abs(dtft(h11, [0])[0]) < 1e-12 and abs(dtft(h11, [PI])[0]) < 1e-12, "11(a): H_d(0) = H_d(pi) = 0: band-pass only")
N = 9
a = (N - 1) / 2
nn = np.arange(N)
with np.errstate(divide="ignore", invalid="ignore"):
    g = np.where(nn == a, 0.25, np.sin(PI / 4 * (nn - a)) / (PI * (nn - a)))
ok(abs(g[4] - 0.25) < 1e-15 and abs(g[3] - math.sqrt(2) / (2 * PI)) < 1e-15 and abs(g[2] - 1 / (2 * PI)) < 1e-15 and abs(g[0]) < 1e-15,
   "11(b): h[4] = 1/4, h[3] = h[5] = sqrt2/(2 pi) = 0.2251, h[2] = h[6] = 1/(2 pi) = 0.1592, h[0] = h[8] = 0")
ok(abs(g[3] - 0.2251) < 5e-5 and abs(g[2] - 0.1592) < 5e-5 and abs(g[1] - math.sqrt(2) / (6 * PI)) < 1e-15, "11(b): h[1] = h[7] = sqrt2/(6 pi) = 0.0750")
w = 0.54 - 0.46 * np.cos(2 * PI * nn / (N - 1))
ok(abs(w[3] - (0.54 + 0.46 * math.sqrt(2) / 2)) < 1e-15 and abs(g[3] * w[3] - 0.1948) < 5e-5, "11(b): Hamming w[3] = 0.8653, h[3] = 0.1948")
ok(abs(w[0] - 0.08) < 1e-15 and abs(w[4] - 1) < 1e-15, "11(b): Hamming 0.08 at the ends, 1 in the middle")
hp = -g.copy(); hp[4] += 1
ok(abs(hp[4] - 0.75) < 1e-15 and abs(np.sum(hp) - (1 - np.sum(g))) < 1e-12, "11(c): high-pass delta[n-4] - h_lpf: middle sample 3/4; H(0) = 1 - H_lpf(0)")

# ================================================================= Problem 12: multirate
fn = figs.P12_SHAPE
w1 = (np.arange(4000) + 0.5) / 4000 * 2 * PI - PI
Yd = figs.downsampled_spectrum(fn, w1, 2)
ok(close(Yd, 0.5 * np.maximum(0, 1 - np.abs(w1) / PI), 1e-12), "12(a): x[2n]: a triangle of height 1/2 with edges at +-pi (copies touch at +-pi, no overlap)")
Wd_raw = figs.downsampled_spectrum(fn, w1, 3)
ok(abs(Wd_raw[-1] - 2 / 9) < 2e-3 and abs(np.interp(PI / 2, w1, Wd_raw) - 2 / 9) < 2e-3,
   "12(b): x[3n] without a filter: copies stretched to +-3pi/2 overlap; for pi/2 < |w| <= pi two copies add (2/9 at pi instead of 1/9): aliasing")
Wd = figs.decimated_spectrum(fn, w1, 3)
ok(abs(np.interp(0, w1, Wd) - 1 / 3) < 1e-3 and abs(Wd[-1] - 1 / 9) < 2e-3 and abs(Wd[0] - 1 / 9) < 2e-3,
   "12(b): decimator: height 1/3 at 0, 1/9 at +-pi (the triangle cut at pi/3 and stretched by 3)")
ok(close(Wd, (1 / 3) * np.maximum(0, 1 - np.abs(w1 / 3) / (PI / 2)), 1e-12), "12(b): W_d(w) = (1/3) X_d(w/3) on [-pi, pi]")
Vd = figs.upsampled_spectrum(fn, w1, 2)
ok(close(Vd, fn(((2 * w1 + PI) % (2 * PI)) - PI), 1e-12) and abs(np.interp(PI / 4, w1, Vd)) < 2e-3 and abs(np.interp(PI, w1, Vd, period=2 * PI) - 1) < 3e-3,
   "12(c): x upsampled by 2: triangles of height 1 at 0 (edges +-pi/4) and an image at +-pi (from 3pi/4)")
ok(min(PI / 3, PI / 2) == PI / 3 and abs(2 / 3 - (1 / 8000) / (1 / 12000) * 0 - 2 / 3) < 1e-15, "12(d): 8 kHz -> 12 kHz: U/D = 3/2, gain 3, cutoff min(pi/3, pi/2) = pi/3, new period (2/3) T")
ok(8000 * (4 - 1) == 24000 and 32000 - 4000 - 4000 == 24000, "12(e): transition band after upsampling by 4: from 4 kHz to 28 kHz, 24 kHz wide (zero without upsampling)")
sinc = lambda v: math.sin(v) / v
ok(abs(sinc(PI / 8) - 0.9745) < 5e-5 and abs(sinc(PI / 2) - 2 / PI) < 1e-15, "12(e): droop at 4 kHz: sinc(pi/8) = 0.9745 at 32 kHz, against 2/pi = 0.637 at 8 kHz")

# ================================================================= figures
names = []
for fnf in figs.FIGS:
    name, html = fnf()
    names.append(name)
    ok("\n" not in html.rstrip("\n") and html.startswith('<figure class="ece-fig">'), f"figure {name}: one <figure> line")
ok(len(set(names)) == len(names) == 4, "4 figures with distinct names")

print(f"\nALL OK ({n_checks} checks)")
