#!/usr/bin/env python3
"""Figures for Lectures 28-30: linear-phase FIR filters, the window method, downsampling.

Usage:  python3 -B tools/figs_l28_30.py OUTDIR

Writes OUTDIR/<name>.html, each a single-line <figure class="ece-fig"> block, to be inlined
where a page has the marker <!-- fig:<name> --> (tools/assemble.py does this when OUTDIR is
tools/figs). Needs numpy only. The drawing class and the colours come from figs_l24_27.py
(currentColor and the CSS variables --accent, --accent2, --hi, --muted, --paper), so the
figures follow the light and dark themes. Every curve, stem and number is computed here from
the lectures' formulas; nothing is traced from the slides. The functions that compute the
filters are also used by tools/verify_l28_30.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figs_l24_27 import ACC, ACC2, HI, INK, MUTED, PAPER, Fig, f  # noqa: E402

PI = math.pi
MINUS = "−"


# ------------------------------------------------------------------ filters (shared with verify_l28_30.py)
def ideal_lpf(wc, m):
    """sin(wc m)/(pi m), with the value wc/pi at m = 0; m may be a half-integer grid."""
    m = np.asarray(m, float)
    safe = np.where(m == 0, 1.0, m)
    return np.where(m == 0, wc / PI, np.sin(wc * safe) / (PI * safe))


def window(name, N):
    n = np.arange(N)
    if name == "rectangular":
        return np.ones(N)
    if name == "hamming":
        return 0.54 - 0.46 * np.cos(2 * PI * n / (N - 1))
    if name == "hann":
        return 0.5 - 0.5 * np.cos(2 * PI * n / (N - 1))
    if name == "bartlett":
        return np.where(n <= (N - 1) / 2, 2 * n / (N - 1), 2 - 2 * n / (N - 1))
    if name == "blackman":
        return 0.42 - 0.5 * np.cos(2 * PI * n / (N - 1)) + 0.08 * np.cos(4 * PI * n / (N - 1))
    raise ValueError(name)


def window_lpf(wc, N, name="rectangular"):
    """Window method, low-pass: shift the ideal response by (N-1)/2, multiply by the window."""
    return ideal_lpf(wc, np.arange(N) - (N - 1) / 2) * window(name, N)


def freqz(h, w):
    """DTFT of the causal sequence h at the frequencies w."""
    n = np.arange(len(h))
    return np.exp(-1j * np.outer(np.atleast_1d(w), n)) @ np.asarray(h, complex)


def amplitude(h, w, odd=False):
    """Real amplitude response A(w) of a symmetric (odd=False) or antisymmetric (odd=True) filter."""
    a = (len(h) - 1) / 2
    H = freqz(h, w) * np.exp(1j * a * np.atleast_1d(w))
    return (H / 1j).real if odd else H.real


def stopband_peak(h, wc, grid=1 << 15):
    """Largest |H| after the first dip of the magnitude beyond wc: (level, frequency, first dip).
    Returns None when the magnitude has no dip before pi (it never comes back up)."""
    w = np.arange(grid + 1) * PI / grid
    M = np.abs(np.fft.rfft(h, 2 * grid))
    d = np.diff(M)
    dips = np.where((d[1:] > 0) & (d[:-1] <= 0))[0] + 1
    dips = dips[(w[dips] > wc) & (dips < grid - 8)]          # a dip at pi itself is not a null
    if len(dips) == 0:
        return None
    k = dips[0]
    j = k + int(np.argmax(M[k:]))
    return M[j], w[j], w[k]


def transition_band(h, wc, grid=1 << 15):
    """(wp, ws): the gain leaves 1 - delta at wp and first reaches delta at ws, delta = stopband peak."""
    w = np.arange(grid + 1) * PI / grid
    M = np.abs(np.fft.rfft(h, 2 * grid))
    delta = stopband_peak(h, wc, grid)[0]
    ws = w[np.where(M <= delta)[0][0]]
    k = int(np.searchsorted(w, wc))
    wp = w[np.where(M[:k] >= 1 - delta)[0][-1]]
    return wp, ws


def group_delay(h, w, dw=1e-5):
    """-d(phase)/dw by a centred difference of the unwrapped phase."""
    w = np.atleast_1d(w)
    p = np.angle(freqz(h, w + dw) / freqz(h, w - dw))
    return -p / (2 * dw)


# ------------------------------------------------------------------ small drawing helpers
def mn(v, fmt):
    return format(v, fmt).replace("-", MINUS)


def pifrac(num, den):
    """Label of num*pi/den."""
    if num == 0:
        return "0"
    s = MINUS if num < 0 else ""
    num = abs(num)
    g = math.gcd(num, den)
    num, den = num // g, den // g
    return s + ("" if num == 1 else str(num)) + "π" + ("" if den == 1 else f"/{den}")


def simplify(pts, tol=0.12):
    """Ramer-Douglas-Peucker on pixel coordinates: drop points that lie within tol px of the polyline."""
    if len(pts) < 3:
        return list(pts)
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        (x1, y1), (x2, y2) = pts[a], pts[b]
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1e-12
        best, bi = 0.0, None
        for i in range(a + 1, b):
            d = abs((pts[i][0] - x1) * dy - (pts[i][1] - y1) * dx) / L
            if d > best:
                best, bi = d, i
        if bi is not None and best > tol:
            keep[bi] = True
            stack += [(a, bi), (bi, b)]
    return [p for p, k in zip(pts, keep) if k]


class Panel:
    """A rectangular plot area inside a Fig, with data coordinates."""

    def __init__(self, F, x, y, w, h, xr, yr):
        self.F, self.x, self.y, self.w, self.h, self.xr, self.yr = F, x, y, w, h, xr, yr

    def X(self, u):
        return self.x + (u - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.w

    def Y(self, v):
        return self.y + self.h - (v - self.yr[0]) / (self.yr[1] - self.yr[0]) * self.h

    def frame(self):
        self.F.rect(self.x, self.y, self.w, self.h, stroke=INK, sw=1)

    def zero(self, op=0.75):
        self.F.line(self.x, self.Y(0), self.x + self.w, self.Y(0), w=1, op=op)

    def hgrid(self, v, c=MUTED, dash="3 3", op=0.6, w=0.6):
        self.F.line(self.x, self.Y(v), self.x + self.w, self.Y(v), c=c, w=w, dash=dash, op=op)

    def vgrid(self, u, c=MUTED, dash="3 3", op=0.6, w=0.6):
        self.F.line(self.X(u), self.y, self.X(u), self.y + self.h, c=c, w=w, dash=dash, op=op)

    def xticks(self, ticks, size=11, dy=16, c=MUTED):
        for u, s in ticks:
            self.F.line(self.X(u), self.y + self.h, self.X(u), self.y + self.h + 4, w=1)
            if s:
                self.F.text(self.X(u), self.y + self.h + dy, s, size=size, c=c)

    def yticks(self, ticks, size=11, c=MUTED):
        for v, s in ticks:
            self.F.line(self.x - 4, self.Y(v), self.x, self.Y(v), w=1)
            if s:
                self.F.text(self.x - 7, self.Y(v) + 4, s, anchor="end", size=size, c=c)

    def title(self, s, size=12, dy=-8, bold=True, c=INK):
        self.F.text(self.x + self.w / 2, self.y + dy, s, size=size, bold=bold, c=c)

    def curve(self, us, vs, c=ACC, w=1.6, dash=None, fill=None, fop=None):
        lo, hi = min(self.yr), max(self.yr)
        xy = simplify([(self.X(u), self.Y(min(max(v, lo), hi))) for u, v in zip(us, vs)])
        pts = [f"{f(px)},{f(py)}" for px, py in xy]
        self.F.path("M" + " L".join(pts), c=c, w=w, dash=dash, fill=fill or "none", fop=fop)

    def segments(self, us, vs, c=ACC, w=1.6, jump=None):
        """Like curve, but the line is broken wherever consecutive values differ by more than jump."""
        us, vs = list(us), list(vs)
        start = 0
        for i in range(1, len(us) + 1):
            if i == len(us) or abs(vs[i] - vs[i - 1]) > jump:
                if i - start > 1:
                    self.curve(us[start:i], vs[start:i], c=c, w=w)
                start = i

    def stems(self, ns, vs, c=ACC, r=2.6, w=1.5):
        for n, v in zip(ns, vs):
            self.F.line(self.X(n), self.Y(0), self.X(n), self.Y(v), c=c, w=w)
            self.F.dot(self.X(n), self.Y(v), r, c)


def db(x, floor=1e-9):
    return 20 * np.log10(np.maximum(np.abs(x), floor))


W_HALF = [(0, "0"), (PI / 4, "π/4"), (PI / 2, "π/2"), (3 * PI / 4, "3π/4"), (PI, "π")]
W_FULL = [(-PI, "−π"), (-PI / 2, "−π/2"), (0, "0"), (PI / 2, "π/2"), (PI, "π")]


# ------------------------------------------------------------------ Lecture 28: why shift before cutting
L28_N, L28_WC = 25, PI / 3


def naive_and_shifted():
    n = np.arange(L28_N)
    return ideal_lpf(L28_WC, n), ideal_lpf(L28_WC, n - (L28_N - 1) / 2)


def fig_truncate_vs_shift():
    F = Fig("fir-truncate-vs-shift", 680, 400,
            "impulse response, magnitude and phase of the ideal low-pass filter cut at n = 0 and cut after a shift by 12")
    naive, shifted = naive_and_shifted()
    w = np.linspace(0, PI, 361)
    cols = [(58, 176), (292, 160), (504, 160)]
    rows = [(46, 124), (236, 124)]
    F.text(cols[0][0] + cols[0][1] / 2, 16, "impulse response", size=12, bold=True)
    F.text(cols[1][0] + cols[1][1] / 2, 16, "magnitude in dB", size=12, bold=True)
    F.text(cols[2][0] + cols[2][1] / 2, 16, "phase (principal value)", size=12, bold=True)
    for r, (h, name, col) in enumerate(((naive, "cut at n = 0: the first 25 causal samples", HI),
                                         (shifted, "shifted by α = 12, then cut: symmetric about n = 12", ACC))):
        y0, ph = rows[r]
        F.text(12, y0 - 10, name, anchor="start", size=12, c=col, bold=True)
        P = Panel(F, cols[0][0], y0, cols[0][1], ph, (-1, 25), (-0.1, 0.38))
        P.zero()
        P.stems(np.arange(L28_N), h, c=col, r=2.2, w=1.3)
        P.xticks([(k, str(k)) for k in (0, 6, 12, 18, 24)])
        P.yticks([(0, "0"), (1 / 3, "1/3")])
        F.text(P.x + P.w + 4, P.Y(0) + 4, "n", math=True, size=12, anchor="start")
        H = freqz(h, w)
        P = Panel(F, cols[1][0], y0, cols[1][1], ph, (0, PI), (-45, 5))
        P.frame()
        for d in (0, -20, -40):
            P.hgrid(d)
        P.yticks([(0, "0"), (-20, "−20"), (-40, "−40")])
        P.xticks(W_HALF)
        P.curve(w, db(H), c=col)
        P = Panel(F, cols[2][0], y0, cols[2][1], ph, (0, PI), (-PI * 1.08, PI * 1.08))
        P.frame()
        P.hgrid(0)
        P.yticks([(PI, "π"), (0, "0"), (-PI, "−π")])
        P.xticks(W_HALF)
        wf = np.linspace(0, PI, 1441)
        P.segments(wf, np.angle(freqz(h, wf)), c=col, w=1.2, jump=2.0)
    F.text(292 + 80, 392, "ω (rad/sample)", size=11, c=MUTED)
    F.text(504 + 80, 392, "ω (rad/sample)", size=11, c=MUTED)
    Hn = freqz(naive, w)
    sp = stopband_peak(shifted, L28_WC)
    return F.html(
        "<strong>Cutting the ideal low-pass response two ways (Lecture 28, Figures 1 and 2; computed, N = 25, "
        "ω<sub>c</sub> = π/3).</strong> Top: the first 25 causal samples. The passband gain is only "
        f"{abs(Hn[0]):.2f} ({mn(db(Hn[0]), '.1f')} dB), the stopband leaks at {abs(Hn[-1]):.2f} "
        f"({mn(db(Hn[-1]), '.1f')} dB), and the phase bends. Bottom: the same ideal response shifted right by 12 "
        f"before cutting. The passband is near 0 dB, the largest stopband lobe is {mn(db(sp[0]), '.1f')} dB, and the "
        "phase is a straight line of slope −12 that wraps from −π to π and jumps by π at each null of the "
        "magnitude. The notes plot −π to π; the magnitude is even and the phase odd, so 0 to π shows everything.")


def fig_group_delay_compare():
    F = Fig("fir-group-delay", 680, 212, "group delay of the truncated and of the shifted low-pass filter")
    naive, shifted = naive_and_shifted()
    w = np.linspace(0.002, PI - 0.002, 600)
    gn = group_delay(naive, w)
    P = Panel(F, 70, 26, 560, 140, (0, PI), (-4, 17))
    P.frame()
    for v in (0, 4, 8, 12):
        P.hgrid(v)
    P.yticks([(0, "0"), (4, "4"), (8, "8"), (12, "12")])
    P.xticks([(k * PI / 6, pifrac(k, 6)) for k in range(7)])
    P.vgrid(L28_WC, c=ACC2, dash="5 3", op=0.9, w=1)
    F.text(P.X(L28_WC) + 5, P.y + P.h - 8, "ω" + '<tspan dy="3" style="font-size:9px">c</tspan>', anchor="start", size=12, c=ACC2, math=True)
    P.curve(w, gn, c=HI, w=1.6)
    P.curve([0, PI], [12, 12], c=ACC, w=2)
    F.text(P.X(0.62 * PI), P.Y(12) - 8, "shifted, then cut: 12 samples at every frequency", size=12, c=ACC, halo=True)
    F.text(P.X(0.66 * PI), P.Y(4.4), "cut at n = 0: a different delay for every frequency", size=12, c=HI, halo=True)
    F.text(P.x + P.w / 2, 204, "ω (rad/sample)", size=11, c=MUTED)
    F.vtext(22, P.y + P.h / 2, "group delay (samples)", size=11)
    hi = gn[w < PI / 4].max()
    return F.html(
        "<strong>Group delay of the two filters of the previous figure (computed).</strong> "
        "τ<sub>gd</sub>(ω) = −d∠H<sub>d</sub>(ω)/dω. The shifted filter delays every frequency by "
        "α = (N − 1)/2 = 12 samples. The filter cut at n = 0 delays the frequencies below π/4 by amounts between "
        f"0 and {hi:.1f} samples, reaches {gn.max():.1f} samples at the cutoff and {mn(gn.min(), '.1f')} samples just "
        "beyond it, so the parts of a signal do not stay lined up. (A negative group delay is not a filter that "
        "predicts the future; it only says how the phase bends there.)")


# ------------------------------------------------------------------ Lecture 28: the four types
GLP_EXAMPLES = [
    ("Type I", "even symmetry, odd N", [1, 2, 3, 2, 1], False),
    ("Type II", "even symmetry, even N", [1, -2, -2, 1], False),
    ("Type III", "odd symmetry, odd N", [1, 2, 0, -2, -1], True),
    ("Type IV", "odd symmetry, even N", [1, 2, -2, -1], True),
]


def fig_glp_four_types():
    F = Fig("glp-four-types", 680, 378, "impulse responses and amplitude responses of the four linear-phase FIR filter types")
    w = np.linspace(0, PI, 181)
    pw = 128
    xs = [44 + i * 162 for i in range(4)]
    for i, (name, desc, h, odd) in enumerate(GLP_EXAMPLES):
        h = np.array(h, float)
        N, a = len(h), (len(h) - 1) / 2
        F.text(xs[i] + pw / 2, 18, name, size=13, bold=True)
        F.text(xs[i] + pw / 2, 34, desc, size=11, c=MUTED)
        P = Panel(F, xs[i], 50, pw, 100, (-0.7, 4.7), (-3.1, 4.1))
        P.zero()
        P.vgrid(a, c=ACC2, dash="5 3", op=0.95, w=1.1)
        P.stems(np.arange(N), h, c=ACC)
        for n in range(N):
            F.line(P.X(n), 156, P.X(n), 160, w=1)
            F.text(P.X(n), 172, str(n), size=10, c=MUTED)
            lab = str(int(h[n])).replace("-", MINUS)
            F.text(P.X(n), P.Y(h[n]) + (-7 if h[n] >= 0 else 15), lab, size=11, halo=True)
        F.line(P.x, 156, P.x + P.w, 156, w=0.8, op=0.5)
        F.text(P.x + P.w + 3, 172, "n", size=11, math=True, anchor="start", c=MUTED)
        F.text(P.X(a), 190, "centre α = " + ("2" if a == 2 else "3/2"), size=11, c=ACC2)
        A = amplitude(h, w, odd)
        top = 10.0
        Q = Panel(F, xs[i], 218, pw, 108, (0, PI), (-top, top))
        Q.frame()
        Q.hgrid(0, c=INK, dash=None, op=0.6, w=0.8)
        Q.xticks([(0, "0"), (PI / 2, "π/2"), (PI, "π")])
        Q.yticks([(-8, "−8"), (0, "0"), (8, "8")] if i == 0 else [(-8, ""), (0, ""), (8, "")])
        Q.curve(w, A, c=ACC, w=1.8)
        for u in (0, PI):
            forced = abs(A[0 if u == 0 else -1]) < 1e-9
            if forced:
                F.out.append(f'<circle cx="{f(Q.X(u))}" cy="{f(Q.Y(0))}" r="5" fill="none" stroke="{HI}" stroke-width="2"/>')
        zeros = [("0" if u == 0 else "π") for u in (0, PI) if abs(A[0 if u == 0 else -1]) < 1e-9]
        note = "no forced zero" if not zeros else "always 0 at ω = " + " and ".join(zeros)
        F.text(xs[i] + pw / 2, 364, note, size=11, c=HI if zeros else MUTED)
    F.text(10, 56, "h[n]", anchor="start", size=12, math=True)
    F.text(10, 212, "A(ω)", anchor="start", size=12, math=True)
    return F.html(
        "<strong>The four types, with the slides' examples (Lecture 28, slides 14–21; computed).</strong> "
        "Top: h<sub>1</sub> = {1, 2, 3, 2, 1}, h<sub>2</sub> = {1, −2, −2, 1}, h<sub>3</sub> = {1, 2, 0, −2, −1}, "
        "h<sub>4</sub> = {1, 2, −2, −1}; the dashed line is the centre of symmetry α = (N − 1)/2, which falls "
        "between two samples when N is even. Bottom: the real amplitude A(ω) in H<sub>d</sub>(ω) = A(ω)e<sup>−jαω</sup> "
        "(Types I, II) or A(ω)·j·e<sup>−jαω</sup> (Types III, IV). The red circles mark the values that the symmetry "
        "forces to zero whatever the coefficients are: they decide which of low-pass, high-pass, band-pass and "
        "band-stop each type can be.")


EX3 = [("(b) {1, 3, 1}", "Type I", [1, 3, 1], False), ("(a) {2, 0, 0, −2}", "Type IV", [2, 0, 0, -2], True),
       ("(d) {3, 1, 1, 3}", "Type II", [3, 1, 1, 3], False)]


def fig_glp_phase():
    F = Fig("glp-phase-types", 680, 372, "amplitude and phase responses of three filters: strict linear phase and generalized linear phase")
    w = np.linspace(-PI, PI, 721)
    pw = 170
    xs = [56 + i * 212 for i in range(3)]
    verdict = ["A never changes sign: strict linear phase", "offset π/2 and π jumps: GLP only", "A changes sign: GLP only"]
    for i, (name, typ, h, odd) in enumerate(EX3):
        h = np.array(h, float)
        a = (len(h) - 1) / 2
        F.text(xs[i] + pw / 2, 18, f"{name} · {typ}", size=13, bold=True)
        A = amplitude(h, w, odd)
        P = Panel(F, xs[i], 34, pw, 116, (-PI, PI), (-9, 9))
        P.frame()
        P.hgrid(0, c=INK, dash=None, op=0.6, w=0.8)
        P.vgrid(0)
        P.xticks(W_FULL)
        P.yticks([(-8, "−8"), (0, "0"), (8, "8")])
        P.curve(w, A, c=ACC, w=1.8)
        Q = Panel(F, xs[i], 206, pw, 116, (-PI, PI), (-PI * 1.1, PI * 1.1))
        Q.frame()
        Q.hgrid(0, c=INK, dash=None, op=0.6, w=0.8)
        Q.vgrid(0)
        Q.xticks(W_FULL)
        Q.yticks([(PI, "π"), (PI / 2, "π/2"), (0, "0"), (-PI / 2, "−π/2"), (-PI, "−π")])
        wf = np.linspace(-PI, PI, 2881)
        wf = wf[np.abs(amplitude(h, wf, odd)) > 1e-3]
        ph = np.angle(freqz(h, wf))
        ue = min(PI, 1.1 * PI / a)
        Q.curve([-ue, ue], [a * ue, -a * ue], c=MUTED, w=1, dash="4 3")
        Q.segments(wf, ph, c=HI, w=1.9, jump=1.0)
        F.text(xs[i] + pw / 2, 354, verdict[i], size=11, c=MUTED)
    F.text(10, 30, "A(ω)", anchor="start", size=12, math=True)
    F.text(10, 202, "∠H" + '<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">(ω)</tspan>', anchor="start", size=12, math=True)
    h = np.array([3.0, 1, 1, 3])
    wz = 2 * math.acos(math.sqrt(2 / 3))
    return F.html(
        "<strong>Example 3 in pictures (Lecture 28, slide 27; computed).</strong> Top: the real amplitude; bottom: the "
        "phase (red) against the pure delay line −αω (dashed, drawn where it fits in the frame). {1, 3, 1}: A(ω) = 3 + 2cos ω "
        "stays positive, so the phase is exactly −ω. {2, 0, 0, −2}: A(ω) = 4 sin(3ω/2), the factor j lifts the line by π/2, "
        "and each sign change of A (at ω = 0 and ±2π/3) adds a jump of π. {3, 1, 1, 3}: A(ω) = 6cos(3ω/2) + 2cos(ω/2) "
        f"changes sign at ω = ±{wz / PI:.3f}π, where the phase jumps by π. In all three the slope between jumps is −α, "
        "so the group delay is α = (N − 1)/2 samples.")


# ------------------------------------------------------------------ Lecture 29: windows
WIN_ORDER = [("rectangular", "rectangular", INK), ("bartlett", "Bartlett", ACC2), ("hann", "Hann", ACC),
             ("hamming", "Hamming", HI), ("blackman", "Blackman", MUTED)]


def fig_window_shapes():
    F = Fig("window-shapes", 680, 252, "rectangular, Bartlett, Hann, Hamming and Blackman windows of length 25")
    N = 25
    P = Panel(F, 60, 22, 420, 180, (-0.8, 24.8), (0, 1.12))
    P.zero()
    F.line(P.x, P.Y(1), P.x + P.w, P.Y(1), c=MUTED, w=0.6, dash="3 3", op=0.6)
    P.yticks([(0, "0"), (0.5, "0.5"), (1, "1")])
    P.xticks([(k, str(k)) for k in (0, 4, 8, 12, 16, 20, 24)])
    F.text(P.x + P.w + 6, P.Y(0) + 4, "n", math=True, size=12, anchor="start")
    n = np.arange(N)
    for key, _, col in WIN_ORDER:
        wv = window(key, N)
        P.curve(n, wv, c=col, w=1.3 if key != "rectangular" else 1.1, dash=None)
        for k in n:
            F.dot(P.X(k), P.Y(wv[k]), 2.1, col)
    lx, ly = 506, 44
    rows = [("rectangular", "all samples 1"), ("Bartlett", "straight ramps, ends 0"), ("Hann", "raised cosine, ends 0"),
            ("Hamming", "raised cosine, ends 0.08"), ("Blackman", "two cosines, ends 0")]
    for i, ((key, lab, col), (_, note)) in enumerate(zip(WIN_ORDER, rows)):
        y = ly + i * 34
        F.line(lx, y, lx + 26, y, c=col, w=2)
        F.dot(lx + 13, y, 2.6, col)
        F.text(lx + 34, y + 4, lab, anchor="start", size=12, bold=True)
        F.text(lx + 34, y + 18, note, anchor="start", size=11, c=MUTED)
    F.text(P.x + P.w / 2, 240, "w[n] for N = 25: every window is symmetric about n = (N − 1)/2 = 12, where it equals 1", size=11, c=MUTED)
    return F.html(
        "<strong>The windows of Lecture 29, N = 25 (eqs. 2–6; computed).</strong> All are symmetric about the middle "
        "sample, so multiplying a symmetric impulse response by any of them keeps it symmetric. The tapered windows "
        "weight the middle samples fully and the end samples little: Hamming ends at 0.08, while Bartlett, Hann and "
        "Blackman end at exactly 0, so their first and last samples contribute nothing.")


def fig_window_method_steps():
    F = Fig("window-method-steps", 680, 350, "the three steps of the window method: ideal response, shift, window")
    N, wc = 25, PI / 3
    a = (N - 1) // 2
    x0, x1 = 86, 646
    nr = (-19, 37)
    X = lambda n: x0 + (n - nr[0]) / (nr[1] - nr[0]) * (x1 - x0)
    rows = [(70, "1", "ideal d[n]", "two-sided, never ends"), (196, "2", "shift: g[n] = d[n − 12]", "still infinite, centred on n = 12"),
            (322, "3", "window: h[n] = g[n]·w[n]", "25 samples, causal, symmetric")]
    sc = 150.0
    for r, (yb, num, lab, note) in enumerate(rows):
        F.out.append(f'<circle cx="20" cy="{f(yb - 50)}" r="9" fill="none" stroke="{ACC2}" stroke-width="1.4"/>')
        F.text(20, yb - 45.5, num, size=12, c=ACC2, bold=True)
        F.text(36, yb - 46, lab, anchor="start", size=12, bold=True)
        F.text(x1, yb - 46, note, anchor="end", size=11, c=MUTED)
        if r >= 1:
            F.rect(X(-0.5), yb - 60, X(N - 0.5) - X(-0.5), 80, fill=ACC, stroke=None, fop=0.08, rx=3)
        F.line(x0 - 6, yb, x1 + 6, yb, w=1, op=0.75)
        for n in range(nr[0], nr[1] + 1):
            c0 = n if r == 0 else n - a
            v = float(ideal_lpf(wc, c0))
            if r == 2:
                if not 0 <= n < N:
                    continue
                vw = v * float(window("hamming", N)[n])
                F.line(X(n), yb, X(n), yb - sc * v, c=MUTED, w=1, op=0.9)
                F.out.append(f'<circle cx="{f(X(n))}" cy="{f(yb - sc * v)}" r="2.4" fill="none" stroke="{MUTED}" stroke-width="1.1"/>')
                F.line(X(n), yb, X(n), yb - sc * vw, c=ACC, w=1.6)
                F.dot(X(n), yb - sc * vw, 2.5, ACC)
            else:
                col = HI if (r == 0 and n < 0) or (r == 1 and not 0 <= n < N) else ACC
                F.line(X(n), yb, X(n), yb - sc * v, c=col, w=1.4)
                F.dot(X(n), yb - sc * v, 2.3, col)
        for n in (-18, -12, -6, 0, 6, 12, 18, 24, 30, 36):
            F.line(X(n), yb, X(n), yb + 3, w=1)
            F.text(X(n), yb + 15, str(n).replace("-", MINUS), size=10, c=MUTED)
        F.text(x1 + 12, yb + 4, "n", math=True, size=12, anchor="start")
        if r < 2:
            F.text(x0 - 12, yb - 8, "⋯", size=14, c=MUTED, anchor="end")
            F.text(x1 + 12, yb - 12, "⋯", size=14, c=MUTED, anchor="start")
    F.text(X(-9), 70 - 26, "n &lt; 0: non-causal", size=11, c=HI)
    F.text(X(31), 196 - 26, "cut away in step 3", size=11, c=HI)
    F.text(X(-9), 196 - 26, "cut away in step 3", size=11, c=HI)
    F.text(X(30.5), 322 - 30, "filled: Hamming window", size=11, c=ACC)
    F.text(X(30.5), 322 - 16, "open: rectangular window", size=11, c=MUTED)
    return F.html(
        "<strong>The window method in three steps (Lecture 29, slide 4; computed for a low-pass filter with "
        "ω<sub>c</sub> = π/3 and N = 25).</strong> Step 1: the inverse DTFT of the ideal response, d[n] = sin(ω<sub>c</sub>n)/(πn). "
        "Step 2: shift it right by α = (N − 1)/2 = 12, so that the 25 samples from n = 0 to 24 (shaded) are centred on the peak. "
        "Step 3: multiply by a window that is zero outside 0 ≤ n ≤ 24. The rectangular window keeps the 25 samples as they are; "
        "the Hamming window also shrinks the ones near the two ends. Either way h[n] = h[24 − n]: a Type I filter with a "
        "group delay of 12 samples.")


def fig_window_method_lpf():
    F = Fig("window-method-lpf", 680, 432, "magnitude responses in dB of length-25 low-pass filters designed with four windows")
    N, wc = 25, PI / 3
    w = np.linspace(0, PI, 521)
    order = [("rectangular", "(a) rectangular window"), ("hamming", "(b) Hamming window"),
             ("bartlett", "(c) Bartlett window"), ("hann", "(d) Hann window")]
    for i, (key, title) in enumerate(order):
        px, py = 66 + (i % 2) * 318, 30 + (i // 2) * 200
        P = Panel(F, px, py, 270, 140, (0, PI), (-100, 8))
        P.frame()
        for d in (0, -20, -40, -60, -80):
            P.hgrid(d)
        P.yticks([(0, "0"), (-20, "−20"), (-40, "−40"), (-60, "−60"), (-80, "−80")])
        P.xticks(W_HALF)
        P.title(title)
        h = window_lpf(wc, N, key)
        P.vgrid(wc, c=ACC2, dash="5 3", op=0.9, w=1)
        P.curve(w, db(freqz(h, w)), c=ACC, w=1.6)
        sp = stopband_peak(h, wc)
        if sp is not None:
            lev = float(db(sp[0]))
            F.line(P.X(wc) + 4, P.Y(lev), P.x + P.w, P.Y(lev), c=HI, w=1, dash="5 3")
            F.text(P.x + P.w - 5, P.Y(lev) - 5, f"largest stopband lobe {mn(lev, '.1f')} dB", anchor="end", size=11, c=HI, halo=True)
            wp, ws = transition_band(h, wc)
            F.rect(P.X(wp), P.y, P.X(ws) - P.X(wp), P.h, fill=ACC2, stroke=None, fop=0.13)
            F.text(P.X(ws) - 4, P.Y(-88), f"transition {(ws - wp) / PI:.3f}π", anchor="end", size=11, c=ACC2, halo=True)
        else:
            g1, g2 = float(db(freqz(h, PI / 2)[0])), float(db(freqz(h, PI)[0]))
            F.text(P.x + P.w - 5, P.Y(g1) - 12, f"no nulls: {mn(g1, '.1f')} dB at π/2,", anchor="end", size=11, c=HI, halo=True)
            F.text(P.x + P.w - 5, P.Y(g2) - 6, f"{mn(g2, '.1f')} dB at π", anchor="end", size=11, c=HI, halo=True)
        F.text(P.X(wc) - 4, P.Y(-66), "ω" + '<tspan dy="3" style="font-size:9px">c</tspan>', anchor="end", size=12, c=ACC2, math=True)
    F.text(66 + 135, 424, "ω (rad/sample)", size=11, c=MUTED)
    F.text(384 + 135, 424, "ω (rad/sample)", size=11, c=MUTED)
    F.vtext(18, 200, "|H" + '<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">(ω)| in dB</tspan>', size=12)
    return F.html(
        "<strong>One low-pass design, four windows (Lecture 29, Figure 1; computed, N = 25, ω<sub>c</sub> = π/3, "
        "all on the same dB scale).</strong> The rectangular window gives the steepest fall and the weakest stopband; "
        "Hamming the strongest stopband of the four and the widest transition; Hann and Bartlett lie between. "
        "The shaded transition band is measured here from where the gain leaves 1 − δ to where it first reaches δ, with δ the "
        "largest stopband lobe. The Bartlett design has no nulls, so its stopband has no clear edge. Dashed vertical line: ω<sub>c</sub>.")


def fig_window_method_length():
    F = Fig("window-method-length", 680, 246, "effect of the filter length on a window-method low-pass filter")
    wc = PI / 3
    w = np.linspace(0, PI, 1041)
    for i, (key, title) in enumerate((("rectangular", "rectangular window"), ("hamming", "Hamming window"))):
        px = 66 + i * 318
        P = Panel(F, px, 30, 270, 150, (0, PI), (-90, 8))
        P.frame()
        for d in (0, -20, -40, -60, -80):
            P.hgrid(d)
        P.yticks([(0, "0"), (-20, "−20"), (-40, "−40"), (-60, "−60"), (-80, "−80")])
        P.xticks(W_HALF)
        P.title(title)
        P.vgrid(wc, c=ACC2, dash="5 3", op=0.9, w=1)
        for N, col, wd in ((25, MUTED, 1.5), (101, ACC, 1.3)):
            h = window_lpf(wc, N, key)
            P.curve(w, db(freqz(h, w)), c=col, w=wd)
        l25 = float(db(stopband_peak(window_lpf(wc, 25, key), wc)[0]))
        l101 = float(db(stopband_peak(window_lpf(wc, 101, key), wc)[0]))
        F.text(P.x + P.w - 6, P.y + 16, f"N = 25: {mn(l25, '.1f')} dB", anchor="end", size=11, c=INK, halo=True)
        F.text(P.x + P.w - 6, P.y + 31, f"N = 101: {mn(l101, '.1f')} dB", anchor="end", size=11, c=ACC, halo=True)
        F.text(px + 135, 214, "ω (rad/sample)", size=11, c=MUTED)
    F.line(246, 236, 272, 236, c=MUTED, w=2)
    F.text(278, 240, "N = 25", anchor="start", size=12)
    F.line(356, 236, 382, 236, c=ACC, w=2)
    F.text(388, 240, "N = 101", anchor="start", size=12)
    F.vtext(18, 105, "|H" + '<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">(ω)| in dB</tspan>', size=12)
    return F.html(
        "<strong>A longer filter narrows the transition band but does not lower the tallest stopband lobe (computed, "
        "ω<sub>c</sub> = π/3).</strong> Going from N = 25 to N = 101 makes the fall about four times steeper with either "
        "window, while the largest stopband lobe (the number printed in each panel) stays near −21 dB for the rectangular "
        "window and near −53 dB for the Hamming window. The lobes do get narrower, and with the rectangular window the "
        "later ones are lower.")


# ------------------------------------------------------------------ Lecture 29: other filters from a low-pass
def hpf_odd(wc, N, name):
    """High-pass, odd N: (delta[n - alpha] - shifted ideal low-pass) times the window."""
    a = (N - 1) // 2
    d = -ideal_lpf(wc, np.arange(N) - a)
    d[a] += 1.0
    return d * window(name, N)


def bpf(wl, wu, N, name):
    """Band-pass by modulation: 2 cos(w0 (n - alpha)) times the shifted ideal low-pass with cutoff (wu - wl)/2."""
    m = np.arange(N) - (N - 1) / 2
    return 2 * np.cos((wl + wu) / 2 * m) * ideal_lpf((wu - wl) / 2, m) * window(name, N)


def fig_hpf_from_lpf():
    F = Fig("hpf-from-lpf", 680, 300, "a length-31 high-pass filter obtained as delta minus a low-pass filter")
    N, wc = 31, PI / 3
    lp = window_lpf(wc, N, "hamming")
    hp = hpf_odd(wc, N, "hamming")
    n = np.arange(N)
    for i, (h, title, col) in enumerate(((lp, "low-pass h" + '<tspan dy="3" style="font-size:9px">lpf</tspan><tspan dy="-3">[n]</tspan>', MUTED),
                                         (hp, "high-pass h[n] = δ[n − 15] − h" + '<tspan dy="3" style="font-size:9px">lpf</tspan><tspan dy="-3">[n]</tspan>', ACC))):
        P = Panel(F, 46, 34 + i * 142, 280, 92, (-1, 31), (-0.42, 0.78))
        P.zero()
        P.stems(n, h, c=col, r=2.1, w=1.3)
        P.xticks([(k, str(k)) for k in (0, 5, 10, 15, 20, 25, 30)], size=10, dy=14)
        P.yticks([(0, "0"), (2 / 3, "2/3")] if i else [(0, "0"), (1 / 3, "1/3")])
        F.text(P.x, P.y - 12, title, anchor="start", size=12, bold=True)
        F.text(P.x + P.w + 4, P.Y(0) + 4, "n", math=True, size=12, anchor="start")
    F.text(46 + 152, 34 + 142 + 14, "h[15] = 1 − 1/3", anchor="start", size=11, c=ACC)
    F.text(46 + 152, 34 + 142 + 28, "the others: sign flipped", anchor="start", size=11, c=MUTED)
    w = np.linspace(0, PI, 301)
    Q = Panel(F, 404, 40, 236, 204, (0, PI), (-0.12, 1.14))
    Q.frame()
    Q.hgrid(0, c=INK, dash=None, op=0.6, w=0.8)
    Q.hgrid(1)
    Q.hgrid(0.5)
    Q.yticks([(0, "0"), (0.5, "½"), (1, "1")])
    Q.xticks(W_HALF)
    Q.vgrid(wc, c=ACC2, dash="5 3", op=0.9, w=1)
    Q.curve(w, amplitude(lp, w), c=MUTED, w=1.8)
    Q.curve(w, amplitude(hp, w), c=ACC, w=2)
    F.text(Q.X(0.12 * PI), Q.Y(1) - 7, "low-pass", size=12, anchor="start", halo=True)
    F.text(Q.X(0.98 * PI), Q.Y(1) - 7, "high-pass", size=12, c=ACC, anchor="end", halo=True)
    F.text(Q.X(wc) + 5, Q.Y(-0.085), "ω" + '<tspan dy="3" style="font-size:9px">c</tspan>', anchor="start", size=12, c=ACC2, math=True)
    F.text(Q.x + Q.w / 2, 278, "ω (rad/sample)", size=11, c=MUTED)
    F.text(Q.x + Q.w / 2, 22, "amplitude responses: they add up to 1", size=12, bold=True)
    return F.html(
        "<strong>High-pass = δ − low-pass (Lecture 29, Example 1 and slide 10; computed for N = 31, "
        "ω<sub>c</sub> = π/3, Hamming window).</strong> Left: subtracting the low-pass filter from a single unit sample "
        "at the centre n = α = 15 flips the sign of every coefficient and turns the centre value 1/3 into 2/3. Right: "
        "in frequency that is 1 − (low-pass amplitude) at every ω, so passband and stopband trade places and both "
        "curves cross ½ at ω<sub>c</sub>. The unit sample can only sit on a sample when N is odd.")


def fig_bpf_example2():
    F = Fig("bpf-example2", 680, 330, "the length-25 band-pass filter of Example 2 and its amplitude response")
    N, wl, wu = 25, PI / 4, PI / 2
    h = bpf(wl, wu, N, "rectangular")
    hh = bpf(wl, wu, N, "hamming")
    n = np.arange(N)
    P = Panel(F, 60, 34, 560, 96, (-1, 25), (-0.24, 0.32))
    P.zero()
    P.stems(n, h, c=ACC, r=2.4, w=1.4)
    P.xticks([(k, str(k)) for k in (0, 4, 8, 12, 16, 20, 24)], size=10, dy=14)
    P.yticks([(0, "0"), (0.25, "1/4")])
    F.text(P.x + P.w + 4, P.Y(0) + 4, "n", math=True, size=12, anchor="start")
    F.text(P.x, 20, "h[n] = ¼ cos(3π(n − 12)/8) · sinc(π(n − 12)/8),  0 ≤ n ≤ 24  (rectangular window)", anchor="start", size=12, bold=True)
    w = np.linspace(-PI, PI, 601)
    proto = window_lpf(PI / 8, N, "rectangular")
    for i, (hv, title, col) in enumerate(((proto, "low-pass prototype, cutoff ω" + '<tspan dy="3" style="font-size:9px">c</tspan><tspan dy="-3"> = π/8</tspan>', MUTED),
                                          (h, "after 2cos(ω" + '<tspan dy="3" style="font-size:9px">0</tspan><tspan dy="-3">(n − 12)), ω</tspan>'
                                           + '<tspan dy="3" style="font-size:9px">0</tspan><tspan dy="-3"> = 3π/8</tspan>', ACC))):
        Q = Panel(F, 60 + i * 300, 190, 260, 100, (-PI, PI), (-0.2, 1.25))
        Q.frame()
        Q.hgrid(0, c=INK, dash=None, op=0.6, w=0.8)
        Q.hgrid(1)
        Q.yticks([(0, "0"), (1, "1")])
        Q.xticks(W_FULL)
        Q.title(title)
        if i == 0:
            box = [(-PI, 0), (-PI / 8, 0), (-PI / 8, 1), (PI / 8, 1), (PI / 8, 0), (PI, 0)]
        else:
            box = [(-PI, 0), (-wu, 0), (-wu, 1), (-wl, 1), (-wl, 0), (wl, 0), (wl, 1), (wu, 1), (wu, 0), (PI, 0)]
        Q.curve([b[0] for b in box], [b[1] for b in box], c=ACC2, w=1.2, dash="5 3")
        Q.curve(w, amplitude(hv, w), c=col, w=1.7)
        if i == 1:
            Q.curve(w, amplitude(hh, w), c=HI, w=1.4)
        F.text(Q.x + Q.w / 2, 322, "ω (rad/sample)", size=11, c=MUTED)
    F.text(60 + 300 + 130, 190 + 34, "red:", size=10, c=HI, halo=True)
    F.text(60 + 300 + 130, 190 + 47, "Hamming", size=10, c=HI, halo=True)
    return F.html(
        "<strong>Example 2: a length-25 band-pass filter for π/4 ≤ |ω| ≤ π/2 (Lecture 29, slide 13; computed).</strong> "
        "Top: the coefficients with a rectangular window; h[12] = ¼ and h[n] = h[24 − n]. Bottom left: the low-pass "
        "prototype has half the width of the passband, ω<sub>c</sub> = (π/2 − π/4)/2 = π/8. Bottom right: multiplying by "
        "2cos(ω<sub>0</sub>(n − 12)) moves one copy of it to +ω<sub>0</sub> and one to −ω<sub>0</sub>, with "
        "ω<sub>0</sub> = (π/4 + π/2)/2 = 3π/8, the centre of the passband. Dashed: the ideal responses. The red curve is "
        "the same design with a Hamming window: smaller ripples, wider transitions.")


def lpf_to_hpf_even(wc, N, name):
    """Even N: Type II low-pass with cutoff pi - wc, then multiplied by (-1)^n: a Type IV high-pass."""
    lp = window_lpf(PI - wc, N, name)
    return lp, (-1.0) ** np.arange(N) * lp


def fig_hpf_even_length():
    F = Fig("hpf-even-length", 680, 300, "an even-length high-pass filter made by multiplying a low-pass filter by minus one to the n")
    N, wc = 30, 2 * PI / 3
    lp, hp = lpf_to_hpf_even(wc, N, "hamming")
    n = np.arange(N)
    for i, (h, title, col) in enumerate(((lp, "Type II low-pass, cutoff π − ω" + '<tspan dy="3" style="font-size:9px">c</tspan><tspan dy="-3"> = π/3</tspan>', MUTED),
                                         (hp, "times (−1)" + '<tspan dy="-5" style="font-size:9px">n</tspan><tspan dy="5">: Type IV high-pass, cutoff ω</tspan>'
                                          + '<tspan dy="3" style="font-size:9px">c</tspan><tspan dy="-3"> = 2π/3</tspan>', ACC))):
        P = Panel(F, 46, 34 + i * 142, 280, 92, (-1, 30), (-0.4, 0.4))
        P.zero()
        P.vgrid(14.5, c=ACC2, dash="5 3", op=0.95, w=1.1)
        P.stems(n, h, c=col, r=2.1, w=1.3)
        P.xticks([(k, str(k)) for k in (0, 5, 10, 15, 20, 25, 29)], size=10, dy=14)
        P.yticks([(0, "0")])
        F.text(P.x, P.y - 12, title, anchor="start", size=12, bold=True)
        F.text(P.x + P.w + 4, P.Y(0) + 4, "n", math=True, size=12, anchor="start")
    F.text(46 + 280, 34 + 8, "even about 14.5", anchor="end", size=11, c=MUTED)
    F.text(46 + 280, 34 + 142 + 8, "odd about 14.5", anchor="end", size=11, c=ACC)
    w = np.linspace(0, PI, 301)
    Q = Panel(F, 404, 40, 236, 204, (0, PI), (-0.06, 1.14))
    Q.frame()
    Q.hgrid(1)
    Q.hgrid(0.5)
    Q.yticks([(0, "0"), (0.5, "½"), (1, "1")])
    Q.xticks([(k * PI / 3, pifrac(k, 3)) for k in range(4)])
    Q.vgrid(wc, c=ACC2, dash="5 3", op=0.9, w=1)
    Q.vgrid(PI - wc, c=MUTED, dash="5 3", op=0.9, w=1)
    Q.curve(w, np.abs(freqz(lp, w)), c=MUTED, w=1.8)
    Q.curve(w, np.abs(freqz(hp, w)), c=ACC, w=2)
    F.text(Q.X(0.03 * PI), Q.Y(1) - 7, "low-pass", size=12, anchor="start", halo=True)
    F.text(Q.X(0.98 * PI), Q.Y(1) - 7, "high-pass", size=12, c=ACC, anchor="end", halo=True)
    F.text(Q.x + Q.w / 2, 278, "ω (rad/sample)", size=11, c=MUTED)
    F.text(Q.x + Q.w / 2, 22, "magnitude responses: mirror images about π/2", size=12, bold=True)
    return F.html(
        "<strong>An even-length high-pass filter (Lecture 29 notes, §2.2; computed for N = 30, ω<sub>c</sub> = 2π/3, "
        "Hamming window).</strong> With N even the centre α = 14.5 lies between two samples, so there is no sample for "
        "δ[n − α]. Instead: design a low-pass filter with cutoff π − ω<sub>c</sub> = π/3 and flip the sign of every "
        "other coefficient. Multiplying by (−1)<sup>n</sup> = cos(πn) moves the response by π, so the passband around "
        "ω = 0 lands around ω = π and the cutoff π/3 becomes π − π/3 = 2π/3. The even symmetry becomes odd symmetry: "
        "Type II (always zero at π) turns into Type IV (always zero at 0).")


# ------------------------------------------------------------------ Lecture 30: downsampling
def fig_downsample_time():
    F = Fig("downsample-time", 680, 392, "samples of cos(40 pi t) kept after downsampling by 2 and by 3, with the signals a D/A converter rebuilds")
    x0, x1 = 70, 640
    T = 0.01
    tmax = 0.155
    X = lambda t: x0 + t / tmax * (x1 - x0)
    rows = [(74, 1, "x[n] = cos(2πn/5): one sample every T = 10 ms (100 Hz)", ACC, 40 * PI, "x" + '<tspan dy="3" style="font-size:9px">a</tspan><tspan dy="-3">(t) = cos(40πt), 20 Hz</tspan>'),
            (200, 2, "y[n] = x[2n] = cos(4πn/5): every 20 ms (50 Hz)", ACC, 40 * PI, "y" + '<tspan dy="3" style="font-size:9px">a</tspan><tspan dy="-3">(t) = cos(40πt): recovered</tspan>'),
            (326, 3, "z[n] = x[3n] = cos(4πn/5): every 30 ms (33.3 Hz)", HI, 80 * PI / 3, "z" + '<tspan dy="3" style="font-size:9px">a</tspan><tspan dy="-3">(t) = cos(80πt/3), 13.3 Hz: aliased</tspan>')]
    amp = 34
    tt = np.linspace(0, tmax, 400)
    for yb, D, title, col, Om, lab in rows:
        F.text(12, yb - 50, title, anchor="start", size=12, bold=True)
        F.line(x0 - 6, yb, x1 + 8, yb, w=1, op=0.75)
        orig = "M" + " L".join(f"{f(X(t))},{f(yb - amp * math.cos(40 * PI * t))}" for t in tt)
        F.path(orig, c=MUTED, w=1.1, dash="3 3" if D == 3 else None)
        if D == 3:
            rec = "M" + " L".join(f"{f(X(t))},{f(yb - amp * math.cos(Om * t))}" for t in tt)
            F.path(rec, c=col, w=1.5)
        for k in range(0, 16):
            t = k * T
            v = math.cos(40 * PI * t)
            keep = k % D == 0
            if keep:
                F.line(X(t), yb, X(t), yb - amp * v, c=col, w=1.6)
                F.dot(X(t), yb - amp * v, 3.2, col)
            else:
                F.out.append(f'<circle cx="{f(X(t))}" cy="{f(yb - amp * v)}" r="2.6" fill="{PAPER}" stroke="{MUTED}" stroke-width="1.1"/>')
        for k in range(0, 16, 5):
            F.line(X(k * T), yb + 38, X(k * T), yb + 42, w=1)
            F.text(X(k * T), yb + 54, f"{k * 10} ms", size=10, c=MUTED)
        F.text(x1 + 4, yb - 44, lab, anchor="end", size=11, c=col if D > 1 else MUTED, halo=True)
    F.text(x0 - 10, 74 - amp + 4, "1", anchor="end", size=10, c=MUTED)
    F.text(x0 - 10, 74 + amp + 4, "−1", anchor="end", size=10, c=MUTED)
    return F.html(
        "<strong>Example 1: downsampling cos(40πt) sampled at 100 Hz (Lecture 30, slide 8; computed).</strong> Filled "
        "dots are the samples that are kept, open dots the ones that are dropped. Keeping every 2nd sample is the same "
        "as sampling at 50 Hz, still above the Nyquist rate of 40 Hz, and a D/A converter running at 50 Hz rebuilds the "
        "original cosine. Keeping every 3rd sample is the same as sampling at 33.3 Hz, below the Nyquist rate: the kept "
        "samples also fit a 13.3 Hz cosine (red), and that is what the D/A converter rebuilds.")


def tri(u, half):
    return np.maximum(0.0, 1 - np.abs(u) / half)


def periodic(fn, w):
    """2 pi-periodic extension of the baseband shape fn (defined for |w| <= pi)."""
    w = np.asarray(w, float)
    return fn(((w + PI) % (2 * PI)) - PI)


def downsampled_spectrum(fn, w, D):
    """Y_d(w) = (1/D) sum_{k=0}^{D-1} X_d((w - 2 pi k)/D) with X_d the periodic extension of fn."""
    w = np.asarray(w, float)
    return sum(periodic(fn, (w - 2 * PI * k) / D) for k in range(D)) / D


def fig_downsample_spectrum():
    F = Fig("downsample-spectrum", 680, 412, "DTFT of a signal before and after downsampling by 2, built up term by term")
    x0, x1 = 40, 640
    wr = (-5 * PI, 5 * PI)
    X = lambda u: x0 + (u - wr[0]) / (wr[1] - wr[0]) * (x1 - x0)
    sc = 70.0
    half = PI / 3
    rows = [(108, "(a) original X" + '<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">(ω): height 1, edges at ±π/3, copies every 2π</tspan>'),
            (236, "(b) the k = 0 term, ½ X" + '<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">(ω/2): height ½, edges at ±2π/3, copies every 4π</tspan>'),
            (364, "(c) adding the k = 1 term, ½ X" + '<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">((ω − 2π)/2): Y</tspan>'
             + '<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">(ω), copies every 2π again</tspan>')]

    def triangle(c, hw, ht, yb, col, fop=0.18):
        d = f"M{f(X(c - hw))},{f(yb)} L{f(X(c))},{f(yb - sc * ht)} L{f(X(c + hw))},{f(yb)}"
        F.path(d + " Z", c="none", w=0, fill=col, fop=fop)
        F.path(d, c=col, w=1.8)

    for r, (yb, title) in enumerate(rows):
        F.text(12, yb - 84, title, anchor="start", size=12, bold=True)
        F.rect(X(-PI), yb - 78, X(PI) - X(-PI), 78, fill=MUTED, stroke=None, fop=0.10)
        F.line(x0 - 6, yb, x1 + 10, yb, w=1, op=0.8, arrow=True)
        F.text(x1 + 16, yb + 4, "ω", math=True, size=13, anchor="start")
        for k in range(-5, 6):
            F.line(X(k * PI), yb - 3, X(k * PI), yb + 3, w=1)
            F.text(X(k * PI), yb + 17, pifrac(k, 1), size=10, c=MUTED)
        if r == 0:
            for c in (-4, -2, 0, 2, 4):
                triangle(c * PI, half, 1, yb, ACC)
            F.text(X(0) + 8, yb - sc + 4, "1", anchor="start", size=11, c=MUTED)
            F.text(X(half) + 3, yb - 8, "π/3", anchor="start", size=10)
        else:
            for c in (-4, 0, 4):
                triangle(c * PI, 2 * half, 0.5, yb, ACC)
            if r == 2:
                for c in (-2, 2):
                    triangle(c * PI, 2 * half, 0.5, yb, ACC2)
            F.text(X(0) + 8, yb - sc * 0.5 - 2, "½", anchor="start", size=11, c=MUTED)
            F.text(X(2 * half) + 2, yb - 8, "2π/3", anchor="start", size=10)
    F.text(X(0.0), 404, "shaded: the period −π ≤ ω ≤ π that is normally drawn", size=11, c=MUTED)
    return F.html(
        "<strong>Downsampling by D = 2 in the frequency domain (Lecture 30, Figure 1; computed from eq. 8).</strong> "
        "(a) The DTFT of x[n]: a triangle with edges at ±π/3, repeated every 2π. (b) The k = 0 term of the sum scales "
        "the height by ½ and stretches the whole ω axis by 2, so the copies now sit every 4π: on its own this is not "
        "2π-periodic. (c) The k = 1 term is the same picture moved by 2π (orange) and fills the gaps. The result: each "
        "original copy is stretched by D about its own centre and lowered by 1/D. Here the stretched edge 2π/3 is still "
        "below π, so nothing overlaps.")


def box(F, x, y, w, h, lines, sizes=None):
    F.rect(x, y, w, h, fill=ACC, stroke=INK, sw=1.3, rx=5, fop=0.10)
    n = len(lines)
    for i, s in enumerate(lines):
        F.text(x + w / 2, y + h / 2 + 5 + (i - (n - 1) / 2) * 19, s, size=(sizes or [13] * n)[i], math=False)


def fig_decimator_block():
    F = Fig("decimator-block", 680, 150, "block diagram of a decimator: anti-aliasing filter followed by a downsampler")
    y = 62
    F.text(48, y + 5, "x[n]", anchor="end", math=True, size=15)
    F.line(54, y, 96, y, w=1.5, arrow=True)
    box(F, 100, y - 34, 196, 68, ["anti-aliasing filter H" + '<tspan dy="3" style="font-size:9px">D</tspan><tspan dy="-3">(ω)</tspan>',
                                  "low-pass, cutoff ω" + '<tspan dy="3" style="font-size:9px">c</tspan><tspan dy="-3"> = π/D</tspan>'], [13, 12])
    F.line(296, y, 366, y, w=1.5, arrow=True)
    F.text(331, y - 9, "z[n]", math=True, size=14)
    box(F, 370, y - 34, 130, 68, ["downsampler", "↓ D"], [13, 17])
    F.line(500, y, 546, y, w=1.5, arrow=True)
    F.text(552, y + 5, "y[n] = z[Dn]", anchor="start", math=True, size=15)
    F.text(74, y + 60, "rate f" + '<tspan dy="3" style="font-size:9px">s</tspan>', size=11, c=MUTED)
    F.text(331, y + 60, "rate f" + '<tspan dy="3" style="font-size:9px">s</tspan><tspan dy="-3">, nothing above π/D left</tspan>', size=11, c=MUTED)
    F.text(590, y + 60, "rate f" + '<tspan dy="3" style="font-size:9px">s</tspan><tspan dy="-3">/D</tspan>', size=11, c=MUTED)
    F.text(331, 142, "decimator = filter first, then keep every D-th sample", size=12, c=MUTED)
    return F.html(
        "<strong>The decimator (Lecture 30, Figure 2 and slide 12).</strong> The anti-aliasing filter is an ideal low-pass "
        "filter with cutoff π/D. It removes everything that the stretch by D would push past π, and it has to come "
        "before the downsampler: once the copies have overlapped, no filter can separate them.")


def trapezoid(u):
    """Example 2: 1 for |w| <= pi/4, falling linearly to 0 at |w| = pi/2."""
    u = np.abs(u)
    return np.clip((PI / 2 - u) / (PI / 4), 0.0, 1.0)


def lowpassed(fn, wc):
    return lambda u: np.where(np.abs(u) <= wc + 1e-12, fn(u), 0.0)


def spectrum_panel(F, x, y, pw, ph, title, w, vals, col, left=(), right=(), extra=None, ymax=1.18):
    """One baseband spectrum on -pi..pi, filled; left/right = (value, label) marks outside the panel."""
    P = Panel(F, x, y, pw, ph, (-PI, PI), (0, ymax))
    for v, _ in list(left) + list(right):
        P.hgrid(v)
    P.zero(op=0.9)
    F.line(P.X(0), P.Y(0), P.X(0), P.y - 2, w=1, op=0.5)
    P.xticks(W_FULL, size=10, dy=15)
    for v, lab in left:
        F.text(P.x - 5, P.Y(v) + 4, lab, anchor="end", size=10, c=MUTED)
    for v, lab in right:
        F.text(P.x + P.w + 5, P.Y(v) + 4, lab, anchor="start", size=10, c=MUTED)
    if extra:
        extra(P)
    pts = "M" + " L".join(f"{f(a)},{f(b)}" for a, b in simplify([(P.X(u), P.Y(v)) for u, v in zip(w, vals)]))
    F.path(pts + f" L{f(P.X(PI))},{f(P.Y(0))} L{f(P.X(-PI))},{f(P.Y(0))} Z", c="none", w=0, fill=col, fop=0.14)
    F.path(pts, c=col, w=1.9)
    F.text(x + pw / 2, y - 12, title, size=12, bold=True)
    return P


def filter_outline(F, wc):
    def draw(P):
        d = f"M{f(P.X(-wc))},{f(P.Y(0))} L{f(P.X(-wc))},{f(P.Y(1.1))} L{f(P.X(wc))},{f(P.Y(1.1))} L{f(P.X(wc))},{f(P.Y(0))}"
        F.path(d, c=ACC2, w=1.2, dash="5 3")
    return draw


W_OPEN = np.linspace(-PI + 1e-6, PI - 1e-6, 961)      # open interval: a band edge is counted once


def fig_decimation_example2():
    F = Fig("decimation-example2", 680, 398, "spectra in a decimator for D = 3 and D = 2, with and without the anti-aliasing filter")
    w = W_OPEN
    pw, ph = 168, 104
    xs = [52 + i * 216 for i in range(3)]
    ys = [50, 244]
    sd = '<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">(ω)</tspan>'
    F.text(12, 22, "D = 3", anchor="start", size=13, bold=True, c=ACC2)
    F.text(12, 216, "D = 3 without the filter, and D = 2", anchor="start", size=13, bold=True, c=ACC2)
    z3 = lowpassed(trapezoid, PI / 3)
    spectrum_panel(F, xs[0], ys[0], pw, ph, "input X" + sd + ", filter cutoff π/3", w, trapezoid(w), ACC,
                   left=[(1, "1")], extra=filter_outline(F, PI / 3))
    spectrum_panel(F, xs[1], ys[0], pw, ph, "(a) Z" + sd + " after the filter", w, z3(w), ACC, left=[(1, "1"), (2 / 3, "2/3")])
    spectrum_panel(F, xs[2], ys[0], pw, ph, "(b) Y" + sd + " after ↓3", w, downsampled_spectrum(z3, w, 3), ACC,
                   left=[(1 / 3, "1/3")], right=[(2 / 9, "2/9")])
    spectrum_panel(F, xs[0], ys[1], pw, ph, "↓3 with no filter: aliasing", w, downsampled_spectrum(trapezoid, w, 3), HI,
                   left=[(1 / 3, "1/3")], right=[(4 / 9, "4/9")])
    spectrum_panel(F, xs[1], ys[1], pw, ph, "(c) D = 2: Z" + sd + " = X" + sd, w, trapezoid(w), ACC,
                   left=[(1, "1")], extra=filter_outline(F, PI / 2))
    spectrum_panel(F, xs[2], ys[1], pw, ph, "(c) D = 2: Y" + sd + " after ↓2", w, downsampled_spectrum(trapezoid, w, 2), ACC,
                   left=[(0.5, "1/2")])
    F.text(340, 390, "all panels: −π ≤ ω ≤ π; dashed outline: the anti-aliasing filter", size=11, c=MUTED)
    return F.html(
        "<strong>Example 2 (Lecture 30, slides 13–15; worked and computed here, the slides are not yet annotated).</strong> "
        "Top row, D = 3: the filter with cutoff π/3 cuts the trapezoid where it has fallen to 2/3; downsampling stretches "
        "the result by 3 and lowers it to 1/3, so it fills −π to π exactly, ending at 2/9. Bottom left: without the filter "
        "the stretched edge would reach 3π/2, wrap around and add to the spectrum between π/2 and π (red), up to 4/9. "
        "Bottom middle and right, D = 2: the filter with cutoff π/2 removes nothing, and the stretched trapezoid reaches "
        "exactly ±π.")


def fig_decimation_d5():
    F = Fig("decimation-d5", 680, 330, "decimation by 5 of a triangular spectrum with and without the anti-aliasing filter")
    w = W_OPEN
    X5 = lambda u: tri(u, PI / 2)
    Z5 = lowpassed(X5, PI / 5)
    sd = '<tspan dy="3" style="font-size:9px">d</tspan><tspan dy="-3">(ω)</tspan>'
    items = [("(a) original X" + sd, X5(w), ACC, [(1, "1")], [], None),
             ("(b) after the ideal filter, cutoff π/5", Z5(w), ACC, [(1, "1"), (0.6, "0.6")], [], filter_outline(F, PI / 5)),
             ("(c) ↓5 with no filter: aliased", downsampled_spectrum(X5, w, 5), HI, [(0.28, "0.28")], [(0.24, "0.24")], None),
             ("(d) decimator output Y" + sd, downsampled_spectrum(Z5, w, 5), ACC, [(0.2, "0.2")], [(0.12, "0.12")], None)]
    for i, (title, vals, col, left, right, extra) in enumerate(items):
        px, py = 76 + (i % 2) * 310, 40 + (i // 2) * 150
        spectrum_panel(F, px, py, 244, 92, title, w, vals, col, left=left, right=right, extra=extra, ymax=1.15)
    F.text(340, 322, "all panels: −π ≤ ω ≤ π; left labels: value at ω = 0 (and at the cut in b); right labels: value at ±π", size=11, c=MUTED)
    return F.html(
        "<strong>Decimation by D = 5 of a triangle with highest frequency π/2 (after Lecture 30, Figure 3; computed with "
        "an ideal filter).</strong> (a) → (c): downsampling directly stretches the edge to 5π/2; the overlapping copies "
        "add up to an almost flat spectrum between 0.24 and 0.28, and the triangle is gone. (a) → (b) → (d): the filter "
        "first keeps only |ω| ≤ π/5, where the triangle has fallen to 0.6; the stretch by 5 then fills −π to π exactly, "
        "from 0.2 at the centre to 0.12 at the edges, and the kept part has its shape intact. The notes' figure uses a "
        "practical filter with a transition band, so its curves have rounded corners.")


FIGS = [fig_truncate_vs_shift, fig_group_delay_compare, fig_glp_four_types, fig_glp_phase, fig_window_shapes,
        fig_window_method_steps, fig_window_method_lpf, fig_window_method_length, fig_hpf_from_lpf,
        fig_bpf_example2, fig_hpf_even_length, fig_downsample_time, fig_downsample_spectrum,
        fig_decimator_block, fig_decimation_example2, fig_decimation_d5]


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for fn in FIGS:
        name, html = fn()
        assert "\n" not in html.rstrip("\n"), name
        with open(os.path.join(out, name + ".html"), "w", encoding="utf-8") as fh:
            fh.write(html)
        print(f"{name:24s} {len(html) / 1024:6.1f} kB")


if __name__ == "__main__":
    main()
