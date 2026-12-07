"""Build the Lemche.NET video-call backgrounds from the lockups in assets/.

Run tools/build.py first. Outputs to assets/wallpapers/: one SVG per concept,
and PNGs at 1920x1080 and 3840x2160. Text is outlined in IBM Plex Sans, so the
SVGs do not depend on installed fonts.
Usage: python3 -I tools/wallpapers.py   (needs fontTools, google-chrome)

Layout rules for Teams and similar tools: the centre stays empty for the
person; text sits top left, clear of the name badge Teams draws bottom left;
the mark sits in the right third, beside the shoulder rather than behind the head.
"""
import pathlib
import re
import subprocess
import tempfile

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
OUT = ASSETS / "wallpapers"
OUT.mkdir(exist_ok=True)
PLEX = pathlib.Path("/usr/share/fonts/truetype/ibm-plex")
W, H = 1920, 1080
TAGLINE = "Scaling from the outside in"
CUSTOMER = "#ffc247"
TILE_START, TILE_END = "#3d5bd9", "#2a2f8f"
BG, BG_DARK, LINE, LINE_DARK = "#f7f7f5", "#16171a", "#e3e3df", "#2d2f34"
MUTED, MUTED_DARK = "#5d6066", "#a2a5ab"
# The frame and core of the mark, on its 64-unit grid (see src/).
FRAME = "M44 25V20a5 5 0 0 0-5-5H19a5 5 0 0 0-5 5v24a5 5 0 0 0 5 5h20a5 5 0 0 0 5-5v-5"


def inner(name):
    """The lockup's content, without its outer <svg> and <title>."""
    svg = (ASSETS / name).read_text()
    svg = re.sub(r"<title>.*?</title>", "", svg, flags=re.S)
    body = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
    vb = re.search(r'viewBox="0 0 (\d+) 64"', svg).group(1)
    return body, int(vb)


def lockup(name, x=96, y=80, h=72):
    body, vbw = inner(name)
    return f'<svg x="{x}" y="{y}" width="{h * vbw / 64:.1f}" height="{h}" viewBox="0 0 {vbw} 64">{body}</svg>'


def lockup_mono(colour, opacity, x=96, y=80, h=72):
    """The dark lockup in one colour: the mono mark and the wordmark, both in colour at opacity."""
    body, vbw = inner("lemchenet-lockup-dark.svg")
    mono = (ASSETS / "lemchenet-mark-mono.svg").read_text()
    mono = re.sub(r"<title>.*?</title>", "", re.search(r"<svg[^>]*>(.*)</svg>", mono, re.S).group(1), flags=re.S)
    body = re.sub(r"(<svg[^>]*>).*?</svg>", lambda m: m.group(1) + mono + "</svg>", body, count=1, flags=re.S)
    body = re.sub(r'fill="#[0-9a-fA-F]{3,6}"', 'fill="currentColor"', body)
    return (f'<g color="{colour}" opacity="{opacity}"><svg x="{x}" y="{y}" width="{h * vbw / 64:.1f}" height="{h}" '
            f'viewBox="0 0 {vbw} 64">{body}</svg></g>')


def tagline(fill, x=96, baseline=196, size=26):
    font = TTFont(PLEX / "IBMPlexSans-Regular.ttf")
    cmap, gs, hmtx = font.getBestCmap(), font.getGlyphSet(), font["hmtx"]
    scale = size / font["head"].unitsPerEm
    ds = []
    for ch in TAGLINE:
        name = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x, baseline)))
        ds.append(pen.getCommands())
        x += hmtx[name][0] * scale
    return f'<path d="{" ".join(ds)}" fill="{fill}"/>'


def motif(x, y, s, colour, opacity):
    """The frame and core drawn large and faint, with the amber route coming in from the right edge."""
    yy = y + 32 * s
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="{FRAME}" fill="none" stroke="{colour}" stroke-opacity="{opacity}" stroke-width="2.2" stroke-linecap="round"/>'
            f'<rect x="23" y="26" width="12" height="12" rx="3" fill="{colour}" fill-opacity="{opacity}"/></g>'
            f'<path d="M{W} {yy}H{x + 33 * s}" stroke="{CUSTOMER}" stroke-width="{1.4 * s}" stroke-linecap="round"/>')


def grid(step, colour, opacity):
    lines = [f"M{x} 0V{H}" for x in range(0, W + 1, step)] + [f"M0 {y}H{W}" for y in range(0, H + 1, step)]
    return f'<path d="{"".join(lines)}" stroke="{colour}" stroke-opacity="{opacity}"/>'


def doc(title, defs, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">'
            f"<title>{title}</title><defs>{defs}</defs>{body}</svg>\n")


CONCEPTS = {
    # Dark page, indigo glow from the tile gradient behind a large faint mark.
    "dark": doc(
        "Lemche.NET background, dark",
        f'<radialGradient id="g" cx=".75" cy=".45" r=".7"><stop offset="0" stop-color="{TILE_END}" stop-opacity=".55"/>'
        f'<stop offset="1" stop-color="{TILE_END}" stop-opacity="0"/></radialGradient>',
        f'<rect width="{W}" height="{H}" fill="{BG_DARK}"/><rect width="{W}" height="{H}" fill="url(#g)"/>'
        + motif(1180, 250, 14, "#fff", .10) + lockup("lemchenet-lockup-dark.svg") + tagline(MUTED_DARK)),
    # The tile gradient, full bleed. Reversed (dark corner top left) so the lockup's tile stands out.
    "tile": doc(
        "Lemche.NET background, tile",
        f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{TILE_END}"/>'
        f'<stop offset="1" stop-color="{TILE_START}"/></linearGradient>',
        f'<rect width="{W}" height="{H}" fill="url(#g)"/>'
        + motif(1150, 230, 15, "#fff", .16) + lockup("lemchenet-lockup-dark.svg") + tagline("#ffffffbf")),
    # Light page with a faint grid, for daylight and formal meetings.
    "light": doc(
        "Lemche.NET background, light",
        "",
        f'<rect width="{W}" height="{H}" fill="{BG}"/>' + grid(80, LINE, .6)
        + motif(1200, 260, 13, TILE_END, .12) + lockup("lemchenet-lockup.svg") + tagline(MUTED)),
    # Dark blueprint grid, nothing but the amber route coming in from the right.
    "blueprint": doc(
        "Lemche.NET background, blueprint",
        f'<radialGradient id="g" cx=".5" cy=".5" r=".6"><stop offset=".3" stop-color="{BG_DARK}" stop-opacity=".9"/>'
        f'<stop offset="1" stop-color="{BG_DARK}" stop-opacity="0"/></radialGradient>',
        f'<rect width="{W}" height="{H}" fill="{BG_DARK}"/>' + grid(48, LINE_DARK, .7)
        + f'<rect width="{W}" height="{H}" fill="url(#g)"/>'
        + f'<path d="M{W} 540H1660" stroke="{CUSTOMER}" stroke-width="14" stroke-linecap="round"/>'
        + lockup("lemchenet-lockup-dark.svg") + tagline(MUTED_DARK)),
    # The blueprint without colour or tagline: a faint one-colour lockup on the dark grid.
    "neutral": doc(
        "Lemche.NET background, neutral",
        f'<radialGradient id="g" cx=".5" cy=".5" r=".6"><stop offset=".3" stop-color="{BG_DARK}" stop-opacity=".9"/>'
        f'<stop offset="1" stop-color="{BG_DARK}" stop-opacity="0"/></radialGradient>',
        f'<rect width="{W}" height="{H}" fill="{BG_DARK}"/>' + grid(48, LINE_DARK, .7)
        + f'<rect width="{W}" height="{H}" fill="url(#g)"/>'
        + lockup_mono(MUTED_DARK, .35)),
}

with tempfile.TemporaryDirectory() as tmp:
    for name, svg in CONCEPTS.items():
        stem = f"lemchenet-background-{name}"
        (OUT / f"{stem}.svg").write_text(svg)
        page = pathlib.Path(tmp, f"{name}.html")
        page.write_text(f'<html><body style="margin:0">{svg}</body></html>')
        for scale, px in ((1, "1920x1080"), (2, "3840x2160")):
            subprocess.run(["google-chrome", "--headless", "--disable-gpu", "--hide-scrollbars",
                            f"--force-device-scale-factor={scale}", f"--window-size={W},{H}",
                            f"--screenshot={OUT / f'{stem}-{px}.png'}", page.as_uri()],
                           check=True, capture_output=True)
for p in sorted(OUT.iterdir()):
    print(f"{p.stat().st_size:>8}  {p.name}")
