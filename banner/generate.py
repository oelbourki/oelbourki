#!/usr/bin/env python3
"""Generate the profile banner as SVG and PNG.

    pip install fonttools uharfbuzz cairosvg
    python banner/generate.py

Change the words in content.json, the drawings in artwork.py and illustrations.py,
or the layouts below.
Text is converted to outlines, so the SVG looks the same everywhere without any font.
"""

import json
from html import escape
from pathlib import Path

import cairosvg
import uharfbuzz as hb

import artwork
import illustrations

HERE = Path(__file__).parent
OUT = HERE.parent / "assets"
CONTENT = json.loads((HERE / "content.json").read_text(encoding="utf-8"))

ORANGE, WHITE, BLUE, TEXT, MUTED = "#fd734e", "#f3f5ff", "#3d9ff0", "#d9dee6", "#8d98a8"
COLORS = {"orange": ORANGE, "white": WHITE, "blue": BLUE, "text": TEXT, "muted": MUTED, "dark": "#1a0a05"}


def load(name):
    face = hb.Face(hb.Blob.from_file_path(str(HERE / "fonts" / name)))
    return hb.Font(face), face.upem


FONTS = {
    "bold": load("Inter-ExtraBold.otf"),
    "medium": load("Inter-Medium.otf"),
    "mono": load("DejaVuSansMono.ttf"),
}


def text(x, y, size, parts, tracking=0.0, max_width=None):
    """Draw [text, color, font] parts one after the other, as outlines."""
    out, start = [], x
    for value, color, name in parts:
        font, upem = FONTS[name]
        scale = size / upem
        buffer = hb.Buffer()
        buffer.add_str(value)
        buffer.guess_segment_properties()
        hb.shape(font, buffer)
        path = []
        for info, pos in zip(buffer.glyph_infos, buffer.glyph_positions):
            pen = hb.DrawFuncs()
            to = lambda px, py, ox=x + pos.x_offset * scale: f"{ox + px * scale:.1f} {y - py * scale:.1f}"
            pen.set_move_to_func(lambda a, b, d, to=to: d.append("M" + to(a, b)))
            pen.set_line_to_func(lambda a, b, d, to=to: d.append("L" + to(a, b)))
            pen.set_quadratic_to_func(lambda a, b, c, e, d, to=to: d.append(f"Q{to(a, b)} {to(c, e)}"))
            pen.set_cubic_to_func(lambda a, b, c, e, f, g, d, to=to: d.append(f"C{to(a, b)} {to(c, e)} {to(f, g)}"))
            pen.set_close_path_func(lambda d: d.append("Z"))
            font.draw_glyph(info.codepoint, pen, path)
            x += pos.x_advance * scale + tracking
        out.append(f'<path fill="{COLORS[color]}" d="{"".join(path)}"/>')
    if max_width and x - start > max_width:
        raise SystemExit(f"Too long by {x - start - max_width:.0f}px: {''.join(p[0] for p in parts)!r}")
    return "".join(out)


def text_width(value, size, name):
    font, upem = FONTS[name]
    buffer = hb.Buffer()
    buffer.add_str(value)
    buffer.guess_segment_properties()
    hb.shape(font, buffer)
    return sum(p.x_advance for p in buffer.glyph_positions) * size / upem


def rich(value, base="text"):
    """'*3×* faster' becomes an orange bold part and a normal part."""
    return [[bit, "orange" if n % 2 else base, "bold" if n % 2 else "medium"] for n, bit in enumerate(value.split("*")) if bit]


STYLE = """<style>
.signal{animation:run 8s linear infinite}.node{animation:glow 6.6s ease-in-out infinite}
@keyframes run{0%{stroke-dashoffset:4;opacity:0}4%{opacity:.9}30%{opacity:.9}36%,100%{stroke-dashoffset:-100;opacity:0}}
@keyframes glow{0%,30%,100%{opacity:0}14%{opacity:.55}}
@media (prefers-reduced-motion:reduce){.signal,.node{animation:none}}
</style>"""


def page(width, height, body, radius=0, glow=(0.76, 0.52)):
    c = CONTENT
    title = f"{c['name']}, {c['role'].replace('@', 'at')}. " + " ".join(f"{r['text']} ({r['where']}).".replace("*", "") for r in c["results"])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{escape(title)}">
<title>{escape(title)}</title>{STYLE}<defs>{artwork.defs()}
<radialGradient id="glow" cx="{glow[0]}" cy="{glow[1]}" r=".42"><stop stop-color="#14304a"/><stop offset="1" stop-color="#14304a" stop-opacity="0"/></radialGradient>
<linearGradient id="base" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#02070a"/><stop offset="1" stop-color="#0c1218"/></linearGradient>
<pattern id="dots" width="32" height="32" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.5" fill="#16314a" fill-opacity=".75"/></pattern>
<clipPath id="card"><rect width="{width}" height="{height}" rx="{radius}"/></clipPath></defs>
<g clip-path="url(#card)"><rect width="{width}" height="{height}" fill="url(#base)"/><rect width="{width}" height="{height}" fill="url(#glow)"/><rect width="{width}" height="{height}" fill="url(#dots)"/>
{body}</g></svg>
"""


def art(x, y, scale, **options):
    return f'<g transform="translate({x} {y}) scale({scale})">{artwork.drawing(**options)}</g>'


def bar(x, y, height, width=5):
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{width / 2}" fill="{ORANGE}"/>'


def linkedin():
    """1584 x 396. The left side stays empty because the profile photo covers it."""
    c, x = CONTENT, 830
    body = art(227, 0, 0.5) + bar(800, 52, 292)
    # LinkedIn shows the job title and skills in the headline, so the banner only adds proof.
    body += text(x, 76, 20, [["// " + c["linkedin_label"].upper(), "orange", "mono"]], 0.8)
    for n, result in enumerate(c["results"]):
        parts = [[bit, "orange" if m % 2 else "white", "bold"] for m, bit in enumerate(result["text"].split("*")) if bit]
        body += text(x, 137 + n * 100, 34, parts, -0.6, 594)  # keep text left of x = 1424, the edges can be cropped
        body += text(x, 174 + n * 100, 27, [[result["where"], "blue", "medium"]], 0, 594)
    body += text(x, 336, 21, [[c["site"], "orange", "mono"]])
    return page(1584, 396, body)


def linkedin_classic():
    """The first LinkedIn layout: skills on top, results below. Skills are the ones the headline leaves out."""
    c, x = CONTENT, 830
    body = art(227, 0, 0.5) + bar(800, 52, 292)
    body += text(x, 74, 20, [["// " + c["classic"]["label"].upper(), "orange", "mono"]], 0.8)
    body += text(x, 122, 37, [[c["classic"]["title"], "white", "bold"]], -0.6, 594)
    body += text(x, 156, 23, [[c["classic"]["tools"], "blue", "medium"]], 0, 594)
    for n, result in enumerate(c["results"]):
        body += text(x, 212 + n * 62, 28, rich(result["text"]), 0, 594)
        body += text(x, 237 + n * 62, 19, [[result["where"], "muted", "medium"]], 0, 594)
    body += text(x, 338, 19, [[c["site"], "orange", "mono"]])
    return page(1584, 396, body)


def github():
    """1280 x 420. No name or links here: GitHub already shows them beside the README."""
    c, x = CONTENT, 618
    body = art(-26, -8, 0.55) + bar(584, 54, 312, 6)
    body += text(x, 80, 22, [["// " + c["role"].upper(), "orange", "mono"]], 0.8)
    body += text(x, 136, 37, [[c["headline"], "white", "bold"]], -0.7, 616)
    body += text(x, 176, 23.6, [[c["focus"], "blue", "medium"]], 0, 616)
    for n, result in enumerate(c["results"]):
        body += text(x, 244 + n * 80, 31, rich(result["text"]), -0.2, 640)
        body += text(x, 276 + n * 80, 22, [[result["where"], "muted", "medium"]], 0, 640)
    return page(1280, 420, body, radius=16)


def phone():
    """720 x 620. Drawing on top, text below, readable on a phone."""
    c, x = CONTENT, 62
    body = '<g opacity=".9">' + art(62, -4, 0.6, with_pills=False) + "</g>"
    body += '<linearGradient id="down" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#050b10" stop-opacity="0"/><stop offset="1" stop-color="#050b10"/></linearGradient><rect y="170" width="720" height="130" fill="url(#down)"/><rect y="299" width="720" height="321" fill="#050b10"/>'
    body += bar(30, 306, 282, 6)
    body += text(x, 328, 24, [["// " + c["role"].upper(), "orange", "mono"]], 0.5)
    body += text(x, 382, 38, [[c["headline"], "white", "bold"]], -0.7, 640)
    body += text(x, 420, 24.5, [[c["focus"], "blue", "medium"]], 0, 640)
    for n, result in enumerate(c["results"]):
        body += text(x, 480 + n * 76, 32, rich(result["text"]), -0.3, 640)
        body += text(x, 512 + n * 76, 24, [[result["where"], "muted", "medium"]], 0, 640)
    return page(720, 620, body, radius=16, glow=(0.6, 0.75))


def illustration(name):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 260" width="640" height="260" role="img" aria-label="{name}"><defs>
<radialGradient id="glow" cx=".5" cy=".5" r=".6"><stop stop-color="#14304a"/><stop offset="1" stop-color="#14304a" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="32" height="32" patternUnits="userSpaceOnUse"><circle cx="16" cy="18" r="1.6" fill="#16314a"/></pattern></defs>
<rect width="640" height="260" rx="14" fill="#050b10"/><rect width="640" height="260" rx="14" fill="url(#glow)"/><rect width="640" height="260" rx="14" fill="url(#dots)"/>
{illustrations.ALL[name]()}</svg>
'''


def button(label, primary=False):
    """A link button that reads well on GitHub's light and dark pages."""
    size, pad = 17, 20
    width = pad * 2 + text_width(label, size, "medium")
    fill, color = (ORANGE, "dark") if primary else ("#0c1a26", "white")
    edge = "" if primary else f' stroke="{BLUE}" stroke-opacity=".7"'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} 40" width="{width:.0f}" height="40" role="img" aria-label="{escape(label)}">'
        f'<rect x=".75" y=".75" width="{width - 1.5:.1f}" height="38.5" rx="8" fill="{fill}"{edge}/>{text(pad, 26, size, [[label, color, "medium"]])}</svg>\n'
    )


def main():
    OUT.mkdir(exist_ok=True)
    for name, layout, png in (("banner", github, True), ("banner-phone", phone, False), ("banner-linkedin", linkedin, True), ("banner-linkedin-classic", linkedin_classic, True)):
        svg = layout()
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
        if png:
            cairosvg.svg2png(bytestring=svg.encode(), write_to=str(OUT / f"{name}.png"), scale=2)
        print(f"assets/{name}.svg  {len(svg) // 1024} KB")
    for name in illustrations.ALL:
        (OUT / f"project-{name}.svg").write_text(illustration(name), encoding="utf-8")
    for n, label in enumerate(CONTENT["buttons"]):
        (OUT / f"button-{label.lower()}.svg").write_text(button(label, primary=n == 0), encoding="utf-8")


if __name__ == "__main__":
    main()
