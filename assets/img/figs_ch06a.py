"""Pictures for Chapter 6, sections 1 to 3.   python assets/img/figs_ch06a.py"""
from fractions import Fraction as F

from figkit import Fig, C

DARK = '#D98A55'                       # prints darker than mint, so the two shades differ in gray


def hatch(f, x, y, w, h, gap=9, color=C.teal):
    """slanted stripes inside a rectangle, so that color is never the only clue"""
    t = -h + gap / 2
    while t < w:
        a, b = max(t, 0), min(t + h, w)
        f.line(x + a, y + h - (a - t), x + b, y + h - (b - t), color, 1)
        t += gap


def cells(f, x, y, w, h, parts, a, b, a0=0, b0=None):
    """a strip of equal parts: a dark ones starting at a0, then b striped ones"""
    b0 = a0 + a if b0 is None else b0
    u = w / parts
    f.rect(x, y, w, h, C.white)
    f.rect(x + a0 * u, y, a * u, h, DARK, 'none')
    f.rect(x + b0 * u, y, b * u, h, C.mint, 'none')
    if b:
        hatch(f, x + b0 * u, y, b * u, h)
    for i in range(1, parts):
        f.line(x + i * u, y, x + i * u, y + h, C.ink, 1.2)
    f.rect(x, y, w, h, 'none', C.ink, 1.6)


def line_fifths():
    f = Fig(420, 130)
    f.numberline(28, 392, 74, [(i / 10, {0: '−1', 5: '0', 10: '1'}.get(i)) for i in range(11)], size=18)
    x = lambda v: 28 + 364 * float(v + 1) / 2
    f.arc_arrow(x(F(-3, 5)), x(F(2, 5)), 60, 30, '5 fifths', size=18)
    f.circle(x(F(-3, 5)), 74, 5, C.teal).circle(x(F(2, 5)), 74, 5, C.teal)
    f.text(x(F(-3, 5)) - 11, 113, '−', 18).frac(x(F(-3, 5)) + 4, 107, 3, 5, 17).frac(x(F(2, 5)), 107, 2, 5, 17)
    return f, 'ch06-line-fifths.svg'


def unlike():
    f = Fig(420, 262)
    X, W, H = 62, 348, 36
    cells(f, X, 10, W, H, 3, 2, 0); f.frac(30, 28, 2, 3, 18)
    cells(f, X, 58, W, H, 4, 0, 1); f.frac(30, 76, 1, 4, 18)
    f.arrow(X + W / 2, 102, X + W / 2, 124)
    f.text(X + W / 2 + 14, 118, 'cut into twelfths', 17, anchor='start', color=C.teal)
    cells(f, X, 132, W, H, 12, 8, 0); f.frac(30, 150, 8, 12, 18)
    cells(f, X, 176, W, H, 12, 0, 3); f.frac(30, 194, 3, 12, 18)
    cells(f, X, 220, W, H, 12, 8, 3); f.frac(30, 238, 11, 12, 18)
    return f, 'ch06-unlike.svg'


def count_up():
    f = Fig(420, 150)
    x = lambda v: 24 + 372 * float(v - 2) / 4
    f.numberline(24, 396, 92, [(i / 4, str(i + 2)) for i in range(5)], size=18)
    a, b = F(8, 3), F(21, 4)
    for u, v, t, h in ((a, 3, (1, 3), 13), (3, 5, '2', 34), (5, b, (1, 4), 11)):
        f.arc_arrow(x(u), x(v), 82, h)
        m = (x(u) + x(v)) / 2
        f.frac(m, 82 - h - 28, t[0], t[1], 16, C.teal) if isinstance(t, tuple) else f.text(m, 82 - h - 8, t, 18, True, color=C.teal)
    for v, s in ((a, (2, 2, 3)), (b, (5, 1, 4))):
        f.circle(x(v), 92, 5, C.teal)
        d = -4 if v == a else 12
        f.text(x(v) + d - 8, 128, s[0], 18).frac(x(v) + d + 6, 122, s[1], s[2], 15)
    return f, 'ch06-count-up.svg'


def read_sum():
    f = Fig(420, 70)
    cells(f, 12, 12, 396, 46, 10, 4, 5)
    return f, 'ch06-read-sum.svg'


def sheet(f, x, y, w, h, cols, rows, c, a, dashed=False):
    """an area picture: c columns shaded, and a rows of those striped"""
    u, v = w / cols, h / rows
    f.rect(x, y, w, h, C.white)
    f.rect(x, y, c * u, h, C.peach, 'none').rect(x, y, c * u, a * v, C.mint, 'none')
    hatch(f, x, y, c * u, a * v)
    for i in range(1, cols):
        f.line(x + i * u, y, x + i * u, y + h, C.ink, 1.8)
    for i in range(1, rows):
        f.line(x, y + i * v, x + w, y + i * v, C.ink, 1.3, '6 4')
    return f.rect(x, y, w, h, 'none', C.ink, 2)


def sixteenth():
    f = Fig(260, 260)
    x, w = 10, 240
    f.rect(x + 120, x + 120, 60, 60, C.mint, 'none')
    hatch(f, x + 120, x + 120, 60, 60)
    for i in (1, 3):
        f.line(x + 60 * i, x, x + 60 * i, x + w, C.gray, 1.3, '6 5').line(x, x + 60 * i, x + w, x + 60 * i, C.gray, 1.3, '6 5')
    f.line(x + 120, x, x + 120, x + w, C.ink, 2.4).line(x, x + 120, x + w, x + 120, C.ink, 2.4).rect(x, x, w, w, 'none', C.ink, 2.4)
    return f, 'ch06-sixteenth.svg'


def of_area():
    f = Fig(400, 262)
    x, y, w, h = 62, 40, 325, 180
    sheet(f, x, y, w, h, 5, 3, 4, 2)
    f.text(x + 130, 24, '4 of 5 columns', 18, True).line(x, 31, x + 260, 31, C.ink, 1.6)
    f.line(52, y, 52, y + 120, C.teal, 2).frac(28, y + 60, 2, 3, 19, C.teal)
    f.text(x + w / 2, 248, 'whole pan: 3 rows of 5', 18)
    return f, 'ch06-of-area.svg'


def mixed_area():
    f = Fig(420, 252)
    U = 132
    x, y, w, h = 66, 40, 2.5 * U, U * 4 / 3
    f.rect(x, y, 2 * U, U, C.peach).rect(x + 2 * U, y, U / 2, U, C.mint).rect(x, y + U, 2 * U, U / 3, C.mint).rect(x + 2 * U, y + U, U / 2, U / 3, C.gold)
    f.line(x + U, y, x + U, y + h, C.gray, 1.2, '5 5').rect(x, y, w, h, 'none', C.ink, 2)
    f.text(x + U, 28, '2', 19, True).frac(x + 2.25 * U, 20, 1, 2, 16)
    f.text(42, y + U / 2 + 6, '1', 19, True).frac(42, y + U * 7 / 6, 1, 3, 16)
    f.rect(x + U - 16, y + U / 2 - 18, 32, 32, C.peach, 'none').text(x + U, y + U / 2 + 7, '2', 22, True)
    f.frac(x + 2.25 * U, y + U / 2, 1, 2, 19).rect(x + U - 14, y + U + 2, 28, U / 3 - 4, C.mint, 'none').frac(x + U, y + U * 7 / 6, 2, 3, 17).frac(x + 2.25 * U, y + U * 7 / 6, 1, 6, 17)
    f.text(x + w / 2, 240, 'area in square feet', 17, color=C.gray)
    return f, 'ch06-mixed-area.svg'


def read_area():
    f = Fig(280, 230)
    sheet(f, 12, 12, 256, 205, 4, 5, 3, 2)
    return f, 'ch06-read-area.svg'


def ruler(f, X, y, marks, size=18):
    f.line(X(0), y, X(marks[-1][0]), y)
    for v, t in marks:
        f.line(X(v), y - 6, X(v), y + 6).text(X(v), y + 24, t, size)


def leftover():
    f = Fig(420, 184)
    X = lambda v: 16 + 388 * float(v) / 3
    f.rect(X(0), 12, X(3) - X(0), 34, C.peach, C.ink, 1.6).text(X(F(3, 2)), 36, '3 minutes', 18)
    for k in range(4):
        f.rect(X(k * F(2, 3)), 60, X(F(2, 3)) - X(0), 40, C.mint, C.teal, 2).text(X((k + F(1, 2)) * F(2, 3)), 86, k + 1, 18, True, color=C.teal)
    a = X(F(8, 3))
    f.rect(a, 60, X(3) - a, 40, C.white, C.teal, 2, '5 4')
    f.text((a + X(3)) / 2, 87, '?', 20, True, color=C.teal)
    ruler(f, X, 126, [(k, str(k)) for k in range(4)])
    f.text(X(F(3, 2)), 178, 'each clip is 2/3 of a minute', 17, color=C.gray)
    return f, 'ch06-leftover.svg'


def one_minute():
    f = Fig(420, 168)
    X = lambda v: 40 + 250 * float(v)
    f.rect(X(0), 12, 250, 34, C.peach, C.ink, 1.6).text(X(F(1, 2)), 36, '1 minute', 18)
    f.rect(X(0), 62, X(F(2, 3)) - X(0), 44, C.mint, C.teal, 2).text(X(F(1, 3)), 91, '1 clip', 18, True, color=C.teal)
    f.rect(X(F(2, 3)), 62, X(1) - X(F(2, 3)), 44, C.mint, 'none').rect(X(F(2, 3)), 62, X(F(4, 3)) - X(F(2, 3)), 44, 'none', C.teal, 2, '5 4')
    f.frac(X(F(5, 6)) - 22, 82, 1, 2, 17, C.teal).text(X(F(5, 6)) + 12, 90, 'clip', 18, True, color=C.teal)
    f.line(X(1), 6, X(1), 112, C.ink, 1.8, '4 4')
    ruler(f, X, 132, [(0, '0'), (F(1, 3), ''), (F(2, 3), ''), (1, '1')])
    return f, 'ch06-one-minute.svg'


def whole_trip():
    f = Fig(420, 140)
    u = 97
    for k in range(4):
        f.rect(16 + k * u, 48, u, 42, C.peach if k < 3 else C.white, C.ink, 1.8, None if k < 3 else '6 5')
        f.text(16 + (k + .5) * u, 76, '2' if k < 3 else '?', 20, True)
    f.line(16, 38, 16 + 3 * u, 38, C.teal, 2).line(16, 32, 16, 44, C.teal, 2).line(16 + 3 * u, 32, 16 + 3 * u, 44, C.teal, 2)
    f.text(16 + 1.5 * u, 24, '6 miles so far', 18, True, color=C.teal)
    f.text(16 + 2 * u, 124, 'the whole trip', 18)
    f.line(16, 104, 16 + 4 * u, 104, C.ink, 1.6).line(16, 98, 16, 110).line(16 + 4 * u, 98, 16 + 4 * u, 110)
    return f, 'ch06-whole-trip.svg'


def read_fit():
    f = Fig(420, 130)
    X = lambda v: 20 + 380 * float(v) / 2
    f.rect(X(0), 14, X(F(5, 3)) - X(0), 40, C.peach, C.ink, 1.8)
    for k in range(1, 5):
        f.line(X(F(k, 3)), 14, X(F(k, 3)), 54, C.ink, 1)
    for a, b in ((0, F(2, 3)), (F(2, 3), F(4, 3)), (F(4, 3), F(5, 3))):
        f.path(f'M{X(a) + 4:.1f} 60v10H{X(b) - 4:.1f}v-10', 'none', C.teal, 2.6)
    ruler(f, X, 92, [(F(k, 3), {0: '0', 3: '1', 6: '2'}.get(k, '')) for k in range(7)])
    return f, 'ch06-read-fit.svg'


ALL = [line_fifths, unlike, count_up, read_sum, sixteenth, of_area, mixed_area, read_area, leftover, one_minute, whole_trip, read_fit]

if __name__ == '__main__':
    for make in ALL:
        fig, name = make()
        print(fig.save(name))
