#!/usr/bin/env python3
"""Figures for the Quiz 3 review page (content/exams/quiz-3.md): direct-form diagrams for HW11 and
the practice quiz, a partial FFT diagram, and two wrapped phase plots of GLP filters.

Usage:  python3 -B tools/figs_quiz3.py OUTDIR [PAGE.md]

Writes OUTDIR/<name>.html, each a single-line <figure class="ece-fig"> block. With a second
argument, every marker line `<!-- fig:<name> -->` (or `> <!-- fig:<name> -->` inside a callout) of
that page is replaced by the figure, in place. Needs numpy and tools/figs_l24_27.py (the drawing
helpers). The phase plots are computed from actual filters, nothing is traced.
"""
import math
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs_l24_27 import ACC2, HI, INK, MUTED, Fig, ladder_df1, ladder_df2, partial_butterfly  # noqa: E402

PI = math.pi


# ------------------------------------------------------------------ direct forms
def fig_hw11_df():
    F = Fig("q3-hw11-df", 680, 206, "direct form I and II flow graphs of y[n] = y[n-1]/4 - y[n-2] + x[n] - 4x[n-2]")
    cs, bs = ["1", None, "−4"], ["1/4", "−1"]
    for fn, ox, title in ((ladder_df1, 80, "Direct form I"), (ladder_df2, 458, "Direct form II")):
        fn(F, ox, 62, cs, bs, dx=68, title=title, gmath=False)
    return F.html("<strong>HW11 #3(b), (c): y[n] = ¼y[n−1] − y[n−2] + x[n] − 4x[n−2].</strong> "
                  "c<sub>0</sub> = 1, c<sub>1</sub> = 0 (no branch), c<sub>2</sub> = −4; b<sub>1</sub> = ¼, b<sub>2</sub> = −1. "
                  "Direct form I: two delays on x[n] and two on y[n], four in all. Direct form II: the same gains "
                  "around one shared delay line, two delays. Drawn in the lecture's flow-graph style; the homework "
                  "draws gains as triangles and delays as boxes.")


def fig_hw11_p4():
    F = Fig("q3-hw11-p4", 420, 262, "the direct form II diagram of homework 11 problem 4, redrawn")
    ladder_df2(F, 140, 52, ["3/2", "−1", "1/3", "1"], ["1/2", "1", "−3"], dx=70, gmath=False)
    return F.html("<strong>HW11 #4: the given direct form II diagram (redrawn as a flow graph).</strong> "
                  "Feedback gains on the left: ½, 1, −3 from the first, second and third delay. Output gains on the "
                  "right: 3/2 on the top branch, then −1, ⅓, 1. The highlighted column is the delay line; its top node is v[n].")


def fig_p8_df():
    F = Fig("q3-p8-df", 680, 262, "direct form I and II flow graphs of y[n] = -y[n-2]/2 + 2x[n] + 3x[n-1] - x[n-3]")
    cs, bs = ["2", "3", None, "−1"], [None, "−1/2"]
    for fn, ox, title in ((ladder_df1, 80, "Direct form I"), (ladder_df2, 458, "Direct form II")):
        fn(F, ox, 62, cs, bs, dx=68, title=title, gmath=False)
    return F.html("<strong>Problem 8: y[n] = −½y[n−2] + 2x[n] + 3x[n−1] − x[n−3].</strong> "
                  "c = (2, 3, 0, −1), b<sub>1</sub> = 0, b<sub>2</sub> = −½. Missing terms remove a branch, not a delay. "
                  "Direct form I: 3 + 2 = 5 delays. Direct form II: max(2, 3) = 3 delays.")


def fig_p9_df2():
    F = Fig("q3-p9-df2", 420, 262, "a direct form II diagram with three delays to be read")
    ladder_df2(F, 140, 52, ["1", None, "−2", "4"], ["−1/3", None, "1/2"], dx=70, gmath=False)
    return F.html("<strong>Problem 9: a direct form II diagram.</strong> Gains are written next to their branches; "
                  "where no branch is drawn, that coefficient is 0. The highlighted column is the delay line.")


# ------------------------------------------------------------------ FFT diagram
BUTTERFLY_ANSWERS = {
    "a": np.exp(-2j * PI * 1 / 8),       # length-8 stage, rows 13 -> 9: lower -> upper, k = 1
    "b": -np.exp(-2j * PI * 3 / 16),     # last stage, row 11 -> 11: lower -> lower, k = 3
    "c": 1,                              # last stage, rows 7 -> 15: upper -> lower
    "d": -np.exp(-2j * PI * 2 / 8),      # length-8 stage, row 6 -> 6: lower -> lower, k = 2
    "e": np.exp(-2j * PI * 7 / 16),      # last stage, rows 15 -> 7: lower -> upper, k = 7
}


def fig_butterfly():
    return partial_butterfly(
        "q3-butterfly", "part of a 16-point decimation-in-time FFT with five unknown branch weights a to e",
        stages=[[(2, 6), (9, 13)], [(3, 11), (7, 15)]],
        marks=[(0, 13, 9, "a", 0.74, (-2, 15)), (0, 6, 6, "d", 0.5, (0, -7)), (1, 11, 11, "b", 0.3, (0, -7)),
               (1, 7, 15, "c", 0.86, (5, -9)), (1, 15, 7, "e", 0.9, (-12, 17))],
        caption="<strong>Problem 3: part of a 16-point radix-2 DIT FFT.</strong> Four butterflies are drawn, two in "
                "each of the last two stages. Rows are numbered 0 to 15 from the top; the small numbers are the "
                "index k inside each shaded group.")


# ------------------------------------------------------------------ wrapped phase plots
def hw12_filter():
    """A length-7 symmetric filter whose amplitude is R = x(x + sqrt(3)/2)(x + 2), x = cos(w):
    positive on [0, pi/2), negative on (pi/2, 5pi/6), positive on (5pi/6, pi]."""
    r = math.sqrt(3) / 2
    # x^3 + (2 + r) x^2 + 2 r x  with  x^3 = (3cos w + cos 3w)/4,  x^2 = (1 + cos 2w)/2
    a0 = (2 + r) / 2
    a1 = 3 / 4 + 2 * r
    a2 = (2 + r) / 2
    a3 = 1 / 4
    return np.array([a3 / 2, a2 / 2, a1 / 2, a0, a1 / 2, a2 / 2, a3 / 2])


P11_FILTER = np.array([1, 3, 0, -3, -1])


def glp_parts(h):
    h = np.asarray(h, dtype=float)
    N = len(h)
    if np.allclose(h, h[::-1]):
        alpha = 0.0
    elif np.allclose(h, -h[::-1]):
        alpha = PI / 2
    else:
        raise ValueError("not symmetric or antisymmetric")
    M = (N - 1) / 2

    def R(w):
        w = np.atleast_1d(np.asarray(w, dtype=float))
        H = (h[None, :] * np.exp(-1j * w[:, None] * np.arange(N)[None, :])).sum(axis=1)
        return (H * np.exp(-1j * (alpha - M * w))).real

    return M, alpha, R


def phase_pieces(h):
    """Break (-pi, pi) at the zeros of the amplitude (jumps of pi) and at the wraps (jumps of 2 pi).
    Returns (pieces, breaks): pieces = [(a, b, value at a+, value at b-)], breaks = [(w, kind, left, right)]."""
    M, alpha, R = glp_parts(h)
    grid = np.linspace(-PI, PI, 400001)[1:-1]
    r = R(grid)
    zeros = []
    idx = np.where(np.sign(r[:-1]) * np.sign(r[1:]) < 0)[0]
    for i in idx:
        lo, hi = grid[i], grid[i + 1]
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if np.sign(R(lo)[0]) * np.sign(R(mid)[0]) <= 0:
                hi = mid
            else:
                lo = mid
        zeros.append(0.5 * (lo + hi))
    if alpha != 0.0 and not any(abs(z) < 1e-9 for z in zeros):
        zeros.append(0.0)                                   # odd amplitude: sign change at 0 (grid may miss it)
    zeros = sorted(z for z in zeros)
    edges = [-PI] + zeros + [PI]
    breaks = [(z, "zero") for z in zeros]
    for a, b in zip(edges[:-1], edges[1:]):
        s = np.sign(R(0.5 * (a + b))[0])
        base = alpha + (PI if s < 0 else 0.0)               # unwrapped phase = base - M w on this interval
        m_lo = math.floor((base - M * b - PI) / (2 * PI)) - 1
        m_hi = math.ceil((base - M * a - PI) / (2 * PI)) + 1
        for m in range(m_lo, m_hi + 1):
            if M == 0:
                continue
            w = (base - (2 * m + 1) * PI) / M
            if a + 1e-9 < w < b - 1e-9:
                breaks.append((w, "wrap"))
    breaks.sort()
    pts = [-PI] + [w for w, _ in breaks] + [PI]
    wrap = lambda v: (v + PI) % (2 * PI) - PI
    pieces = []
    for a, b in zip(pts[:-1], pts[1:]):
        mid = 0.5 * (a + b)
        s = np.sign(R(mid)[0])
        v = wrap(alpha + (PI if s < 0 else 0.0) - M * mid)
        pieces.append((a, b, v + M * (mid - a), v - M * (b - mid)))
    out = []
    for k, (w, kind) in enumerate(breaks):
        out.append((w, kind, pieces[k][3], pieces[k + 1][2]))
    return pieces, out


def phase_plot(name, label, h, caption, xticks, w=640, hgt=318, legend=True):
    if not legend:
        hgt -= 28
    F = Fig(name, w, hgt, label)
    x0, x1, yt, yb = 64, w - 34, 34, hgt - (58 if legend else 30)
    X = lambda om: x0 + (om + PI) / (2 * PI) * (x1 - x0)
    Y = lambda ph: yt + (PI - ph) / (2 * PI) * (yb - yt)
    F.line(x0 - 8, Y(0), x1 + 16, Y(0), w=1.1, arrow=True)
    F.line(X(0), yb + 14, X(0), yt - 16, w=1.1, arrow=True)
    F.text(x1 + 20, Y(0) + 4, "ω", anchor="start", math=True, size=15)
    F.text(X(0) + 8, yt - 12, "∠H<tspan dy=\"4\" style=\"font-size:9px\">d</tspan><tspan dy=\"-4\">(ω)</tspan>", anchor="start", math=True, size=14)
    for val, txt in ((PI, "π"), (PI / 2, "π/2"), (-PI / 2, "−π/2"), (-PI, "−π")):
        F.line(x0, Y(val), x1, Y(val), c=MUTED, w=0.7, dash="2 4", op=0.7)
        F.text(x0 - 8, Y(val) + 4, txt, anchor="end", size=12)
    for val, txt in xticks:
        F.line(X(val), Y(0) - 4, X(val), Y(0) + 4, w=1.1)
        F.text(X(val), yb + 20, txt, size=12)
    pieces, breaks = phase_pieces(h)
    for (bw, kind, left, right) in breaks:
        if not legend:
            F.line(X(bw), Y(left), X(bw), Y(right), c=MUTED, w=1.2, dash="2 4")
        elif kind == "wrap":
            F.line(X(bw), Y(left), X(bw), Y(right), c=MUTED, w=1.2, dash="5 4")
        else:
            F.line(X(bw), Y(left), X(bw), Y(right), c=HI, w=1.8)
    for (a, b, va, vb) in pieces:
        F.line(X(a), Y(va), X(b), Y(vb), c=INK, w=2.2)
    if legend:
        yl = hgt - 14
        F.line(x0 + 6, yl, x0 + 34, yl, c=HI, w=1.8)
        F.text(x0 + 40, yl + 4, "jump of π", anchor="start", size=12)
        F.line(x0 + 150, yl, x0 + 178, yl, c=MUTED, w=1.2, dash="5 4")
        F.text(x0 + 184, yl + 4, "jump of 2π (the plot wraps from −π to π)", anchor="start", size=12)
    return F.html(caption)


def tick(num, den, neg=False):
    s = "π" if num == 1 else f"{num}π"
    s = s if den == 1 else f"{s}/{den}"
    return ((-1 if neg else 1) * num * PI / den, ("−" if neg else "") + s)


def fig_hw12_phase():
    xt = [tick(1, 1, True), tick(5, 6, True), tick(2, 3, True), tick(1, 2, True), tick(1, 3, True),
          tick(1, 3), tick(1, 2), tick(2, 3), tick(5, 6), tick(1, 1)]
    return phase_plot(
        "q3-hw12-phase", "the phase response of homework 12 problem 2, redrawn: slope minus 3, jumps of pi at pi/2 and 5pi/6",
        hw12_filter(),
        "<strong>HW12 #2: the given phase response (redrawn).</strong> Straight pieces of slope −3. The plot wraps "
        "from −π to π at ω = π/3 and 2π/3 (dashed in the handout as well). It jumps by π at ω = π/2 and at a "
        "frequency the handout does not label: the line that starts from π at 2π/3 reaches π/2 at 5π/6. "
        "The picture is odd in ω. Computed here from a length-7 symmetric filter with zeros at π/2 and 5π/6.", xt)


def fig_p11_phase():
    xt = [tick(1, 1, True), tick(3, 4, True), tick(1, 2, True), tick(1, 4, True), tick(1, 4), tick(1, 2), tick(3, 4), tick(1, 1)]
    return phase_plot(
        "q3-p11-phase", "phase response of a generalized linear-phase filter for problem 11",
        P11_FILTER,
        "<strong>Problem 11: the phase response of a GLP FIR filter with real coefficients.</strong> "
        "Vertical lines join the two sides of each discontinuity.", xt, legend=False)


FIGS = [fig_hw11_df, fig_hw11_p4, fig_hw12_phase, fig_butterfly, fig_p8_df, fig_p9_df2, fig_p11_phase]

MARK = re.compile(r"^(> )?<!--[ \t]*fig:([a-z0-9-]+)[ \t]*-->[ \t]*$", re.M)


def main():
    if len(sys.argv) not in (2, 3):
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
    if len(sys.argv) == 3:
        page = sys.argv[2]
        text = open(page, encoding="utf-8").read()
        used = []

        def sub(m):
            used.append(m.group(2))
            return (m.group(1) or "") + made[m.group(2)]
        new = MARK.sub(sub, text)
        open(page, "w", encoding="utf-8").write(new)
        print(f"inlined into {page}: {used}")


if __name__ == "__main__":
    main()
