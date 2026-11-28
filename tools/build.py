"""Build the Lemche.NET brand assets from src/lemchenet-mark.source.svg.

Outputs to assets/: mark (colour and mono), lockups (light and dark) with the
wordmark outlined in IBM Plex Sans, favicon.svg, PNGs and favicon.ico.
Usage: python3 -I tools/build.py   (needs fontTools, google-chrome, magick)
"""
import pathlib
import re
import subprocess
import tempfile

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)
PLEX = pathlib.Path("/usr/share/fonts/truetype/ibm-plex")

INK, INK_DARK = "#1c1d1f", "#ececec"
ACCENT, ACCENT_DARK = "#3b6fd8", "#7aa2f7"

mark_svg = (ROOT / "src" / "lemchenet-mark.source.svg").read_text()
mark_body = re.search(r"<svg[^>]*>(.*)</svg>", mark_svg, re.S).group(1)
mark_body = re.sub(r"<title>.*?</title>", "", mark_body, flags=re.S).strip()


def mark(size=None, body=mark_body, title="Lemche.NET"):
    wh = f' width="{size}" height="{size}"' if size else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"{wh} role="img">'
            f"<title>{title}</title>{body}</svg>\n")


mono_body = re.sub(r"<defs>.*?</defs>|<rect x=\"2\"[^>]*/>", "", mark_body, flags=re.S)
mono_body = mono_body.replace("#fff", "currentColor").replace("#ffc247", "currentColor")


def outline(text, font_file, x, baseline, size):
    """Return (svg path d, advance) for text set in font_file at size px."""
    font = TTFont(font_file)
    cmap, gs, hmtx = font.getBestCmap(), font.getGlyphSet(), font["hmtx"]
    scale = size / font["head"].unitsPerEm
    ds = []
    for ch in text:
        name = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x, baseline)))
        ds.append(pen.getCommands())
        x += hmtx[name][0] * scale
    return " ".join(ds), x


def lockup(ink, accent):
    size, base = 30, 43
    d1, x = outline("Lemche", PLEX / "IBMPlexSans-Bold.ttf", 76, base, size)
    d2, x = outline(".NET", PLEX / "IBMPlexSans-Medium.ttf", x, base, size)
    w = round(x + 4)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 64" width="{w * 3}" height="192" role="img">'
            f"<title>Lemche.NET</title><svg x=\"0\" y=\"0\" width=\"64\" height=\"64\" viewBox=\"0 0 64 64\">{mark_body}</svg>"
            f'<path d="{d1}" fill="{ink}"/><path d="{d2}" fill="{accent}"/></svg>\n')


files = {
    "lemchenet-mark.svg": mark(256),
    "lemchenet-mark-mono.svg": mark(256, mono_body),
    "lemchenet-lockup.svg": lockup(INK, ACCENT),
    "lemchenet-lockup-dark.svg": lockup(INK_DARK, ACCENT_DARK),
    "favicon.svg": mark(),
}
for name, svg in files.items():
    (OUT / name).write_text(svg)

# Rasterise the mark with headless Chrome (accurate gradients and antialiasing).
with tempfile.TemporaryDirectory() as tmp:
    for px in (16, 32, 48, 180, 192, 512):
        page = pathlib.Path(tmp, f"{px}.html")
        page.write_text(f'<html><body style="margin:0;background:transparent">{mark(px)}</body></html>')
        subprocess.run(["google-chrome", "--headless", "--disable-gpu", "--hide-scrollbars",
                        "--default-background-color=00000000", f"--window-size={px},{px}",
                        f"--screenshot={OUT / f'lemchenet-{px}.png'}", page.as_uri()],
                       check=True, capture_output=True)
subprocess.run(["magick", *(str(OUT / f"lemchenet-{p}.png") for p in (16, 32, 48)), str(OUT / "favicon.ico")], check=True)
for p in sorted(OUT.iterdir()):
    print(f"{p.stat().st_size:>7}  {p.name}")
