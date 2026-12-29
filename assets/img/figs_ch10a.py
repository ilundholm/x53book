"""Pictures for Chapter 10, Data, sections 1 to 3.   python assets/img/figs_ch10a.py"""
import math
import random
from itertools import combinations
from figkit import Fig, C

# ---------- Ask a Better Question
f = Fig(420, 176)
YES = 'AB'
for k, (a, b) in enumerate(combinations('ABCDE', 2)):
    x, y = 42 + 84 * (k % 5), 32 + 88 * (k // 5)
    for q, dx in ((a, -17), (b, 17)):
        f.circle(x + dx, y, 16, C.orange if q in YES else C.white, C.ink, 1.5).text(x + dx, y + 6.5, q, 18, True, color=C.white if q in YES else C.ink)
    f.text(x, y + 39, f'{50 * ((a in YES) + (b in YES))}%', 18)
f.save('ch10-ten-pairs.svg')

BY_COLUMN = [9, 8, 6, 4, 3, 2, 2, 1, 1, 0]


def concert():
    """ten people in each column; fewer say 'too loud' farther from the speaker. Returns {(column, row)}; row 9 is the bottom."""
    for seed in range(10000):
        r = random.Random(seed)
        on = {(c, j) for c, n in enumerate(BY_COLUMN) for j in r.sample(range(10), n)}
        if sum(j >= 8 for _, j in on) == 7:
            return on



# ---------- Picture It: the made-up data behind the pictures
SOLD = [412, 418, 425, 431, 440]
READY = [8, 12, 15, 15, 15, 18, 21, 21, 24, 24, 24, 27, 27, 33, 33, 36, 39, 42, 45, 84]
SHAPES = {'symmetric': [1, 3, 5, 6, 5, 3, 1], 'skewed right': [5, 6, 4, 3, 2, 1, 1], 'skewed left': [1, 1, 2, 3, 4, 6, 5], 'two peaks': [2, 5, 3, 1, 3, 6, 3]}
SATURDAY = [('asleep', 18), ('working', 10), ('playing a sport', 8), ('other', 4)]
CLUBS = {'Art': (24, 30), 'Chess': (18, 12), 'Drama': (28, 22), 'Robotics': (20, 36)}
SHOPS = {'Corner Cup': [40, 45, 45, 60, 80], 'Bean There': [70, 60, 55, 50, 35]}
DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
BOOKS = [('Grade 2', 14), ('Grade 3', 10), ('Grade 4', 18)]

# ---------- About Average
STACKS = [3, 8, 2, 5, 7]
PETS = {0: 3, 1: 4, 2: 2, 3: 1, 5: 2}
FRIENDS = [26, 27, 28, 29, 30, 31, 32, 33, 34]                # thousands of dollars; the friend at 30 signs the deal
DEAL = [1200 if x == 30 else x for x in FRIENDS]


def book(f, x, y, half=False):
    f.rect(x, y, 14, 26, C.peach, C.ink, 1.4)
    if not half:
        f.rect(x + 14, y, 14, 26, C.peach, C.ink, 1.4)


def ticket(f, x, y, k, label=None):
    """a k-by-k size ticket stub, 40 by 26 at k = 1"""
    f.rect(x, y, 40 * k, 26 * k, C.peach, C.ink, 1.6, r=4 * k).line(x + 28 * k, y + 3 * k, x + 28 * k, y + 23 * k, C.ink, 1.4, '3 4')


if __name__ == '__main__':
    on = concert()
    f = Fig(420, 372)
    f.poly([(8, 150), (28, 150), (52, 118), (52, 222), (28, 190), (8, 190)], C.light).text(32, 250, 'speaker', 16)
    for c in range(10):
        for j in range(10):
            f.circle(92 + 33 * c, 40 + 33 * j, 11, C.orange if (c, j) in on else C.white, C.ink, 1.4)
    f.rect(75, 23, 67, 331, 'none', C.teal, 3.4).rect(70, 287, 336, 72, 'none', C.ink, 3.4, '8 5')
    f.text(108, 17, 'Box A', 18, True, color=C.teal).text(36, 330, 'Box B', 18, True)
    f.save('ch10-concert.svg')

    # ---------- Picture It
    f = Fig(420, 256)
    for k, (lo, hi, ticks, head) in enumerate(((408, 442, (410, 420, 430, 440), 'Ticket sales soar!'), (0, 1200, (0, 400, 800, 1200), 'Ticket sales stuck'))):
        x0 = 46 + 214 * k
        Y = lambda v: 212 - 166 * (v - lo) / (hi - lo)
        f.text(x0 + 74, 22, head, 18, True)
        for t in ticks:
            f.line(x0, Y(t), x0 + 154, Y(t), C.light, 1.2).text(x0 - 5, Y(t) + 6, t, 16, anchor='end')
        for i, v in enumerate(SOLD):
            f.rect(x0 + 5 + 30 * i, Y(v), 24, 212 - Y(v), C.peach if k == 0 else C.mint, C.ink, 1.2).text(x0 + 17 + 30 * i, 231, i + 1, 16)
        f.line(x0, 212, x0 + 154, 212)
        f.text(x0 + 77, 248, 'year', 16)
    f.save('ch10-two-headlines.svg')

    X = lambda v: 24 + 372 * v / 90
    f = Fig(420, 136)
    f.line(X(0) - 8, 84, X(90) + 8, 84)
    seen = {}
    for v in READY:
        seen[v] = seen.get(v, 0) + 1
        f.circle(X(v), 84 - 7 - 13 * (seen[v] - 1), 5.6, C.orange, C.ink, .8)
    for t in range(0, 91, 10):
        f.line(X(t), 84, X(t), 90).text(X(t), 107, t, 16)
    f.text(210, 128, 'minutes to get ready', 16)
    f.save('ch10-ready-dots.svg')

    f = Fig(420, 230)
    n = [sum(10 * k <= v < 10 * k + 10 for v in READY) for k in range(9)]
    for t in (2, 4, 6):
        f.line(X(0), 178 - 23 * t, X(90), 178 - 23 * t, C.light, 1.2).text(X(0) - 5, 184 - 23 * t, t, 16, anchor='end')
    for k, v in enumerate(n):
        if v:
            f.rect(X(10 * k), 178 - 23 * v, X(10) - X(0), 23 * v, C.mint, C.ink, 1.4)
    f.line(X(0) - 8, 178, X(90) + 8, 178)
    for t in range(0, 91, 10):
        f.line(X(t), 178, X(t), 184).text(X(t), 201, t, 16)
    f.text(210, 222, 'minutes to get ready', 16)
    f.save('ch10-ready-hist.svg')

    f = Fig(420, 226)
    for k, (name, v) in enumerate(SHAPES.items()):
        x0, y0 = 28 + 208 * (k % 2), 82 + 112 * (k // 2)
        for i, m in enumerate(v):
            f.rect(x0 + 22 * i, y0 - 12 * m, 22, 12 * m, [C.mint, C.peach][k in (1, 2)], C.ink, 1.2)
        f.line(x0 - 6, y0, x0 + 160, y0).text(x0 + 77, y0 + 21, name, 18, True)
    f.save('ch10-shapes.svg')

    f = Fig(420, 170)
    ticket(f, 24, 92, 1.6)
    ticket(f, 210, 50, 3.2)
    f.line(210 + 64, 50, 210 + 64, 133.2, C.teal, 2, '6 4').line(210, 91.6, 338, 91.6, C.teal, 2, '6 4')
    f.text(56, 158, '200 tickets', 18, True).text(274, 158, '400 tickets', 18, True)
    f.save('ch10-big-ticket.svg')

    f = Fig(420, 424)                                         # the same data as a circle and as bars
    a, total = -90, sum(v for _, v in SATURDAY)
    for (name, v), fill in zip(SATURDAY, (C.mint, C.peach, C.white, C.light)):
        b = a + 360 * v / total
        p = [(210 + 100 * math.cos(math.radians(t)), 122 + 100 * math.sin(math.radians(t))) for t in (a, b)]
        f.path(f'M210 122L{p[0][0]:.2f} {p[0][1]:.2f}A100 100 0 {int(b - a > 180)} 1 {p[1][0]:.2f} {p[1][1]:.2f}Z', fill, C.ink, 1.5)
        m = math.radians((a + b) / 2)
        f.text(round(210 + 64 * math.cos(m), 1), round(122 + 64 * math.sin(m) + 6, 1), f'{round(100 * v / total)}%', 17, True)
        q = 112
        f.text(round(210 + q * math.cos(m), 1), round(122 + q * math.sin(m) + 6, 1), {'playing a sport': 'sport'}.get(name, name), 18, anchor='start' if math.cos(m) > 0 else 'end')
        a = b
    X = lambda v: 98 + 15 * v
    for t in range(0, 21, 5):
        f.line(X(t), 254, X(t), 384, C.light, 1.2).text(X(t), 402, t, 17)
    for i, ((name, v), fill) in enumerate(zip(SATURDAY, (C.mint, C.peach, C.white, C.light))):
        y = 259 + 32 * i
        f.rect(X(0), y, 15 * v, 22, fill, C.ink, 1.4).text(90, y + 17, {'playing a sport': 'sport'}.get(name, name), 18, anchor='end')
    f.line(X(0), 254, X(0), 384).text(X(10), 421, 'students', 16)
    f.save('ch10-saturday.svg')

    f = Fig(420, 290)
    for t in range(0, 41, 10):
        f.line(44, 210 - 4.6 * t, 412, 210 - 4.6 * t, C.light, 1.2).text(37, 216 - 4.6 * t, t, 17, anchor='end')
    for i, (name, v) in enumerate(CLUBS.items()):
        x = 56 + 91 * i
        for j in range(2):
            h = 4.6 * v[j]
            f.rect(x + 35 * j, 210 - h, 35, h, [C.white, C.orange][j], C.ink, 1.4)
        f.text(x + 35, 231, name, 18)
    f.line(44, 210, 412, 210)
    f.rect(110, 256, 22, 18, C.white, C.ink, 1.4).text(140, 271, 'fall', 18, anchor='start').rect(230, 256, 22, 18, C.orange, C.ink, 1.4).text(260, 271, 'spring', 18, anchor='start')
    f.save('ch10-clubs.svg')

    f = Fig(420, 290)
    for t in range(0, 101, 20):
        f.line(46, 220 - 2 * t, 408, 220 - 2 * t, C.light, 1.2).text(39, 226 - 2 * t, t, 17, anchor='end')
    for (name, v), col, dash in zip(SHOPS.items(), (C.orange, C.teal), (None, '7 5')):
        pts = [(80 + 75 * i, 220 - 2 * y) for i, y in enumerate(v)]
        f.poly(pts, 'none', col, 3, dash, close=False)
        for x, y in pts:
            f.circle(x, y, 5, col) if dash is None else f.rect(x - 5, y - 5, 10, 10, col)
    f.line(46, 220, 408, 220)
    for i, d in enumerate(DAYS):
        f.text(80 + 75 * i, 242, d, 17)
    f.line(40, 272, 74, 272, C.orange, 3).circle(57, 272, 5, C.orange).text(82, 278, 'Corner Cup', 17, anchor='start')
    f.line(230, 272, 264, 272, C.teal, 3, '7 5').rect(242, 267, 10, 10, C.teal).text(272, 278, 'Bean There', 17, anchor='start')
    f.save('ch10-shops.svg')

    f = Fig(420, 190)
    for i, (name, v) in enumerate(BOOKS):
        y = 12 + 42 * i
        f.text(100, y + 20, name, 18, True, anchor='end').line(108, y - 6, 108, y + 36)
        for k in range(v // 4):
            book(f, 120 + 40 * k, y)
        if v % 4 == 2:
            book(f, 120 + 40 * (v // 4), y, True)
    book(f, 150, 150)
    f.text(186, 170, '= 4 books', 18, anchor='start')
    f.save('ch10-books.svg')

    # ---------- About Average
    f = Fig(420, 262)
    m = sum(STACKS) // len(STACKS)
    Y = lambda k: 222 - 25 * k                                # the top of block number k
    for i, v in enumerate(STACKS):
        x = 52 + 66 * i
        for k in range(1, max(v, m) + 1):
            if k > v:
                f.rect(x, Y(k), 44, 25, C.white, C.gray, 1.4, '5 4')
            else:
                f.rect(x, Y(k), 44, 25, C.bright if k > m else C.peach, C.ink, 1.3)
        f.text(x + 22, 246, v, 20, True)
    f.line(34, 222, 396, 222).line(34, Y(m), 396, Y(m), C.teal, 3.4)
    f.text(24, Y(m) + 7, m, 20, True, color=C.teal)
    f.save('ch10-level-stacks.svg')

    f = Fig(420, 182)
    X = lambda v: 26 + 356 * v / 1200
    f.line(18, 108, 402, 108)
    for i, v in enumerate(sorted(DEAL)):
        # the eight ordinary incomes are too close together to tell apart on this scale, so they stack at 30
        x, k = (X(1200), 0) if v == 1200 else (X(30), i)
        f.circle(x, 101 - 12 * k, 5.4, C.orange, C.ink, .9)
    for t in range(0, 1201, 400):
        f.line(X(t), 108, X(t), 114).text(X(t), 132, {0: '$0', 1200: '$1,200,000'}.get(t, f'${t},000'), 16, anchor='end' if t == 1200 else 'middle')
    f.arrow(X(160), 62, X(160), 102, C.teal, 2.6).text(X(160) - 8, 54, 'mean: $160,000', 18, True, anchor='start', color=C.teal)
    f.text(210, 166, 'income for one year', 17)
    f.save('ch10-record-deal.svg')

    f = Fig(420, 178)
    for v in range(7):
        f.line(42 + 56 * v, 120, 42 + 56 * v, 127).text(42 + 56 * v, 147, v, 19)
        for k in range(PETS.get(v, 0)):
            f.circle(42 + 56 * v, 107 - 25 * k, 10.5, C.orange, C.ink, 1.2)
    f.line(20, 120, 400, 120).text(210, 171, 'number of pets', 18)
    f.save('ch10-pets.svg')
