"""The circuit and brain drawing, as plain geometry. Units match a 1120 x 792 canvas."""

from math import atan2, cos, hypot, sin, tau

BLUE, CYAN, TEAL, DIM, BACK = "#3294cc", "#41cfd4", "#56bcd8", "#1c4867", "#03080c"

# Brain outline: clockwise, each step is (a point the curve passes through, where it ends).
OUTLINE_START = (453, 190)
OUTLINE = [
    ((490, 137), (553, 118)), ((585, 89), (617, 94)), ((648, 74), (677, 82)),
    ((710, 70), (742, 82)), ((800, 84), (850, 118)), ((882, 125), (903, 152)),
    ((908, 162), (915, 170)), ((953, 204), (968, 255)), ((998, 300), (968, 346)),
    ((992, 397), (962, 445)), ((937, 502), (880, 513)), ((833, 537), (785, 490)),
    ((757, 482), (733, 458)), ((650, 504), (552, 432)), ((425, 448), (396, 316)),
    ((393, 281), (418, 255)), ((421, 216), (453, 190)),
]  # fmt: skip

NODES = {
    "a": (500, 222, 24), "b": (579, 208, 24), "c": (734, 207, 24), "d": (850, 228, 22),
    "e": (744, 282, 22), "f": (612, 315, 22), "g": (501, 341, 22), "h": (541, 383, 22),
    "i": (874, 343, 22), "j": (804, 364, 22), "k": (724, 395, 22),
}  # fmt: skip

# Lines between nodes (letters) and points on the outline or inside it (coordinates).
P, Q, R = (700, 338), (807, 316), (850, 467)
EDGES = [
    ((453, 190), "a"), ((553, 118), "a"), ((553, 118), "b"), ((617, 94), "b"), ((617, 94), "c"),
    ((742, 82), "c"), ((850, 118), "c"), ((850, 118), "d"), ("a", "b"), ("b", "c"), ("c", "d"),
    ("d", (968, 255)), ("d", (968, 346)), ("c", "e"), ("e", "d"), ("a", "f"), ("b", "f"),
    ("c", "f"), ((453, 190), "g"), ((396, 316), "g"), ((396, 316), "h"), ("g", "h"), ("g", "f"),
    ("f", P), ("h", P), (P, "e"), (P, "k"), ("h", (552, 432)), ((552, 432), "k"), ("k", "j"),
    ("e", "j"), ("e", Q), (Q, "j"), (Q, "i"), ("i", (968, 346)), ("i", (880, 513)),
    ("k", (733, 458)), ((733, 458), R), (R, (880, 513)),
]  # fmt: skip

# Circuit traces: points from the bright end to the end that fades out.
TRACES = [
    [(388, 96), (243, 96), (195, 142), (80, 142), (17, 204)],
    [(152, 172), (90, 172), (31, 232), (31, 465), (58, 495), (95, 495), (108, 510), (108, 548), (80, 579), (17, 579)],
    [(117, 468), (82, 468), (55, 440), (55, 340), (63, 325), (63, 247)],
    [(147, 502), (176, 470), (176, 380), (165, 368), (127, 368), (87, 325), (87, 247)],
    [(289, 148), (220, 217), (167, 217), (112, 272), (112, 305), (145, 340), (198, 340), (210, 352), (210, 475), (167, 520), (167, 580), (125, 623), (17, 623)],
    [(344, 279), (256, 279), (221, 245), (172, 245), (145, 275), (145, 295), (165, 318), (196, 318)],
    [(344, 409), (262, 409), (250, 422), (250, 485), (201, 535), (201, 600), (145, 655), (17, 655)],
    [(344, 448), (290, 448), (279, 460), (279, 505), (235, 550), (235, 582)],
    [(535, 518), (467, 518), (417, 566), (315, 566), (279, 599)],
    [(474, 571), (445, 600), (332, 600), (298, 631), (240, 631), (183, 685), (183, 714)],
    [(525, 653), (505, 673), (338, 673), (318, 656), (250, 656), (220, 690)],
]  # fmt: skip
SIGNALS = (0, 4, 6, 7, 8)  # traces that carry a moving signal

DOTS = [
    (289, 148, 14, CYAN), (344, 409, 14, CYAN), (344, 448, 14, CYAN), (235, 582, 14, CYAN),
    (344, 279, 9.5, CYAN), (196, 318, 9.5, CYAN), (535, 518, 8.5, CYAN), (152, 172, 8, BLUE),
    (147, 502, 8.5, BLUE), (279, 599, 8.5, BLUE),
    (48, 687, 8.5, CYAN), (83, 687, 8.5, CYAN), (118, 687, 8.5, CYAN), (152, 687, 8.5, CYAN),
]  # fmt: skip
RINGS = [(403, 96, 15), (63, 239, 8), (87, 239, 8), (125, 468, 8), (481, 564, 9), (535, 643, 14)]
SQUARES = [
    *((x, y, CYAN) for x, y in ((96, 122), (156, 122), (79, 365), (79, 397), (79, 429), (252, 365), (287, 365))),
    *((x, y, BLUE) for x, y in ((344, 533), (393, 533))),
    *((x, y, "#22618c") for x, y in ((38, 604), (67, 604), (344, 696), (400, 696), (456, 696))),
]  # fmt: skip


def _arc(start, through, end):
    """SVG arc from start to end that passes through a third point."""
    (ax, ay), (bx, by), (cx, cy) = start, through, end
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    a2, b2, c2 = ax * ax + ay * ay, bx * bx + by * by, cx * cx + cy * cy
    ox = (a2 * (by - cy) + b2 * (cy - ay) + c2 * (ay - by)) / d
    oy = (a2 * (cx - bx) + b2 * (ax - cx) + c2 * (bx - ax)) / d
    r = hypot(ax - ox, ay - oy)
    sweep = d > 0
    turn = atan2(cy - oy, cx - ox) - atan2(ay - oy, ax - ox)
    turn = turn % tau if sweep else -turn % tau
    return f"A{r:.1f} {r:.1f} 0 {int(turn > tau / 2)} {int(sweep)} {cx} {cy}"


def _rounded(points, radius=9):
    """A polyline with softened corners."""
    out = [f"M{points[0][0]} {points[0][1]}"]
    for before, at, after in zip(points, points[1:], points[2:]):
        cut = []
        for other in (before, after):
            length = hypot(other[0] - at[0], other[1] - at[1])
            t = min(radius, length / 2) / length
            cut.append((at[0] + (other[0] - at[0]) * t, at[1] + (other[1] - at[1]) * t))
        out.append(f"L{cut[0][0]:.1f} {cut[0][1]:.1f}Q{at[0]} {at[1]} {cut[1][0]:.1f} {cut[1][1]:.1f}")
    out.append(f"L{points[-1][0]} {points[-1][1]}")
    return "".join(out)


def defs():
    out = []
    for n, points in enumerate(TRACES):
        (x1, y1), (x2, y2) = points[0], points[-1]
        bright = "#2b6d96" if n > 8 else "#4aa9cf"
        out.append(
            f'<linearGradient id="t{n}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
            f'<stop stop-color="{bright}"/><stop offset=".55" stop-color="#2a6a93"/><stop offset="1" stop-color="{DIM}" stop-opacity=".25"/></linearGradient>'
        )
    # Strokes that fade out towards the text. (A mask would do it too, but not every PNG renderer supports one.)
    for name, color, start, end, last in (("blue", BLUE, 860, 1040, 0.35), ("teal", TEAL, 900, 1085, 0)):
        out.append(
            f'<linearGradient id="{name}" gradientUnits="userSpaceOnUse" x1="{start}" y1="0" x2="{end}" y2="0">'
            f'<stop stop-color="{color}"/><stop offset="1" stop-color="{color}" stop-opacity="{last}"/></linearGradient>'
        )
    return "".join(out)


def circuit():
    out = ['<g fill="none" stroke-width="2.6" stroke-linecap="round">']
    out += [f'<path d="{_rounded(p)}" stroke="url(#t{n})"/>' for n, p in enumerate(TRACES)]
    out += [f'<circle cx="{x}" cy="{y}" r="{r}" stroke="#2f6f97"/>' for x, y, r in RINGS]
    out += [f'<path d="M{x} 696V712" stroke="{DIM}"/>' for x in (48, 83, 118, 152)]
    out.append("</g>")
    for order, n in enumerate(SIGNALS):
        out.append(
            f'<path class="signal" style="animation-delay:{order * 1.3:.1f}s" d="{_rounded(TRACES[n][::-1])}" '
            f'pathLength="100" fill="none" stroke="#c9fbff" stroke-width="3.4" stroke-linecap="round" stroke-dasharray="4 200" opacity="0"/>'
        )
    out += [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in DOTS]
    out += [f'<rect x="{x - 6.5}" y="{y - 6.5}" width="13" height="13" rx="2" fill="{c}"/>' for x, y, c in SQUARES]
    return "".join(out)


def brain():
    at = OUTLINE_START
    outline = f"M{at[0]} {at[1]}"
    for through, end in OUTLINE:
        outline += _arc(at, through, end)
        at = end
    lines, joints = "", []
    for ends in EDGES:
        a, b = (NODES[e][:2] if isinstance(e, str) else e for e in ends)
        lines += f"M{a[0]} {a[1]}L{b[0]} {b[1]}"
        for name, other in ((ends[0], b), (ends[1], a)):
            if isinstance(name, str):
                x, y, r = NODES[name]
                angle = atan2(other[1] - y, other[0] - x)
                joints.append((x + r * cos(angle), y + r * sin(angle)))
    out = [f'<g fill="none" stroke="url(#blue)" stroke-linejoin="round"><path d="{lines}" stroke-width="4.6"/><path d="{outline}Z" stroke-width="6.4"/></g>']
    for n, (x, y, r) in enumerate(NODES.values()):
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BLUE}"/>')
        out.append(f'<circle class="node" style="animation-delay:{n * 7 % 11 * 0.6:.1f}s" cx="{x}" cy="{y}" r="{r}" fill="#7fd6ff" opacity="0"/>')
    out += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.9" fill="{BACK}"/>' for x, y in joints]
    return "".join(out)


def pills():
    return (
        '<g fill="none" stroke="url(#teal)" stroke-width="5">'
        '<rect x="768" y="596" width="200" height="52" rx="26"/><rect x="583" y="679" width="227" height="51" rx="25.5"/>'
        '<circle cx="883" cy="704" r="26"/><circle cx="983" cy="704" r="14"/><circle cx="1051" cy="622" r="14"/><circle cx="1082" cy="704" r="26"/>'
        '<circle cx="787" cy="790" r="16"/><circle cx="686" cy="790" r="27"/>'
        '<path d="M968 622H1037M1065 622H1100M1056 635L1073 680M810 704H857M909 704H969M997 704H1056M865 723L799 779M713 790H771M803 790H870Q870 762 892 762H1100"/></g>'
    )


def drawing(with_pills=True):
    return circuit() + brain() + (pills() if with_pills else "")
