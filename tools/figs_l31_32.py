#!/usr/bin/env python3
"""Figures for Lectures 31-32 (upsampling, interpolation, rate conversion by U/D, practical A/D and D/A
with the zero-order hold) and for the slide-10 example of Lecture 30 (instructor's ink).

Usage:  python3 -B tools/figs_l31_32.py OUTDIR [PAGE.md ...]

Writes OUTDIR/<name>.html, each a single-line <figure class="ece-fig"> block. With page arguments, every
marker line `<!-- fig:<name> -->` (or `> <!-- fig:<name> -->` inside a callout) of those pages is replaced by
the figure, in place. Needs numpy only. The drawing class and the colours come from figs_l24_27.py and the
plot helpers from figs_l28_30.py (keep all three files): currentColor and the CSS variables --accent,
--accent2, --hi, --muted, --paper, so the figures follow the light and dark themes. Every curve, stem and
number is computed here from the lectures' formulas; nothing is traced from the slides. The spectra and
signals are also used by tools/verify_l31_32.py.
"""
import math
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs_l24_27 import ACC, ACC2, HI, INK, MUTED, PAPER, Fig, f  # noqa: E402
from figs_l28_30 import Panel, box, pifrac, simplify, tri, periodic, downsampled_spectrum  # noqa: E402

PI = math.pi
MINUS = "−"
SUBD = '<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">(ω)</tspan>'


def sub(s):
    return f'<tspan dy="3" style="font-size:9px">{s}</tspan><tspan dy="-3">'


# ------------------------------------------------------------------ spectra (shared with verify_l31_32.py)
def dome(u, half):
    """The lecture's dome (drawn as a half-ellipse here): height 1 at 0, zero for |u| >= half."""
    u = np.asarray(u, float)
    return np.sqrt(np.clip(1 - (u / half) ** 2, 0.0, None))


def upsampled_spectrum(fn, w, U):
    """Y_d(w) = X_d(U w), with X_d the 2 pi-periodic extension of the baseband shape fn."""
    return periodic(fn, U * np.asarray(w, float))


def ideal_lpf_resp(w, wc, gain=1.0):
    w = np.asarray(w, float)
    return np.where(np.abs(((w + PI) % (2 * PI)) - PI) <= wc + 1e-12, gain, 0.0)


def rate_convert_spectrum(fn, w, U, D):
    """Output spectrum of: up by U, ideal low-pass (gain U, cutoff min(pi/U, pi/D)), down by D."""
    wc = min(PI / U, PI / D)

    def z(u):
        return upsampled_spectrum(fn, u, U) * ideal_lpf_resp(u, wc, U)
    return sum(z((np.asarray(w, float) - 2 * PI * k) / D) for k in range(D)) / D


def decimate_then_interpolate(fn, w, U, D):
    """The wrong order: anti-alias (cutoff pi/D) and down by D, then up by U and filter (gain U, cutoff pi/U)."""
    def v(u):     # after the decimator, baseband shape on |u| <= pi
        u = np.asarray(u, float)
        return sum(periodic(lambda s: fn(s) * (np.abs(s) <= PI / D + 1e-12), (u - 2 * PI * k) / D) for k in range(D)) / D
    w = np.asarray(w, float)
    return periodic(v, U * w) * ideal_lpf_resp(w, PI / U, U)


def sinc(x):
    return np.sinc(np.asarray(x, float) / PI)        # sin(x)/x


def gzoh_mag_over_T(Om_T):
    """|G_zoh(Omega)| / T as a function of Omega*T."""
    return np.abs(sinc(np.asarray(Om_T, float) / 2))


def Hr(Om_T):
    """Compensation filter of Lecture 32, eq. 7, as a function of Omega*T."""
    Om_T = np.asarray(Om_T, float)
    return np.where(np.abs(Om_T) < PI, 1 / sinc(Om_T / 2), 0.0)


ZOH_EDGE = 0.8 * PI              # the triangle X_a used in the ZOH figure ends at Omega*T = 0.8 pi


def xs_times_T(Om_T, edge=ZOH_EDGE):
    """T * X_s(Omega) for the triangle X_a (height 1, edge at Omega T = edge), copies every 2 pi / T."""
    Om_T = np.asarray(Om_T, float)
    k = np.arange(-6, 7)[:, None]
    return np.maximum(0.0, 1 - np.abs(Om_T[None, :] - 2 * PI * k) / edge).sum(axis=0)


def interp_signal(n, U=1):
    """x[n] = cos(pi n/4) + 0.5 cos(3 pi n/5) for U = 1, and its ideal interpolation by U."""
    n = np.asarray(n, float)
    return np.cos(PI * n / (4 * U)) + 0.5 * np.cos(3 * PI * n / (5 * U))


# ------------------------------------------------------------------ drawing helpers
def spanel(F, x, y, pw, ph, xr, yr, ticks, title=None, tsize=12):
    P = Panel(F, x, y, pw, ph, xr, yr)
    P.zero(op=0.9)
    if xr[0] < 0 < xr[1]:
        F.line(P.X(0), P.Y(0), P.X(0), P.y - 2, w=1, op=0.5)
    P.xticks(ticks, size=10, dy=15)
    if title:
        F.text(x + pw / 2, y - 10, title, size=tsize, bold=True)
    return P


def fillcurve(F, P, w, vals, col, fop=0.14, lw=1.9):
    xy = simplify([(P.X(u), P.Y(v)) for u, v in zip(w, vals)])
    pts = "M" + " L".join(f"{f(a)},{f(b)}" for a, b in xy)
    F.path(pts + f" L{f(P.X(w[-1]))},{f(P.Y(0))} L{f(P.X(w[0]))},{f(P.Y(0))} Z", c="none", w=0, fill=col, fop=fop)
    F.path(pts, c=col, w=lw)


def ylab(F, P, v, s, side="left"):
    if side == "left":
        F.text(P.x - 5, P.Y(v) + 4, s, anchor="end", size=10, c=MUTED)
    else:
        F.text(P.x + P.w + 5, P.Y(v) + 4, s, anchor="start", size=10, c=MUTED)


def pticks(nums, den):
    return [(k * PI / den, pifrac(k, den)) for k in nums]


W1 = (np.arange(1440) + 0.5) / 1440 * 2 * PI - PI     # never exactly on a band edge


# ------------------------------------------------------------------ Lecture 30, slide 10 (ink)
def fig_downsample_slide10():
    F = Fig("downsample-slide10", 680, 420, "downsampling by 3 of a spectrum made of triangles of half-width pi/4, built from the k = 0, 1 and 2 terms")
    x0, x1 = 40, 640
    wr = (-7 * PI, 7 * PI)
    X = lambda u: x0 + (u - wr[0]) / (wr[1] - wr[0]) * (x1 - x0)
    sc = 62.0
    rows = [(110, "k = 0 alone: ⅓ X" + sub("d") + "(ω/3)</tspan>: copies at 0 and ±6π, edges at ±3π/4"),
            (238, "adding k = 1: the same picture moved by 2π (orange)"),
            (366, "adding k = 2, moved by 4π (red): Y" + SUBD + ", a copy every 2π")]
    cols = {0: ACC, 1: ACC2, 2: HI}
    for r, (yb, title) in enumerate(rows):
        F.text(12, yb - 80, title, anchor="start", size=12, bold=True)
        F.rect(X(-PI), yb - 74, X(PI) - X(-PI), 74, fill=MUTED, stroke=None, fop=0.10)
        F.line(x0 - 6, yb, x1 + 10, yb, w=1, op=0.8, arrow=True)
        F.text(x1 + 16, yb + 4, "ω", math=True, size=13, anchor="start")
        for k in range(-7, 8):
            F.line(X(k * PI), yb - 3, X(k * PI), yb + 3, w=1)
            F.text(X(k * PI), yb + 17, pifrac(k, 1), size=10, c=MUTED)
        for kk in range(r + 1):
            for m in range(-2, 3):
                c = 6 * PI * m + 2 * PI * kk
                if abs(c) > 7 * PI:
                    continue
                d = f"M{f(X(c - 3 * PI / 4))},{f(yb)} L{f(X(c))},{f(yb - sc / 3 * 3)} L{f(X(c + 3 * PI / 4))},{f(yb)}"
                F.path(d + " Z", c="none", w=0, fill=cols[kk], fop=0.18)
                F.path(d, c=cols[kk], w=1.8)
        F.text(X(0) + 7, yb - sc + 4, "⅓", anchor="start", size=12, c=MUTED)
    F.text(X(0.0), 410, "shaded: −π ≤ ω ≤ π · every triangle here has height ⅓ (the original ones: height 1, edges ±π/4)",
           size=11, c=MUTED)
    return F.html(
        "<strong>Slide 10 (Lecture 30), D = 3: the instructor's ink, recomputed from eq. 8.</strong> X<sub>d</sub>(ω) is "
        "a triangle of height 1 with edges at ±π/4, repeated every 2π. The k = 0 term stretches the whole axis by 3: "
        "triangles of height ⅓ with edges at ±3π/4, but only every 6π. The k = 1 and k = 2 terms are the same picture "
        "moved by 2π and 4π and fill the gaps. The sum Y<sub>d</sub>(ω) has a triangle every 2π with edges at ±3π/4 "
        "&lt; π: no overlap, no aliasing.")


# ------------------------------------------------------------------ Lecture 31: upsampling
def fig_upsample_time():
    F = Fig("upsample-time", 680, 346, "the sequence 1 2 3 4 upsampled by 2 and by 3: zeros inserted after each sample")
    rows = [(78, 1, "x[n] = {1, 2, 3, 4}"), (184, 2, "U = 2: {1, 0, 2, 0, 3, 0, 4, 0}"),
            (290, 3, "U = 3: {1, 0, 0, 2, 0, 0, 3, 0, 0, 4, 0, 0}")]
    xs = [1, 2, 3, 4]
    x0, dx, amp = 210, 34, 13
    for yb, U, title in rows:
        F.text(14, yb - 30, title, anchor="start", size=12, bold=True, math=True)
        F.line(x0 - 20, yb, x0 + 12 * dx + 6, yb, w=1, op=0.8)
        for n in range(4 * U):
            v = xs[n // U] if n % U == 0 else 0
            X = x0 + n * dx
            F.text(X, yb + 16, str(n), size=10, c=MUTED)
            if v:
                F.line(X, yb, X, yb - amp * v, c=ACC, w=1.7)
                F.dot(X, yb - amp * v, 3.4, ACC)
                F.text(X + 6, yb - amp * v - 3, str(v), anchor="start", size=10)
            else:
                F.out.append(f'<circle cx="{f(X)}" cy="{f(yb)}" r="3" fill="{PAPER}" stroke="{HI}" stroke-width="1.4"/>')
        F.text(x0 - 26, yb + 16, "n", anchor="end", size=11, math=True, c=MUTED)
    F.text(14, 338, "filled: the original samples, now at n = 0, U, 2U, 3U · open red: the U − 1 zeros inserted after each one",
           anchor="start", size=11, c=MUTED)
    return F.html(
        "<strong>Upsampling in the time domain (Lecture 31, slide 3, with the instructor's ink).</strong> y[n] = x[n/U] "
        "when n is a multiple of U and 0 otherwise: the original samples spread out to every U-th index and U − 1 zeros "
        "fill the gaps. The length grows by the factor U.")


def fig_upsample_spectrum():
    F = Fig("upsample-spectrum", 680, 198, "DTFT of a triangle spectrum and of the signal upsampled by 3 and by 4")
    pw, ph = 186, 104
    xs = [44, 260, 476]
    tk = [(-PI, "−π"), (-PI / 2, "−π/2"), (0, "0"), (PI / 2, "π/2"), (PI, "π")]
    fn = lambda u: tri(u, PI / 2)
    items = [("(a) X" + SUBD, fn(W1), tk), ("(b) U = 3: X" + sub("d") + "(3ω)</tspan>", upsampled_spectrum(fn, W1, 3),
             [(-PI, "−π"), (-2 * PI / 3, "−2π/3"), (0, "0"), (2 * PI / 3, "2π/3"), (PI, "π")]),
             ("(c) U = 4: X" + sub("d") + "(4ω)</tspan>", upsampled_spectrum(fn, W1, 4), tk)]
    for x, (title, vals, ticks) in zip(xs, items):
        P = spanel(F, x, 46, pw, ph, (-PI, PI), (0, 1.18), ticks, title)
        P.hgrid(1)
        fillcurve(F, P, W1, vals, ACC)
        ylab(F, P, 1, "1")
    F.text(340, 190, "all panels: −π ≤ ω ≤ π; the height stays 1", size=11, c=MUTED)
    return F.html(
        "<strong>Upsampling in the frequency domain (Lecture 31, Figure 1 and slide 6; computed from Y<sub>d</sub>(ω) "
        "= X<sub>d</sub>(Uω)).</strong> (a) A triangle with edges at ±π/2. (b) Upsampling by 3 squeezes the frequency axis "
        "by 3: the central copy now ends at ±π/6, and the copies that sat at ±2π move in to ±2π/3. (c) Upsampling by 4: "
        "copies at 0, ±π/2 and ±π. U copies in all appear in one period; the U − 1 extra ones are images to be removed.")


def fig_upsample_example1():
    F = Fig("upsample-example1", 680, 198, "a dome spectrum and the spectra X(2 omega) and X(3 omega)")
    pw, ph = 186, 104
    xs = [44, 260, 476]
    fn = lambda u: dome(u, PI / 2)
    items = [("X" + SUBD + ": dome, edges ±π/2", fn(W1), [(-PI, "−π"), (-PI / 2, "−π/2"), (0, "0"), (PI / 2, "π/2"), (PI, "π")]),
             ("(a) Y" + SUBD + " = X" + sub("d") + "(2ω)</tspan>", upsampled_spectrum(fn, W1, 2),
              [(-PI, ""), (-3 * PI / 4, "−3π/4"), (-PI / 4, "−π/4"), (PI / 4, "π/4"), (3 * PI / 4, "3π/4"), (PI, "")]),
             ("(b) Z" + SUBD + " = X" + sub("d") + "(3ω)</tspan>", upsampled_spectrum(fn, W1, 3),
              [(-PI, "−π"), (-2 * PI / 3, "−2π/3"), (-PI / 6, ""), (PI / 6, "π/6"), (PI / 2, "π/2"), (5 * PI / 6, "5π/6"), (PI, "")])]
    for x, (title, vals, ticks) in zip(xs, items):
        P = spanel(F, x, 46, pw, ph, (-PI, PI), (0, 1.18), ticks, title)
        P.hgrid(1)
        fillcurve(F, P, W1, vals, ACC)
        ylab(F, P, 1, "1")
    F.text(340, 190, "all panels: −π ≤ ω ≤ π; the dome is drawn as a half-ellipse", size=11, c=MUTED)
    return F.html(
        "<strong>Example 1 (Lecture 31, slide 7): the instructor's ink, recomputed.</strong> (a) Upsampling by 2: the "
        "central dome shrinks to ±π/4 and the copy from 2π moves to π, so half-domes show from 3π/4 to π (and from −π to "
        "−3π/4). (b) Upsampling by 3: the central dome ends at ±π/6 and the copies centred at ±2π/3 run from π/2 to 5π/6. "
        "The height stays 1.")


def fig_interpolator_block():
    F = Fig("interpolator-block", 680, 150, "block diagram of an interpolator: upsampler followed by an interpolation filter")
    y = 62
    F.text(48, y + 5, "x[n]", anchor="end", math=True, size=15)
    F.line(54, y, 96, y, w=1.5, arrow=True)
    box(F, 100, y - 34, 130, 68, ["upsampler", "↑ U"], [13, 17])
    F.line(230, y, 300, y, w=1.5, arrow=True)
    F.text(265, y - 9, "y[n]", math=True, size=14)
    box(F, 304, y - 34, 230, 68, ["interpolation filter H" + sub("U") + "(ω)</tspan>",
                                  "low-pass, gain U, cutoff π/U"], [13, 12])
    F.line(534, y, 580, y, w=1.5, arrow=True)
    F.text(586, y + 5, "z[n]", anchor="start", math=True, size=15)
    F.text(74, y + 60, "rate f" + sub("s") + "</tspan>", size=11, c=MUTED)
    F.text(265, y + 60, "rate U f" + sub("s") + ", U copies</tspan>", size=11, c=MUTED)
    F.text(610, y + 60, "rate U f" + sub("s") + "</tspan>", size=11, c=MUTED)
    F.text(340, 142, "interpolator = insert zeros first, then fill them in with the low-pass filter", size=12, c=MUTED)
    return F.html(
        "<strong>The interpolator (Lecture 31, Figure 4 and slide 9).</strong> The upsampler inserts U − 1 zeros after "
        "each sample, which squeezes the spectrum and brings U − 1 images into −π ≤ ω ≤ π. The interpolation filter, "
        "an ideal low-pass filter with cutoff π/U and gain U, keeps only the central copy. It comes after the upsampler.")


def fig_interpolator_example():
    F = Fig("interpolator-example", 680, 420, "interpolator by 3 in frequency and in time")
    pw, ph = 186, 96
    xs = [44, 260, 476]
    fn = lambda u: tri(u, PI / 2)
    Y = upsampled_spectrum(fn, W1, 3)
    Z = Y * ideal_lpf_resp(W1, PI / 3, 3)
    tk = [(-PI, "−π"), (-PI / 3, "−π/3"), (0, "0"), (PI / 3, "π/3"), (PI, "π")]
    for x, (title, vals, ym, labs) in zip(xs, [("(a) X" + SUBD, fn(W1), 3.4, [(1, "1")]),
                                                ("(b) Y" + SUBD + " after ↑3", Y, 3.4, [(1, "1")]),
                                                ("(c) Z" + SUBD + " after H" + sub("3") + "(ω)</tspan>", Z, 3.4, [(3, "3")])]):
        P = spanel(F, x, 40, pw, ph, (-PI, PI), (0, ym), tk if x > 44 else
                   [(-PI, "−π"), (-PI / 2, "−π/2"), (0, "0"), (PI / 2, "π/2"), (PI, "π")], title)
        for v, s in labs:
            P.hgrid(v)
            ylab(F, P, v, s)
        if x == 260:
            d = f"M{f(P.X(-PI / 3))},{f(P.Y(0))} L{f(P.X(-PI / 3))},{f(P.Y(3))} L{f(P.X(PI / 3))},{f(P.Y(3))} L{f(P.X(PI / 3))},{f(P.Y(0))}"
            F.path(d, c=ACC2, w=1.2, dash="5 3")
            F.text(P.X(PI / 3) + 4, P.Y(3) + 12, "H" + sub("3") + "</tspan>", anchor="start", size=10, c=ACC2)
        fillcurve(F, P, W1, vals, ACC)
    # time domain
    tw, th = 186, 110
    ty = 236
    nx = np.arange(0, 11)
    nz = np.arange(0, 31)
    xv = interp_signal(nx)
    yv = np.zeros(31)
    yv[::3] = xv
    zv = interp_signal(nz, 3)
    for x, title, ns, vs, col, nmax in [(44, "(d) x[n]", nx, xv, ACC, 10.5), (260, "(e) y[n]: zeros inserted", nz, yv, ACC, 31.5),
                                        (476, "(f) z[n]: the gaps filled", nz, zv, ACC2, 31.5)]:
        P = Panel(F, x, ty, tw, th, (-0.5, nmax), (-1.7, 1.7))
        P.zero(op=0.8)
        F.text(x + tw / 2, ty - 10, title, size=12, bold=True)
        for nn in range(0, int(nmax) + 1, 5 if nmax < 20 else 15):
            F.line(P.X(nn), P.Y(-1.7), P.X(nn), P.Y(-1.7) + 4, w=1)
            F.text(P.X(nn), P.Y(-1.7) + 16, str(nn), size=10, c=MUTED)
        r = 2.6 if nmax < 20 else 1.9
        if col == ACC2:
            for n_, v_ in zip(ns, vs):
                keep = n_ % 3 == 0
                F.line(P.X(n_), P.Y(0), P.X(n_), P.Y(v_), c=ACC if keep else ACC2, w=1.3)
                F.dot(P.X(n_), P.Y(v_), r + (0.5 if keep else 0), ACC if keep else ACC2)
        else:
            P.stems(ns, vs, c=col, r=r, w=1.3)
    F.text(340, 392, "time signals: x[n] = cos(πn/4) + ½cos(3πn/5) and its ideal interpolation by 3, z[n] = cos(πn/12) + ½cos(πn/5);",
           size=11, c=MUTED)
    F.text(340, 408, "in (f) the blue stems at n = 0, 3, 6, … are the original samples, unchanged: z[3m] = x[m]", size=11, c=MUTED)
    return F.html(
        "<strong>An interpolator with U = 3 (after Lecture 31, Figures 2 and 3; computed).</strong> Top: (a) a triangle "
        "with edges at ±π/2; (b) upsampling squeezes it to ±π/6 and brings in two images, at ±2π/3; (c) the filter "
        "H<sub>3</sub> (dashed in b, cutoff π/3, gain 3) keeps the central copy, three times taller. Bottom: the same "
        "steps in time for a sum of two cosines. The zeros of (e) are replaced by the values the slower cosines take "
        "between the original samples, and the original samples keep their heights because of the gain U.")


def fig_rate_block():
    F = Fig("rate-conversion-block", 680, 150, "rate conversion by U over D: upsampler, one low-pass filter, downsampler")
    y = 62
    F.text(44, y + 5, "x[n]", anchor="end", math=True, size=15)
    F.line(50, y, 76, y, w=1.5, arrow=True)
    box(F, 80, y - 34, 106, 68, ["upsample", "↑ U"], [13, 17])
    F.line(186, y, 222, y, w=1.5, arrow=True)
    box(F, 226, y - 34, 226, 68, ["low-pass filter, gain U", "cutoff min(π/U, π/D)"], [13, 13])
    F.line(452, y, 488, y, w=1.5, arrow=True)
    box(F, 492, y - 34, 106, 68, ["downsample", "↓ D"], [13, 17])
    F.line(598, y, 624, y, w=1.5, arrow=True)
    F.text(630, y + 5, "y[n]", anchor="start", math=True, size=15)
    F.text(133, y + 60, "interpolation", size=11, c=MUTED)
    F.text(339, y + 60, "interpolation and anti-aliasing filter in one", size=11, c=MUTED)
    F.text(545, y + 60, "decimation", size=11, c=MUTED)
    F.text(340, 142, "new sampling rate (U/D)·f" + sub("s") + ", new sampling period (D/U)·T</tspan>", size=12, c=MUTED)
    return F.html(
        "<strong>Rate conversion by a non-integer factor R = U/D (Lecture 31, Figure 5 and slide 13).</strong> "
        "Interpolate first, then decimate. The interpolation filter (cutoff π/U, gain U) and the anti-aliasing filter "
        "(cutoff π/D) sit next to each other, so one low-pass filter with gain U and the smaller of the two cutoffs does "
        "both jobs.")


def fig_rate_order():
    F = Fig("rate-conversion-order", 680, 262, "rate conversion by 3/5 in the two orders, for a spectrum that fills the band")
    fn = lambda u: tri(u, PI)
    pw, ph = 186, 104
    xs = [44, 260, 476]
    good = rate_convert_spectrum(fn, W1, 3, 5)
    bad = decimate_then_interpolate(fn, W1, 3, 5)
    tk = [(-PI, "−π"), (-PI / 3, "−π/3"), (0, "0"), (PI / 3, "π/3"), (PI, "π")]
    P = spanel(F, xs[0], 50, pw, ph, (-PI, PI), (0, 1.18), [(-PI, "−π"), (-3 * PI / 5, "−3π/5"), (-PI / 5, "−π/5"), (PI / 5, "π/5"),
                                                            (3 * PI / 5, "3π/5"), (PI, "π")], "input X" + SUBD)
    P.hgrid(1)
    ylab(F, P, 1, "1")
    for e, c in ((PI / 5, HI), (3 * PI / 5, ACC2)):
        P.vgrid(e, c=c, op=0.9, w=1)
        P.vgrid(-e, c=c, op=0.9, w=1)
    fillcurve(F, P, W1, fn(W1), ACC)
    P = spanel(F, xs[1], 50, pw, ph, (-PI, PI), (0, 0.72), tk, "↑3, filter, ↓5 (right order)")
    P.hgrid(0.6)
    ylab(F, P, 0.6, "3/5")
    fillcurve(F, P, W1, good, ACC2)
    P = spanel(F, xs[2], 50, pw, ph, (-PI, PI), (0, 0.72), tk, "↓5 first, then ↑3 (wrong order)")
    P.hgrid(0.6)
    ylab(F, P, 0.6, "3/5")
    fillcurve(F, P, W1, bad, HI)
    F.text(340, 200, "right order: the output keeps all input frequencies up to 3π/5 (between the orange lines)", size=11, c=MUTED)
    F.text(340, 218, "wrong order: the anti-aliasing filter of ↓5 already removed everything above π/5 (red lines);", size=11, c=MUTED)
    F.text(340, 234, "in the output that loss is the empty band π/3 &lt; |ω| ≤ π", size=11, c=MUTED)
    return F.html(
        "<strong>Why interpolate before decimating (Lecture 31 §2, with U = 3 and D = 5; computed with ideal "
        "filters).</strong> The input spectrum fills the whole band. Upsampling first squeezes it by 3, so the shared "
        "cutoff π/5 corresponds to 3π/5 on the input's axis: everything the new rate (3/5)·f<sub>s</sub> can represent is "
        "kept. Downsampling first needs an anti-aliasing cutoff of π/5 on the input's own axis and throws away the band "
        "from π/5 to 3π/5 for good.")


def fig_rate_example2():
    F = Fig("rate-conversion-example2", 680, 404, "spectra in a rate converter by 2/5 and by 2/3 for a dome spectrum")
    fn = lambda u: dome(u, 2 * PI / 3)
    pw, ph = 186, 96
    xs = [44, 260, 476]
    G = upsampled_spectrum(fn, W1, 2)
    H5 = ideal_lpf_resp(W1, PI / 5, 2)
    Z5 = G * H5
    Y5 = rate_convert_spectrum(fn, W1, 2, 5)
    H3 = ideal_lpf_resp(W1, PI / 3, 2)
    Z3 = G * H3
    Y3 = rate_convert_spectrum(fn, W1, 2, 3)
    F.text(12, 22, "D = 5: rate 2/5", anchor="start", size=13, bold=True, c=ACC2)
    tk3 = [(-PI, "−π"), (-2 * PI / 3, "−2π/3"), (-PI / 3, "−π/3"), (PI / 3, "π/3"), (2 * PI / 3, "2π/3"), (PI, "π")]
    tk5 = [(-PI, "−π"), (-PI / 5, "−π/5"), (PI / 5, "π/5"), (PI, "π")]
    P = spanel(F, xs[0], 50, pw, ph, (-PI, PI), (0, 2.3), tk3, "(b) G" + SUBD + " = X" + sub("d") + "(2ω)</tspan>")
    P.hgrid(1)
    ylab(F, P, 1, "1")
    fillcurve(F, P, W1, G, ACC)
    P = spanel(F, xs[1], 50, pw, ph, (-PI, PI), (0, 2.3), tk5, "(c), (d) H(ω) and Z" + SUBD)
    P.hgrid(2)
    ylab(F, P, 2, "2")
    d = f"M{f(P.X(-PI / 5))},{f(P.Y(0))} L{f(P.X(-PI / 5))},{f(P.Y(2))} L{f(P.X(PI / 5))},{f(P.Y(2))} L{f(P.X(PI / 5))},{f(P.Y(0))}"
    F.path(d, c=ACC2, w=1.3, dash="5 3")
    fillcurve(F, P, W1, Z5, ACC)
    P = spanel(F, xs[2], 50, pw, ph, (-PI, PI), (0, 2.3), [(-PI, "−π"), (0, "0"), (PI, "π")], "(e) Y" + SUBD + " after ↓5")
    P.hgrid(0.4)
    ylab(F, P, 0.4, "2/5")
    fillcurve(F, P, W1, Y5, ACC)
    F.text(12, 220, "(f) D = 3: rate 2/3", anchor="start", size=13, bold=True, c=ACC2)
    tk = [(-PI, "−π"), (-PI / 3, "−π/3"), (PI / 3, "π/3"), (PI, "π")]
    P = spanel(F, xs[0], 248, pw, ph, (-PI, PI), (0, 2.3), [(-PI, "−π"), (-2 * PI / 3, "−2π/3"), (0, "0"), (2 * PI / 3, "2π/3"), (PI, "π")],
               "(given) X" + SUBD)
    P.hgrid(1)
    ylab(F, P, 1, "1")
    fillcurve(F, P, W1, fn(W1), ACC)
    P = spanel(F, xs[1], 248, pw, ph, (-PI, PI), (0, 2.3), tk, "H(ω) and Z" + SUBD)
    P.hgrid(2)
    ylab(F, P, 2, "2")
    d = f"M{f(P.X(-PI / 3))},{f(P.Y(0))} L{f(P.X(-PI / 3))},{f(P.Y(2))} L{f(P.X(PI / 3))},{f(P.Y(2))} L{f(P.X(PI / 3))},{f(P.Y(0))}"
    F.path(d, c=ACC2, w=1.3, dash="5 3")
    fillcurve(F, P, W1, Z3, ACC)
    P = spanel(F, xs[2], 248, pw, ph, (-PI, PI), (0, 2.3), [(-PI, "−π"), (0, "0"), (PI, "π")], "Y" + SUBD + " after ↓3")
    P.hgrid(2 / 3)
    ylab(F, P, 2 / 3, "2/3")
    fillcurve(F, P, W1, Y3, ACC)
    F.text(340, 394, "all panels: −π ≤ ω ≤ π; dashed: the filter H(ω), gain 2; the dome is drawn as a half-ellipse", size=11, c=MUTED)
    return F.html(
        "<strong>Example 2 (Lecture 31, slides 14–15): the instructor's ink, recomputed.</strong> The input is a dome of "
        "height 1 with edges at ±2π/3. Top, U = 2 and D = 5: upsampling squeezes the dome to ±π/3 and brings the copy "
        "from ±2π in to ±π; the filter (gain 2, cutoff min(π/2, π/5) = π/5) keeps only |ω| ≤ π/5 and doubles the height; "
        "downsampling by 5 stretches that slice over the whole band at height 2/5. Bottom, D = 3: the cutoff is "
        "min(π/2, π/3) = π/3, exactly the edge of the squeezed dome, so nothing is lost; the output is the whole dome, "
        "stretched to ±π, at height 2/3.")


# ------------------------------------------------------------------ Lecture 32: practical A/D and D/A
def fig_sample_hold():
    F = Fig("sample-and-hold", 680, 180, "sample-and-hold circuit: a switch, a resistor and a capacitor")
    y = 70
    F.text(70, y + 5, "x(t)", anchor="end", math=True, size=15)
    F.line(76, y, 140, y, w=1.6)
    F.dot(140, y, 3.4, INK)
    F.line(140, y, 196, y - 26, w=1.8)
    F.dot(200, y - 28, 3.4, INK)
    F.dot(200, y, 3.4, INK)
    F.text(200, y - 40, "hold", size=12)
    F.text(206, y + 22, "sample", size=12)
    F.line(200, y, 250, y, w=1.6)
    zz = [(250, y)]
    for i in range(6):
        zz.append((258 + i * 14, y + (-9 if i % 2 == 0 else 9)))
    zz.append((340, y))
    F.path("M" + " L".join(f"{f(a)},{f(b)}" for a, b in zz), w=1.6)
    F.text(295, y - 18, "R", math=True, size=14)
    F.line(340, y, 470, y, w=1.6)
    F.dot(420, y, 3.2, INK)
    F.line(420, y, 420, y + 30, w=1.6)
    F.line(398, y + 30, 442, y + 30, w=2.2)
    F.line(398, y + 40, 442, y + 40, w=2.2)
    F.line(420, y + 40, 420, y + 66, w=1.6)
    F.line(404, y + 66, 436, y + 66, w=1.6)
    F.line(410, y + 72, 430, y + 72, w=1.6)
    F.line(416, y + 78, 424, y + 78, w=1.6)
    F.text(452, y + 40, "C", math=True, size=14, anchor="start")
    F.text(476, y + 5, "x" + sub("sampled") + "(t)</tspan>", anchor="start", math=True, size=15)
    F.text(340, 172, "sample: the capacitor charges to x(t) · hold: no closed loop, the voltage stays while it is measured",
           size=11, c=MUTED)
    return F.html(
        "<strong>A sample-and-hold circuit (Lecture 32, Figure 1 and slide 4).</strong> With the switch in the "
        "\"sample\" position the capacitor charges to the instantaneous value of x(t); in the \"hold\" position it has no "
        "path to discharge, so the voltage stays put while it is measured and stored. This is the practical stand-in "
        "for multiplying by an impulse train.")


def quantize(x, bits=3, lo=-1.0, hi=1.0):
    """Uniform (mid-rise) quantizer with 2**bits levels on [lo, hi]."""
    L = 2 ** bits
    delta = (hi - lo) / L
    k = np.clip(np.floor((np.asarray(x, float) - lo) / delta), 0, L - 1)
    return lo + (k + 0.5) * delta


def fig_quantizer():
    F = Fig("quantizer", 680, 268, "a 3-bit uniform quantizer: output against input, and the quantization error")
    x = np.linspace(-1, 1, 2001)
    q = quantize(x)
    P = Panel(F, 70, 30, 250, 180, (-1, 1), (-1.05, 1.05))
    P.zero(op=0.7)
    P.vgrid(0, op=0.7)
    F.line(P.X(-1), P.Y(-1), P.X(1), P.Y(1), c=MUTED, w=1, dash="4 3")
    P.segments(x, q, c=ACC, w=2.0, jump=0.1)
    P.xticks([(-1, "−1"), (0, "0"), (1, "1")], size=10, dy=15)
    P.yticks([(-0.875, "−7Δ/2"), (0.875, "7Δ/2")], size=10)
    F.text(195, 22, "quantized value against input (8 levels)", size=12, bold=True)
    P2 = Panel(F, 400, 30, 250, 180, (-1, 1), (-0.2, 0.2))
    P2.zero(op=0.7)
    P2.hgrid(0.125)
    P2.hgrid(-0.125)
    P2.segments(x, q - x, c=HI, w=1.6, jump=0.1)
    P2.xticks([(-1, "−1"), (0, "0"), (1, "1")], size=10, dy=15)
    P2.yticks([(0.125, "Δ/2"), (-0.125, "−Δ/2")], size=10)
    F.text(525, 22, "error: quantized − input", size=12, bold=True)
    F.text(340, 260, "range [−1, 1], 3 bits: 2³ = 8 levels, step Δ = 2/8 = 0.25; the error stays within ±Δ/2", size=11, c=MUTED)
    return F.html(
        "<strong>A uniform quantizer (added here to illustrate Lecture 32, slide 5).</strong> Eight evenly spaced "
        "levels cover the range from −1 to 1, so each step is Δ = 0.25. Every input is rounded to the level in the middle "
        "of its step, and the quantization error never exceeds half a step. Each extra bit halves Δ.")


def zoh_signal(t):
    """A smooth signal for the ZOH figure (t in units of T)."""
    t = np.asarray(t, float)
    return 0.9 * np.cos(2 * PI * t / 14 + 0.3) + 0.45 * np.sin(2 * PI * t / 6.5) - 0.2


def fig_zoh_time():
    F = Fig("zoh-time", 680, 236, "zero-order hold: samples and the staircase rebuilt from them")
    n = np.arange(0, 21)
    xn = zoh_signal(n)
    tt = np.linspace(0, 21, 1200)
    P = Panel(F, 50, 34, 260, 150, (-0.5, 21), (-1.8, 1.8))
    P.zero(op=0.8)
    P.curve(tt[tt <= 20.5], zoh_signal(tt[tt <= 20.5]), c=MUTED, w=1.0, dash="3 3")
    P.stems(n, xn, c=ACC, r=2.4, w=1.3)
    F.text(180, 24, "x[n] = x(nT)", size=12, bold=True)
    P2 = Panel(F, 390, 34, 260, 150, (-0.5, 21), (-1.8, 1.8))
    P2.zero(op=0.8)
    P2.curve(tt, zoh_signal(tt), c=MUTED, w=1.0, dash="3 3")
    stair = []
    for k in range(21):
        stair += [(k, xn[k]), (k + 1, xn[k])]
    d = "M" + " L".join(f"{f(P2.X(a))},{f(P2.Y(b))}" for a, b in stair)
    F.path(d, c=ACC2, w=2.0)
    F.text(520, 24, "x" + sub("r") + "(t) = Σ x[n] g</tspan>" + sub("zoh") + "(t − nT)</tspan>", size=12, bold=True)
    for Pp in (P, P2):
        for k in (0, 5, 10, 15, 20):
            F.line(Pp.X(k), Pp.Y(-1.8), Pp.X(k), Pp.Y(-1.8) + 4, w=1)
            F.text(Pp.X(k), Pp.Y(-1.8) + 16, "0" if k == 0 else f"{k}T", size=10, c=MUTED)
    F.text(340, 226, "dashed grey: the analog signal that was sampled · each sample is held for one period T", size=11, c=MUTED)
    return F.html(
        "<strong>Zero-order hold D/A (after Lecture 32, Figure 2 and slide 10; computed).</strong> Instead of a sinc, "
        "each sample is turned into a pulse of height x[n] and width T. The result is a staircase: causal (each step "
        "uses only the current sample) and stable, but only an approximation of the analog signal, half a sample late "
        "on average.")


def fig_zoh_spectrum():
    F = Fig("zoh-spectrum", 680, 400, "zero-order hold in frequency: images, droop, the compensation filter and the result")
    Om = np.linspace(-3 * PI, 3 * PI, 2401)
    xs = xs_times_T(Om)
    g = gzoh_mag_over_T(Om)
    xr = xs * g
    hr = Hr(Om)
    out = xr * hr
    pw, ph = 268, 112
    tk = [(-2 * PI, "−2π/T"), (-PI, "−π/T"), (0, "0"), (PI, "π/T"), (2 * PI, "2π/T")]
    pos = [(56, 40), (380, 40), (56, 232), (380, 232)]
    P = spanel(F, *pos[0], pw, ph, (-3 * PI, 3 * PI), (0, 1.2), tk, "(a) T·|X" + sub("s") + "(Ω)| and |G</tspan>" + sub("zoh") + "(Ω)|/T</tspan>")
    P.hgrid(1)
    ylab(F, P, 1, "1")
    fillcurve(F, P, Om, xs, ACC)
    P.curve(Om, g, c=HI, w=1.5, dash="5 3")
    P = spanel(F, *pos[1], pw, ph, (-3 * PI, 3 * PI), (0, 1.2), tk, "(b) |X" + sub("r") + "(Ω)| = |X</tspan>" + sub("s") + "G</tspan>" + sub("zoh") + "|</tspan>")
    P.hgrid(1)
    ylab(F, P, 1, "1")
    fillcurve(F, P, Om, xr, ACC)
    P = spanel(F, *pos[2], pw, ph, (-3 * PI, 3 * PI), (0, 1.75), tk, "(c) |H" + sub("r") + "(Ω)| = 1/sinc(ΩT/2) on |Ω| &lt; π/T</tspan>")
    P.hgrid(1)
    P.hgrid(PI / 2)
    ylab(F, P, 1, "1")
    ylab(F, P, PI / 2, "π/2")
    P.segments(Om, hr, c=ACC2, w=1.9, jump=0.3)
    for e in (-PI, PI):
        F.line(P.X(e), P.Y(0), P.X(e), P.Y(PI / 2), c=ACC2, w=1.9)
    P = spanel(F, *pos[3], pw, ph, (-3 * PI, 3 * PI), (0, 1.2), tk, "(d) |X" + sub("r") + "(Ω) H</tspan>" + sub("r") + "(Ω)| = |X</tspan>" + sub("a") + "(Ω)|</tspan>")
    P.hgrid(1)
    ylab(F, P, 1, "1")
    fillcurve(F, P, Om, out, ACC)
    F.text(340, 392, "Ω axis in units of 1/T; the analog spectrum is a triangle of height 1 ending at 0.8π/T", size=11, c=MUTED)
    return F.html(
        "<strong>Zero-order hold in the frequency domain (after Lecture 32, Figure 3 and slides 11–14; computed).</strong> "
        "(a) The sampled spectrum has copies every 2π/T; the hold multiplies it by |G<sub>zoh</sub>| (dashed), a sinc with "
        "zeros at multiples of 2π/T. (b) The result: the central copy sags towards its edges (droop) and pieces of the "
        "neighbouring copies survive as images. (c) The compensation filter is the inverse sinc on |Ω| &lt; π/T and zero "
        "outside: 1 at Ω = 0, π/2 at the band edge. (d) It removes the images and undoes the droop.")


def fig_zoh_transition():
    F = Fig("zoh-transition", 680, 396, "room for the reconstruction filter's transition band in three cases")
    x0, x1 = 50, 640
    wr = (-5 * PI, 5 * PI)
    X = lambda u: x0 + (u - wr[0]) / (wr[1] - wr[0]) * (x1 - x0)
    sc = 52
    rows = [(96, "(a) sampled at the Nyquist rate: edge π/T, next copy starts at 2π/T − π/T = π/T", PI, 2 * PI, "width 0"),
            (222, "(b) sampled at twice the Nyquist rate: edge π/(2T), next copy at 3π/(2T)", PI / 2, 2 * PI, "width π/T"),
            (348, "(c) Nyquist-rate samples upsampled by U = 2: copies at 2πU/T = 4π/T, starting at 3π/T", PI, 4 * PI, "width 2π/T")]
    for r, (yb, title, edge, per, lab) in enumerate(rows):
        lab = {0: "width 0", 1: "π/T", 2: "2π/T"}[r]
        F.text(12, yb - 64, title, anchor="start", size=12, bold=True)
        F.line(x0 - 6, yb, x1 + 10, yb, w=1, op=0.8, arrow=True)
        F.text(x1 + 16, yb + 4, "Ω", math=True, size=13, anchor="start")
        for k in range(-4, 5):
            F.line(X(k * PI), yb - 3, X(k * PI), yb + 3, w=1)
            F.text(X(k * PI), yb + 17, "0" if k == 0 else pifrac(k, 1) + "/T", size=10, c=MUTED)
        for m in range(-3, 4):
            c = m * per
            if abs(c) - edge > 5 * PI:
                continue
            lo, hi = max(c - edge, wr[0]), min(c + edge, wr[1])
            if lo >= hi:
                continue
            col = ACC if m == 0 else MUTED
            us = np.linspace(lo, hi, 50)
            vs = np.maximum(0, 1 - np.abs(us - c) / edge)
            d = "M" + " L".join(f"{f(X(u))},{f(yb - sc * v)}" for u, v in zip(us, vs))
            F.path(d + f" L{f(X(hi))},{f(yb)} L{f(X(lo))},{f(yb)} Z", c="none", w=0, fill=col, fop=0.18)
            F.path(d, c=col, w=1.6)
        a, b = edge, per - edge
        if b > a:
            F.rect(X(a), yb - sc, X(b) - X(a), sc, fill=HI, stroke=None, fop=0.13)
            F.line(X(a), yb - 22, X(b), yb - 22, c=HI, w=1.3, both=True)
            F.text((X(a) + X(b)) / 2, yb - 28, lab, size=11, c=HI, bold=True)
        else:
            F.text(X(a) + 4, yb - sc + 6, lab, anchor="start", size=11, c=HI, bold=True)
    F.text(340, 388, "blue: the copy to keep · grey: copies the reconstruction filter must reject · red band: room for its transition",
           size=11, c=MUTED)
    return F.html(
        "<strong>How much room the analog reconstruction filter has (Lecture 32 §3, slides 16–18; worked and computed "
        "here).</strong> T is the period at which x<sub>a</sub>(t) was sampled. (a) At the Nyquist rate the copies touch "
        "and the filter would have to be ideal. (b) Oversampling by 2 opens a gap of π/T. (c) If the samples cannot be "
        "taken faster, upsampling by U before the zero-order hold moves the neighbouring copies out to 2πU/T: the gap "
        "becomes 2π(U − 1)/T.")


FIGS = [fig_downsample_slide10, fig_upsample_time, fig_upsample_spectrum, fig_upsample_example1, fig_interpolator_block,
        fig_interpolator_example, fig_rate_block, fig_rate_order, fig_rate_example2, fig_sample_hold, fig_quantizer,
        fig_zoh_time, fig_zoh_spectrum, fig_zoh_transition]

MARK = re.compile(r"^(> )?<!--[ \t]*fig:([a-z0-9-]+)[ \t]*-->[ \t]*$", re.M)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    made = {}
    for fn in FIGS:
        name, html = fn()
        assert "\n" not in html.rstrip("\n"), name
        made[name] = html.rstrip("\n")
        with open(os.path.join(out, name + ".html"), "w", encoding="utf-8") as fh:
            fh.write(html)
        print(f"{name:26s} {len(html) / 1024:6.1f} kB")
    for page in sys.argv[2:]:
        text = open(page, encoding="utf-8").read()
        used = []

        def rep(m):
            if m.group(2) not in made:
                return m.group(0)
            used.append(m.group(2))
            return (m.group(1) or "") + made[m.group(2)]
        open(page, "w", encoding="utf-8").write(MARK.sub(rep, text))
        print(f"inlined into {page}: {used}")


if __name__ == "__main__":
    main()
