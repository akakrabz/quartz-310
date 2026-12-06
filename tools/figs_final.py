#!/usr/bin/env python3
"""Figures for the practice final (content/exams/final/practice-final.md).

Usage:  python3 -B tools/figs_final.py OUTDIR [PAGE.md ...]

Writes OUTDIR/<name>.html, each a single-line <figure class="ece-fig"> block. With page arguments, every marker
line `<!-- fig:<name> -->` (or `> <!-- fig:<name> -->` inside a callout) of those pages is replaced by the figure,
in place. Needs numpy only. The drawing class comes from figs_l24_27.py and the plot helpers from figs_l28_30.py
and figs_l31_32.py (keep all four files). Every curve is computed from the formulas; the spectra are also used
by tools/verify_final.py.
"""
import math
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs_l24_27 import ACC, ACC2, HI, INK, MUTED, Fig, f, ladder_df2, partial_butterfly  # noqa: E402
from figs_l28_30 import Panel, tri, periodic, downsampled_spectrum  # noqa: E402
from figs_l31_32 import spanel, fillcurve, ylab, upsampled_spectrum, ideal_lpf_resp, SUBD, sub  # noqa: E402

PI = math.pi

# ------------------------------------------------------------------ shared with verify_final.py
def P12_SHAPE(u):
    """X_d of problem 12: a triangle of height 1 with edges at +-pi/2."""
    return tri(u, PI / 2)


def decimated_spectrum(fn, w, D):
    """Ideal anti-aliasing low-pass (gain 1, cutoff pi/D), then down by D."""
    return downsampled_spectrum(lambda u: fn(u) * (np.abs(u) <= PI / D + 1e-12), w, D)


BUTTERFLY_ANSWERS = {
    "a": np.exp(-2j * PI * 2 / 8),        # length-8 stage, row 14 -> 10: lower -> upper, k = 2
    "b": -np.exp(-2j * PI * 1 / 8),       # length-8 stage, row 5 -> 5: lower -> lower, k = 1
    "c": np.exp(-2j * PI * 5 / 16),       # last stage, row 13 -> 5: lower -> upper, k = 5
    "d": 1,                               # last stage, row 2 -> 10: upper -> lower
}

W1 = (np.arange(1440) + 0.5) / 1440 * 2 * PI - PI


# ------------------------------------------------------------------ Problem 7 (solution)
def fig_sampling():
    F = Fig("pf-sampling", 680, 236, "spectra for practice-final problem 7: the analog triangle, the sampled spectrum with the digital high-pass filter, and the analog output")
    pw, ph = 186, 112
    xs = [44, 260, 476]
    # (a) X_a against f in Hz
    fr = np.linspace(-500, 500, 1001)
    P = spanel(F, xs[0], 60, pw, ph, (-500, 500), (0, 1.25), [(-400, "−400"), (0, "0"), (400, "400")],
               "(a) X" + sub("a") + "</tspan> against f (Hz)")
    fillcurve(F, P, fr, np.maximum(0, 1 - np.abs(fr) / 400), ACC)
    ylab(F, P, 1, "1")
    # (b) X_d at T = 1 ms, with the high-pass filter
    wr = np.linspace(-3 * PI, 3 * PI, 2401)
    xd = sum(np.maximum(0, 1 - np.abs(wr - 2 * PI * k) / (0.8 * PI)) for k in range(-2, 3))
    P = spanel(F, xs[1], 60, pw, ph, (-3 * PI, 3 * PI), (0, 1.25),
               [(-2 * PI, "−2π"), (-0.8 * PI, ""), (0, "0"), (0.8 * PI, "0.8π"), (2 * PI, "2π")], "(b) X" + SUBD + ", T = 1 ms")
    for lo, hi in ((-PI, -PI / 2), (PI / 2, PI)):
        F.rect(P.X(lo), P.Y(1.12), P.X(hi) - P.X(lo), P.Y(0) - P.Y(1.12), fill=HI, stroke=None, fop=0.13)
    fillcurve(F, P, wr, xd, ACC)
    P.vgrid(-PI, op=0.8)
    P.vgrid(PI, op=0.8)
    ylab(F, P, 1, "1000")
    F.text(P.X(0.75 * PI), P.Y(1.18), "H" + SUBD, size=11, c=HI)
    # (c) Y_a
    ya = np.where(np.abs(fr) > 250, np.maximum(0, 1 - np.abs(fr) / 400), 0.0)
    P = spanel(F, xs[2], 60, pw, ph, (-500, 500), (0, 1.25), [(-400, ""), (-250, ""), (0, "0"), (250, "250"), (400, "400")],
               "(c) Y" + sub("a") + "</tspan> against f (Hz)")
    fillcurve(F, P, fr, ya, ACC)
    ylab(F, P, 1, "1")
    F.text(340, 222, "(b): shaded = passband of the digital high-pass, π/2 &lt; |ω| ≤ π; dotted lines at ±π",
           size=11, c=MUTED)
    return F.html(
        "<strong>Problem 7(b)–(c), solution sketch.</strong> (a) The triangle X<sub>a</sub>, height 1, band edge 400 Hz. "
        "(b) Sampling at 1 kHz puts its edges at ±2π·400/1000 = ±0.8π, with copies every 2π and height 1/T = 1000; "
        "the copy at 2π starts at 1.2π, so nothing overlaps. The digital high-pass keeps π/2 &lt; |ω| ≤ π. "
        "(c) The ideal D/A maps ω back to f = ω/(2πT) and multiplies by T: the two outer pieces of the triangle, "
        "250 Hz &lt; |f| ≤ 400 Hz, at height 1.")


# ------------------------------------------------------------------ Problem 9 (question)
def fig_butterfly():
    return partial_butterfly(
        "pf-butterfly", "part of a 16-point decimation-in-time FFT with four unknown branch weights a to d",
        stages=[[(1, 5), (10, 14)], [(2, 10), (5, 13)]],
        marks=[(0, 14, 10, "a", 0.74, (-2, 15)), (0, 5, 5, "b", 0.5, (0, -7)), (1, 13, 5, "c", 0.22, (-14, 2)),
               (1, 2, 10, "d", 0.17, (12, -2))],
        caption="<strong>Problem 9(a): part of a 16-point radix-2 DIT FFT.</strong> Four butterflies are drawn, two in "
                "each of the last two stages. Rows are numbered 0 to 15 from the top; the small numbers are the index "
                "k inside each shaded group.")


# ------------------------------------------------------------------ Problem 10 (solution)
def fig_df2():
    F = Fig("pf-df2", 420, 214, "direct form II flow graph of y[n] = y[n-1]/2 - y[n-2]/4 + 2x[n] - x[n-2]")
    ladder_df2(F, 140, 52, ["2", None, "−1"], ["1/2", "−1/4"], dx=70, gmath=False)
    return F.html("<strong>Problem 10(c), solution: direct form II.</strong> Feedback gains ½ and −¼ on the left, "
                  "output gains 2 (top branch) and −1 (second delay) on the right; c<sub>1</sub> = 0 removes a branch, "
                  "not the delay. Two delays.")


# ------------------------------------------------------------------ Problem 12 (solution)
def fig_multirate():
    F = Fig("pf-multirate", 680, 372, "spectra for practice-final problem 12: the original triangle, downsampled by 2, decimated by 3, and upsampled by 2")
    pw, ph = 268, 104
    tk = [(-PI, "−π"), (-PI / 2, "−π/2"), (0, "0"), (PI / 2, "π/2"), (PI, "π")]
    fn = P12_SHAPE
    panels = [
        (44, 48, "X" + SUBD + " (given)", fn(W1), 1.0, "1", tk),
        (372, 48, "(a) x[2n]: Y" + SUBD, downsampled_spectrum(fn, W1, 2), 0.5, "½", tk),
        (44, 222, "(b) decimator, D = 3: W" + SUBD, decimated_spectrum(fn, W1, 3), 1 / 3, "⅓", tk),
        (372, 222, "(c) upsampled by 2: V" + SUBD, upsampled_spectrum(fn, W1, 2), 1.0, "1",
         [(-PI, "−π"), (-3 * PI / 4, "−3π/4"), (-PI / 4, "−π/4"), (PI / 4, "π/4"), (3 * PI / 4, "3π/4"), (PI, "π")]),
    ]
    for (x, y, title, vals, top, lab, ticks) in panels:
        P = spanel(F, x, y, pw, ph, (-PI, PI), (0, 1.18), ticks, title)
        P.hgrid(top)
        fillcurve(F, P, W1, vals, ACC)
        ylab(F, P, top, lab)
    P = Panel(F, 44, 222, pw, ph, (-PI, PI), (0, 1.18))
    ylab(F, P, 1 / 9, "1/9", side="right")
    F.text(340, 364, "all panels: −π ≤ ω ≤ π, one period", size=11, c=MUTED)
    return F.html(
        "<strong>Problem 12(a)–(c), solution sketches.</strong> (a) Downsampling by 2 stretches the triangle to ±π and "
        "halves its height; neighbouring copies just touch at ±π, so there is no aliasing. (b) The anti-aliasing filter "
        "(cutoff π/3) cuts the triangle where it has fallen to ⅓; downsampling by 3 stretches that piece to ±π and "
        "divides by 3: height ⅓ at 0, 1/9 at ±π. (c) Upsampling by 2 squeezes the axis: the triangle ends at ±π/4 and "
        "an image appears around ±π (from 3π/4 on). The interpolation filter (cutoff π/2, gain 2) removes the image.")


FIGS = [fig_sampling, fig_butterfly, fig_df2, fig_multirate]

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
        print(f"{name:20s} {len(html) / 1024:6.1f} kB")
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
