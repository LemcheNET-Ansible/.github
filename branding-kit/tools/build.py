"""Draw the logos with text as SVG, and render the PNG and JPEG files from the SVG files.

Letters become outlines: a browser loads no fonts for an SVG that is shown as an image.
Usage: python3 build.py <Roboto Slab Bold font> <Noto Sans Mono Regular font>
Needs fontTools (and brotli for .woff2), google-chrome, magick and optipng.
"""
import pathlib
import subprocess
import sys
import tempfile

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

KIT = pathlib.Path(__file__).resolve().parent.parent
SVG, PNG = KIT / "logos/svg", KIT / "logos/png"
BLUE, TEAL, CHARCOAL, WHITE = "#2546C7", "#5BBDBF", "#343131", "#FCFCFC"
ICON = (SVG / "icon-terminal-chevron.svg").read_text()
BADGE = "\n".join(line for line in ICON.splitlines() if line.startswith("    <"))


def outline(text, font, x, width, baseline, cap=None):
    """Return path data for text that fills width from x. With cap height, spread the letters."""
    cmap, glyphs, advance = font.getBestCmap(), font.getGlyphSet(), font["hmtx"]
    names = [cmap[ord(c)] for c in text]
    bounds = []
    for name in names:
        pen = BoundsPen(glyphs)
        glyphs[name].draw(pen)
        bounds.append(pen.bounds)
    left = bounds[0][0]
    natural = sum(advance[n][0] for n in names[:-1]) + bounds[-1][2] - left
    if cap:
        scale = cap / bounds[names.index(cmap[ord("I")])][3]
        gap = (width / scale - natural) / (len(names) - 1)
    else:
        scale, gap = width / natural, 0
    position, data = -left, []
    for name in names:
        pen = SVGPathPen(glyphs, lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x + position * scale, baseline)))
        data.append(pen.getCommands())
        position += advance[name][0] + gap
    return "".join(data)


def logo(size, badge, word, label, bar, ink):
    x, y, w, h = bar
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size[0]} {size[1]}" width="{size[0]}" height="{size[1]}" role="img">
  <title>Lemche.NET Ansible</title>
  <g transform="{badge}">
{BADGE}
  </g>
  <path fill="{ink}" d="{word}"/>
  <path fill="{ink}" d="{label}"/>
  <rect x="{x}" y="{y}" width="{w / 2:g}" height="{h}" fill="{BLUE}"/>
  <rect x="{x + w / 2:g}" y="{y}" width="{w / 2:g}" height="{h}" fill="{TEAL}"/>
</svg>
"""


def render(source, target, width, height, pad=0, background="00000000"):
    with tempfile.TemporaryDirectory() as tmp:
        page = pathlib.Path(tmp, "page.html")
        page.write_text(f'<body style="margin:0"><img src="{source.as_uri()}" style="display:block;'
                        f'margin:{pad}px;width:{width - 2 * pad}px;height:{height - 2 * pad}px">')
        shot = pathlib.Path(tmp, "shot.png")
        subprocess.run(["google-chrome", "--headless=new", f"--user-data-dir={tmp}/chrome", "--hide-scrollbars",
                        "--allow-file-access-from-files", f"--default-background-color={background}",
                        f"--window-size={width},{height}", f"--screenshot={shot}", page.as_uri()],
                       check=True, capture_output=True)
        if target.suffix == ".jpg":
            subprocess.run(["magick", shot, "-quality", "92", target], check=True)
        else:
            target.unlink(missing_ok=True)  # optipng would leave a backup of it
            subprocess.run(["optipng", "-quiet", "-o2", "-strip", "all", "-out", target, shot], check=True)


slab, mono = TTFont(sys.argv[1]), TTFont(sys.argv[2])
stacked = ((800, 900), "translate(144 48)", outline("Lemche.NET", slab, 50, 700, 712),
           outline("ANSIBLE", mono, 222, 356, 807, 58), (222, 840, 356, 11))
horizontal = ((942, 378), "translate(35.5 35.5) scale(.6)", outline("Lemche.NET", slab, 395, 512, 173),
              outline("ANSIBLE", mono, 395, 264, 243, 42), (395, 268, 264, 8))
for name, layout in (("stacked", stacked), ("horizontal", horizontal)):
    for mode, ink in (("light", CHARCOAL), ("dark", WHITE)):
        (SVG / f"logo-{name}-{mode}.svg").write_text(logo(*layout, ink))

icon = SVG / "icon-terminal-chevron.svg"
(KIT / "favicons/favicon.svg").write_text(ICON)
render(icon, PNG / "github-org-avatar-512.png", 512, 512)
render(icon, KIT / "favicons/icon-512x512.png", 512, 512)
render(icon, PNG / "icon-terminal-chevron-1024.png", 1024, 1024)
render(icon, PNG / "icon-terminal-chevron-2048-padded.png", 2048, 2048, pad=256)
render(SVG / "logo-stacked-light.svg", PNG / "logo-stacked-light.png", 1600, 1800)
render(SVG / "logo-stacked-dark.svg", PNG / "logo-stacked-dark-transparent.png", 1600, 1800)
render(SVG / "logo-stacked-dark.svg", PNG / "logo-stacked-dark-surface.jpg", 1600, 1800, background="343131ff")
render(SVG / "logo-horizontal-light.svg", PNG / "logo-horizontal-light.png", 1884, 756)
render(SVG / "logo-horizontal-dark.svg", PNG / "logo-horizontal-dark-transparent.png", 1884, 756)
