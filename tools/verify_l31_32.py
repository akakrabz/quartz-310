#!/usr/bin/env python3
"""Recomputes every number, formula and worked example that Build 11 added for Lectures 30 (completed
slides), 31 (upsampling, interpolation, rate conversion by U/D) and 32 (practical A/D and D/A, zero-order
hold): the instructor's ink copied onto the site, the site's own worked answers, the figures' spectra.
Needs numpy only.

    python3 -B tools/verify_l31_32.py        # prints each check, ends with ALL OK
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figs_l31_32 as figs  # noqa: E402
from figs_l28_30 import downsampled_spectrum, periodic, tri  # noqa: E402
from figs_l31_32 import (Hr, decimate_then_interpolate, dome, gzoh_mag_over_T, ideal_lpf_resp,  # noqa: E402
                         interp_signal, quantize, rate_convert_spectrum, sinc, upsampled_spectrum, xs_times_T)

PI = math.pi
n_checks = 0
rng = np.random.default_rng(3132)


def ok(cond, what):
    global n_checks
    n_checks += 1
    print(("ok   " if cond else "FAIL ") + what)
    if not cond:
        sys.exit(1)


def close(a, b, tol=1e-9):
    return np.allclose(a, b, atol=tol, rtol=0)


def dtft(x, w, n0=0):
    x = np.asarray(x, float)
    n = np.arange(len(x)) + n0
    return (x[None, :] * np.exp(-1j * np.asarray(w)[:, None] * n[None, :])).sum(axis=1)


def upsample(x, U):
    y = np.zeros(len(x) * U)
    y[::U] = x
    return y


def support(fn_vals, w, tol=1e-9):
    """Sorted list of (start, end) intervals where the sampled spectrum is non-zero."""
    nz = fn_vals > tol
    out, i = [], 0
    while i < len(w):
        if nz[i]:
            j = i
            while j + 1 < len(w) and nz[j + 1]:
                j += 1
            out.append((w[i], w[j]))
            i = j + 1
        else:
            i += 1
    return out


def lpf_fir(wc, gain, half=4000):
    """A long Hamming-windowed sinc: an accurate stand-in for the ideal low-pass filter."""
    m = np.arange(-half, half + 1)
    h = gain * wc / PI * np.sinc(wc * m / PI)
    return h * (0.54 + 0.46 * np.cos(PI * m / half))


W = (np.arange(14400) + 0.5) / 14400 * 2 * PI - PI     # dense grid on (-pi, pi), never exactly on an edge

# ================================================================= Lecture 30, completed slides (ink)
x8 = np.arange(1, 9)
ok(list(x8[::2]) == [1, 3, 5, 7] and list(x8[::3]) == [1, 4, 7], "L30 slide 6 (ink): {1..8} downsampled by 2 -> {1,3,5,7}, by 3 -> {1,4,7}")
ok(close(5 / 1000, 1 / 200), "L30 slide 7 (ink): T_D = 5T = 1/200 s, f_s,D = f_s/5")
w_x = 40 * PI / 100
ok(close(w_x, 2 * PI / 5), "L30 Example 1(a) (ink): x[n] = cos(2 pi n/5)")
ok(close(2 * w_x, 4 * PI / 5) and close((4 * PI / 5) / (2 / 100), 40 * PI), "L30 Example 1(b) (ink): w0 = 4pi/5, Omega0 = w0/(DT) = 40 pi -> y_a(t) = cos(40 pi t)")
w_z = 3 * w_x - 2 * PI
ok(close(w_z, -4 * PI / 5) and close(w_z / (3 / 100), -80 * PI / 3) and abs(w_z / (3 / 100) / PI + 26.667) < 1e-3,
   "L30 Example 1(c) (ink): 6pi/5 = -4pi/5 (mod 2pi), Omega0 = -26.67 pi = -80pi/3 -> z_a(t) = cos(80 pi t/3), aliasing")
ok(2 * 20 == 40 and 100 / 2 > 40 and 100 / 3 < 40, "L30 Example 1 (ink): B = 20 Hz, f_Nyquist = 40 Hz; 50 Hz > 40 Hz, 33.3 Hz < 40 Hz")
fn10 = lambda u: tri(u, PI / 4)
Y10 = downsampled_spectrum(fn10, W, 3)
ok(close(Y10, tri(W, 3 * PI / 4) / 3), "L30 slide 10 (ink): D = 3 turns height-1 triangles with edges pi/4 into height-1/3 triangles with edges 3pi/4, one every 2 pi")
k0 = periodic(fn10, W / 3) / 3
ok(close(periodic(fn10, (np.array([6 * PI, -6 * PI, 2 * PI])) / 3), [1, 1, 0]), "L30 slide 10 (ink): the k = 0 term alone has its copies at 0 and +-6 pi, none at 2 pi")
ok(close(k0, Y10), "L30 slide 10: on -pi..pi only the k = 0 term contributes (no overlap)")

# ================================================================= Lecture 31: upsampling, time domain
ok(list(upsample([1, 2, 3, 4], 2)) == [1, 0, 2, 0, 3, 0, 4, 0], "L31 slide 3 (ink): U = 2 -> {1,0,2,0,3,0,4,0}")
ok(list(upsample([1, 2, 3, 4], 3)) == [1, 0, 0, 2, 0, 0, 3, 0, 0, 4, 0, 0], "L31 slide 3 (ink): U = 3 -> {1,0,0,2,0,0,3,0,0,4,0,0}")
ok(list(upsample([3, 1, 1, 4], 3)) == [3, 0, 0, 1, 0, 0, 1, 0, 0, 4, 0, 0], "L31 notes eqs. 2-3: {3,1,1,4} up by 3")
ok(5 * 1000 == 5000 and 5 * 5000 == 25000 and 25000 / 5 == 5000 and 4 * 5000 / 5 == 4000,
   "L31 slide 4 (ink) and notes eq. 6: 5 s at 1 kHz = 5000 samples; up by 5 -> 25 000 samples = 5 kHz; up by 4 -> 4 kHz")
x = rng.standard_normal(13)
y = np.zeros(13 * 3)
y[::3] = x
ok(all(y[n] == (x[n // 3] if n % 3 == 0 else 0) for n in range(39)), "L31 eq. 1: y[n] = x[n/U] for n = 0, U, 2U, ..., else 0")
x2 = rng.standard_normal(10)
ys = upsample(np.r_[0, x2], 2)
ok(close(ys, np.r_[0, 0, upsample(x2, 2)]) and not close(ys, np.r_[0, upsample(x2, 2), 0]),
   "upsampling is not time-invariant: delaying x by one sample delays y by U samples, not by one")
a1, a2 = rng.standard_normal(2)
xa, xb = rng.standard_normal(8), rng.standard_normal(8)
ok(close(upsample(a1 * xa + a2 * xb, 3), a1 * upsample(xa, 3) + a2 * upsample(xb, 3)), "upsampling is linear")

# ================================================================= eq. 12: Y_d(w) = X_d(U w)
wt = np.linspace(-PI, PI, 37)
for U in (2, 3, 4):
    xr = rng.standard_normal(9)
    ok(close(dtft(upsample(xr, U), wt), dtft(xr, U * wt), 1e-9), f"L31 eq. 12: DTFT of x upsampled by {U} equals X_d({U} w) (random x)")
fnF1 = lambda u: tri(u, PI / 2)
s3 = support(upsampled_spectrum(fnF1, W, 3), W)
ok(len(s3) == 3 and abs(s3[1][0] + PI / 6) < 1e-3 and abs(s3[1][1] - PI / 6) < 1e-3 and abs((s3[2][0] + s3[2][1]) / 2 - 2 * PI / 3) < 1e-3,
   "L31 Figure 1 / slide 6 (ink): U = 3 -> centre copy to +-pi/6, the copy from 2 pi appears at 2pi/3")
s4 = support(upsampled_spectrum(fnF1, W, 4), W)
centres = sorted(round((a + b) / 2 / PI, 3) for a, b in s4 if b - a > 0.6)
ok(centres == [-0.5, 0.0, 0.5] and len(s4) == 5, "L31 Figure 1(c): U = 4 -> copies centred at 0, +-pi/2 and half copies at +-pi")
ok(close(upsampled_spectrum(fnF1, W, 3).max(), 1, 1e-3), "upsampling keeps the height (no 1/U)")

# ================================================================= Example 1 (slide 7, ink)
fnE1 = lambda u: dome(u, PI / 2)
sY = support(upsampled_spectrum(fnE1, W, 2), W)
ok(len(sY) == 3 and abs(sY[0][1] + 3 * PI / 4) < 1e-3 and abs(sY[1][0] + PI / 4) < 1e-3 and abs(sY[1][1] - PI / 4) < 1e-3
   and abs(sY[2][0] - 3 * PI / 4) < 1e-3, "L31 Example 1(a) (ink): X(2w) -> centre dome on +-pi/4, half domes from 3pi/4 to pi")
sZ = support(upsampled_spectrum(fnE1, W, 3), W)
ok(len(sZ) == 3 and abs(sZ[1][1] - PI / 6) < 1e-3 and abs(sZ[2][0] - PI / 2) < 1e-3 and abs(sZ[2][1] - 5 * PI / 6) < 1e-3
   and abs(sZ[0][0] + 5 * PI / 6) < 1e-3, "L31 Example 1(b) (ink): X(3w) -> centre dome on +-pi/6, copies on [pi/2, 5pi/6] centred at 2pi/3")

# ================================================================= interpolation filter and interpolator
for U in (2, 3, 5):
    m = np.arange(-40, 41)
    hU = np.sinc(m / U)                                     # inverse DTFT of U on |w| <= pi/U
    num = np.array([U / (2 * PI) * np.trapezoid(np.cos(np.linspace(-PI / U, PI / U, 20001) * k), np.linspace(-PI / U, PI / U, 20001)) for k in m[::7]])
    ok(np.max(np.abs(num - hU[::7])) < 1e-6, f"h_U[n] = sin(pi n/U)/(pi n/U) is the inverse DTFT of H_U (U = {U})")
    ok(close(hU[(m % U == 0) & (m != 0)], 0) and hU[40] == 1, f"h_U[mU] = delta[m] (U = {U}): the original samples pass unchanged")
nx = np.arange(-2000, 2000)
xs_ = interp_signal(nx)
yU = upsample(xs_, 3)
zf = np.convolve(yU, lpf_fir(PI / 3, 3), mode="same")
nz = np.arange(-6000, 6000)
mid = slice(6000 - 300, 6000 + 300)
ok(np.max(np.abs(zf[mid] - interp_signal(nz[mid], 3))) < 2e-3, "interpolator U = 3 on cos(pi n/4) + 0.5cos(3pi n/5): output = cos(pi n/12) + 0.5cos(pi n/5)")
ok(np.max(np.abs(zf[mid][::3] - interp_signal(nz[mid][::3] / 3))) < 2e-3, "interpolator: z[3m] = x[m], the original samples keep their heights")
zf1 = np.convolve(yU, lpf_fir(PI / 3, 1), mode="same")
ok(np.max(np.abs(zf1[mid] * 3 - zf[mid])) < 1e-9, "with gain 1 instead of U the result is U times too small")
Yi = upsampled_spectrum(fnF1, W, 3)
Zi = Yi * ideal_lpf_resp(W, PI / 3, 3)
ok(close(Zi, 3 * tri(W, PI / 6)), "interpolator figure: Z_d = 3 x triangle with edges pi/6 (images removed)")

# ================================================================= rate conversion by U/D
ok(close(min(PI / 4, PI / 7), PI / 7), "L31 slide 12: rate 4/7 -> up by 4, low-pass gain 4 with cutoff min(pi/4, pi/7) = pi/7, down by 7")
fnO = lambda u: tri(u, PI)
good = rate_convert_spectrum(fnO, W, 3, 5)
bad = decimate_then_interpolate(fnO, W, 3, 5)
ok(close(good, 0.6 * tri(3 * W / 5, PI)), "U = 3, D = 5, interpolate first: Y = (3/5) X(3w/5) on all of -pi..pi (input up to 3pi/5 kept)")
ok(close(bad, np.where(np.abs(W) <= PI / 3, 0.6 * tri(3 * W / 5, PI), 0)), "decimate first: the same on |w| <= pi/3, zero on pi/3 < |w| <= pi (input above pi/5 lost)")
ok(close(3 * PI / 5, PI / 5 * 3) and close(PI / 3 * 3 / 5, PI / 5), "output pi corresponds to input 3pi/5; output pi/3 to input pi/5")
# end-to-end time-domain check with sinusoids, U = 3, D = 5
nn = np.arange(-1500, 1500)
for theta, expect in ((0.3 * PI, 0.5 * PI), (0.55 * PI, 11 * PI / 12)):
    xx = np.cos(theta * nn)
    g = upsample(xx, 3)
    z = np.convolve(g, lpf_fir(PI / 5, 3), mode="same")
    yy = z[::5]
    m = np.arange(len(yy))
    sl = slice(len(yy) // 2 - 100, len(yy) // 2 + 100)
    ref = np.cos(expect * (m - len(yy) // 2) + theta * nn[(len(yy) // 2) * 5 // 3] * 0)
    amp = np.sqrt(2 * np.mean(yy[sl] ** 2))
    spec = np.abs(np.fft.rfft(yy[sl] * np.hanning(200), 4096))
    fpk = np.argmax(spec) / 4096 * 2 * PI
    ok(abs(amp - 1) < 0.02 and abs(fpk - expect) < 0.01, f"up 3, filter, down 5: cos({theta / PI:.2f} pi n) comes out as a unit cosine at {expect / PI:.3f} pi = 5/3 x theta")
xx = np.cos(0.7 * PI * nn)
z = np.convolve(upsample(xx, 3), lpf_fir(PI / 5, 3), mode="same")
ok(np.sqrt(np.mean(z[::5][200:400] ** 2)) < 0.01, "up 3, filter, down 5: cos(0.7 pi n) is above 3pi/5 and is removed")
# Example 2 (slides 14-15, ink)
ok(close(5 / 2, 1 / (2 / 5)), "L31 Example 2(a) (ink): T_new = T/R = (5/2) T")
fnX = lambda u: dome(u, 2 * PI / 3)
G = upsampled_spectrum(fnX, W, 2)
sG = support(G, W)
ok(len(sG) == 3 and abs(sG[1][1] - PI / 3) < 1e-3 and abs(sG[2][0] - 2 * PI / 3) < 1e-3, "L31 Example 2(b) (ink): G = X(2w): dome on +-pi/3, copies from 2pi/3 to pi")
ok(close(min(PI / 2, PI / 5), PI / 5) and close(min(PI / 2, PI / 3), PI / 3), "L31 Example 2(c), (f) (ink): H has gain 2, cutoff pi/5 (D = 5) or pi/3 (D = 3)")
Z5 = G * ideal_lpf_resp(W, PI / 5, 2)
sZ5 = support(Z5, W)
ok(len(sZ5) == 1 and abs(sZ5[0][1] - PI / 5) < 1e-3 and abs(Z5.max() - 2) < 1e-3, "L31 Example 2(d) (ink): Z = 2G on |w| <= pi/5, height 2")
Y5 = rate_convert_spectrum(fnX, W, 2, 5)
ok(abs(Y5.max() - 0.4) < 1e-3 and Y5.min() > 0.3, "L31 Example 2(e) (ink): Y fills -pi..pi, height 2/5 at w = 0")
ok(close(Y5, 0.4 * dome(2 * W / 5, 2 * PI / 3)), "L31 Example 2(e): Y = (2/5) X(2w/5) on |w| <= pi")
Y3 = rate_convert_spectrum(fnX, W, 2, 3)
ok(close(Y3, (2 / 3) * dome(W, PI)) and abs(Y3.max() - 2 / 3) < 1e-3, "L31 Example 2(f) (ink): D = 3: nothing removed, Y = (2/3) x the whole dome stretched to +-pi")
ok(abs(0.4 * dome(np.array([2 * PI / 5]), 2 * PI / 3)[0] - 0.32) < 1e-12, "figure only: with the half-ellipse, Y of part (e) ends at 0.32 at +-pi")

# ================================================================= Lecture 32: ZOH
t = np.linspace(0, 1, 200001)
for Om in (0.3, 1.7, 5.0, 9.0):
    Gn = np.trapezoid(np.exp(-1j * Om * t), t)                           # T = 1
    ok(abs(Gn - np.exp(-1j * Om / 2) * np.sinc(Om / 2 / PI)) < 1e-9, f"L32 eq. 5: CTFT of the unit pulse on [0, T] = T e^(-j Omega T/2) sinc(Omega T/2) at Omega T = {Om}")
ok(close(gzoh_mag_over_T(np.array([2 * PI, 4 * PI])), 0, 1e-12), "|G_zoh| has zeros at Omega = 2 pi k / T")
droop = sinc(PI / 2)
ok(abs(droop - 2 / PI) < 1e-12 and abs(20 * math.log10(droop) + 3.92) < 0.005, "droop at the band edge pi/T: sinc(pi/2) = 2/pi = 0.637, -3.92 dB")
ok(abs(Hr(np.array([PI - 1e-9]))[0] - PI / 2) < 1e-6 and Hr(np.array([PI + 1e-9]))[0] == 0 and abs(Hr(np.array([0.0]))[0] - 1) < 1e-12,
   "L32 eq. 7: H_r = 1/sinc(Omega T/2) on |Omega| < pi/T: 1 at 0, pi/2 at the edge, 0 outside")
Om = np.linspace(-3 * PI, 3 * PI, 6001)
Xr = xs_times_T(Om) * gzoh_mag_over_T(Om)
ok(abs(np.interp(0.0, Om, Xr) - 1) < 1e-9 and Xr[np.abs(Om) > 1.2 * PI].max() > 0.05, "ZOH figure: |X_r| keeps height 1 at 0, images of about 0.1 survive beyond pi/T")
out = Xr * Hr(Om)
ok(close(out, np.maximum(0, 1 - np.abs(Om) / figs.ZOH_EDGE), 1e-9), "ZOH figure: |X_r H_r| = |X_a| exactly (triangle ending at 0.8 pi/T)")
# transition bandwidths, in units of 1/T
tb = lambda k: (2 * PI - PI / k) - PI / k
ok(close(tb(1), 0) and close(tb(2), PI) and close(tb(4), 1.5 * PI), "L32 slides 16 (worked here): k = 1 -> 0, k = 2 -> pi/T, k = 4 -> 3pi/(2T)")
ok(all(close(tb(k), 2 * PI * (k - 1) / k) for k in (1, 2, 3, 5, 10)), "transition bandwidth at k x Nyquist = 2 pi (k-1)/(k T) = 2pi/T - 2 Omega_max")
tu = lambda U: (2 * PI * U - PI) - PI
ok(close(tu(1), 0) and close(tu(2), 2 * PI) and close(tu(3), 4 * PI) and all(close(tu(U), 2 * PI * (U - 1)) for U in range(1, 9)),
   "L32 §3 and slide 18 (worked here): upsampled by U -> 2pi(U-1)/T: 0, 2pi/T, 4pi/T for U = 1, 2, 3")
ok(close([sinc(PI / (2 * U)) for U in (1, 2, 4)], [2 / PI, math.sin(PI / 4) / (PI / 4), math.sin(PI / 8) / (PI / 8)])
   and abs(sinc(PI / 4) - 0.9003) < 5e-5 and abs(sinc(PI / 8) - 0.9745) < 5e-5,
   "added here: droop at pi/T after upsampling by U is sinc(pi/(2U)): 0.637, 0.900, 0.974 for U = 1, 2, 4")
# quantizer
xq = np.linspace(-1, 1, 100001)
qv = quantize(xq)
ok(len(np.unique(np.round(qv, 12))) == 8 and abs(np.max(np.abs(qv - xq)) - 0.125) < 1e-4, "3-bit uniform quantizer on [-1, 1]: 8 levels, step 0.25, error within +-0.125")
q16 = quantize(xq, bits=16)
ok(np.max(np.abs(q16 - xq)) <= 2 / 2 ** 16 / 2 + 1e-12, "16 bits: error at most 2^-16 (about 1.5e-5)")


# ================================================================= quick checks and practice problems on the new pages
from fractions import Fraction as Fr  # noqa: E402
ok(list(upsample([2, -1, 3], 2)) == [2, 0, -1, 0, 3, 0], "upsampling quick check (a): {2,-1,3} up by 2 -> {2,0,-1,0,3,0}")
ok(close(0.4 / 3, 0.13333, 1e-5) and close(2 / 3 - 0.4 / 3, 0.53333, 1e-5) and close(2 / 3 + 0.4 / 3, 0.8) and close(4 / 3 - 0.4 / 3, 1.2),
   "upsampling quick check (b): edge 0.133 pi; image on [0.533 pi, 0.8 pi]; the next one starts at 1.2 pi")


def tone_peaks(x, fs, thresh=0.05):
    """Frequencies in Hz (0..fs/2) where the windowed spectrum has a peak above thresh x the largest, and the amplitudes."""
    N = len(x)
    X = np.abs(np.fft.rfft(x * np.hanning(N))) / (np.hanning(N).sum() / 2)
    f = np.fft.rfftfreq(N, 1 / fs)
    pk = [i for i in range(1, len(X) - 1) if X[i] > X[i - 1] and X[i] >= X[i + 1] and X[i] > thresh * X.max()]
    return f[pk], X[pk]


xt = np.cos(PI / 4 * np.arange(4000))                     # 1 kHz at 8 kHz
fpk, apk = tone_peaks(upsample(xt, 6), 48000)
ok(close(np.round(fpk / 1000, 2), [1, 7, 9, 15, 17, 23], 1e-9) and np.allclose(apk, 1 / 6, atol=0.01),
   "upsampling quick check (c): a 1 kHz tone at 8 kHz, up by 6 -> components at 1, 7, 9, 15, 17, 23 kHz (8k +- 1), each of amplitude 1/6")
ok(close(PI / 4 / 6, PI / 24) and close((PI / 24) / (2 * PI) * 48, 1.0), "upsampling quick check (c): pi/4 -> pi/24, which is 1 kHz at 48 kHz")
xt3 = np.cos(3 * PI / 4 * np.arange(4000))                # 3 kHz at 8 kHz
fpk, apk = tone_peaks(upsample(xt3, 4), 32000)
ok(close(np.round(fpk / 1000, 2), [3, 5, 11, 13], 1e-9) and np.allclose(apk, 0.25, atol=0.01),
   "interpolator practice (b), (c): a 3 kHz tone up by 4 -> 3, 5, 11, 13 kHz, amplitude 1/4 each in y[n]")
ok(close((PI / 4) / (2 * PI) * 32, 4.0) and close([3 / 16, 5 / 16, 11 / 16, 13 / 16], [3 / 16, (2 - 3 / 4) / 4, (2 + 3 / 4) / 4, (4 - 3 / 4) / 4]),
   "interpolator practice (a), (b): cutoff pi/4 = 4 kHz at 32 kHz; 3pi/16 and images 5pi/16, 11pi/16, 13pi/16")
z3 = np.convolve(upsample(np.cos(3 * PI / 4 * np.arange(-3000, 3000)), 4), lpf_fir(PI / 4, 4, half=6000), mode="same")
mid4 = z3[12000 - 400:12000 + 400]
fpk, apk = tone_peaks(mid4, 32000, thresh=0.01)
ok(len(fpk) == 1 and abs(fpk[0] - 3000) < 50 and abs(apk[0] - 1) < 0.02, "interpolator practice (c): after the filter only the 3 kHz component is left, amplitude 1")
r = Fr(48000, 44100)
ok((r.numerator, r.denominator) == (160, 147) and 160 == 2 ** 5 * 5 and 147 == 3 * 7 ** 2, "rate conversion practice (a): 48/44.1 = 160/147 in lowest terms")
ok(close(min(PI / 160, PI / 147), PI / 160) and close(147 / 160 / 44100, 1 / 48000), "rate conversion practice (a): cutoff pi/160, gain 160, T_new = (147/160) T = 1/48000 s")
ok(close(147 / 160 * 24, 22.05), "rate conversion practice (b): 48 -> 44.1 kHz keeps up to (147/160) x 24 kHz = 22.05 kHz")
ok(close(4 * PI / 7, 4 * (PI / 7)), "rate conversion practice (c): 4/7 interpolating first keeps 4pi/7, decimating first only pi/7")
ok(abs(quantize(np.array([0.3]))[0] - 0.375) < 1e-12 and abs(quantize(np.array([0.3]))[0] - 0.3 - 0.075) < 1e-12,
   "quantizer quick check (b): 0.3 -> 0.375, error 0.075")
bmin = next(b for b in range(1, 30) if 2 / 2 ** (b + 1) < 0.001)
ok(bmin == 10 and abs(2 / 2 ** 11 - 0.000977) < 1e-6, "quantizer quick check (c): 10 bits keep the error below 0.001 on [-1, 1]")
ok(abs(20 * math.log10(2) - 6.02) < 0.005, "6 dB per bit")

# ================================================================= figures
names = []
for fn in figs.FIGS:
    name, html = fn()
    names.append(name)
    ok("\n" not in html.rstrip("\n") and html.startswith('<figure class="ece-fig">') and html.rstrip().endswith("</figure>"), f"figure {name}: one <figure> line")
ok(len(names) == len(set(names)) == 14, "14 figures with distinct names")

print(f"\nALL OK ({n_checks} checks)")
