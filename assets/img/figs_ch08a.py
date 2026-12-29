"""Pictures for Chapter 8, Sections 1 to 3.   python assets/img/figs_ch08a.py"""
import math
from figkit import Fig, C

INK = [C.orange, C.teal, C.gold, C.ink, C.bright, '#6F9FA6']
GAP = [2.3, 3.5, 5.2, 7.4, 10, 13]


def spin(x, y, a):
    return x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)


def necklace(sizes):
    """Dots of radius 1 and rings, for ring sizes listed from the outside in (the rule number-necklaces.html uses)."""
    dots, rings = [(0, 0, 0)], []
    for lev, p in enumerate(reversed(sizes)):
        ang = [2 * math.pi * i / p + (math.pi / 2 if p == 2 else 0) for i in range(p)]

        def copy(i, R):
            return [(a + R * math.sin(ang[i]), b - R * math.cos(ang[i])) for a, b in (spin(x, y, ang[i]) for x, y, _ in dots)]

        def fits(R):
            A = copy(0, R)
            return all(math.dist(u, v) >= GAP[lev] for k in range(1, p) for u in A for v in copy(k, R))
        R = (max(math.hypot(x, y) for x, y, _ in dots) + GAP[lev]) / math.sin(math.pi / p)
        while fits(R - .02):
            R -= .02
        new = [(x, y, i) for i in range(p) for x, y in copy(i, R)]
        nr = [(0, 0, R, p, 0)]
        for i in range(p):
            for x, y, r, q, t in rings:
                a, b = spin(x, y, ang[i])
                nr.append((a + R * math.sin(ang[i]), b - R * math.cos(ang[i]), r, q, t + ang[i]))
        dots, rings = new, nr
    return dots, rings


def draw(f, cx, cy, half, sizes, plain=False):
    dots, rings = necklace(sizes)
    xs, ys = [d[0] for d in dots], [d[1] for d in dots]
    mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    s = half / max(max(xs) - mx + 1, max(ys) - my + 1, 4)
    for x, y, r, q, t in rings:
        x, y, r = cx + (x - mx) * s, cy + (y - my) * s, r * s
        if q > 2:
            f.circle(x, y, r, 'none', C.gray, .8)
        else:
            f.line(x - r * math.cos(t), y - r * math.sin(t), x + r * math.cos(t), y + r * math.sin(t), C.gray, .8)
    for x, y, i in dots:
        k = 3 if i == sizes[0] - 1 and i % 6 == 0 and i else i % 6
        f.circle(cx + (x - mx) * s, cy + (y - my) * s, s * .95, INK[k] if len(sizes) > 1 and not plain else C.orange, C.ink, .5)


# ---------- Number Necklaces ----------
f = Fig(480, 190)
for i, (sz, t) in enumerate([([3, 2, 2], '3 groups of 4'), ([2, 3, 2], '2 groups of 6'), ([2, 2, 3], '4 groups of 3')]):
    draw(f, 80 + 160 * i, 80, 66, sz)
    f.text(80 + 160 * i, 178, t, 16)
f.save('ch08-twelve.svg')

f = Fig(300, 300)
draw(f, 150, 150, 138, [7, 3, 2])
f.save('ch08-forty-two.svg')

f = Fig(460, 230)


def tree(x, y, node, dx, dy=52):
    v, kids = node if isinstance(node, tuple) else (node, None)
    if kids:
        for s, k in zip((-1, 1), kids):
            f.line(x, y, x + s * dx, y + dy, C.gray, 1.5)
            tree(x + s * dx, y + dy, k, max(27, dx * .62))
        f.circle(x, y, 17, C.white, C.white).text(x, y + 6, v, 18)
    else:
        f.circle(x, y, 16, C.peach, C.orange, 2).text(x, y + 6, v, 18, True)


tree(110, 24, (60, ((6, (2, 3)), (10, (2, 5)))), 55)
tree(330, 24, (60, (2, (30, (3, (10, (2, 5)))))), 40)
f.save('ch08-trees.svg')

f = Fig(330, 440)
for v in range(1, 61):
    c, r = (v - 1) % 6, (v - 1) // 6
    x, y = 40 + 50 * c, 28 + 43 * r
    prime = v > 1 and all(v % d for d in range(2, v))
    if prime:
        f.circle(x, y, 18, C.peach, C.orange, 2.2)
    f.text(x, y + 6, v, 17, prime, color=C.ink if prime else C.gray)
    if not prime:
        f.line(x - 13, y + 11, x + 13, y - 11, C.gray, 1.3)
f.save('ch08-sieve.svg')


def primes(v):
    return [] if v < 2 else (lambda p: primes(v // p) + [p])(next(p for p in range(2, v + 1) if v % p == 0))


f = Fig(480, 380)                          # 8 to 19, for the print version (no numbers: that's the puzzle)
for i in range(12):
    draw(f, 62 + 119 * (i % 4), 66 + 124 * (i // 4), 50, primes(i + 8))
f.save('ch08-parade.svg')


# ---------- Odd Friends ----------
def pairs(f, x, y, k, fill, s=24, flip=False):
    """k tiles stacked in twos. The odd one out sits at the right end (or the top left, if flip)."""
    for i in range(k // 2):
        for j in (0, 1):
            f.rect(x + (i + (flip and k % 2)) * s, y + j * s, s, s, fill, C.ink, 1.3)
    if k % 2:
        f.rect(x + (0 if flip else k // 2 * s), y + (0 if flip else s), s, s, C.white, C.ink, 2.4)


f = Fig(440, 100)
pairs(f, 30, 16, 8, C.mint); f.text(78, 90, '8 is even', 16)
pairs(f, 180, 16, 7, C.peach); f.text(228, 90, '7 is odd', 16)
f.rect(330, 16, 72, 48, 'none', C.gray, 1.3, dash='4 4'); f.text(366, 90, '0 is even', 16)
f.save('ch08-pairs.svg')

f = Fig(440, 100)
pairs(f, 16, 16, 7, C.peach); pairs(f, 146, 16, 5, C.mint, flip=True)
f.text(64, 90, '7', 16).text(129, 46, '+', 20, True).text(182, 90, '5', 16).text(238, 46, '=', 20, True)
for i in range(6):
    for j in (0, 1):
        f.rect(266 + 24 * i, 16 + 24 * j, 24, 24, C.peach if i < 3 else C.white if i == 3 else C.mint, C.ink, 1.3)
f.rect(266 + 72, 16, 24, 48, 'none', C.ink, 2.8)
f.text(338, 90, '12', 16)
f.save('ch08-odd-plus-odd.svg')

f = Fig(300, 210)
for j in range(5):
    for i in range(7):
        x, y = 34 + 33 * i, 12 + 33 * j
        f.rect(x, y, 33, 33, C.white if (i, j) == (6, 4) else C.peach if i < 6 else C.mint, C.gray, .6)
for j in range(5):
    for i in range(3):
        f.rect(34 + 66 * i, 12 + 33 * j, 66, 33, 'none', C.ink, 2)
for j in range(2):
    f.rect(232, 12 + 66 * j, 33, 66, 'none', C.ink, 2)
f.rect(232, 144, 33, 33, 'none', C.ink, 3)
f.text(150, 199, '7 in each row', 15).text(18, 100, '5', 15)
f.save('ch08-odd-times-odd.svg')

f = Fig(320, 250)
P = {'Jo': (70, 40), 'Kai': (250, 40), 'Lena': (160, 105), 'Mo': (50, 175), 'Nia': (170, 215), 'Omar': (275, 165)}
for a, b in [e.split() for e in ('Jo Kai', 'Jo Lena', 'Jo Mo', 'Kai Lena', 'Lena Nia', 'Lena Omar', 'Mo Nia')]:
    f.line(*P[a], *P[b], C.gray, 2.5)
for k, (x, y) in P.items():
    f.circle(x, y, 25, C.paper, C.ink, 1.5).text(x, y + 5, k, 15, True)
f.save('ch08-chat.svg')


# ---------- The Locker Problem ----------
def rainbow(f, x0, x1, y, labels, rise=9):
    m, step = len(labels), (x1 - x0) / (len(labels) - 1)
    for i in range(m // 2):
        a, b = x0 + i * step, x1 - i * step
        f.path(f'M{a:.1f} {y - 20:.1f}C{a:.1f} {y - 20 - (b - a) * .42:.1f} {b:.1f} {y - 20 - (b - a) * .42:.1f} {b:.1f} {y - 20:.1f}', 'none', C.teal, 2)
    for i, t in enumerate(labels):
        x, mid = x0 + i * step, m % 2 and i == m // 2
        if t == '':
            f.rect(x - 15, y - 16, 30, 26, C.white, C.gray, 1.4, dash='4 3')
        else:
            if mid:
                f.circle(x, y - 3, 16, C.peach, C.orange, 2.2)
            f.text(x, y + 3, t, 17, bool(mid))


f = Fig(420, 330)
rainbow(f, 30, 390, 140, [d for d in range(1, 25) if 24 % d == 0])
rainbow(f, 30, 390, 310, [d for d in range(1, 37) if 36 % d == 0])
f.save('ch08-rainbows.svg')

f = Fig(420, 175)
rainbow(f, 24, 396, 156, ['', '', '', '', 10, '', '', '', ''])
f.save('ch08-mystery.svg')
