"""One small drawing per project, in the style of the banner. 640 x 260 canvas."""

from artwork import BLUE, CYAN, TEAL

ORANGE = "#fd734e"
PANEL = "#0b1a26"


def _bar(x, y, width, color, height=10):
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{height / 2}" fill="{color}"/>'


def _arrow(x1, x2, y, color=TEAL):
    return f'<path d="M{x1} {y}H{x2}M{x2 - 11} {y - 10}L{x2} {y}L{x2 - 11} {y + 10}" fill="none" stroke="{color}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'


def _chart(x, base, heights, width=26, gap=14):
    top = max(heights)
    return "".join(
        f'<rect x="{x + n * (width + gap)}" y="{base - h}" width="{width}" height="{h}" rx="4" fill="{ORANGE if h == top else BLUE}"/>'
        for n, h in enumerate(heights)
    )


def data_analyst():
    """A question becomes a chart."""
    bubble = f'<path d="M92 74H242Q262 74 262 94V146Q262 166 242 166H142L112 194V166H92Q72 166 72 146V94Q72 74 92 74Z" fill="{PANEL}" stroke="{BLUE}" stroke-width="4" stroke-linejoin="round"/>'
    lines = _bar(98, 100, 136, CYAN) + _bar(98, 126, 88, "#2a6a93")
    axis = f'<path d="M364 54V204H578" fill="none" stroke="#2f6f97" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    return bubble + lines + _arrow(290, 336, 130) + axis + _chart(384, 198, [52, 84, 138, 104, 66])


def real_estate():
    """Six agents around one house."""
    places = [(118, 62), (78, 130), (118, 198), (522, 62), (562, 130), (522, 198)]
    out = ""
    for x, y in places:
        side = 262 if x < 320 else 378
        mid = (x + side) / 2
        out += f'<path d="M{x} {y}C{mid} {y} {mid} 130 {side} 130" fill="none" stroke="#2f6f97" stroke-width="3.5"/>'
    out += "".join(f'<circle cx="{x}" cy="{y}" r="19" fill="{BLUE if n % 2 else CYAN}"/>' for n, (x, y) in enumerate(places))
    out += f'<circle cx="320" cy="130" r="72" fill="{PANEL}" stroke="{BLUE}" stroke-width="4"/>'
    out += f'<path d="M280 130L320 94L360 130M291 122V166H349V122M311 166V142H329V166" fill="none" stroke="{ORANGE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    return out


def codibox():
    """Code runs inside a closed box, results come out."""
    box = f'<rect x="66" y="38" width="300" height="184" rx="18" fill="none" stroke="{ORANGE}" stroke-width="4" stroke-dasharray="14 10" stroke-linecap="round"/>'
    window = f'<rect x="92" y="64" width="248" height="132" rx="10" fill="{PANEL}" stroke="{BLUE}" stroke-width="3.5"/>'
    dots = "".join(f'<circle cx="{x}" cy="82" r="5" fill="#2a6a93"/>' for x in (110, 127, 144))
    code = _bar(110, 104, 62, ORANGE) + _bar(182, 104, 92, BLUE) + _bar(132, 126, 118, CYAN) + _bar(132, 148, 74, BLUE) + _bar(216, 148, 52, "#2a6a93") + _bar(110, 170, 96, CYAN)
    page = f'<rect x="452" y="62" width="126" height="136" rx="10" fill="{PANEL}" stroke="{BLUE}" stroke-width="3.5"/>'
    return box + window + dots + code + _arrow(388, 434, 130) + page + _chart(472, 178, [34, 58, 88], 22, 10)


def matrix():
    """A row times a column gives one cell."""

    def grid(x, lit):
        size, step = 42, 50
        return "".join(
            f'<rect x="{x + c * step}" y="{59 + r * step}" width="{size}" height="{size}" rx="6" fill="{lit(r, c) or PANEL}" stroke="#2f6f97" stroke-width="2.5"/>'
            for r in range(3)
            for c in range(3)
        )

    left = grid(50, lambda r, c: BLUE if r == 1 else None)
    right = grid(249, lambda r, c: CYAN if c == 1 else None)
    result = grid(448, lambda r, c: ORANGE if (r, c) == (1, 1) else None)
    signs = f'<path d="M211 121L229 139M229 121L211 139M410 123H430M410 137H430" stroke="{TEAL}" stroke-width="5" stroke-linecap="round"/>'
    return left + right + result + signs


ALL = {"agentic-data-analyst": data_analyst, "real-estate": real_estate, "codibox": codibox, "matrix": matrix}
