#!/usr/bin/env python3
"""Recomputes every number on content/exams/quiz-3.md (Quiz 3 review: Lectures 25-29, HW10-HW12):
the formula sheet, the worked answers to HW11 and HW12 (this site's: no official key was in the
course folder on Dec 1, 2026), the practice quiz and the True/False list. Needs numpy only.

    python3 -B tools/verify_quiz3.py        # prints each check, ends with ALL OK
"""
import math
import os
import sys
from fractions import Fraction as Fr

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figs_quiz3 as figs  # noqa: E402

PI = math.pi
n_checks = 0
rng = np.random.default_rng(31003)


def ok(cond, what):
    global n_checks
    n_checks += 1
    print(("ok   " if cond else "FAIL ") + what)
    if not cond:
        sys.exit(1)


def close(a, b, tol=1e-9):
    return np.allclose(a, b, atol=tol, rtol=0)


def E(a):
    return np.exp(1j * np.asarray(a))


def Wt(N, k):
    """Twiddle factor W_N^k."""
    return np.exp(-2j * PI * k / N)


def dft(x):
    x = np.asarray(x, dtype=complex)
    N = len(x)
    n = np.arange(N)
    return np.array([np.sum(x * np.exp(-2j * PI * k * n / N)) for k in range(N)])


def idft(X):
    X = np.asarray(X, dtype=complex)
    N = len(X)
    k = np.arange(N)
    return np.array([np.sum(X * np.exp(2j * PI * k * n / N)) for n in range(N)]) / N


def Hd(h, w):
    """Frequency response of the causal FIR filter h[0..N-1] at the frequencies w."""
    h = np.asarray(h, dtype=float)
    w = np.atleast_1d(np.asarray(w, dtype=float))
    return (h[None, :] * np.exp(-1j * w[:, None] * np.arange(len(h))[None, :])).sum(axis=1)


def lccde(b, c, x):
    """y[n] = sum_i b[i-1] y[n-i] + sum_j c[j] x[n-j], at rest."""
    y = np.zeros(len(x))
    for n in range(len(x)):
        y[n] = (sum(c[j] * x[n - j] for j in range(len(c)) if n - j >= 0)
                + sum(b[i - 1] * y[n - i] for i in range(1, len(b) + 1) if n - i >= 0))
    return y


def df2(b, c, x):
    """Direct form II: v[n] = x[n] + sum b_i v[n-i]; y[n] = sum c_j v[n-j]."""
    v = np.zeros(len(x))
    y = np.zeros(len(x))
    for n in range(len(x)):
        v[n] = x[n] + sum(b[i - 1] * v[n - i] for i in range(1, len(b) + 1) if n - i >= 0)
        y[n] = sum(c[j] * v[n - j] for j in range(len(c)) if n - j >= 0)
    return y


def df1(b, c, x):
    """Direct form I: v[n] = sum c_j x[n-j]; y[n] = v[n] + sum b_i y[n-i]."""
    v = np.array([sum(c[j] * x[n - j] for j in range(len(c)) if n - j >= 0) for n in range(len(x))])
    y = np.zeros(len(x))
    for n in range(len(x)):
        y[n] = v[n] + sum(b[i - 1] * y[n - i] for i in range(1, len(b) + 1) if n - i >= 0)
    return y


def glp_kind(h):
    h = np.asarray(h, dtype=float)
    if close(h, h[::-1]):
        return "sym"
    if close(h, -h[::-1]):
        return "anti"
    return None


def amplitude(h, w):
    """Real R(w) with H_d = R e^{j(alpha - M w)}, alpha = 0 (symmetric) or pi/2 (antisymmetric)."""
    kind = glp_kind(h)
    assert kind
    M = (len(h) - 1) / 2
    alpha = 0.0 if kind == "sym" else PI / 2
    R = Hd(h, w) * np.exp(-1j * (alpha - M * np.atleast_1d(w)))
    assert np.max(np.abs(R.imag)) < 1e-9
    return R.real


def sign_changes(h, lo=1e-6, hi=PI - 1e-6, n=200001):
    w = np.linspace(lo, hi, n)
    R = amplitude(h, w)
    idx = np.where(np.sign(R[:-1]) * np.sign(R[1:]) < 0)[0]
    return [0.5 * (w[i] + w[i + 1]) for i in idx]


def circ(x, h, N):
    y = np.convolve(x, h)
    out = np.zeros(N)
    for i, v in enumerate(y):
        out[i % N] += v
    return out


W = np.linspace(-PI, PI, 1201)

# ================================================================= formula sheet: FFT
ok(close(Wt(4, 1), -1j) and close(Wt(8, 2), -1j) and close(Wt(16, 4), -1j), "W_4^1 = W_8^2 = W_16^4 = -j")
ok(all(close(Wt(N, k + N // 2), -Wt(N, k)) for N in (4, 8, 16, 32) for k in range(N // 2)), "W_N^{k+N/2} = -W_N^k")
ok(all(close(Wt(N, 2 * k), Wt(N // 2, k)) for N in (4, 8, 16) for k in range(N)), "W_N^{2k} = W_{N/2}^k")
for N in (4, 8, 16, 32):
    x = rng.standard_normal(N) + 1j * rng.standard_normal(N)
    A, B, X = dft(x[0::2]), dft(x[1::2]), dft(x)
    k = np.arange(N // 2)
    ok(close(X[:N // 2], A + Wt(N, k) * B) and close(X[N // 2:], A - Wt(N, k) * B), f"merging equations, N = {N}")
ok([int(format(i, "03b")[::-1], 2) for i in range(8)] == [0, 4, 2, 6, 1, 5, 3, 7], "input order for N = 8: 0 4 2 6 1 5 3 7 (bit-reversed)")
ok(64 * 64 == 4096 and 64 * 6 == 384 and 1024 * 10 == 10240 and 16 * 4 == 64, "N^2 and N log2 N for N = 64, 1024, 16")

# ================================================================= formula sheet: convolution
x, h = rng.integers(-3, 4, 9), rng.integers(-3, 4, 5)
y = np.convolve(x, h)
ok(len(y) == 9 + 5 - 1, "length of x*h is N + L - 1")
for M in (13, 16):
    xz, hz = np.r_[x, np.zeros(M - 9)], np.r_[h, np.zeros(M - 5)]
    ok(close(idft(dft(xz) * dft(hz)).real[:13], y) , f"pad both to {M} >= N+L-1: IDFT of the product is x*h")
ok(not close(idft(dft(np.r_[x, np.zeros(3)]) * dft(np.r_[h, np.zeros(7)])).real, y[:12]) and close(idft(dft(np.r_[x, np.zeros(3)]) * dft(np.r_[h, np.zeros(7)])).real, circ(x, h, 12)), "pad to 12 < 13: the result is the 12-point circular convolution (index 12 wraps onto 0)")
p, q, M = 4, 8, 13
xf, hf = np.r_[np.zeros(p), x], np.r_[np.zeros(q), h]
r = idft(dft(xf) * dft(hf)).real
ok(close(r, np.roll(y, p + q)), "zeros in front: the result is x*h rotated right by the total number of leading zeros, mod M")

# ================================================================= HW10 (answers of the official key, for the summary line)
ok(close(-Wt(16, 0), -1) and close(Wt(16, 6), E(-3 * PI / 4)) and close(Wt(8, 2), -1j), "HW10 #1: a = -1, b = e^{-j3pi/4}, c = -j")
ok(list(np.convolve([1, 2, 3, 4, 5], [1, 1])) == [1, 3, 5, 7, 9, 5] and list(circ([1, 2, 3, 4, 5], [1, 1], 5)) == [6, 3, 5, 7, 9], "HW10 #2: {1,3,5,7,9,5}, {6,3,5,7,9}, N = 6")
ok(47 + 33 - 1 == 79 and 79 - 47 == 32 and 79 - 33 == 46 and 128 - 47 == 81 and 128 - 33 == 95, "HW10 #3: 32 and 46 zeros; 81 and 95 for radix 2")

# ================================================================= HW11
f2w = lambda f, fs: Fr(2 * f, fs)                     # omega / pi
ok([f2w(4000, 24000), f2w(8000, 24000)] == [Fr(1, 3), Fr(2, 3)], "HW11 #1(a): 4 kHz -> pi/3, 8 kHz -> 2pi/3 at 24 kHz")
ok(Fr(2, 3) - Fr(1, 3) == Fr(1, 3), "HW11 #1(a): transition bandwidth pi/3")
ok([f2w(f, 2000) for f in (50, 200, 300, 500, 600, 800)] == [Fr(1, 20), Fr(1, 5), Fr(3, 10), Fr(1, 2), Fr(3, 5), Fr(4, 5)],
   "HW11 #1(b): pi/20, pi/5, 3pi/10, pi/2, 3pi/5, 4pi/5 at 2 kHz")
ok(Fr(3, 10) - Fr(1, 5) == Fr(1, 10) and Fr(3, 5) - Fr(1, 2) == Fr(1, 10), "HW11 #1(b): both transition bands are pi/10 wide")
# #2: impulse responses
d = np.zeros(40); d[0] = 1
hb = lccde([0.5], [1, 0.5], d)
ok(close(hb[:4], [1, 1, 0.5, 0.25]) and abs(hb[30]) > 0, "HW11 #2(b): h = {1, 1, 1/2, 1/4, ...} never ends (pole at 1/2): IIR")
ok(close(np.roots([1, -0.5]), [0.5]) and close(np.roots([1, 0.5]), [-0.5]), "HW11 #2(b): pole 1/2, zero -1/2, no cancellation")
pc = np.poly([1 / 3, 1j])
ok(close(sorted(np.abs(np.roots(pc))), [1 / 3, 1]), "HW11 #2(c): poles at 1/3 and j")
hd_ = lccde([0.6], [0, 0, 0, 5, -3], d)
ok(close(hd_[:8], [0, 0, 0, 5, 0, 0, 0, 0]) and close(hd_[8:], 0), "HW11 #2(d): the zero at 3/5 cancels the pole; h = 5 delta[n-3]: FIR")
ok(close(np.polymul([5], [1, -0.6]), [5, -3]), "HW11 #2(d): 5z^-3 - 3z^-4 = 5z^-3 (1 - (3/5) z^-1)")
# #3
b3, c3 = [0.25, -1], [1, 0, -4]
x = rng.standard_normal(40)
ok(close(lccde(b3, c3, x), df1(b3, c3, x)) and close(lccde(b3, c3, x), df2(b3, c3, x)), "HW11 #3: direct form I and II reproduce the LCCDE")
zz = E(rng.uniform(0, 2 * PI, 6)) * 1.3
Hz = lambda z, b, c: sum(cj * z ** (-j) for j, cj in enumerate(c)) / (1 - sum(bi * z ** (-(i + 1)) for i, bi in enumerate(b)))
ok(close(Hz(zz, b3, c3), (1 - 4 * zz ** -2) / (1 - 0.25 * zz ** -1 + zz ** -2)), "HW11 #3(a): H(z) = (1 - 4z^-2)/(1 - z^-1/4 + z^-2)")
ok(2 + 2 == 4 and max(2, 2) == 2, "HW11 #3: direct form I 4 delays, direct form II 2 delays")
# #4
b4, c4 = [0.5, 1, -3], [1.5, -1, 1 / 3, 1]
ok(np.allclose(df2(b4, c4, x), lccde(b4, c4, x), rtol=1e-9, atol=1e-9), "HW11 #4: the diagram's two equations give y[n] = y[n-1]/2 + y[n-2] - 3y[n-3] + 3x[n]/2 - x[n-1] + x[n-2]/3 + x[n-3]")
ok(close(Hz(zz, b4, c4), (1.5 - zz ** -1 + zz ** -2 / 3 + zz ** -3) / (1 - 0.5 * zz ** -1 - zz ** -2 + 3 * zz ** -3)), "HW11 #4(a): H(z)")
ok(close(np.polymul([1, 1.5], [1, -2, 2]), [1, -0.5, -1, 3]) and close(sorted(np.abs(np.roots([1, -0.5, -1, 3]))), [math.sqrt(2), math.sqrt(2), 1.5]),
   "HW11 #4 (not asked): z^3 - z^2/2 - z + 3 = (z + 3/2)(z^2 - 2z + 2): poles at -3/2 and 1 +- j, all outside the unit circle")

# ================================================================= HW12 #1
hw12 = {"a": [2, 1, 2], "b": [1, 2, 3], "c": [-1, 3, 1], "d": [1, 1, 1, -1, -1], "e": [1, 0, -1], "f": [2, 1, 1, 2]}
ok([glp_kind(hw12[k]) for k in "abcdef"] == ["sym", None, None, None, "anti", "sym"], "HW12 #1: (a), (f) symmetric; (e) antisymmetric; (b), (c), (d) neither")
ok(close(amplitude(hw12["a"], W), 1 + 4 * np.cos(W)), "HW12 #1(a): R = 1 + 4 cos w, M = 1, alpha = 0")
sc = sign_changes(hw12["a"])
ok(len(sc) == 1 and abs(sc[0] - math.acos(-0.25)) < 1e-4 and abs(sc[0] / PI - 0.580) < 1e-3, "HW12 #1(a): R changes sign at cos w = -1/4, w = 0.580 pi: GLP, not linear phase")
ok(close(amplitude(hw12["e"], W), 2 * np.sin(W)), "HW12 #1(e): R = 2 sin w, M = 1, alpha = pi/2")
ok(close(amplitude(hw12["f"], W), 4 * np.cos(1.5 * W) + 2 * np.cos(0.5 * W)), "HW12 #1(f): R = 4 cos(3w/2) + 2 cos(w/2), M = 3/2, alpha = 0")
c_ = np.cos(W / 2)
ok(close(amplitude(hw12["f"], W), 2 * c_ * (8 * c_ ** 2 - 5)), "HW12 #1(f): R = 2c(8c^2 - 5), c = cos(w/2)")
sc = sign_changes(hw12["f"])
ok(len(sc) == 1 and abs(sc[0] - 2 * math.acos(math.sqrt(5 / 8))) < 1e-4 and abs(sc[0] / PI - 0.420) < 1e-3, "HW12 #1(f): sign change at w = 2 acos(sqrt(5/8)) = 0.420 pi: GLP, not linear phase")
for k in "bcd":
    hh = np.array(hw12[k], float)
    w0 = np.linspace(0.1, 3.0, 2000)
    ph = np.unwrap(np.angle(Hd(hh, w0)))
    gd = -np.gradient(ph, w0)
    ok(np.ptp(gd) > 0.2, f"HW12 #1({k}): the group delay is not constant (varies by {np.ptp(gd):.2f} samples): not GLP")

# ================================================================= HW12 #2 (the phase plot)
h2 = figs.hw12_filter()
ok(len(h2) == 7 and glp_kind(h2) == "sym", "HW12 #2: the example filter behind the redrawn plot is symmetric with N = 7 (Type I)")
sc = sign_changes(h2)
ok(len(sc) == 2 and abs(sc[0] - PI / 2) < 1e-4 and abs(sc[1] - 5 * PI / 6) < 1e-4, "HW12 #2: its amplitude changes sign at pi/2 and 5pi/6 only")
R2 = lambda w: amplitude(h2, np.array([w]))[0]
ok(R2(0.3) > 0 and R2(2.0) < 0 and R2(3.0) > 0, "HW12 #2: R > 0 on [0, pi/2), < 0 on (pi/2, 5pi/6), > 0 on (5pi/6, pi]")
wrapv = lambda a: (a + PI) % (2 * PI) - PI
for w0, val in ((0.5, -1.5), (PI / 3 + 0.2, PI - 0.6), (PI / 2 + 0.2, -PI / 2 - 0.6), (2 * PI / 3 + 0.2, PI - 0.6), (5 * PI / 6 + 0.2, -PI / 2 - 0.6)):
    ok(abs(wrapv(np.angle(Hd(h2, w0))[0] - val)) < 1e-9, f"HW12 #2: phase at w = {w0:.3f} is {val:.3f}, as read off the plot")
ok(abs(Hd(h2, PI / 2)[0]) < 1e-12, "HW12 #2(d): H_d(pi/2) = 0")
ok(2 * 3 + 1 == 7, "HW12 #2(b): slope -3 -> M = 3 -> N = 7")
ok(abs(abs(Hd(h2, 0)[0]) / abs(Hd(h2, PI)[0]) - 41.8) < 0.05 and abs(Hd(h2, PI / 3)[0]) > 1.27 * abs(Hd(h2, PI)[0]),
   "HW12 #2(c): the example filter is low-pass, |H(0)| = 41.8 |H(pi)|")
# going further on (c): R = c x (x + sqrt(3)/2)(x - r), x = cos w, with |r| >= 1 (no third sign change inside (0, pi))
rt = math.sqrt(3) / 2
worst = min(abs(0.5 * (0.5 + rt) * (0.5 - r)) / abs((-1) * (-1 + rt) * (-1 - r))
            for r in list(np.linspace(1, 60, 20001)) + list(np.linspace(-60, -1.0001, 20001)))
ok(abs(worst - 0.5 * (0.5 + rt) * 0.5 / (2 * (1 - rt))) < 1e-9 and 1.27 < worst < 1.28,
   f"HW12 #2(c), further: for every length-7 filter with this phase plot, |H(pi/3)| >= {worst:.3f} |H(pi)|")
for r in (1.0, 1.5, -2.0, -7.0):
    cc = -1.0 if r >= 1 else 1.0
    xs = np.cos(np.linspace(1e-3, PI - 1e-3, 5001))
    Rr = cc * xs * (xs + rt) * (xs - r)
    idx = np.where(np.sign(Rr[:-1]) * np.sign(Rr[1:]) < 0)[0]
    ok(len(idx) == 2 and Rr[10] > 0, f"HW12 #2(c), further: r = {r}: R > 0 near 0 and exactly two sign changes in (0, pi)")
# a symmetric odd-length filter can be low-pass or high-pass
ok(abs(Hd([1, 2, 1], 0)[0]) == 4 and abs(Hd([1, 2, 1], PI)[0]) < 1e-12 and abs(Hd([1, -2, 1], 0)[0]) < 1e-12 and abs(Hd([1, -2, 1], PI)[0]) == 4,
   "Type I can be low-pass ({1,2,1}) or high-pass ({1,-2,1}): no forced zero")

# ================================================================= HW12 #3: the four R formulas
def R_formula(h, w):
    N = len(h)
    M = (N - 1) / 2
    kind = glp_kind(h)
    if kind == "sym" and N % 2 == 0:
        return 2 * sum(h[n] * np.cos(w * (M - n)) for n in range(N // 2))
    if kind == "sym":
        return h[(N - 1) // 2] + 2 * sum(h[n] * np.cos(w * (M - n)) for n in range((N - 1) // 2))
    if N % 2 == 0:
        return 2 * sum(h[n] * np.sin(w * (M - n)) for n in range(N // 2))
    return 2 * sum(h[n] * np.sin(w * (M - n)) for n in range((N - 1) // 2))


for N in (4, 5, 6, 7):
    half = rng.standard_normal(N // 2)
    sym = np.r_[half, rng.standard_normal(1) if N % 2 else [], half[::-1]]
    anti = np.r_[half, [0.0] if N % 2 else [], -half[::-1]]
    ok(close(amplitude(sym, W), R_formula(sym, W)) and close(amplitude(anti, W), R_formula(anti, W)),
       f"HW12 #3: R(w) formulas for symmetric and antisymmetric h, N = {N}")

# ================================================================= HW12 #4 and #5
def lpf_g(N, wc):
    a = (N - 1) / 2
    n = np.arange(N)
    with np.errstate(divide="ignore", invalid="ignore"):
        g = np.where(np.isclose(n, a), wc / PI, np.sin(wc * (n - a)) / (PI * (n - a)))
    return g


def hamming(N):
    return 0.54 - 0.46 * np.cos(2 * PI * np.arange(N) / (N - 1))


for N in (8, 9, 21):
    g = lpf_g(N, PI / 3)
    hr, hh = g, g * hamming(N)
    ok(close(hr, hr[::-1]) and close(hh, hh[::-1]), f"HW12 #4, N = {N}: both designs are symmetric (GLP)")
    # g is the inverse DTFT of the ideal response with linear phase e^{-j a w} on |w| <= pi/3
    ww = np.linspace(-PI / 3, PI / 3, 20001)
    a = (N - 1) / 2
    num = np.array([np.sum(np.exp(-1j * a * ww) * np.exp(1j * ww * n)) * (ww[1] - ww[0]) / (2 * PI) for n in range(N)])
    ok(np.max(np.abs(num.real - g)) < 2e-4, f"HW12 #4, N = {N}: sin(pi(n-a)/3)/(pi(n-a)) is the inverse DTFT of the delayed ideal low-pass")
ok(abs(lpf_g(9, PI / 3)[4] - 1 / 3) < 1e-12, "HW12 #4: the centre value is omega_c/pi = 1/3 when N is odd")
ok(abs(hamming(21)[0] - 0.08) < 1e-12 and abs(hamming(21)[10] - 1) < 1e-12, "Hamming window: 0.08 at the ends, 1 in the middle")
# #5: the truncation minimises the mean-square error
N = 11
a = (N - 1) / 2
n_all = np.arange(-400, 401)
with np.errstate(divide="ignore", invalid="ignore"):
    h_ideal = np.where(np.isclose(n_all, a), 1 / 3, np.sin(PI / 3 * (n_all - a)) / (PI * (n_all - a)))
inside = (n_all >= 0) & (n_all <= N - 1)
base = np.sum(h_ideal[~inside] ** 2)
best = h_ideal[inside]
for trial in range(4):
    other = best + 0.05 * rng.standard_normal(N)
    ok(np.sum((best - other) ** 2) + base > base, "HW12 #5: any other choice of the N samples adds its own squared difference to the error")
ww = np.linspace(-PI, PI, 4001)
Hi = (h_ideal[None, :] * np.exp(-1j * ww[:, None] * n_all[None, :])).sum(axis=1)
Hh = Hd(best, ww)
mse_f = np.trapezoid(np.abs(Hi - Hh) ** 2, ww) / (2 * PI) if hasattr(np, "trapezoid") else np.trapz(np.abs(Hi - Hh) ** 2, ww) / (2 * PI)
ok(abs(mse_f - base) < 1e-6, "HW12 #5(a): Parseval, the frequency-domain mean-square error equals the sum of squared differences in time")

# ================================================================= practice quiz
# 1
ok(close(Wt(8, 2), -1j) and close(Wt(8, 6), 1j) and close(Wt(16, 12), 1j) and close(Wt(8, 5) + Wt(8, 1), 0), "P1(a): W_8^2 = -j, W_8^6 = j, W_16^12 = j, W_8^5 + W_8^1 = 0")
ok(64 ** 2 == 4096 and 64 * 6 == 384 and 64 // 2 == 32, "P1(b): 4096 against 384; 6 stages of 32 butterflies")
ok(close([Wt(8, k) for k in range(4)], [1, E(-PI / 4), -1j, E(-3 * PI / 4)]), "P1(c): W_8^0..W_8^3 = 1, e^{-j pi/4}, -j, e^{-j 3pi/4}")
# 2
x = np.array([1, 2, 0, -1])
A, B = dft(x[0::2]), dft(x[1::2])
ok(close(A, [1, 1]) and close(B, [1, 3]), "P2: A = {1, 1}, B = {1, 3}")
ok(close(dft(x), [2, 1 - 3j, 0, 1 + 3j]), "P2: X = {2, 1-3j, 0, 1+3j}")
ok(close(A[0] + B[0], 2) and close(A[1] - 1j * B[1], 1 - 3j) and close(A[0] - B[0], 0) and close(A[1] + 1j * B[1], 1 + 3j), "P2: the four merging steps")
# 3: branch weights in the practice diagram
ans3 = figs.BUTTERFLY_ANSWERS
ok(close(ans3["a"], Wt(8, 1)) and close(ans3["a"], (1 - 1j) / math.sqrt(2)), "P3 a: W_8^1 = e^{-j pi/4} = (1-j)/sqrt2")
ok(close(ans3["b"], -Wt(16, 3)) and close(ans3["b"], E(5 * PI / 8)), "P3 b: -W_16^3 = e^{j 5pi/8}")
ok(ans3["c"] == 1, "P3 c: 1")
ok(close(ans3["d"], -Wt(8, 2)) and close(ans3["d"], 1j), "P3 d: -W_8^2 = j")
ok(close(ans3["e"], Wt(16, 7)) and close(ans3["e"], E(-7 * PI / 8)), "P3 e: W_16^7 = e^{-j 7pi/8}")
# the weights really are the entries of one FFT stage: check against the merging equations with random inputs
A8, B8 = rng.standard_normal(8) + 0j, rng.standard_normal(8) + 0j
X16 = np.r_[A8 + Wt(16, np.arange(8)) * B8, A8 - Wt(16, np.arange(8)) * B8]
ok(close(X16[11], 1 * A8[3] + ans3["b"] * B8[3]) and close(X16[15], ans3["c"] * A8[7] - Wt(16, 7) * B8[7]) and close(X16[7], A8[7] + ans3["e"] * B8[7]),
   "P3: rows 11, 15 and 7 of the last stage use exactly these weights")
A4, B4 = rng.standard_normal(4) + 0j, rng.standard_normal(4) + 0j     # one length-8 group: its rows 0-3 (A), 4-7 (B)
G = np.r_[A4 + Wt(8, np.arange(4)) * B4, A4 - Wt(8, np.arange(4)) * B4]
ok(close(G[1], A4[1] + ans3["a"] * B4[1]) and close(G[6], A4[2] + ans3["d"] * B4[2]), "P3: row 9 (k = 1 of rows 8-15) uses W_8^1 from row 13; row 6 uses -W_8^2 from row 6")
# 4
x, h = [2, -1, 3, 1], [1, 2, 1]
ok(list(np.convolve(x, h)) == [2, 3, 3, 6, 5, 1], "P4(a): x*h = {2, 3, 3, 6, 5, 1}")
ok(list(circ(x, h, 4)) == [7, 4, 3, 6], "P4(b): 4-point circular = {7, 4, 3, 6}")
ok(close(idft(dft(x) * dft(np.r_[h, 0])).real, [7, 4, 3, 6]), "P4(b): the same from IDFT{X[k]H[k]} with N = 4")
ok(list(circ(x, h, 5)) == [3, 3, 3, 6, 5] and list(circ(x, h, 6)) == [2, 3, 3, 6, 5, 1], "P4(c), (d): N = 6 is the smallest; 5-point = {3, 3, 3, 6, 5}")
ok(sum(x) * sum(h) == 20 == sum(np.convolve(x, h)) == sum(circ(x, h, 4)), "P4: the sum check, 5 x 4 = 20")
# 5
ok(100 + 30 - 1 == 129 and 129 - 100 == 29 and 129 - 30 == 99 and 256 - 100 == 156 and 256 - 30 == 226 and 2 ** 7 < 129 <= 2 ** 8, "P5(a), (b): 29 and 99 zeros; 156 and 226 for radix 2")
xx, hh = rng.standard_normal(100), rng.standard_normal(30)
yy = np.convolve(xx, hh)
yc = circ(xx, hh, 128)
ok(close(yc[1:], yy[1:128]) and close(yc[0], yy[0] + yy[128]), "P5(c): padded to 128 only, sample 0 alone is wrong: it is y[0] + y[128]")
# 6
ok([f2w(f, 8000) for f in (200, 1000, 1500, 3000)] == [Fr(1, 20), Fr(1, 4), Fr(3, 8), Fr(3, 4)], "P6(a): pi/20, pi/4, 3pi/8, 3pi/4 at 8 kHz")
ok(Fr(1, 4) - Fr(1, 20) == Fr(1, 5) and Fr(3, 4) - Fr(3, 8) == Fr(3, 8), "P6(a): transition bandwidths pi/5 and 3pi/8")
ok([f2w(f, 16000) for f in (100, 300)] == [Fr(1, 80), Fr(3, 80)] and Fr(3, 80) - Fr(1, 80) == Fr(1, 40), "P6(b): pi/80, 3pi/80; transition bandwidth pi/40")
ok(abs(20 * math.log10(0.01) + 40) < 1e-12 and abs(10 ** (-60 / 20) - 0.001) < 1e-15 and abs(20 * math.log10(0.5) + 6.02) < 0.01, "P6(c): 0.01 is -40 dB; -60 dB is 1/1000; 1/2 is -6 dB")
# 7
d = np.zeros(40); d[0] = 1
ok(close(lccde([1], [1, 0, 0, 0, -1], d)[:6], [1, 1, 1, 1, 0, 0]) and close(lccde([1], [1, 0, 0, 0, -1], d)[4:], 0), "P7(a): (1 - z^-4)/(1 - z^-1) = 1 + z^-1 + z^-2 + z^-3: FIR")
ok(close(lccde([0.5], [1, 0, -0.25], d)[:4], [1, 0.5, 0, 0]) and close(lccde([0.5], [1, 0, -0.25], d)[2:], 0), "P7(b): (1 - z^-2/4)/(1 - z^-1/2) = 1 + z^-1/2: FIR")
hc = lccde([0, -0.25], [0, 0, 1], d)
ok(close(hc[:7], [0, 0, 1, 0, -0.25, 0, 0.0625]) and abs(hc[38]) > 0 and close(np.abs(np.roots([1, 0, 0.25])), [0.5, 0.5]), "P7(c): poles at +-j/2; h = {0, 0, 1, 0, -1/4, 0, 1/16, ...}: IIR")
he = lccde([-0.5, 0.5], [1, 1], d)                    # (1 + z^-1)/((1 - z^-1/2)(1 + z^-1)), denominator 1 + z^-1/2 - z^-2/2
ok(close(np.polymul([1, -0.5], [1, 1]), [1, 0.5, -0.5]) and close(he[:5], [1, 0.5, 0.25, 0.125, 0.0625]), "P7(e): cancels to 1/(1 - z^-1/2), h = (1/2)^n u[n]: IIR")
# 8
b8, c8 = [0, -0.5], [2, 3, 0, -1]
x = rng.standard_normal(40)
ok(close(lccde(b8, c8, x), df1(b8, c8, x)) and close(lccde(b8, c8, x), df2(b8, c8, x)), "P8: both direct forms reproduce the LCCDE")
ok(close(Hz(zz, b8, c8), (2 + 3 * zz ** -1 - zz ** -3) / (1 + 0.5 * zz ** -2)), "P8(a): H(z) = (2 + 3z^-1 - z^-3)/(1 + z^-2/2)")
ok(3 + 2 == 5 and max(2, 3) == 3, "P8(b): 5 delays in direct form I, 3 in direct form II")
ok(close(lccde(b8, c8, d)[:6], [2, 3, -1, -2.5, 0.5, 1.25]), "P8: h starts {2, 3, -1, -5/2, 1/2, 5/4}")
# 9
b9, c9 = [-1 / 3, 0, 0.5], [1, 0, -2, 4]
ok(close(df2(b9, c9, x), lccde(b9, c9, x)), "P9: the diagram is y[n] = -y[n-1]/3 + y[n-3]/2 + x[n] - 2x[n-2] + 4x[n-3]")
ok(close(Hz(zz, b9, c9), (1 - 2 * zz ** -2 + 4 * zz ** -3) / (1 + zz ** -1 / 3 - 0.5 * zz ** -3)), "P9: H(z)")
poles, zeros = np.roots([1, 1 / 3, 0, -0.5]), np.roots([1, 0, -2, 4])
ok(min(abs(pp - zr) for pp in poles for zr in zeros) > 0.3 and min(abs(poles)) > 0.1, "P9: no pole is cancelled and none is at 0: IIR")
ok(max(abs(poles)) < 1, f"P9: all poles inside the unit circle (largest |p| = {max(abs(poles)):.3f}): stable")
# 10
P10 = {"a": [1, 4, 1], "b": [1, 2, 2, 1], "c": [3, 1, -1, -3], "d": [2, 0, 1], "e": [1, 0, 0, 0, -1]}
ok([glp_kind(P10[k]) for k in "abcde"] == ["sym", "sym", "anti", None, "anti"], "P10: symmetric, symmetric, antisymmetric, neither, antisymmetric")
ok(close(amplitude(P10["a"], W), 4 + 2 * np.cos(W)) and sign_changes(P10["a"]) == [] and np.min(amplitude(P10["a"], W)) >= 2 - 1e-12, "P10(a): R = 4 + 2 cos w >= 2: linear phase")
ok(close(amplitude(P10["b"], W), 2 * np.cos(1.5 * W) + 4 * np.cos(0.5 * W)) and close(amplitude(P10["b"], W), 2 * c_ * (4 * c_ ** 2 - 1)), "P10(b): R = 2cos(3w/2) + 4cos(w/2) = 2c(4c^2 - 1)")
sc = sign_changes(P10["b"])
ok(len(sc) == 1 and abs(sc[0] - 2 * PI / 3) < 1e-4 and abs(Hd(P10["b"], 2 * PI / 3)[0]) < 1e-12, "P10(b): sign change (a zero of H_d) at 2pi/3: GLP only")
ok(close(amplitude(P10["c"], W), 6 * np.sin(1.5 * W) + 2 * np.sin(0.5 * W)), "P10(c): R = 6 sin(3w/2) + 2 sin(w/2), M = 3/2, alpha = pi/2")
ok(close(amplitude(P10["e"], W), 2 * np.sin(2 * W)), "P10(e): R = 2 sin 2w, M = 2, alpha = pi/2")
ok(abs(Hd(P10["b"], PI)[0]) < 1e-12 and abs(Hd(P10["c"], 0)[0]) < 1e-12 and abs(Hd(P10["e"], 0)[0]) < 1e-12 and abs(Hd(P10["e"], PI)[0]) < 1e-12,
   "P10: forced zeros, Type II at pi, Type IV at 0, Type III at 0 and pi")
# 11
h11 = figs.P11_FILTER
ok(list(h11) == [1, 3, 0, -3, -1] and glp_kind(h11) == "anti", "P11: the filter behind the plot is {1, 3, 0, -3, -1} (Type III)")
ok(close(amplitude(h11, W), 2 * np.sin(2 * W) + 6 * np.sin(W)) and close(amplitude(h11, W), 2 * np.sin(W) * (2 * np.cos(W) + 3)) and sign_changes(h11) == [],
   "P11: R = 2 sin 2w + 6 sin w = 2 sin w (2 cos w + 3) > 0 on (0, pi): no jump of pi inside (0, pi)")
for w0 in (0.3, 1.0, 2.0, 2.4, 3.0):
    ok(abs(wrapv(np.angle(Hd(h11, w0))[0] - (PI / 2 - 2 * w0))) < 1e-9 and abs(wrapv(np.angle(Hd(h11, -w0))[0] - (-PI / 2 + 2 * w0))) < 1e-9, f"P11: phase = pi/2 - 2w at w = {w0}, and odd in w")
ok(abs(wrapv(PI / 2 - 2 * (3 * PI / 4)) - (-PI)) < 1e-9 or abs(wrapv(PI / 2 - 2 * (3 * PI / 4)) - PI) < 1e-9, "P11: the line reaches -pi at w = 3pi/4: a wrap of 2pi, not a zero")
ok(abs(abs(Hd(h11, 3 * PI / 4)[0]) - (3 * math.sqrt(2) - 2)) < 1e-12 and abs(Hd(h11, 0)[0]) < 1e-12 and abs(Hd(h11, PI)[0]) < 1e-12, "P11: H_d(3pi/4) is not zero; H_d(0) = H_d(pi) = 0")
# 12
N = 7
g = lpf_g(N, PI / 2)
ok(close(g, [-1 / (3 * PI), 0, 1 / PI, 0.5, 1 / PI, 0, -1 / (3 * PI)]) and close(np.round(g, 4), [-0.1061, 0, 0.3183, 0.5, 0.3183, 0, -0.1061]), "P12(a): g = {-0.1061, 0, 0.3183, 0.5, 0.3183, 0, -0.1061}")
wH = hamming(N)
ok(close(np.round(wH, 4), [0.08, 0.31, 0.77, 1, 0.77, 0.31, 0.08]), "P12(b): Hamming window {0.08, 0.31, 0.77, 1, 0.77, 0.31, 0.08}")
hH = g * wH
ok(close(np.round(hH, 4), [-0.0085, 0, 0.2451, 0.5, 0.2451, 0, -0.0085]), "P12(b): h = {-0.0085, 0, 0.2451, 0.5, 0.2451, 0, -0.0085}")
ok(abs(g.sum() - 0.9244) < 5e-5 and abs(hH.sum() - 0.9732) < 5e-5, "P12(d): H_d(0) = 0.9244 (rectangular), 0.9732 (Hamming)")
alt = (-1.0) ** np.arange(N)
ok(abs(abs((alt * g).sum()) - 0.0756) < 5e-5 and abs(abs((alt * hH).sum()) - 0.0268) < 5e-5, "P12(d): |H_d(pi)| = 0.0756 (rectangular), 0.0268 (Hamming)")
hp = -g.copy(); hp[3] += 1
ok(close(np.round(hp, 4), [0.1061, 0, -0.3183, 0.5, -0.3183, 0, 0.1061]), "P12(e): high-pass = delta[n-3] - h_lpf = {0.1061, 0, -0.3183, 0.5, -0.3183, 0, 0.1061}")
ok(abs(abs(hp.sum()) - 0.0756) < 5e-5 and abs(abs((alt * hp).sum()) - 0.9244) < 5e-5, "P12(e): |H(0)| = 0.0756, |H(pi)| = 0.9244")
ok(glp_kind(hp) == "sym" and glp_kind(hH) == "sym", "P12(c): Type I, group delay 3 samples")
# 13
N, a = 5, 2
n = np.arange(N)
w0_, wc_ = PI / 2, PI / 4
with np.errstate(divide="ignore", invalid="ignore"):
    hb = np.where(n == a, 2 * wc_ / PI, 2 * np.cos(w0_ * (n - a)) * np.sin(wc_ * (n - a)) / (PI * (n - a)))
ok(close(hb, [-1 / PI, 0, 0.5, 0, -1 / PI]) and close(np.round(hb, 4), [-0.3183, 0, 0.5, 0, -0.3183]), "P13: h = {-1/pi, 0, 1/2, 0, -1/pi}")
ok(abs(abs(Hd(hb, PI / 2)[0]) - (0.5 + 2 / PI)) < 1e-12 and abs(abs(Hd(hb, PI / 2)[0]) - 1.1366) < 5e-5, "P13: |H_d(pi/2)| = 1/2 + 2/pi = 1.1366")
ok(abs(abs(Hd(hb, 0)[0]) - (2 / PI - 0.5)) < 1e-12 and abs(abs(Hd(hb, PI)[0]) - 0.1366) < 5e-5, "P13: |H_d(0)| = |H_d(pi)| = 2/pi - 1/2 = 0.1366")
ok(close(amplitude(hb, W), 0.5 - (2 / PI) * np.cos(2 * W)), "P13: R(w) = 1/2 - (2/pi) cos 2w")

# ================================================================= True/False
ok(close(np.fft.fft([3, 1, 4, 1, 5, 9, 2, 6]), dft([3, 1, 4, 1, 5, 9, 2, 6])), "T/F 1: an FFT gives the same X[k] as the DFT sum")
ok(50 + 15 - 1 == 64, "T/F 4: 50 + 15 - 1 = 64, already a power of 2")
ok(close(lccde([1], [1, 0, 0, -1], d)[:5], [1, 1, 1, 0, 0]), "T/F 5: y[n] = y[n-1] + x[n] - x[n-3] has feedback and h = {1, 1, 1}: FIR")
ok(1 + 2 == 3 and max(1, 2) == 2, "T/F 6: K = 1, M = 3: direct form I 3 delays, direct form II 2")
ok(glp_kind([1, 2, 3]) is None, "T/F 7: {1, 2, 3} is FIR and not GLP")
for trial in range(3):
    half = rng.standard_normal(3)
    ok(abs(Hd(np.r_[half, half[::-1]], PI)[0]) < 1e-12, "T/F 8: a random Type II filter has H_d(pi) = 0")


def stop_peak(h, edge):
    w = np.linspace(edge, PI, 6000)
    return 20 * math.log10(np.max(np.abs(Hd(h, w))) / abs(Hd(h, 0)[0]))


def first_null(h, wc):
    w = np.linspace(wc, PI, 40000)
    m = np.abs(Hd(h, w))
    i = np.where((m[1:-1] < m[:-2]) & (m[1:-1] <= m[2:]))[0][0] + 1
    return w[i]


r25, r51 = lpf_g(25, PI / 3), lpf_g(51, PI / 3)
p25, p51 = stop_peak(r25, first_null(r25, PI / 3)), stop_peak(r51, first_null(r51, PI / 3))
ok(abs(p25 - p51) < 1.0 and -23 < p25 < -20, f"T/F 10: rectangular window, largest stopband lobe {p25:.1f} dB at N = 25 and {p51:.1f} dB at N = 51: no 6 dB gain")
h25 = r25 * hamming(25)
ok(stop_peak(h25, first_null(h25, PI / 3)) < -50 and first_null(h25, PI / 3) > first_null(r25, PI / 3), "Hamming at N = 25: stopband below -50 dB, and a wider transition band than the rectangular window")
ok(abs(10 ** (-40 / 20) - 0.01) < 1e-15, "T/F 12: -40 dB is a gain of 1/100")

# ================================================================= figures
names = []
for fn in figs.FIGS:
    name, html = fn()
    names.append(name)
    ok("\n" not in html.rstrip("\n") and html.startswith('<figure class="ece-fig">') and html.rstrip().endswith("</figure>"), f"figure {name}: one <figure> line")
ok(len(names) == len(set(names)) == 7, "7 figures with distinct names")

print(f"\nALL OK ({n_checks} checks)")
