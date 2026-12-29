"""Draws the book's still pictures as SVG, in one consistent style.

    from figkit import Fig, C
    f = Fig(400, 160)                      # units are about pixels at normal size
    f.rect(10, 10, 80, 40, C.peach)        # x, y, w, h, fill; stroke=, sw=, dash=, r=
    f.line(0, 0, 50, 50); f.circle(x, y, r, C.teal); f.poly([(x, y), ...], C.mint); f.path('M0 0L10 10')
    f.text(x, y, '3/4', size=16, bold=True, anchor='middle', color=C.ink)    # y is the baseline
    f.frac(x, y, 3, 4)                     # a stacked fraction centered on (x, y)
    f.numberline(x0, x1, y, [(pos, label), ...])   # pos from 0 to 1; label may be a string, a (top, bottom) fraction or None
    f.bar(x, y, w, h, parts=5, shaded=3)   # a strip cut into equal parts
    f.grid(x, y, cols, rows, cell, C.peach, shaded=None)      # shaded: set of (col, row) or a number of cells
    f.arrow(x1, y1, x2, y2); f.arc_arrow(x1, x2, y, height, label)
    f.blocks(x, y, h, t, o, cell=6)        # base-ten blocks: hundreds, tens, ones
    f.save('ch05-fold.svg')                # next to this file; use as img/ch05-fold.svg
"""
import math
from pathlib import Path
from xml.sax.saxutils import escape


class C:
    orange, bright, peach, paper, teal, mint, gray, light, ink, gold, white = (
        '#B34A0E', '#F36E24', '#F8C9A8', '#FDF6F0', '#1F6670', '#BFDDE0', '#5B5F66', '#D9DBDE', '#23262B', '#E0A526', '#FFFFFF')


def n(v):
    return f'{v:.2f}'.rstrip('0').rstrip('.') if isinstance(v, float) else str(v)


class Fig:
    def __init__(self, w, h):
        self.w, self.h, self.o = w, h, []

    def add(self, s):
        self.o.append(s)
        return self

    def _s(self, fill, stroke, sw, dash=None, op=None):
        return (f' fill="{fill}" stroke="{stroke}" stroke-width="{n(sw)}"' + (f' stroke-dasharray="{dash}"' if dash else '') + (f' opacity="{op}"' if op else ''))

    def rect(self, x, y, w, h, fill='none', stroke=C.ink, sw=1.3, dash=None, r=0, op=None):
        return self.add(f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{r}"{self._s(fill, stroke, sw, dash, op)}/>')

    def circle(self, x, y, r, fill='none', stroke=C.ink, sw=1.3, dash=None, op=None):
        return self.add(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}"{self._s(fill, stroke, sw, dash, op)}/>')

    def line(self, x1, y1, x2, y2, stroke=C.ink, sw=1.5, dash=None):
        return self.add(f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}"{self._s("none", stroke, sw, dash)} stroke-linecap="round"/>')

    def poly(self, pts, fill='none', stroke=C.ink, sw=1.5, dash=None, op=None, close=True):
        tag = 'polygon' if close else 'polyline'
        return self.add(f'<{tag} points="{" ".join(n(a) + "," + n(b) for a, b in pts)}"{self._s(fill, stroke, sw, dash, op)} stroke-linejoin="round"/>')

    def path(self, d, fill='none', stroke=C.ink, sw=1.5, dash=None, op=None):
        return self.add(f'<path d="{d}"{self._s(fill, stroke, sw, dash, op)} stroke-linecap="round" stroke-linejoin="round"/>')

    def text(self, x, y, t, size=15, bold=False, anchor='middle', color=C.ink, italic=False):
        return self.add(f'<text x="{n(x)}" y="{n(y)}" font-size="{size}" text-anchor="{anchor}" fill="{color}"' + (' font-weight="700"' if bold else '')
                        + (' font-style="italic"' if italic else '') + f'>{escape(str(t))}</text>')

    def frac(self, x, y, a, b, size=15, color=C.ink):
        w = size * .32 * max(len(str(a)), len(str(b))) + 3
        return self.text(x, y - size * .22, a, size, color=color).line(x - w, y, x + w, y, color, 1.2).text(x, y + size * .95, b, size, color=color)

    def label(self, x, y, t, size=15, color=C.ink):
        return self if t is None else self.frac(x, y + size * 1.15, t[0], t[1], size, color) if isinstance(t, tuple) else self.text(x, y + size * .8, t, size, color=color)

    def numberline(self, x0, x1, y, marks, arrows=True, size=15, tick=7):
        e = 14 if arrows else 0
        self.line(x0 - e, y, x1 + e, y)
        if arrows:
            self.path(f'M{n(x1 + e - 6)} {n(y - 4)}L{n(x1 + e)} {n(y)}L{n(x1 + e - 6)} {n(y + 4)}').path(f'M{n(x0 - e + 6)} {n(y - 4)}L{n(x0 - e)} {n(y)}L{n(x0 - e + 6)} {n(y + 4)}')
        for p, t in marks:
            x = x0 + (x1 - x0) * p
            self.line(x, y - tick, x, y + tick).label(x, y + tick + 5, t, size)
        return self

    def bar(self, x, y, w, h, parts=1, shaded=0, fill=C.peach, empty=C.white, stroke=C.ink):
        for i in range(parts):
            self.rect(x + w * i / parts, y, w / parts, h, fill if i < shaded else empty, stroke)
        return self

    def grid(self, x, y, cols, rows, cell, fill=C.peach, shaded=None, empty=C.white, stroke=C.orange, sw=.7, border=True):
        on = {(i % cols, i // cols) for i in range(shaded)} if isinstance(shaded, int) else shaded
        for j in range(rows):
            for i in range(cols):
                self.rect(x + i * cell, y + j * cell, cell, cell, fill if on is None or (i, j) in on else empty, stroke, sw)
        return self.rect(x, y, cols * cell, rows * cell, 'none', C.ink, 1.4) if border else self

    def arrow(self, x1, y1, x2, y2, stroke=C.teal, sw=2):
        a = math.atan2(y2 - y1, x2 - x1)
        p = [(x2 - 9 * math.cos(a + s), y2 - 9 * math.sin(a + s)) for s in (.45, -.45)]
        return self.line(x1, y1, x2, y2, stroke, sw).poly([(x2, y2)] + p, stroke, stroke, 1)

    def arc_arrow(self, x1, x2, y, height, label=None, stroke=C.teal, sw=2, size=14):
        self.path(f'M{n(x1)} {n(y)}Q{n((x1 + x2) / 2)} {n(y - 2 * height)} {n(x2)} {n(y)}', 'none', stroke, sw)
        a = math.atan2(2 * height, (x2 - x1) / 2)
        p = [(x2 - 9 * math.cos(a + s), y - 9 * math.sin(a + s)) for s in (.45, -.45)]
        self.poly([(x2, y)] + p, stroke, stroke, 1)
        return self if label is None else self.text((x1 + x2) / 2, y - height - 6, label, size, True, color=stroke)

    def blocks(self, x, y, h=0, t=0, o=0, cell=6):
        for _ in range(h):
            self.grid(x, y, 10, 10, cell, sw=.4); x += 11.5 * cell
        for _ in range(t):
            self.grid(x, y, 1, 10, cell, sw=.4); x += 1.9 * cell
        x += cell if t and o else 0
        for i in range(o):
            self.grid(x + (i % 3) * 1.6 * cell, y + (9 - 1.6 * (i // 3)) * cell, 1, 1, cell)
        return self

    def save(self, name):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(self.w)} {n(self.h)}" width="{n(self.w)}" height="{n(self.h)}" '
               f'font-family="Segoe UI, Noto Sans, Arial, sans-serif"><rect width="100%" height="100%" fill="#fff"/>' + ''.join(self.o) + '</svg>')
        Path(__file__).with_name(name).write_text(svg, encoding='utf-8', newline='\n')
        return name
