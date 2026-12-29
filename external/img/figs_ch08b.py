"""Pictures for Chapter 8, Sections 4 to 6 and the Boss Level.   python assets/img/figs_ch08b.py"""
import math
from figkit import Fig, C

# ---------- Quick Tests ----------
f = Fig(400, 235)                                     # a hundred in 25 fours; a ten in 2 fours and 2 left over
S = 18
for j in range(10):
    for i in range(10):
        f.rect(16 + S * i, 16 + S * j, S, S, C.peach if (i // 2 + j // 2) % 2 else C.paper, C.gray, .5)
for j in range(5):
    for i in range(5):
        f.rect(16 + 2 * S * i, 16 + 2 * S * j, 2 * S, 2 * S, 'none', C.ink, 1.8)
for j in range(10):
    f.rect(290, 16 + S * j, S, S, C.paper if j < 4 else C.peach if j < 8 else C.teal, C.gray, .5)
for j in (0, 4):
    f.rect(290, 16 + S * j, S, 4 * S, 'none', C.ink, 1.8)
f.text(322, 184, '2 left', 15, anchor='start')
f.text(106, 222, '100 = 25 fours', 16).text(299, 222, '10 = 2 fours + 2', 16)
f.save('ch08b-fours.svg')

f = Fig(330, 170)                                     # 125 sticks, one dark in every bundle
S = 13
f.grid(14, 12, 10, 10, S, sw=.6)
f.rect(14 + 9 * S, 12, S, S, C.ink)
for k in range(2):
    f.grid(172 + 26 * k, 12, 1, 10, S, sw=.6)
    f.rect(172 + 26 * k, 12, S, S, C.ink)
for k in range(5):
    f.rect(240 + 24 * (k % 3), 12 + 9 * S - 24 * (k // 3), S, S, C.ink)
f.save('ch08b-marked.svg')


# ---------- When Will We Meet Again? ----------
f = Fig(420, 140)
u = 380 / 24
for y, n, c in ((14, 8, (C.peach, C.paper)), (58, 12, (C.mint, C.white))):
    for i in range(24 // n):
        f.rect(20 + i * n * u, y, n * u, 34, c[i % 2]).text(20 + (i + .5) * n * u, y + 23, n, 17)
for v in range(25):
    f.line(20 + v * u, 100, 20 + v * u, 108 if v % 4 else 112, C.gray, 1.2)
for v in (0, 8, 12, 16, 24):
    f.text(20 + v * u, 130, v, 15)
f.line(20, 100, 400, 100, C.gray, 1.2)
f.save('ch08b-trains.svg')


def recipes(name, rows, labels=True):
    """Prime tiles lined up in columns; columns that both numbers fill are shaded."""
    cols = len(rows[0][1])
    f = Fig(74 + 48 * cols, 118)
    for k in range(cols):
        if rows[0][1][k] and rows[1][1][k]:
            f.rect(66 + 48 * k, 5, 44, 108, C.light, C.ink, 1.5, dash='5 4', r=6)
    for j, (n, t) in enumerate(rows):
        f.text(32, 41 + 50 * j, n, 19, True)
        for k, p in enumerate(t):
            if p:
                f.rect(71 + 48 * k, 16 + 50 * j, 34, 36, C.mint if j else C.peach, C.ink, 1.3, r=4).text(88 + 48 * k, 41 + 50 * j, p, 19)
    f.save(name)


recipes('ch08b-recipes.svg', [(48, [2, 2, 2, 2, 3, 0]), (60, [2, 2, 0, 0, 3, 5])])
recipes('ch08b-recipe-read.svg', [('A', [2, 2, 3, 0, 7]), ('B', [2, 0, 3, 3, 0])])


# ---------- Numbers That Are Not Fractions ----------
def wheel(f, cx, cy, R, d, loops, r=16):
    at = lambda k: (cx + R * math.sin(2 * math.pi * k / d), cy - R * math.cos(2 * math.pi * k / d))
    fills = [C.peach, C.mint]
    for i, loop in enumerate(loops):
        for a in loop:
            b = a * 10 % d
            (x1, y1), (x2, y2) = at(a), at(b)
            k = .94 if math.hypot(x1 - x2, y1 - y2) < 110 else .8
            mx, my = (x1 + x2) / 2 * k + cx * (1 - k), (y1 + y2) / 2 * k + cy * (1 - k)
            L = math.hypot(x2 - mx, y2 - my)
            ex, ey = x2 - (x2 - mx) / L * (r + 1), y2 - (y2 - my) / L * (r + 1)
            col = C.teal if i else C.orange
            f.path(f'M{x1:.1f} {y1:.1f}Q{mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}', 'none', col, 2.4, dash='6 4' if i else None)
            g = math.atan2(ey - my, ex - mx)
            f.poly([(ex, ey)] + [(ex - 10 * math.cos(g + t), ey - 10 * math.sin(g + t)) for t in (.42, -.42)], col, col, 1)
    for k in range(d):
        i = next((i for i, l in enumerate(loops) if k in l), None)
        f.circle(*at(k), r, C.white if i is None else fills[i], C.gray if i is None else C.ink, 1.5)
        f.text(at(k)[0], at(k)[1] + 6, k, 17, i is not None)


def orbit(a, d):
    out = []
    while a not in out:
        out.append(a); a = a * 10 % d
    return out


f = Fig(300, 290)
wheel(f, 150, 145, 118, 7, [orbit(1, 7)])
f.save('ch08b-wheel-7.svg')
f = Fig(320, 310)
wheel(f, 160, 155, 132, 13, [orbit(1, 13), orbit(2, 13)])
f.save('ch08b-wheel-13.svg')

f = Fig(300, 256)                                      # a square of area 2 standing on the diagonals of four unit squares
S, x, y = 100, 50, 30
for i in range(2):
    for j in range(2):
        f.rect(x + S * i, y + S * j, S, S, C.white, C.gray, 1.2)
f.poly([(x + S, y), (x + 2 * S, y + S), (x + S, y + 2 * S), (x, y + S)], C.peach, C.orange, 2.6)
f.line(x + S, y, x + S, y + 2 * S, C.gray, 1.2, dash='4 4').line(x, y + S, x + 2 * S, y + S, C.gray, 1.2, dash='4 4')
f.text(x + S / 2, y - 8, '1', 17).text(x - 12, y + S / 2 + 6, '1', 17).text(x + 1.5 * S + 14, y + 1.5 * S + 22, '?', 22, True, color=C.orange)
f.save('ch08b-diagonal.svg')

f = Fig(420, 250)                                      # where numbers live
f.rect(8, 8, 404, 234, C.white, C.ink, 1.6, r=12)
f.rect(18, 40, 252, 192, C.paper, C.ink, 1.6, r=12)
f.rect(30, 104, 176, 118, C.peach, C.ink, 1.6, r=12)
f.rect(42, 158, 126, 54, C.white, C.ink, 1.6, r=12)
f.text(210, 29, 'real numbers', 16, True).text(144, 62, 'rational', 16, True).text(118, 126, 'integers', 16, True).text(105, 178, 'whole numbers', 15, True)
f.text(105, 200, '0,  1,  2,  40', 15).text(118, 148, '−1,  −12', 15).frac(52, 82, 3, 8, 15).text(110, 88, '0.25', 15).text(178, 88, '0.333…', 15).text(238, 150, '−2.7', 15).text(238, 190, '1.5', 15)
f.text(341, 70, 'irrational', 16, True).text(341, 112, '√2', 19).text(341, 150, 'π', 21).text(341, 192, '0.1011011101…', 14)
f.save('ch08b-map.svg')


# ---------- Boss Level ----------
f = Fig(430, 270)                                      # which of Lamps 1 to 12 flash at seconds 1 to 24
for k in range(1, 13):
    y = 14 + 17.5 * k
    f.line(44, y, 424, y, C.light, 1).text(34, y + 5, k, 16, anchor='end')
    for s in range(k, 25, k):
        f.circle(38 + 15.7 * s, y, 5.6, C.orange, C.ink, .8)
f.text(24, 15, 'Lamp', 16)
for s in range(4, 25, 4):
    f.text(38 + 15.7 * s, 245, s, 16)
f.text(231, 264, 'second', 16)
f.save('ch08b-show.svg')
