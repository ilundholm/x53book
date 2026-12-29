"""Pictures for Chapter 6, sections 4 and 5, and the Boss Level.   python assets/img/figs_ch06b.py"""
from fractions import Fraction as F

from figkit import Fig, C


# ---- Where Does the Point Go? ----
def tenths_grid(f, x, y, cols, rows, u, on_w, on_h):
    """whole squares of side u ruled in tenths, with on_w by on_h tenths shaded from the bottom left"""
    s = u / 10
    f.rect(x, y + rows * u - on_h * s, on_w * s, on_h * s, C.peach, 'none')
    for i in range(1, cols * 10):
        if i % 10:
            f.line(x + i * s, y, x + i * s, y + rows * u, '#C96A34', .5)
    for j in range(1, rows * 10):
        if j % 10:
            f.line(x, y + j * s, x + cols * u, y + j * s, '#C96A34', .5)
    for i in range(cols + 1):
        f.line(x + i * u, y, x + i * u, y + rows * u, C.ink, 1.5)
    for j in range(rows + 1):
        f.line(x, y + j * u, x + cols * u, y + j * u, C.ink, 1.5)


def pennies():
    f = Fig(420, 312)
    u, x, y = 110, 56, 12
    s, w, h = u / 10, 32 * 11, 24 * 11
    top = y
    f.rect(x, top, w, h, C.peach, 'none')
    for i in range(33):
        f.line(x + i * s, top, x + i * s, top + h, C.ink if i % 10 == 0 else '#C96A34', 1.5 if i % 10 == 0 else .6)
    for j in range(25):
        yy = top + h - j * s
        f.line(x, yy, x + w, yy, C.ink if j % 10 == 0 else '#C96A34', 1.5 if j % 10 == 0 else .6)
    f.rect(x, top, w, h, 'none', C.ink, 2)
    f.rect(x + u, top + h - 2 * u, u, u, C.white, C.teal, 4, op='.82').text(x + 1.5 * u, top + h - 1.5 * u + 9, '$1', 26, True, color=C.teal)
    f.rect(x + 24 * s, top + h - 4 * s, s, s, C.ink)
    f.rect(x + 25.5 * s, top + h - 4.6 * s, 38, 24, C.white, 'none').text(x + 25.5 * s + 19, top + h - 4.6 * s + 18, '1¢', 18, True)
    f.text(x + w / 2, top + h + 26, '3.2 yards', 19, True).text(x - 10, top + h / 2 + 6, '2.4', 19, True, 'end')
    return f, 'ch06b-pennies.svg'


def scale():
    f = Fig(420, 150)
    x, w = 22, 376
    for i in range(8):
        f.rect(x + i * w / 8, 54, w / 8, 36, C.peach if i % 2 == 0 else C.white, C.ink, 1.6).text(x + (i + .5) * w / 8, 79, i + 1, 18, True)
    for i in range(9):
        X = x + i * w / 8
        f.line(X, 46, X, 54).line(X, 90, X, 98)
        if i % 2 == 0:
            f.text(X, 39, f'{i * 6 // 10}.{i * 6 % 10}' if i else '0', 17, color=C.teal).text(X, 116, i * 6, 17)
    f.text(210, 16, 'gigabytes', 17, True, color=C.teal).text(210, 141, 'tenths of a gigabyte', 17, True)
    return f, 'ch06b-scale.svg'


def read_grid():
    f = Fig(420, 220)
    tenths_grid(f, 10, 10, 2, 1, 200, 14, 6)
    f.rect(10, 10 + 80, 280, 120, 'none', C.ink, 3)
    return f, 'ch06b-read-grid.svg'


# ---- The Movie Runs Backward ----
M = '\u2212'
num = lambda v: M + str(-v) if v < 0 else str(v)


def tub(f, x, y, w, h, level, top, duck=True):
    """a tub w wide and h tall whose middle is 0; levels run from -top to top"""
    mid = y + h / 2
    yy = mid - level * (h / 2) / top
    f.rect(x, yy, w, y + h - yy, C.mint, 'none')
    f.line(x - 3, mid, x + w + 3, mid, C.orange, 1.8, '5 4')
    f.path(f'M{x} {y - 5}V{y + h}H{x + w}V{y - 5}', 'none', C.ink, 2.4)
    if duck:
        k, cx = w / 62, x + w / 2 - 2
        f.path(f'M{cx - 13 * k:.1f} {yy - 5 * k:.1f}Q{cx - 11 * k:.1f} {yy + 4 * k:.1f} {cx:.1f} {yy + 4 * k:.1f}Q{cx + 12 * k:.1f} {yy + 4 * k:.1f} {cx + 12 * k:.1f} {yy - 4 * k:.1f}Q{cx + 5 * k:.1f} {yy - 7 * k:.1f} {cx + 1 * k:.1f} {yy - 4 * k:.1f}Q{cx - 6 * k:.1f} {yy - 3 * k:.1f} {cx - 13 * k:.1f} {yy - 5 * k:.1f}Z', C.gold, C.ink, 1.2)
        f.circle(cx + 7 * k, yy - 10 * k, 5.6 * k, C.gold, C.ink, 1.2).path(f'M{cx + 12 * k:.1f} {yy - 11 * k:.1f}L{cx + 18 * k:.1f} {yy - 9 * k:.1f}L{cx + 12 * k:.1f} {yy - 7 * k:.1f}Z', C.orange, C.ink, .8)


def film():
    f = Fig(420, 166)
    for i, t in enumerate(range(-3, 4)):
        x = 5 + 59 * i
        f.rect(x, 4, 56, 104, C.white, C.gray, 1.2)
        tub(f, x + 7, 28, 42, 72, -2 * t, 7.4)
        f.text(x + 28, 130, num(t), 18)
        f.text(x + 28, 156, num(-2 * t), 19, True, color=C.orange if t < 0 else C.teal if t > 0 else C.ink)
    return f, 'ch06b-film.svg'


def read_film():
    f = Fig(420, 196)
    for i, (t, lv, lab) in enumerate(((-1, 3, '1 minute ago'), (0, 0, 'now'), (2, -6, 'in 2 minutes'))):
        x = 6 + 138 * i
        f.rect(x, 4, 132, 160, C.white, C.gray, 1.2)
        tub(f, x + 40, 26, 80, 128, lv, 7.4)
        for v in (6, 3, 0, -3, -6):
            yy = 90 - v * 64 / 7.4
            f.line(x + 34, yy, x + 40, yy, C.ink, 1.4).text(x + 30, yy + 6, num(v), 17, anchor='end')
        f.text(x + 66, 186, lab, 18)
    return f, 'ch06b-read-film.svg'


def corner():
    f = Fig(300, 280)
    x, y, u = 40, 34, 24
    f.grid(x, y, 10, 10, u, C.peach, {(i, j) for i in range(8) for j in range(7)}, C.white, C.gray, .8)
    for (a, b, w, h, up) in ((0, 7, 10, 3, 1), (8, 0, 2, 10, 0)):             # rows slant one way, columns the other
        X, Y, W, H = x + a * u, y + b * u, w * u, h * u
        s = -H + 6
        while s < W:
            p, q = max(s, 0), min(s + H, W)
            f.line(X + p, Y + H - (p - s) if up else Y + (p - s), X + q, Y + H - (q - s) if up else Y + (q - s), C.teal if up else C.orange, 1.5)
            s += 12
    f.line(x, y + 7 * u, x + 10 * u, y + 7 * u, C.ink, 2.2).line(x + 8 * u, y, x + 8 * u, y + 10 * u, C.ink, 2.2)
    f.rect(x + 8 * u, y + 7 * u, 2 * u, 3 * u, 'none', C.ink, 3.4)
    f.text(x + 4 * u, 25, '8', 20, True).text(x + 9 * u, 25, '2', 20, True).text(28, y + 3.5 * u + 7, '7', 20, True, 'end').text(28, y + 8.5 * u + 7, '3', 20, True, 'end')
    return f, 'ch06b-corner.svg'


# ---- Boss Level ----
def robot():
    f = Fig(420, 214)
    X = lambda v: 30 + 360 * float(v)
    f.line(X(0), 20, X(0), 176, C.gray, 1.2, '4 4')
    pos, m = F(0), F(1)
    for i in range(4):
        y = 26 + 40 * i
        f.arrow(X(pos), y, X(pos + m), y, C.teal if m > 0 else C.orange, 4)
        f.circle(X(pos), y, 5, C.white, C.ink, 2)
        a = min(pos, pos + m)
        if i == 0:
            f.text(X(a + abs(m) / 2), y + 24, 'forward 1', 18)
        else:
            s = ('half as far, backward', 'half as far, forward', 'and again')[i - 1]
            f.text(X(a) - 14, y + 6, s, 18, anchor='end') if i > 1 else f.text(X(0) + 8, y + 6, '', 18)
            if i == 1:
                f.text(X(pos + m / 2), y + 24, 'back half as far', 18)
        pos += m
        m *= F(-1, 2)
    f.numberline(X(0), X(1), 180, [(0, '0'), (.5, None), (1, '1')], size=18)
    return f, 'ch06b-robot.svg'


def trip():
    f = Fig(420, 138)
    x, w = 24, 372
    for i in range(3):
        f.rect(x + i * w / 3, 40, w / 3, 40, C.peach if i < 2 else C.white, C.ink, 1.8)
    s = 6
    while s < w / 3 + 40:                                                       # stripes on the part that gets undone
        a, b = max(s - 40, 0), min(s, w / 3)
        f.line(x + 2 * w / 3 + a, 40 + s - a, x + 2 * w / 3 + b, 40 + s - b, C.teal, 1.2)
        s += 12
    f.rect(x + 2 * w / 3, 40, w / 3, 40, 'none', C.ink, 1.8)
    f.arrow(x, 24, x + w, 24, C.ink, 2.4).rect(x + w / 2 - 78, 8, 156, 26, C.white, 'none').text(x + w / 2, 28, 'first move, 1 m', 18, True)
    f.arrow(x, 98, x + 2 * w / 3, 98, C.orange, 3).text(x + w / 3, 124, 'to the dock', 18, True, color=C.orange)
    f.arrow(x + w, 98, x + 2 * w / 3 + 2, 98, C.teal, 3).text(x + 5 * w / 6, 124, 'undone', 18, True, color=C.teal)
    return f, 'ch06b-trip.svg'


def hundred():
    f = Fig(250, 250)
    x, u = 10, 23
    f.grid(x, x, 10, 10, u, C.peach, {(i, j) for i in range(6) for j in range(10)}, C.white, C.gray, 1)
    W, H = 6 * u, 3 * u
    s = -H + 5
    while s < W:
        a, b = max(s, 0), min(s + H, W)
        f.line(x + a, x + H - (a - s), x + b, x + H - (b - s), C.teal, 1.7)
        s += 10
    f.rect(x, x, W, H, 'none', C.ink, 3)
    return f, 'ch06b-hundred.svg'


ALL = [pennies, scale, read_grid, film, read_film, corner, robot, trip, hundred]

if __name__ == '__main__':
    for fn in ALL:
        fig, name = fn()
        fig.save(name)
        print(name)
