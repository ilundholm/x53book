"""Pictures for Chapter 11, Chance.   python assets/img/figs_ch11.py"""
import math
from figkit import Fig, C

GOLD = '#F3D690'
SPIN = {'Anchor': ([3, 3, 3, 3, 3], C.mint), 'Bolt': ([4, 1, 4, 1, 4], C.peach), 'Comet': ([2, 5, 2, 5, 2], GOLD)}


def wheel(f, cx, cy, r, parts, size=16):
    """parts: list of (degrees, fill, label), clockwise from the top."""
    a = -90
    assert sum(p[0] for p in parts) == 360
    for d, fill, label in parts:
        b = a + d
        p = [(cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t))) for t in (a, b)]
        f.path(f'M{cx} {cy}L{p[0][0]:.2f} {p[0][1]:.2f}A{r} {r} 0 {int(d > 180)} 1 {p[1][0]:.2f} {p[1][1]:.2f}Z', fill, C.ink, 1.3)
        m = math.radians((a + b) / 2)
        f.text(round(cx + .66 * r * math.cos(m), 1), round(cy + .66 * r * math.sin(m) + size * .36, 1), label, size, True)
        a = b


def needle(f, cx, cy, deg, n):
    t = math.radians(deg - 90)
    f.arrow(cx, cy, cx + n * math.cos(t), cy + n * math.sin(t), C.ink, 2.5).circle(cx, cy, 4.5, C.orange)


# ---------- Fair or Not?
f = Fig(420, 165)
for k, (name, (v, fill)) in enumerate(SPIN.items()):
    cx = 74 + 136 * k
    wheel(f, cx, 74, 60, [(72, fill if x == max(v) else C.white, x) for x in v], 20)
    needle(f, cx, 74, [30, 250, 100][k], 26)
    f.text(cx, 157, name, 16, True)
f.save('ch11-spinners.svg')

f = Fig(420, 158)
f.numberline(48, 372, 56, [(k / 4, None) for k in range(5)], arrows=False)
for p, t, pc in ((0, '0', '0%'), (.25, (1, 4), '25%'), (.5, (1, 2), '50%'), (.75, (3, 4), '75%'), (1, '1', '100%')):
    x = 48 + 324 * p
    f.frac(x, 94, *t, size=19) if isinstance(t, tuple) else f.text(x, 96, t, 19)
    f.text(x, 146, pc, 18, color=C.gray)
f.text(48, 34, 'impossible', 18, True).text(210, 34, 'even chance', 18, True).text(378, 34, 'certain', 18, True)
f.save('ch11-probability-line.svg')

f = Fig(330, 300)
cb, cc = SPIN['Bolt'][0], SPIN['Comet'][0]
bolt, comet = sorted(cb), sorted(cc)
f.text(200, 20, 'Comet', 16, True).text(34, 172, 'Bolt', 16, True)
for i, y in enumerate(comet):
    f.text(100 + 44 * i, 46, y, 17, True)
for j, x in enumerate(bolt):
    f.text(68, 83 + 44 * j, x, 17, True)
    for i, y in enumerate(comet):
        f.rect(78 + 44 * i, 55 + 44 * j, 44, 44, GOLD if y > x else C.white, C.ink, 1.1)
        f.text(100 + 44 * i, 83 + 44 * j, 'C' if y > x else 'B', 17, y > x)
f.save('ch11-bolt-comet.svg')

f = Fig(420, 170)
for k, (o, t) in enumerate(((3, 1), (5, 4))):
    x = 25 + 200 * k
    f.path(f'M{x + 20} 18Q{x - 14} 90 {x + 14} 138L{x + 156} 138Q{x + 184} 90 {x + 150} 18', C.paper, C.ink, 2)
    n = o + t
    order = 'OTOO' if k == 0 else 'OTOTOOTOT'
    assert order.count('O') == o and order.count('T') == t
    for i, ch in enumerate(order):
        cx, cy = x + 40 + 30 * (i % 4) + (15 * (i // 4)), 118 - 32 * (i // 4)
        f.circle(cx, cy, 13, C.bright if ch == 'O' else C.mint).text(cx, cy + 6, ch, 18, True)
    f.text(x + 85, 161, f'Bag {k + 1}', 18, True)
f.save('ch11-two-bags.svg')

f = Fig(240, 220)
wheel(f, 120, 110, 98, [(180, C.peach, 'orange'), (45, C.white, 'red'), (90, C.mint, 'teal'), (45, GOLD, 'gold')], 16)
needle(f, 120, 110, 20, 38)
f.save('ch11-uneven-spinner.svg')

# ---------- Goal Rush
f = Fig(400, 330)
f.text(130, 20, '1st goal', 16, True).text(215, 20, '2nd', 16, True).text(300, 20, '3rd', 16, True).text(368, 20, 'story', 16, True)


def tree(x, y, gap, story, depth):
    if depth == 3:
        f.text(368, y + 6, story, 17, True)
        return
    for s, ch in ((-1, 'F'), (1, 'H')):
        nx, ny = [130, 215, 300][depth], y + s * gap
        f.line(x, y, nx, ny, C.gray, 1.5)
        tree(nx, ny, gap / 2, story + ch, depth + 1)
        f.circle(nx, ny, 14, C.peach if ch == 'F' else C.mint).text(nx, ny + 6, ch, 16, True)


tree(45, 180, 74, '', 0)
f.circle(45, 180, 22, C.white).text(45, 186, '0\u20130', 16, True)
f.save('ch11-tree.svg')


def ways(a, b):
    return math.comb(a + b, a)


f = Fig(420, 300)
for a in range(4):
    for b in range(3):
        x, y = 115 + 84 * a, 82 + 84 * b
        if a < 3:
            f.line(x, y, x + 84, y, C.light, 4)
        if b < 2:
            f.line(x, y, x, y + 84, C.light, 4)
f.arrow(285, 250, 339, 250, C.orange, 4).arrow(367, 166, 367, 222, C.teal, 4)
for a in range(4):
    for b in range(3):
        x, y = 115 + 84 * a, 82 + 84 * b
        key = (a, b) in ((2, 2), (3, 1), (3, 2))
        f.circle(x, y, 25, C.peach if key else C.white, C.ink, 2.6 if (a, b) == (3, 2) else 1.3).text(x, y + 7, ways(a, b), 21, True)
    f.text(115 + 84 * a, 42, a, 18, True)
for b in range(3):
    f.text(66, 88 + 84 * b, b, 18, True)
f.text(241, 20, 'Foxes goals', 17).add(f'<text x="0" y="0" font-size="17" text-anchor="middle" fill="{C.ink}" transform="translate(28 166) rotate(-90)">Herons goals</text>')
f.save('ch11-paths.svg')

f = Fig(400, 330)
for r in range(6):
    for k in range(r + 1):
        x, y = 200 + (k - r / 2) * 66, 28 + 55 * r
        if r < 5:
            f.line(x, y, x - 33, y + 55, C.light, 3).line(x, y, x + 33, y + 55, C.light, 3)
for r in range(6):
    for k in range(r + 1):
        x, y = 200 + (k - r / 2) * 66, 28 + 55 * r
        # k counts Herons goals from the left; the 3-2 score is row 5, k = 2
        f.circle(x, y, 21, C.peach if (r, k) in ((4, 1), (4, 2), (5, 2)) else C.white, C.ink, 2.6 if (r, k) == (5, 2) else 1.2).text(x, y + 7, math.comb(r, k), 19, True)
f.save('ch11-pascal.svg')

f = Fig(370, 372)
f.text(212, 20, 'First die', 17, True).add(f'<text x="0" y="0" font-size="17" font-weight="700" text-anchor="middle" fill="{C.ink}" transform="translate(22 215) rotate(-90)">Second die</text>')
for i in range(1, 7):
    f.text(38 + 50 * i, 46, i, 19, True).text(48, 36 + 50 * i, i, 19, True)
    for j in range(1, 7):
        f.rect(13 + 50 * i, 55 + 50 * (j - 1), 50, 50, C.peach if i + j == 7 else C.white, C.ink, 1.1)
        f.text(38 + 50 * i, 87 + 50 * (j - 1), i + j, 19, i + j == 7)
f.save('ch11-dice.svg')

# ---------- In the Long Run
import random


def coin_run(seed, top=10000):
    """(flips, heads) after every flip of a simulated fair coin"""
    r, h, out = random.Random(seed), 0, []
    for i in range(1, top + 1):
        h += r.random() < .5
        out.append((i, h))
    return out


f = Fig(420, 290)
X = lambda n: 58 + 340 * math.log10(n) / 4
Y = lambda v: 226 - 206 * v
for v in (0, .25, .5, .75, 1):
    f.line(58, Y(v), 398, Y(v), C.light, 1).text(52, Y(v) + 6, f'{round(100 * v)}%', 16, anchor='end')
for k, t in enumerate(('1', '10', '100', '1,000', '10,000')):
    f.line(X(10**k), 20, X(10**k), 232, C.light, 1).text(X(10**k) + (18 if k == 4 else 0), 252, t, 16, anchor='end' if k == 4 else 'middle')
f.line(58, Y(.5), 398, Y(.5), C.ink, 1.6, '6 4')
marks = sorted({round(10**(e / 30)) for e in range(121)})
for seed, col, sw in ((2, C.gray, 1.6), (5, C.teal, 2), (4, C.orange, 2.8)):
    run = coin_run(seed)
    f.poly([(X(i), Y(run[i - 1][1] / i)) for i in marks], 'none', col, sw, close=False)
f.text(228, 280, 'flips so far', 17)
f.save('ch11-long-run.svg')

f = Fig(330, 330)
for i in range(100):
    x, y = 30 + 30 * (i % 10), 30 + 30 * (i // 10)
    if i < 63:
        f.circle(x, y, 13, GOLD).text(x, y + 6, '\u2605', 17)
    else:
        f.circle(x, y, 13, C.white, C.gray, 1.2)
f.save('ch11-hundred-players.svg')

# ---------- What Is It Worth?
prizes = [20] + [3] * 8 + [0] * 11
f = Fig(420, 250)
Y = lambda v: 200 - 8.6 * v
for i, v in enumerate(prizes):
    x = 44 + 18 * i
    if v:
        f.rect(x + 1, Y(v), 16, 200 - Y(v), GOLD if v == 20 else C.mint, C.ink, 1.1)
f.line(40, 200, 408, 200)
for v in (0, 10, 20):
    f.line(36, Y(v), 40, Y(v)).text(32, Y(v) + 6, f'${v}', 17, anchor='end')
mean = sum(prizes) / 20
f.line(40, Y(mean), 408, Y(mean), C.orange, 2.4, '7 4').text(306, Y(mean) - 9, f'average: ${mean:.2f}', 18, True, color=C.orange)
f.text(224, 230, 'the 20 slots', 17)
f.save('ch11-level.svg')

f = Fig(420, 330)
f.circle(34, 165, 26, C.white).text(34, 172, '60', 20, True)
for y, n, lab, fill, frac, kids in (
        (84, 24, 'hit', C.peach, (2, 5), ((42, 6, '$12', (1, 4)), (126, 18, '$2', (3, 4)))),
        (246, 36, 'miss', C.white, (3, 5), ((204, 12, '$1', (1, 3)), (288, 24, '$0', (2, 3))))):
    f.line(60, 165, 160, y, C.gray)
    f.frac(98, (165 + y) / 2 + (-20 if y < 165 else 20), *frac, size=17)
    f.circle(182, y, 24, fill).text(182, y + 7, n, 20, True).text(182, y + (-31 if y < 165 else 42), lab, 17, True)
    for k, m, pay, fr in kids:
        f.line(206, y, 306, k, C.gray)
        f.frac(258, (y + k) / 2 + (-21 if k < y else 21), *fr, size=17)
        f.circle(328, k, 21, GOLD if pay == '$12' else C.mint if pay != '$0' else C.white).text(328, k + 7, m, 19, True).text(356, k + 7, 'win ' + pay, 17, anchor='start')
f.save('ch11-toss-tree.svg')

f = Fig(240, 220)
wheel(f, 120, 110, 100, [(36, GOLD if v == 10 else C.mint if v else C.white, f'${v}') for v in (10, 0, 2, 0, 0, 2, 0, 0, 2, 0)], 17)
f.circle(120, 110, 6, C.orange)
f.save('ch11-prize-wheel.svg')

# ---------- Boss Level
f = Fig(400, 150)
for j, (name, won, fill) in enumerate((('Imani', 2, C.peach), ('Cole', 1, C.mint))):
    y = 42 + 62 * j
    f.text(84, y + 7, name, 21, True, anchor='end')
    for i in range(4):
        x = 130 + 64 * i
        f.circle(x, y, 24, fill if i < won else C.white, C.ink if i < won else C.gray, 2 if i < won else 1.4, None if i < won else '5 4')
        if i < won:
            f.text(x, y + 8, name[0], 22, True)
f.save('ch11-fire-alarm.svg')
