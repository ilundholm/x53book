"""Pictures for Chapter 1, Bundles.   python assets/img/figs_ch01.py"""
import math
from figkit import Fig, C


def star(f, x, y, r=17, fill=C.peach):
    p = [(x + (r if k % 2 == 0 else r * .45) * math.sin(math.pi * k / 5), y - (r if k % 2 == 0 else r * .45) * math.cos(math.pi * k / 5)) for k in range(10)]
    f.poly(p, fill, C.orange, 1.5)


# ---------- Counting Is Harder Than It Looks
f = Fig(420, 270)
rows = [('Child A', [[1], [2], [], [3], [4], [5]], '“Five!”'), ('Child B', [[1], [2], [3, 4], [5], [6], [7]], '“Seven!”'), ('Child C', [[1], [2], [3], [4], [5], [6]], '“1, 2, 3 ...”')]
for j, (name, tags, says) in enumerate(rows):
    y = 34 + 90 * j
    if j:
        f.line(8, y - 32, 412, y - 32, C.light, 1.2)
    f.text(10, y + 6, name, 18, True, 'start')
    for i, t in enumerate(tags):
        x = 104 + 37 * i
        star(f, x, y, 16)
        if t:
            f.text(x, y + 39, ', '.join(map(str, t)), 18, True, color=C.teal)
    f.text(366, y + 6, says, 17 if j < 2 else 16)
f.save('ch01-count-errors.svg')

f = Fig(420, 176)
ANIMALS = ['A', 'B', 'C', 'D', 'E']
for j, order in enumerate(([1, 2, 3, 4, 5], [1, 4, 3, 2, 5])):
    y = 40 + 84 * j
    f.text(10, y + 6, 'First' if j == 0 else 'Then', 18, True, 'start')
    for i, k in enumerate(order):
        x = 100 + 70 * i
        f.circle(x, y, 21, C.peach if i not in (1, 3) else C.gold, C.ink, 1.5).text(x, y + 6, ANIMALS[i], 18)
        f.text(x, y + 45, k, 19, True, color=C.teal)
f.save('ch01-swap.svg')

f = Fig(420, 130)
P = [[(30, 40), (72, 58), (44, 92)], [(20, 30), (60, 24), (94, 52), (38, 62), (72, 84), (22, 98), (100, 100)], [(18, 40), (18, 78), (56, 40), (56, 78), (88, 40), (107, 59), (88, 78)]]
for k, pts in enumerate(P):
    x0 = 12 + 136 * k
    f.rect(x0, 6, 124, 118, C.white, C.gray, 1.3, r=8)
    for x, y in pts:
        f.circle(x0 + x, y, 11, C.orange if k != 2 or x < 60 else C.teal, C.ink, 1)
f.save('ch01-glance.svg')

f = Fig(420, 158)
for j in range(4):
    for i in range(10 if j < 2 else 10 if j == 2 else 3):
        f.rect(20 + 38 * i + (10 if i > 4 else 0), 12 + 36 * j, 28, 26, C.peach, C.ink, 1.3, r=6)
f.save('ch01-chairs.svg')

# ---------- The Planet of Four Fingers
f = Fig(420, 272)
for j, (h, t, o, words) in enumerate(((1, 3, 4, ('1 hundred', '3 tens', '4 ones')), (0, 13, 4, ('13 tens', '4 ones')), (1, 2, 14, ('1 hundred', '2 tens', '14 ones')))):
    y = 14 + 90 * j
    if j:
        f.line(8, y - 13, 412, y - 13, C.light, 1.2)
    f.blocks(14, y, h, t, o, cell=6.2)
    for k, w in enumerate(words):
        f.text(300, y + (22 if len(words) == 3 else 32) + 22 * k, w, 18, True, 'start')
f.save('ch01-regroup.svg')


def switches(f, x, y, bits, w=50, size=18, values=True):
    for i, b in enumerate(bits):
        v = 2 ** (len(bits) - 1 - i)
        cx = x + w * i + w / 2
        f.rect(cx - w * .32, y, w * .64, 54, C.gold if b == '1' else C.white, C.ink, 1.5, r=6)
        f.text(cx, y + 34, b, size + 2, True)
        if values:
            f.text(cx, y + 76, v, size, color=C.gray)


f = Fig(420, 92)
switches(f, 6, 6, '01000001', 51)
f.save('ch01-letter-a.svg')

f = Fig(420, 196)
for j, bits in enumerate(('10110', '01101')):
    f.text(12, 40 + 100 * j, 'Panel ' + 'AB'[j], 19, True, 'start')
    switches(f, 105, 6 + 100 * j, bits, 60, 19)
f.save('ch01-switches.svg')

# ---------- Photo Finish
f = Fig(420, 176)
for i, (d, name, sub) in enumerate((('9', 'ones', '1'), ('7', 'tenths', (1, 10)), ('8', 'hundredths', (1, 100)), ('4', 'thousandths', (1, 1000)))):
    x = 52 + 104 * i
    f.rect(x - 34, 62, 68, 62, C.peach if i else C.mint, C.ink, 1.5, r=8).text(x, 107, d, 38, True)
    f.text(x, 150, name, 17, color=C.ink)
    f.frac(x, 28, *sub, size=18) if isinstance(sub, tuple) else f.text(x, 36, sub, 20)
f.circle(104, 118, 5, C.ink)
f.save('ch01-places.svg')

f = Fig(420, 222)
for k, (cells, lab) in enumerate((({(i, j) for i in range(4) for j in range(10)}, '0.4'), ({(i, j) for i in range(3) for j in range(10)} | {(3, j) for j in range(5)}, '0.35'))):
    f.grid(12 + 212 * k, 8, 10, 10, 18.4, C.peach, cells, sw=.8)
    for i in range(1, 10):
        f.line(12 + 212 * k + 18.4 * i, 8, 12 + 212 * k + 18.4 * i, 192, C.ink, .9)
    f.text(104 + 212 * k, 215, lab, 20, True)
f.save('ch01-grids.svg')

f = Fig(420, 232)
X0, X1 = 30, 390
at = lambda t, lo, w: X0 + (X1 - X0) * (t - lo) / w
rows = [(9.7, .1, 40, ['9.7', '9.8']), (9.78, .01, 122, ['9.78', '9.79']), (9.784, .001, 200, ['9.784', '9.785'])]
for (lo, w, y, _), (lo2, w2, y2, _) in zip(rows, rows[1:]):
    f.poly([(at(lo2, lo, w), y), (at(lo2 + w2, lo, w), y), (X1, y2), (X0, y2)], C.peach, 'none', 0, op=.5)
for lo, w, y, labs in rows:
    f.numberline(X0, X1, y, [(k / 10, labs[0] if k == 0 else labs[1] if k == 10 else None) for k in range(11)], arrows=False, size=17)
    for t, name in ((9.784, 'A'), (9.789, 'B')):
        if lo - 1e-9 <= t <= lo + w + 1e-9:
            x = at(t, lo, w)
            f.circle(x, y, 4.5, C.ink)
            f.text(x + (0 if w < .05 else (-7 if name == 'A' else 9)), y - 11, name, 18, True)
f.save('ch01-zoom.svg')

f = Fig(230, 215)
f.grid(12, 6, 10, 10, 20, C.peach, {(i, j) for i in range(3) for j in range(10)} | {(3, j) for j in range(8)}, sw=.8)
for i in range(1, 10):
    f.line(12 + 20 * i, 6, 12 + 20 * i, 206, C.ink, .9)
f.save('ch01-shaded.svg')

# ---------- Close Enough
f = Fig(420, 112)
X0, X1 = 30, 390
f.rect(X0, 50, (X1 - X0) / 2, 12, C.mint, 'none', 0)
f.numberline(X0, X1, 56, [(k / 10, {0: '3,700', 5: '3,750', 10: '3,800'}.get(k)) for k in range(11)], arrows=False, size=18, tick=8)
x = X0 + (X1 - X0) * .28
f.arrow(x, 24, x, 50).text(x, 18, '3,728', 18, True)
f.save('ch01-round.svg')

f = Fig(420, 170)
f.rect(X0, 110, (X1 - X0) / 2, 12, C.mint, 'none', 0)
f.numberline(X0, X1, 116, [(k / 10, {0: '8.3', 5: '8.35', 10: '8.4'}.get(k)) for k in range(11)], arrows=False, size=18, tick=8)
at = lambda t: X0 + (X1 - X0) * (t - 8.3) / .1
f.circle(at(8.3467), 116, 4.5, C.ink).line(at(8.3467), 110, 150, 72, C.ink, 1.3).text(120, 64, 'Cam: 8.3467', 18, True)
f.arc_arrow(at(8.3467), at(8.35), 106, 9)
f.arc_arrow(at(8.35) + 3, at(8.4), 106, 30)
f.text(at(8.375), 44, 'Pat', 18, True, color=C.teal)
f.save('ch01-twice.svg')

import random
rnd = random.Random(12)
f = Fig(420, 318)
CELL, pts = 100, []
while len(pts) < 148:
    x, y = rnd.uniform(4, 396), rnd.uniform(4, 296)
    if rnd.random() > .1 + .9 * math.exp(-((x - 300) ** 2 + (y - 90) ** 2) / 14000) or (x % CELL < 26 and y % CELL < 26) or min(x % CELL, y % CELL) < 9 or max(x % CELL, y % CELL) > CELL - 9:
        continue
    if all(math.hypot(x - a, y - b) > 14 for a, b in pts):
        pts.append((x, y))
f.grid(10, 9, 4, 3, CELL, C.white, stroke=C.gray, sw=1.2)
for x, y in pts:
    f.circle(10 + x, 9 + y, 4.6, C.orange, C.ink, .8)
for i in range(12):
    f.text(19 + 100 * (i % 4), 24 + 100 * (i // 4), 'ABCDEFGHIJKL'[i], 15, True, color=C.teal)
f.save('ch01-crowd.svg')
CROWD = {'ABCDEFGHIJKL'[i]: sum(int(y // CELL) * 4 + int(x // CELL) == i for x, y in pts) for i in range(12)}
if __name__ == '__main__':
    print('crowd', len(pts), CROWD)


# ---------- Boss Level. The senders' digits: 0 square, 1 triangle, 2 lozenge, 3 bowtie
def sym(f, x, y, d, s=20):
    """one symbol, centered on (x, y), about s wide"""
    h = s / 2
    pts = {0: [(-h * .85, -h * .85), (h * .85, -h * .85), (h * .85, h * .85), (-h * .85, h * .85)], 1: [(0, -h), (h, h * .85), (-h, h * .85)],
           2: [(0, -h * 1.1), (h * .75, 0), (0, h * 1.1), (-h * .75, 0)], 3: [(-h, -h * .75), (h, h * .75), (h, -h * .75), (-h, h * .75)]}[d]
    f.poly([(x + a, y + b) for a, b in pts], C.white, C.ink, 2.2)


def numeral(f, x, y, digits, s=20, gap=1.45):
    """symbols ending at x"""
    for k, d in enumerate(reversed(str(digits))):
        sym(f, x - k * s * gap, y, int(d), s)


BASE4 = {1: '1', 2: '2', 3: '3', 4: '10', 5: '11', 7: '13'}
f = Fig(420, 176)
for i, (n, w) in enumerate(BASE4.items()):
    x, y = 14 + 204 * (i // 3), 14 + 54 * (i % 3)
    f.rect(x, y, 188, 42, C.paper, C.gray, 1.2, r=8)
    for k in range(n):
        f.circle(x + 16 + 16 * k, y + 21, 5.5, C.orange, C.ink, .8)
    numeral(f, x + 172, y + 21, w)
f.save('ch01-message-1.svg')

f = Fig(300, 176)
f.rect(50, 6, 200, 164, C.paper, C.gray, 1.3, r=8)
for j, w in enumerate(('231', '133')):
    numeral(f, 212, 40 + 40 * j, w, 24)
f.text(84, 87, '+', 26, True).line(70, 106, 230, 106, C.ink, 2)
f.path('M100 120Q120 112 140 122T190 118T228 130Q232 150 214 156T150 150T96 154Q82 140 100 120Z', C.light, 'none', 0)
f.text(160, 143, '(smudged)', 17, color=C.ink)
f.save('ch01-message-2.svg')

HAND = ['00101000', '10101010', '10101010', '10101010', '11111110', '11111110', '01111100', '00111000']
ROWS = [''.join(str(int(r[i:i + 2], 2)) for i in range(0, 8, 2)) for r in HAND]
f = Fig(420, 252)
for j, w in enumerate(ROWS):
    y = 24 + 29 * j
    numeral(f, 128, y, w, 20)
    f.text(158, y + 6, j + 1, 16, color=C.gray)
    for i in range(8):
        f.rect(176 + 29 * i, y - 14.5, 29, 29, C.white, C.gray, 1.1)
f.rect(176, 9.5, 232, 232, 'none', C.ink, 1.8)
f.save('ch01-message-4.svg')

f = Fig(232, 232)
for j, r in enumerate(HAND):
    for i, b in enumerate(r):
        f.rect(29 * i, 29 * j, 29, 29, C.orange if b == '1' else C.white, C.gray, 1)
f.save('ch01-message-hand.svg')

# The Fewest Coins proof: one extra 16 against the most that small coins can make
f = Fig(440, 132)
u, x0 = 21, 74
f.text(x0 - 12, 39, 'one 16', 14, bold=True, anchor='end')
f.rect(x0, 18, 16 * u, 32, C.peach, C.ink, 1.6)
f.text(x0 + 8 * u, 39.5, '16', 16, bold=True, anchor='middle')
f.text(x0 - 12, 94, 'the rest', 14, bold=True, anchor='end')
for i in range(3):
    f.rect(x0 + 4 * u * i, 73, 4 * u, 32, C.mint, C.ink, 1.6)
    f.text(x0 + 4 * u * i + 2 * u, 94.5, '4', 16, bold=True, anchor='middle')
for i in range(3):
    f.rect(x0 + (12 + i) * u, 73, u, 32, C.white, C.ink, 1.6)
    f.text(x0 + (12.5 + i) * u, 94.5, '1', 15, bold=True, anchor='middle')
f.rect(x0 + 15 * u, 73, u, 32, 'none', C.orange, 2, dash='4 3')
f.text(x0 + 15.5 * u, 125, 'short by 1', 14, bold=True, anchor='middle', color=C.orange)
f.save('ch01-one-short.svg')
