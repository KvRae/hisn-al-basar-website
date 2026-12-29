#!/usr/bin/env python3
"""Draws the calligraphy of the site: titles, the name in the header, and the logo.

Usage:
  pip install fonttools uharfbuzz skia-pathops
  python3 tools/letters.py Amiri-Bold.ttf ArefRuqaa-Bold.ttf

Every title keeps its words as real text for screen readers and search engines, in <span class="said">. This
script replaces the drawing behind it, so after changing the words, run it again. tools/check.py notices when
somebody forgot.

  Amiri: https://github.com/aliftype/amiri, for Arabic
  Aref Ruqaa: https://github.com/aliftype/aref-ruqaa, for English. Both SIL Open Font License 1.1
"""
import html
import re
import sys
from pathlib import Path

import pathops
import uharfbuzz as hb
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

SITE = Path(__file__).resolve().parent.parent / "site"
SMALLEST_DOT, LARGEST_DOT = 0.001, 0.035  # of a square em
SAID = re.compile(r'(<span class="said">([^<]+)</span>)(?:<svg class="word".*?</svg>\s*)*', re.S)


class Hand:
    """A font, and the side from which it is written."""

    def __init__(self, file, size, from_right):
        self.font, self.size, self.from_right = TTFont(file), size, from_right
        self.glyphs, self.em = self.font.getGlyphSet(), self.font["head"].unitsPerEm
        self.shaper = hb.Font(hb.Face(Path(file).read_bytes()))

    def outlines(self, text):
        """The letters as closed lines without seams where they join, in hundredths of an em, y down."""
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        hb.shape(self.shaper, buffer)
        k, x, shape = 100 * self.size / self.em, 0, pathops.Path()
        for info, pos in zip(buffer.glyph_infos, buffer.glyph_positions):
            fit = (k, 0, 0, -k, k * (x + pos.x_offset), -k * pos.y_offset)
            self.glyphs[self.font.getGlyphName(info.codepoint)].draw(
                TransformPen(shape.getPen(glyphSet=self.glyphs), fit))
            x += pos.x_advance
        shape.simplify(fix_winding=True, keep_starting_points=False)
        pen = DecomposingRecordingPen(None)
        shape.draw(pen)
        return [Line(steps) for steps in split(pen.value)]


def split(steps):
    part = []
    for step in steps:
        part.append(step)
        if step[0] in ("closePath", "endPath"):
            yield part
            part = []


class Line:
    """One closed line."""

    def __init__(self, steps):
        self.steps = steps
        bounds, area = BoundsPen(None), AreaPen(None)
        self.play(bounds), self.play(area)
        self.box, self.area = bounds.bounds, area.value

    def play(self, pen):
        for name, args in self.steps:
            getattr(pen, name)(*args)

    def d(self):
        pen = SVGPathPen(None, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        self.play(pen)
        return pen.getCommands()

    def begun_at(self, from_right):
        """The same line, beginning at the tip where the pen would start."""
        points, moves = [self.steps[0][1][0]], self.steps[1:-1]
        points += [args[-1] for _, args in moves]
        if points[-1] != points[0]:
            moves = moves + [("lineTo", (points[0],))]
            points.append(points[0])
        best = (max if from_right else min)(range(len(moves)), key=lambda i: points[i][0])
        return Line([("moveTo", (points[best],)), *moves[best:], *moves[:best], ("closePath", ())])


def dots_of(lines):
    """Dots are small and filled. A small line that turns the other way is a hole."""
    turn = max(lines, key=lambda l: abs(l.area)).area
    return [l for l in lines if SMALLEST_DOT < abs(l.area) / 1e4 < LARGEST_DOT and l.area * turn > 0
            and .5 < (l.box[2] - l.box[0]) / (l.box[3] - l.box[1]) < 2]


def layers(lines, from_right):
    """The ink, the lines that the pen draws first, and the dots, which are the suns of the name."""
    dots = dots_of(lines)
    letters = [l for l in lines if l not in dots]
    ink = f'<path class="ink" d="{"".join(l.d() for l in letters)}"/>' if letters else ""
    pens = "".join(f'<path class="pen" pathLength="1" d="{l.begun_at(from_right).d()}"/>' for l in letters)
    return ink + pens + "".join(f'<path class="dot" d="{l.d()}"/>' for l in dots)


def title(text, hand):
    """One drawing for each word, all of the same height, so that a long title breaks like text."""
    words = [(w, hand.outlines(w)) for w in text.split()]
    top = min(l.box[1] for _, ls in words for l in ls) - 1
    low = max(l.box[3] for _, ls in words for l in ls) + 1
    drawn = []
    for word, lines in words:
        left, right = min(l.box[0] for l in lines) - 1, max(l.box[2] for l in lines) + 1
        drawn.append(f'<svg class="word" data-word="{html.escape(word)}" aria-hidden="true" '
                     f'viewBox="{left:.1f} {top:.1f} {right - left:.1f} {low - top:.1f}" '
                     f'width="{(right - left) / 100:.2f}em" height="{(low - top) / 100:.2f}em">'
                     f'{layers(lines, hand.from_right)}</svg>')
    return "\n".join(drawn)


def moved(lines, k, x, y):
    out = []
    for l in lines:
        pen = DecomposingRecordingPen(None)
        l.play(TransformPen(pen, (k, 0, 0, k, x, y)))
        out.append(Line(pen.value))
    return out


def box(lines):
    return (min(l.box[0] for l in lines), min(l.box[1] for l in lines),
            max(l.box[2] for l in lines), max(l.box[3] for l in lines))


# The walls and the gate of the logo, made by fort() and gate() in tools/draw_logo.py of the app, for a star of radius
# 100. They begin at the foot, so that they rise from there.
WALLS = (
    "M"
    "0.0 100.0L-29.3 70.7L-39.4 70.7L-39.4 76.0L-76.0 76.0L-76.0 64.0L-72.7 64.0L-72.7 27.3L"
    "-100.0 0.0L-72.7 -27.3L-72.7 -69.7L-76.0 -69.7L-76.0 -85.7L-68.7 -85.7L-68.7 -79.0L-61.4 -79.0L"
    "-61.4 -85.7L-54.0 -85.7L-54.0 -79.0L-46.7 -79.0L-46.7 -85.7L-39.4 -85.7L-39.4 -70.7L-29.3 -70.7L"
    "0.0 -100.0L29.3 -70.7L39.4 -70.7L39.4 -85.7L46.7 -85.7L46.7 -79.0L54.0 -79.0L54.0 -85.7L"
    "61.4 -85.7L61.4 -79.0L68.7 -79.0L68.7 -85.7L76.0 -85.7L76.0 -69.7L72.7 -69.7L72.7 -27.3L"
    "100.0 0.0L72.7 27.3L72.7 27.3L72.7 64.0L76.0 64.0L76.0 76.0L39.4 76.0L39.4 70.7L"
    "29.3 70.7Z"
)
GATE = "M-9.30,82.00V67.37Q-9.30,59.12 0.00,55.40Q9.30,59.12 9.30,67.37V82.00Z"


def name(hand):
    """The logo, placed as in tools/draw_logo.py of the app: two lines within the walls, 200 wide."""
    first, second = hand.outlines("\u062d\u0635\u0646"), hand.outlines("\u0627\u0644\u0628\u0635\u0631")
    a, b = box(first), box(second)
    second = moved(second, 1, (a[0] + a[2] - b[0] - b[2]) / 2, 80)
    l, t, r, u = box(first + second)
    k = 111.7 / max(r - l, u - t)
    lines = [moved(part, k, -k * (l + r) / 2, -k * (t + u) / 2 - 4) for part in (first, second)]
    parts = "".join(f'<g class="line">{layers(part, True)}</g>' for part in lines)
    return (f'<svg class="name" viewBox="-102 -102 204 204" aria-hidden="true">'
            f'<path class="walls" pathLength="1" d="{WALLS}"/>{parts}<path class="dot gate" d="{GATE}"/></svg>')


def main():
    arabic, latin = Hand(sys.argv[1], 1.0, True), Hand(sys.argv[2], 1.12, False)
    for file in sorted(SITE.rglob("*.html")):
        old = file.read_text(encoding="utf-8")
        draw = lambda m: m[1] + title(html.unescape(m[2]), arabic if re.search("[\u0600-\u06ff]", m[2]) else latin)
        new = SAID.sub(draw, old)
        new = re.sub(r'<svg class="name".*?</svg>', lambda m: name(arabic), new, flags=re.S)
        if new != old:
            file.write_text(new, encoding="utf-8")
            print(f"{file.relative_to(SITE)}: {len(new) // 1024} KB")


if __name__ == "__main__":
    main()
