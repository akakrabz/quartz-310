---
title: "The four types of linear-phase FIR filters (Type I–IV)"
description: "Even or odd symmetry about the centre α = (N−1)/2, with odd or even length N, gives four types. Each has H_d(ω) = A(ω)e^{−jαω} (Types I, II) or A(ω)·j·e^{−jαω} (Types III, IV) with a real amplitude A; the symmetry forces zeros at ω = 0 or π, which decides whether a type can be low-pass, high-pass, band-pass or band-stop."
tags: [concept, filter-design, frequency-response]
aliases: ["linear-phase filter types", "types of GLP filters", "Type I filter", "Type II filter", "Type III filter", "Type IV filter", "Type-I", "Type-II", "Type-III", "Type-IV", "four types of linear-phase filters", "symmetric impulse response", "antisymmetric impulse response"]
---

*Lecture 28 (Wed Nov 11 and Fri Nov 13) §2–2.4, slides 13–24 · HW12 #1, #3 · after [[concepts/linear-phase-fir-filters|shift, then truncate]] · continues in [[concepts/generalized-linear-phase|amplitude response and generalized linear phase]]*

> [!abstract] In one breath
> - An FIR filter of length $N$ is **symmetric** about its centre $\alpha=\frac{N-1}{2}$ if $h[n]=h[N-n-1]$ and **antisymmetric** if $h[n]=-h[N-n-1]$. With $N$ odd or even that makes four types.
> - Pair each sample with its mirror image: a symmetric pair makes a cosine, an antisymmetric pair makes $j$ times a sine, each times $e^{-j\alpha\omega}$. So $H_d(\omega)$ is a real amplitude times a pure delay of $\alpha$ samples, with an extra $j$ when the symmetry is odd.
> - The symmetry forces zeros: Type II at $\omega=\pi$, Type III at $0$ and $\pi$, Type IV at $0$. That limits which of low-pass, high-pass, band-pass and band-stop each type can be.

## 1. Symmetry about the centre (slide 13)

> [!key] Even and odd symmetry (Lecture 28, eqs. 5 and 12, slide 13)
> For a filter with samples $h[0],\dots,h[N-1]$ and centre $\alpha=\frac{N-1}{2}$:
> - **Even symmetry:** $h[n]=h[N-n-1]$. Ink examples: $\{\underset{\uparrow}{1},2,3,2,1\}$ ($N=5$) and $\{\underset{\uparrow}{1},-2,-2,1\}$ ($N=4$).
> - **Odd symmetry:** $h[n]=-h[N-n-1]$. Ink examples: $\{\underset{\uparrow}{1},-2,2,-1\}$ ($N=4$) and $\{\underset{\uparrow}{1},2,0,-2,-1\}$ ($N=5$), with the note "the center value must be zero if $N$ odd with odd symmetry": the middle sample is its own mirror image, and $h[\alpha]=-h[\alpha]$ leaves only 0.
>
> "Even" and "odd" here mean symmetry about the middle of the filter, $n=\alpha$, not about $n=0$. When $N$ is odd, $\alpha$ is a sample index; when $N$ is even, $\alpha$ lies halfway between the two middle samples.

| | symmetry | length $N$ | centre $\alpha$ |
|---|---|---|---|
| **Type I** | even | odd | integer |
| **Type II** | even | even | half-integer |
| **Type III** | odd | odd | integer, and $h[\alpha]=0$ |
| **Type IV** | odd | even | half-integer |

The slides call these the four **generalized linear phase (GLP)** types, the notes the four linear-phase types. They are the same four; the difference between the two names is the subject of [[concepts/generalized-linear-phase|the next page]].

<figure class="ece-fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 378" width="680" height="378" role="img" aria-label="impulse responses and amplitude responses of the four linear-phase FIR filter types" style="font-family:'Source Sans 3','Source Sans Pro',system-ui,sans-serif;font-size:13px"><defs><marker id="ah-glp-four-types" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs><text x="108.0" y="18.0" text-anchor="middle" fill="currentColor" style="font-size:13px;font-weight:600;">Type I</text><text x="108.0" y="34.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">even symmetry, odd N</text><line x1="44.0" y1="106.9" x2="172.0" y2="106.9" stroke="currentColor" stroke-width="1" opacity="0.75" stroke-linecap="round"/><line x1="108.0" y1="50.0" x2="108.0" y2="150.0" stroke="var(--accent2)" stroke-width="1.1" stroke-dasharray="5 3" opacity="0.95" stroke-linecap="round"/><line x1="60.6" y1="106.9" x2="60.6" y2="93.1" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="60.6" cy="93.1" r="2.6" fill="var(--accent)"/><line x1="84.3" y1="106.9" x2="84.3" y2="79.2" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="84.3" cy="79.2" r="2.6" fill="var(--accent)"/><line x1="108.0" y1="106.9" x2="108.0" y2="65.3" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="108.0" cy="65.3" r="2.6" fill="var(--accent)"/><line x1="131.7" y1="106.9" x2="131.7" y2="79.2" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="131.7" cy="79.2" r="2.6" fill="var(--accent)"/><line x1="155.4" y1="106.9" x2="155.4" y2="93.1" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="155.4" cy="93.1" r="2.6" fill="var(--accent)"/><line x1="60.6" y1="156.0" x2="60.6" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="60.6" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">0</text><text x="60.6" y="86.1" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">1</text><line x1="84.3" y1="156.0" x2="84.3" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="84.3" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">1</text><text x="84.3" y="72.2" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">2</text><line x1="108.0" y1="156.0" x2="108.0" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="108.0" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">2</text><text x="108.0" y="58.3" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">3</text><line x1="131.7" y1="156.0" x2="131.7" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="131.7" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">3</text><text x="131.7" y="72.2" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">2</text><line x1="155.4" y1="156.0" x2="155.4" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="155.4" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">4</text><text x="155.4" y="86.1" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">1</text><line x1="44.0" y1="156.0" x2="172.0" y2="156.0" stroke="currentColor" stroke-width="0.8" opacity="0.5" stroke-linecap="round"/><text x="175.0" y="172.0" text-anchor="start" fill="var(--muted)" style="font-size:11px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">n</text><text x="108.0" y="190.0" text-anchor="middle" fill="var(--accent2)" style="font-size:11px;">centre α = 2</text><rect x="44.0" y="218.0" width="128.0" height="108.0" fill="none" stroke="currentColor" stroke-width="1"/><line x1="44.0" y1="272.0" x2="172.0" y2="272.0" stroke="currentColor" stroke-width="0.8" opacity="0.6" stroke-linecap="round"/><line x1="44.0" y1="326.0" x2="44.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="44.0" y="342.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">0</text><line x1="108.0" y1="326.0" x2="108.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="108.0" y="342.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">π/2</text><line x1="172.0" y1="326.0" x2="172.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="172.0" y="342.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">π</text><line x1="40.0" y1="315.2" x2="44.0" y2="315.2" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="37.0" y="319.2" text-anchor="end" fill="var(--muted)" style="font-size:11px;">−8</text><line x1="40.0" y1="272.0" x2="44.0" y2="272.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="37.0" y="276.0" text-anchor="end" fill="var(--muted)" style="font-size:11px;">0</text><line x1="40.0" y1="228.8" x2="44.0" y2="228.8" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="37.0" y="232.8" text-anchor="end" fill="var(--muted)" style="font-size:11px;">8</text><path d="M44.0,223.4 L48.3,223.8 L53.2,225.0 L57.5,226.9 L62.5,229.7 L66.8,232.7 L71.7,236.8 L90.2,253.6 L98.0,260.1 L102.3,263.2 L106.6,265.8 L110.8,268.0 L115.1,269.7 L119.4,270.9 L123.6,271.7 L127.9,272.0 L132.2,271.9 L140.7,271.0 L160.6,267.4 L166.3,266.8 L172.0,266.6" fill="none" stroke="var(--accent)" stroke-width="1.8" stroke-linejoin="round"/><text x="108.0" y="364.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">no forced zero</text><text x="270.0" y="18.0" text-anchor="middle" fill="currentColor" style="font-size:13px;font-weight:600;">Type II</text><text x="270.0" y="34.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">even symmetry, even N</text><line x1="206.0" y1="106.9" x2="334.0" y2="106.9" stroke="currentColor" stroke-width="1" opacity="0.75" stroke-linecap="round"/><line x1="258.1" y1="50.0" x2="258.1" y2="150.0" stroke="var(--accent2)" stroke-width="1.1" stroke-dasharray="5 3" opacity="0.95" stroke-linecap="round"/><line x1="222.6" y1="106.9" x2="222.6" y2="93.1" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="222.6" cy="93.1" r="2.6" fill="var(--accent)"/><line x1="246.3" y1="106.9" x2="246.3" y2="134.7" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="246.3" cy="134.7" r="2.6" fill="var(--accent)"/><line x1="270.0" y1="106.9" x2="270.0" y2="134.7" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="270.0" cy="134.7" r="2.6" fill="var(--accent)"/><line x1="293.7" y1="106.9" x2="293.7" y2="93.1" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="293.7" cy="93.1" r="2.6" fill="var(--accent)"/><line x1="222.6" y1="156.0" x2="222.6" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="222.6" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">0</text><text x="222.6" y="86.1" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">1</text><line x1="246.3" y1="156.0" x2="246.3" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="246.3" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">1</text><text x="246.3" y="149.7" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">−2</text><line x1="270.0" y1="156.0" x2="270.0" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="270.0" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">2</text><text x="270.0" y="149.7" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">−2</text><line x1="293.7" y1="156.0" x2="293.7" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="293.7" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">3</text><text x="293.7" y="86.1" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">1</text><line x1="206.0" y1="156.0" x2="334.0" y2="156.0" stroke="currentColor" stroke-width="0.8" opacity="0.5" stroke-linecap="round"/><text x="337.0" y="172.0" text-anchor="start" fill="var(--muted)" style="font-size:11px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">n</text><text x="258.1" y="190.0" text-anchor="middle" fill="var(--accent2)" style="font-size:11px;">centre α = 3/2</text><rect x="206.0" y="218.0" width="128.0" height="108.0" fill="none" stroke="currentColor" stroke-width="1"/><line x1="206.0" y1="272.0" x2="334.0" y2="272.0" stroke="currentColor" stroke-width="0.8" opacity="0.6" stroke-linecap="round"/><line x1="206.0" y1="326.0" x2="206.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="206.0" y="342.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">0</text><line x1="270.0" y1="326.0" x2="270.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="270.0" y="342.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">π/2</text><line x1="334.0" y1="326.0" x2="334.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="334.0" y="342.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">π</text><line x1="202.0" y1="315.2" x2="206.0" y2="315.2" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="202.0" y1="272.0" x2="206.0" y2="272.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="202.0" y1="228.8" x2="206.0" y2="228.8" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><path d="M206.0,282.8 L215.2,283.3 L225.2,284.8 L234.4,286.9 L254.4,292.2 L264.3,294.2 L269.3,294.8 L273.6,295.2 L277.8,295.2 L282.1,295.0 L287.8,294.3 L293.5,293.1 L299.2,291.3 L305.6,288.7 L311.2,286.0 L317.6,282.4 L324.8,278.1 L334.0,272.0" fill="none" stroke="var(--accent)" stroke-width="1.8" stroke-linejoin="round"/><circle cx="334.0" cy="272.0" r="5" fill="none" stroke="var(--hi)" stroke-width="2"/><text x="270.0" y="364.0" text-anchor="middle" fill="var(--hi)" style="font-size:11px;">always 0 at ω = π</text><text x="432.0" y="18.0" text-anchor="middle" fill="currentColor" style="font-size:13px;font-weight:600;">Type III</text><text x="432.0" y="34.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">odd symmetry, odd N</text><line x1="368.0" y1="106.9" x2="496.0" y2="106.9" stroke="currentColor" stroke-width="1" opacity="0.75" stroke-linecap="round"/><line x1="432.0" y1="50.0" x2="432.0" y2="150.0" stroke="var(--accent2)" stroke-width="1.1" stroke-dasharray="5 3" opacity="0.95" stroke-linecap="round"/><line x1="384.6" y1="106.9" x2="384.6" y2="93.1" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="384.6" cy="93.1" r="2.6" fill="var(--accent)"/><line x1="408.3" y1="106.9" x2="408.3" y2="79.2" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="408.3" cy="79.2" r="2.6" fill="var(--accent)"/><line x1="432.0" y1="106.9" x2="432.0" y2="106.9" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="432.0" cy="106.9" r="2.6" fill="var(--accent)"/><line x1="455.7" y1="106.9" x2="455.7" y2="134.7" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="455.7" cy="134.7" r="2.6" fill="var(--accent)"/><line x1="479.4" y1="106.9" x2="479.4" y2="120.8" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="479.4" cy="120.8" r="2.6" fill="var(--accent)"/><line x1="384.6" y1="156.0" x2="384.6" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="384.6" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">0</text><text x="384.6" y="86.1" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">1</text><line x1="408.3" y1="156.0" x2="408.3" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="408.3" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">1</text><text x="408.3" y="72.2" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">2</text><line x1="432.0" y1="156.0" x2="432.0" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="432.0" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">2</text><text x="432.0" y="99.9" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">0</text><line x1="455.7" y1="156.0" x2="455.7" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="455.7" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">3</text><text x="455.7" y="149.7" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">−2</text><line x1="479.4" y1="156.0" x2="479.4" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="479.4" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">4</text><text x="479.4" y="135.8" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">−1</text><line x1="368.0" y1="156.0" x2="496.0" y2="156.0" stroke="currentColor" stroke-width="0.8" opacity="0.5" stroke-linecap="round"/><text x="499.0" y="172.0" text-anchor="start" fill="var(--muted)" style="font-size:11px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">n</text><text x="432.0" y="190.0" text-anchor="middle" fill="var(--accent2)" style="font-size:11px;">centre α = 2</text><rect x="368.0" y="218.0" width="128.0" height="108.0" fill="none" stroke="currentColor" stroke-width="1"/><line x1="368.0" y1="272.0" x2="496.0" y2="272.0" stroke="currentColor" stroke-width="0.8" opacity="0.6" stroke-linecap="round"/><line x1="368.0" y1="326.0" x2="368.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="368.0" y="342.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">0</text><line x1="432.0" y1="326.0" x2="432.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="432.0" y="342.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">π/2</text><line x1="496.0" y1="326.0" x2="496.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="496.0" y="342.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">π</text><line x1="364.0" y1="315.2" x2="368.0" y2="315.2" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="364.0" y1="272.0" x2="368.0" y2="272.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="364.0" y1="228.8" x2="368.0" y2="228.8" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><path d="M368.0,272.0 L375.8,263.8 L381.5,258.3 L386.5,254.0 L391.5,250.4 L396.4,247.5 L401.4,245.4 L405.7,244.4 L410.7,243.9 L414.2,244.2 L418.5,244.9 L422.0,246.0 L426.3,247.6 L434.1,251.6 L448.4,259.9 L454.8,263.4 L461.2,266.4 L466.8,268.5 L473.2,270.3 L479.6,271.3 L486.8,271.9 L496.0,272.0" fill="none" stroke="var(--accent)" stroke-width="1.8" stroke-linejoin="round"/><circle cx="368.0" cy="272.0" r="5" fill="none" stroke="var(--hi)" stroke-width="2"/><circle cx="496.0" cy="272.0" r="5" fill="none" stroke="var(--hi)" stroke-width="2"/><text x="432.0" y="364.0" text-anchor="middle" fill="var(--hi)" style="font-size:11px;">always 0 at ω = 0 and π</text><text x="594.0" y="18.0" text-anchor="middle" fill="currentColor" style="font-size:13px;font-weight:600;">Type IV</text><text x="594.0" y="34.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">odd symmetry, even N</text><line x1="530.0" y1="106.9" x2="658.0" y2="106.9" stroke="currentColor" stroke-width="1" opacity="0.75" stroke-linecap="round"/><line x1="582.1" y1="50.0" x2="582.1" y2="150.0" stroke="var(--accent2)" stroke-width="1.1" stroke-dasharray="5 3" opacity="0.95" stroke-linecap="round"/><line x1="546.6" y1="106.9" x2="546.6" y2="93.1" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="546.6" cy="93.1" r="2.6" fill="var(--accent)"/><line x1="570.3" y1="106.9" x2="570.3" y2="79.2" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="570.3" cy="79.2" r="2.6" fill="var(--accent)"/><line x1="594.0" y1="106.9" x2="594.0" y2="134.7" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="594.0" cy="134.7" r="2.6" fill="var(--accent)"/><line x1="617.7" y1="106.9" x2="617.7" y2="120.8" stroke="var(--accent)" stroke-width="1.5" stroke-linecap="round"/><circle cx="617.7" cy="120.8" r="2.6" fill="var(--accent)"/><line x1="546.6" y1="156.0" x2="546.6" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="546.6" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">0</text><text x="546.6" y="86.1" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">1</text><line x1="570.3" y1="156.0" x2="570.3" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="570.3" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">1</text><text x="570.3" y="72.2" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">2</text><line x1="594.0" y1="156.0" x2="594.0" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="594.0" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">2</text><text x="594.0" y="149.7" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">−2</text><line x1="617.7" y1="156.0" x2="617.7" y2="160.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="617.7" y="172.0" text-anchor="middle" fill="var(--muted)" style="font-size:10px;">3</text><text x="617.7" y="135.8" text-anchor="middle" fill="currentColor" style="font-size:11px;paint-order:stroke;stroke:var(--paper);stroke-width:3.5px;stroke-linejoin:round;">−1</text><line x1="530.0" y1="156.0" x2="658.0" y2="156.0" stroke="currentColor" stroke-width="0.8" opacity="0.5" stroke-linecap="round"/><text x="661.0" y="172.0" text-anchor="start" fill="var(--muted)" style="font-size:11px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">n</text><text x="582.1" y="190.0" text-anchor="middle" fill="var(--accent2)" style="font-size:11px;">centre α = 3/2</text><rect x="530.0" y="218.0" width="128.0" height="108.0" fill="none" stroke="currentColor" stroke-width="1"/><line x1="530.0" y1="272.0" x2="658.0" y2="272.0" stroke="currentColor" stroke-width="0.8" opacity="0.6" stroke-linecap="round"/><line x1="530.0" y1="326.0" x2="530.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="530.0" y="342.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">0</text><line x1="594.0" y1="326.0" x2="594.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="594.0" y="342.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">π/2</text><line x1="658.0" y1="326.0" x2="658.0" y2="330.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><text x="658.0" y="342.0" text-anchor="middle" fill="var(--muted)" style="font-size:11px;">π</text><line x1="526.0" y1="315.2" x2="530.0" y2="315.2" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="526.0" y1="272.0" x2="530.0" y2="272.0" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><line x1="526.0" y1="228.8" x2="530.0" y2="228.8" stroke="currentColor" stroke-width="1" stroke-linecap="round"/><path d="M530.0,272.0 L539.2,265.9 L546.4,261.6 L552.8,258.0 L558.4,255.3 L564.8,252.7 L570.5,250.9 L576.2,249.7 L581.9,249.0 L586.2,248.8 L590.4,248.8 L594.7,249.2 L599.7,249.8 L609.6,251.8 L629.6,257.1 L638.8,259.2 L648.8,260.7 L658.0,261.2" fill="none" stroke="var(--accent)" stroke-width="1.8" stroke-linejoin="round"/><circle cx="530.0" cy="272.0" r="5" fill="none" stroke="var(--hi)" stroke-width="2"/><text x="594.0" y="364.0" text-anchor="middle" fill="var(--hi)" style="font-size:11px;">always 0 at ω = 0</text><text x="10.0" y="56.0" text-anchor="start" fill="currentColor" style="font-size:12px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">h[n]</text><text x="10.0" y="212.0" text-anchor="start" fill="currentColor" style="font-size:12px;font-family:'STIX Two Math','Latin Modern Math','Cambria Math','Times New Roman',serif;font-style:italic;">A(ω)</text></svg><figcaption><strong>The four types, with the slides' examples (Lecture 28, slides 14–21; computed).</strong> Top: h<sub>1</sub> = {1, 2, 3, 2, 1}, h<sub>2</sub> = {1, −2, −2, 1}, h<sub>3</sub> = {1, 2, 0, −2, −1}, h<sub>4</sub> = {1, 2, −2, −1}; the dashed line is the centre of symmetry α = (N − 1)/2, which falls between two samples when N is even. Bottom: the real amplitude A(ω) in H<sub>d</sub>(ω) = A(ω)e<sup>−jαω</sup> (Types I, II) or A(ω)·j·e<sup>−jαω</sup> (Types III, IV). The red circles mark the values that the symmetry forces to zero whatever the coefficients are: they decide which of low-pass, high-pass, band-pass and band-stop each type can be.</figcaption></figure>

## 2. Type I, worked out (slides 14–15)

> [!question] Slide 14 — $h_1[n]=\{\underset{\uparrow}{1},2,3,2,1\}$
> Find $H_1(\omega)$ and show that it is a real function times a linear-phase factor.

> [!success]- Answer (instructor's ink)
> $N=5$, $\alpha=\frac{5-1}{2}=2$.
> $$
> \begin{aligned}
> H_1(\omega)&=\sum_{n=-\infty}^{\infty}h_1[n]e^{-j\omega n}=1+2e^{-j\omega}+3e^{-j2\omega}+2e^{-j3\omega}+e^{-j4\omega}\\
> &=e^{-j2\omega}\Big(3+2\big(e^{j\omega}+e^{-j\omega}\big)+\big(e^{j2\omega}+e^{-j2\omega}\big)\Big)\\
> &=e^{-j2\omega}\big(3+4\cos\omega+2\cos2\omega\big).
> \end{aligned}
> $$
> The step that does the work is the second line: factor out $e^{-j\alpha\omega}$, the exponential of the middle sample. What is left is the middle sample plus pairs $e^{jk\omega}+e^{-jk\omega}=2\cos(k\omega)$. The ink circles $e^{-j2\omega}$ and labels it $e^{-j\alpha\omega}$.

> [!key] Type I (Lecture 28, eq. 10, slide 15)
> $$
> H_1(\omega)=\left(h_1[\alpha]+\sum_{k=1}^{(N-1)/2}2\,h_1[\alpha+k]\cos(k\omega)\right)e^{-j\alpha\omega}=A_1(\omega)\,e^{-j\alpha\omega}.
> $$
> The centre sample gives a constant; each mirrored pair gives one cosine. Check with the example (ink on slide 15): $h_1[2]+2h_1[3]\cos\omega+2h_1[4]\cos2\omega=3+4\cos\omega+2\cos2\omega$. ✓

## 3. Types II, III and IV (slides 16–21)

> [!question] Slide 16 — Type II: $h_2[n]=\{\underset{\uparrow}{1},-2,-2,1\}$

> [!success]- Answer (instructor's ink)
> $N=4$, $\alpha=\frac32$: the centre lies between $n=1$ and $n=2$.
> $$
> \begin{aligned}
> H_2(\omega)&=1-2e^{-j\omega}-2e^{-j2\omega}+e^{-j3\omega}\\
> &=e^{-j\frac32\omega}\Big(-2\big(e^{j\frac12\omega}+e^{-j\frac12\omega}\big)+\big(e^{j\frac32\omega}+e^{-j\frac32\omega}\big)\Big)\\
> &=e^{-j\frac32\omega}\Big(-4\cos\big(\tfrac12\omega\big)+2\cos\big(\tfrac32\omega\big)\Big).
> \end{aligned}
> $$
> There is no centre sample, so there is no constant term, and the cosines have half-integer frequencies $\frac12,\frac32$ because the samples sit half a step away from the centre. The ink on slide 17 says "try matching formula to previous slide": with eq. 11, $k=1$ gives $2h_2[2]\cos(\frac12\omega)=-4\cos(\frac12\omega)$ and $k=2$ gives $2h_2[3]\cos(\frac32\omega)=2\cos(\frac32\omega)$. ✓

> [!question] Slide 18 — Type III: $h_3[n]=\{\underset{\uparrow}{1},2,0,-2,-1\}$

> [!success]- Answer (instructor's ink)
> $N=5$, $\alpha=2$.
> $$
> \begin{aligned}
> H_3(\omega)&=1+2e^{-j\omega}-2e^{-j3\omega}-e^{-j4\omega}\\
> &=e^{-j2\omega}\Big(2\big(e^{j\omega}-e^{-j\omega}\big)+\big(e^{j2\omega}-e^{-j2\omega}\big)\Big)\\
> &=j\,e^{-j2\omega}\big(4\sin\omega+2\sin2\omega\big).
> \end{aligned}
> $$
> The mirrored samples now have opposite signs, so each pair is a *difference*, $e^{jk\omega}-e^{-jk\omega}=2j\sin(k\omega)$. That is where the sines and the factor $j$ come from; the ink underlines the $j$.

> [!question] Slide 20 — Type IV: $h_4[n]=\{\underset{\uparrow}{1},2,-2,-1\}$
> The slide's ink says only "Try this out!"

> [!success]- Answer (worked here)
> $N=4$, $\alpha=\frac32$.
> $$
> \begin{aligned}
> H_4(\omega)&=1+2e^{-j\omega}-2e^{-j2\omega}-e^{-j3\omega}\\
> &=e^{-j\frac32\omega}\Big(\big(e^{j\frac32\omega}-e^{-j\frac32\omega}\big)+2\big(e^{j\frac12\omega}-e^{-j\frac12\omega}\big)\Big)\\
> &=j\,e^{-j\frac32\omega}\Big(4\sin\big(\tfrac12\omega\big)+2\sin\big(\tfrac32\omega\big)\Big).
> \end{aligned}
> $$
> Check with eq. 14: $k=1$: $-2h_4[2]\sin(\frac12\omega)=4\sin(\frac12\omega)$; $k=2$: $-2h_4[3]\sin(\frac32\omega)=2\sin(\frac32\omega)$. ✓ And $H_4(0)=1+2-2-1=0$, as every Type IV filter must have.

> [!key] The four frequency responses (Lecture 28, eqs. 10, 11, 13, 14)
> With $\alpha=\frac{N-1}{2}$ in all four:
> $$
> \begin{aligned}
> \text{I:}\quad&H_1(\omega)=\Big(h_1[\alpha]+\sum_{k=1}^{(N-1)/2}2\,h_1[\alpha+k]\cos(k\omega)\Big)e^{-j\alpha\omega}&&=A_1(\omega)\,e^{-j\alpha\omega}\\
> \text{II:}\quad&H_2(\omega)=\Big(\sum_{k=1}^{N/2}2\,h_2\big[\alpha+k-\tfrac12\big]\cos\big((k-\tfrac12)\omega\big)\Big)e^{-j\alpha\omega}&&=A_2(\omega)\,e^{-j\alpha\omega}\\
> \text{III:}\quad&H_3(\omega)=\Big(\sum_{k=1}^{(N-1)/2}-2\,h_3[\alpha+k]\sin(k\omega)\Big)\,j\,e^{-j\alpha\omega}&&=A_3(\omega)\,j\,e^{-j\alpha\omega}\\
> \text{IV:}\quad&H_4(\omega)=\Big(\sum_{k=1}^{N/2}-2\,h_4\big[\alpha+k-\tfrac12\big]\sin\big((k-\tfrac12)\omega\big)\Big)\,j\,e^{-j\alpha\omega}&&=A_4(\omega)\,j\,e^{-j\alpha\omega}
> \end{aligned}
> $$
> - Each $A(\omega)$ is **real**. It can be negative, so it is an amplitude, not a magnitude.
> - The sums use the samples of the **second half**, $h[\alpha+k]$ or $h[\alpha+k-\frac12]$. For odd symmetry the first-half sample is minus the second-half one, and $h[\alpha+k]\big(e^{-jk\omega}-e^{jk\omega}\big)=-2j\,h[\alpha+k]\sin(k\omega)$: that is the minus sign in Types III and IV.
> - Even length: $\alpha+k-\frac12$ is an integer ($\alpha$ is a half-integer), and the frequencies are $\frac12,\frac32,\dots$

You do not need to memorise the four sums. Factor out $e^{-j\alpha\omega}$ and pair the samples, as in the examples above; the formulas are what that procedure always produces.

## 4. What each type can be (Table 1, slide 23)

Two frequencies are easy to evaluate for any filter (ink on slide 23):
$$
H_d(0)=\sum_nh[n]e^{-j\cdot0\cdot n}=\sum_nh[n],\qquad H_d(\pi)=\sum_nh[n]e^{-j\pi n}=\sum_n(-1)^nh[n].
$$

> [!key] Forced zeros and possible filters (Lecture 28, Table 1, slide 23)
> The symmetry alone fixes some values of $H_d$, whatever the coefficients are:
>
> | type | symmetry | length | $H_d(0)$ | $H_d(\pi)$ | possible filters |
> |---|---|---|---|---|---|
> | Type I | even | odd | can be non-zero | can be non-zero | LP, HP, BP, BS |
> | Type II | even | even | can be non-zero | **always zero** | LP, BP |
> | Type III | odd | odd | **always zero** | **always zero** | BP |
> | Type IV | odd | even | **always zero** | can be non-zero | BP, HP |
>
> Why, by pairing $h[n]$ with $h[N-n-1]$:
> - **Odd symmetry ⇒ $H_d(0)=0$.** The two samples of a pair cancel in $\sum h[n]$ (and the centre of Type III is 0).
> - **Type II ⇒ $H_d(\pi)=0$.** $N-1$ is odd, so $n$ and $N-n-1$ are one even, one odd: the factors $(-1)^n$ have opposite signs, the samples are equal, and each pair cancels.
> - **Type III ⇒ $H_d(\pi)=0$.** $N-1$ is even, so both indices of a pair have the same $(-1)^n$, the samples are opposite, and each pair cancels.
>
> Then match against what each canonical filter needs: a low-pass or band-stop filter must pass $\omega=0$; a high-pass or band-stop filter must pass $\omega=\pi$. The notes' example: "type-II filters cannot represent high-pass filters since $H(\pi)$ will always be zero."

"Can be non-zero" is permission, not a guarantee: $\{1,-2,1\}$ is Type I and still has $H_d(0)=0$.

## 5. Examples

> [!recipe] Identify the type and write $H_d(\omega)=R(\omega)e^{-j(\alpha\omega+\beta)}$
> 1. Count the samples: $N$, and $\alpha=\frac{N-1}{2}$.
> 2. Read the list backwards. Same list: even symmetry. Every sign flipped (and a zero in the middle if $N$ is odd): odd symmetry. Neither: the filter is not one of the four types.
> 3. Write $H_d(\omega)=\sum_nh[n]e^{-j\omega n}$, factor out $e^{-j\alpha\omega}$, and pair the terms into $2\cos(\cdot)$ or $2j\sin(\cdot)$.
> 4. Read off the real function $R(\omega)$. Even symmetry: $\beta=0$. Odd symmetry: the $j=e^{j\pi/2}$ goes into the exponent, $\beta=-\frac\pi2$.
> 5. Check two values: $R(0)$ against $\sum h[n]$ and the forced zeros of the table.

> [!question] Example 1 (slide 22) — identify the type
> For each impulse response, determine the GLP filter type and the frequency response in the form $H_d(\omega)=R(\omega)e^{-j(\alpha\omega+\beta)}$, where $R(\omega)$ is real-valued and $\alpha$, $\beta$ are real constants.
> (a) $h_a[n]=\{\underset{\uparrow}{2},-1,2\}$  (b) $h_b[n]=\{\underset{\uparrow}{1},0,0,0,0,0,-1\}$  (c) $h_c[n]=\{\underset{\uparrow}{-3},2,-2,3\}$

> [!success]- Answer (worked here: slide 22 has no ink in the completed slides)
> **(a)** Even symmetry, $N=3$: **Type I**, $\alpha=1$.
> $$
> H_a(\omega)=2-e^{-j\omega}+2e^{-j2\omega}=e^{-j\omega}\big(-1+2(e^{j\omega}+e^{-j\omega})\big)=(4\cos\omega-1)\,e^{-j\omega}.
> $$
> $R(\omega)=4\cos\omega-1$, $\alpha=1$, $\beta=0$. Check: $R(0)=3=2-1+2$. ✓
>
> **(b)** Odd symmetry ($h_b[0]=1$, $h_b[6]=-1$, zeros between, centre $h_b[3]=0$), $N=7$: **Type III**, $\alpha=3$.
> $$
> H_b(\omega)=1-e^{-j6\omega}=e^{-j3\omega}\big(e^{j3\omega}-e^{-j3\omega}\big)=2j\sin(3\omega)\,e^{-j3\omega}=2\sin(3\omega)\,e^{-j(3\omega-\frac\pi2)}.
> $$
> $R(\omega)=2\sin3\omega$, $\alpha=3$, $\beta=-\frac\pi2$. Check: $R(0)=0$ and $R(\pi)=0$, as Type III requires. ✓
>
> **(c)** Odd symmetry ($-3\leftrightarrow3$, $2\leftrightarrow-2$), $N=4$: **Type IV**, $\alpha=\frac32$.
> $$
> \begin{aligned}
> H_c(\omega)&=-3+2e^{-j\omega}-2e^{-j2\omega}+3e^{-j3\omega}\\
> &=e^{-j\frac32\omega}\Big(-3\big(e^{j\frac32\omega}-e^{-j\frac32\omega}\big)+2\big(e^{j\frac12\omega}-e^{-j\frac12\omega}\big)\Big)\\
> &=\Big(4\sin\big(\tfrac12\omega\big)-6\sin\big(\tfrac32\omega\big)\Big)e^{-j(\frac32\omega-\frac\pi2)}.
> \end{aligned}
> $$
> $R(\omega)=4\sin(\frac12\omega)-6\sin(\frac32\omega)$, $\alpha=\frac32$, $\beta=-\frac\pi2$. Check: $R(0)=0$ ✓ and $R(\pi)=4+6=10=\lvert-3-2-2-3\rvert$ ✓.

> [!question] Example 2 (slide 24) — choose the coefficients
> Determine the value(s) of $\alpha$ and $\beta$ that create the desired filter. (Here $\alpha$ and $\beta$ are unknown coefficients, not the delay.)
> (a) Make $h[n]=\{\underset{\uparrow}{1},2,\alpha,2,1\}$ a high-pass filter.
> (b) Make $h[n]=\{\underset{\uparrow}{\beta},\alpha,-3,\alpha,\beta\}$ a high-pass filter with unit gain at $H_d(\pi)$.

> [!success]- Answer (instructor's ink)
> Both are Type I, so nothing is forced: the coefficients must *make* $H_d(0)=0$.
>
> **(a)** Must have $H_d(0)=0$:
> $$
> H_d(0)=\sum_nh[n]=1+2+\alpha+2+1=0\quad\Longrightarrow\quad\alpha=-6 .
> $$
> Check (added here): $H_d(\pi)=1-2-6-2+1=-8$, so the gain at $\omega=\pi$ is 8.
>
> **(b)** Must have $H_d(0)=0$ and $H_d(\pi)=1$:
> $$
> \begin{aligned}
> H_d(0)&=\sum_nh[n]=2\alpha+2\beta-3=0&&\Rightarrow\ 2\alpha+2\beta=3\\
> H_d(\pi)&=\sum_n(-1)^nh[n]=\beta-\alpha+(-3)-\alpha+\beta=1&&\Rightarrow\ -2\alpha+2\beta=4
> \end{aligned}
> $$
> Adding the two equations: $4\beta=7$, so $\beta=\frac74$ and $\alpha=\frac32-\frac74=-\frac14$.
>
> The ink reads "unit gain" as $H_d(\pi)=1$. If only the magnitude has to be 1, $H_d(\pi)=-1$ also works: $-2\alpha+2\beta=2$ gives $\beta=\frac54$, $\alpha=\frac14$ (added here).

> [!question] Quick check (this site)
> (a) A linear-phase high-pass filter must have length 8. Which type is it? (b) $h[n]=\{\underset{\uparrow}{1},-3,3,-1\}$: type, $R(\omega)$, and which canonical filter can it be? (c) $h[n]=\{\underset{\uparrow}{-1},2,2,-1\}$: type, and the values $H_d(0)$, $H_d(\pi)$.

> [!success]- Answer
> **(a)** Even length leaves Type II or IV. Type II is always zero at $\pi$, so it must be **Type IV** (odd symmetry).
>
> **(b)** Odd symmetry, $N=4$: **Type IV**, $\alpha=\frac32$. With eq. 14: $R(\omega)=-2h[2]\sin(\frac12\omega)-2h[3]\sin(\frac32\omega)=2\sin(\frac32\omega)-6\sin(\frac12\omega)$. Using $\sin3x=3\sin x-4\sin^3x$ this is $-8\sin^3(\frac12\omega)$: zero at $\omega=0$, magnitude 8 at $\omega=\pi$. A **high-pass** filter (it is $(1-z^{-1})^3$, three zeros at $z=1$).
>
> **(c)** Even symmetry, $N=4$: **Type II**, $R(\omega)=4\cos(\frac12\omega)-2\cos(\frac32\omega)$. $H_d(0)=-1+2+2-1=2$ and $H_d(\pi)=-1-2+2+1=0$, forced by the type.

> [!trap]
> - $\alpha=\frac{N-1}{2}$. For $N=4$ it is $\frac32$, and the cosines or sines are in $\frac12\omega$ and $\frac32\omega$, not $\omega$ and $2\omega$.
> - Odd symmetry with odd length needs a zero in the middle. $\{1,2,1,-2,-1\}$ is not antisymmetric.
> - Compare $h[n]$ with $h[N-n-1]$: read the whole list backwards. One matching pair is not symmetry.
> - $R(\omega)$ is real, not non-negative. The magnitude is $\lvert R(\omega)\rvert$.
> - With odd symmetry, do not lose the $j$: $e^{jx}-e^{-jx}=2j\sin x$.
> - In Example 2 the letters $\alpha$, $\beta$ are coefficients; in $R(\omega)e^{-j(\alpha\omega+\beta)}$ they are the delay and the constant phase.

> [!exam] After Midterm 2
> Post-Midterm 2 material. HW12 #1 gives six short sequences to classify, and #3 asks to derive $R(\omega)$ for one of the four types. HW12 writes the form as $H_d(\omega)=R(\omega)e^{j(\alpha-M\omega)}$: its $M$ is this page's delay $\alpha=\frac{N-1}{2}$, and its $\alpha$ is this page's $-\beta$ (0 for even symmetry, $\frac\pi2$ for odd). Both problems are worked on the [[exams/quiz-3|Quiz 3 review]].

**Where it appears:** [[6-filter-design/28-fir-filter-design|Lecture 28]] §2–2.4 (eqs. 5–14, Table 1, slides 13–24, Examples 1–2) · HW12 #1, #3 · used by [[concepts/filter-transformations|high-pass, band-pass and band-stop designs]] (which type each design needs).

## Related
[[concepts/linear-phase-fir-filters|shift, then truncate]] · [[concepts/generalized-linear-phase|amplitude response and generalized linear phase]] · [[concepts/group-delay|group delay]] · [[concepts/magnitude-and-phase-response|magnitude and phase response]] · [[concepts/ideal-filters|ideal filters]] · [[concepts/fir-and-iir|FIR and IIR]] · [[6-filter-design/index|Unit 6]]

### Sources for this page
Snyder, Lecture 28 notes (§2–2.4, eqs. 5–14, Table 1) and completed slides 13–24, Nov 11 and 13, 2026. Worked in ink on the slides: the Type I, II and III examples and Example 2. Not worked on the slides and worked here: the Type IV example (slide 20, "Try this out!") and Example 1 (slide 22, blank). No recording of these classes was available. The figure, the four general formulas (tested on random filters of several lengths) and every example are recomputed in `tools/verify_l28_30.py`.
