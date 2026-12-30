"""Draws rori.svg and song.svg. Letters become shapes, because GitHub does not load fonts inside pictures.

    pip install fonttools && python assets/make.py

Fonts: Reggae One and DotGothic16 (SIL Open Font License). GitHub caches pictures: use a new file name after a change.
"""
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).parent
FONTS = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
reggae, dot = (TTFont(BytesIO(urlopen(FONTS + f, timeout=60).read())) for f in ("reggaeone/ReggaeOne-Regular.ttf", "dotgothic16/DotGothic16-Regular.ttf"))
COLD, ICE, SUN = "#14243d", "#a9c9e8", "#f7cf78"


def text(font, s, x, y, size, end=False, down=0):
    """One path for a line of text. end: x is the right edge. down: vertical text with this step."""
    glyphs, names, k = font.getGlyphSet(), font.getBestCmap(), size / font["head"].unitsPerEm
    line = [glyphs[names[ord(c)]] for c in s]
    if end:
        x -= sum(g.width for g in line) * k
    pen = SVGPathPen(glyphs, lambda v: f"{v:.1f}".removesuffix(".0"))
    for g in line:
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        if down:
            y += down
        else:
            x += g.width * k
    return f'<path d="{pen.getCommands()}"/>'


def save(name, w, h, label, style, body):
    (HERE / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">\n<style>{style}\n'
                             f'@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}</style>\n{body}\n</svg>\n', encoding="utf-8", newline="\n")


# A cold room. Sunlight from a window slides over the name and turns its colours round.
beat = [9, 3, 5, 2, 8, 3, 2, 6, 3, 7, 9, 2, 8, 2, 5, 4]                      # one chopped-up drum break, played twice
bars = "".join(f'<rect class="hit" style="animation-delay:{-(i * 7 % 16) * .088:.2f}s" x="{40 + i * 15.4:.1f}" y="{340 - b * 4}" width="9" height="{b * 4}"/>' for i, b in enumerate(beat * 2))
ink = (f'<g class="chop">{text(reggae, "Rori", 26, 262, 236)}</g>' + text(dot, "hey, i'm", 42, 48, 28) + text(dot, "in early 20s", 550, 166, 43)
       + text(dot, "heading into law", 552, 216, 25) + text(dot, "building for the web", 552, 250, 25) + text(dot, "陽だまりの寒さ", 842, 62, 34, down=43) + bars)
panes = "".join(f'<path d="M{x} {y}h118l-{h * .42:.0f} {h}h-118z"/>' for y, h in ((-10, 180), (184, 190)) for x in (236 - (y + 10) * .42, 368 - (y + 10) * .42))
save("rori.svg", 900, 360, "Hey, I'm Rori in early 20s. Heading into law, building for the web.", """
.sun { animation: drift 26s ease-in-out infinite alternate; }
.still { animation: back 26s ease-in-out infinite alternate; }
.chop { animation: chop 7s step-end infinite; }
.hit { transform-box: fill-box; transform-origin: 50% 100%; animation: hit 1.41s ease-out infinite; }
@keyframes drift { from { transform: translateX(-150px); } to { transform: translateX(430px); } }
@keyframes back { from { transform: translateX(150px); } to { transform: translateX(-430px); } }
@keyframes chop { 0%, 95.5%, 100% { transform: none; } 92% { transform: translateX(13px); } 93.2% { transform: translateX(-7px); } 94.4% { transform: translateX(6px); } }
@keyframes hit { 0% { transform: scaleY(1); } 60%, 100% { transform: scaleY(.3); } }""",
     f'<defs><clipPath id="room"><rect width="900" height="360" rx="14"/></clipPath><clipPath id="window">{panes}</clipPath><g id="ink">{ink}</g></defs>\n'
     f'<g clip-path="url(#room)"><rect width="900" height="360" fill="{COLD}"/><use href="#ink" fill="{ICE}"/>\n'
     f'<g class="sun"><g clip-path="url(#window)"><g class="still"><rect width="900" height="360" fill="{SUN}"/><use href="#ink" fill="{COLD}"/></g></g></g></g>')

# The song, with a bar that takes as long as the song does.
save("song.svg", 900, 92, "Play the song: Hidamari no Samusa by Rory in early 20s, on Apple Music", """
.play { transform-origin: 0 0; animation: play 145s linear infinite; }
@keyframes play { from { transform: scaleX(0); } }""",
     f'<rect width="900" height="92" rx="14" fill="{SUN}"/><path d="M36 26l30 18-30 18z" fill="{COLD}"/>\n<g fill="{COLD}">'
     + text(dot, "陽だまりの寒さ", 88, 44, 28) + text(dot, "Rory in early 20s", 88, 68, 18) + text(dot, "listen on Apple Music", 864, 44, 20, end=True) + text(dot, "2:25", 864, 68, 18, end=True)
     + f'</g>\n<rect x="36" y="78" width="828" height="3" fill="{COLD}" opacity=".25"/><g transform="translate(36 78)"><rect class="play" width="828" height="3" fill="{COLD}"/></g>')
