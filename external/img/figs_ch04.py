"""Pictures for Chapter 4.   python assets/img/figs_ch04.py"""
from figkit import Fig, C


def rounds():
    """12 wings as 4 rounds of 3: each round is a row, each person is a column."""
    f = Fig(420, 296)
    for i, t in enumerate('ABC'):
        x = 176 + 66 * i
        f.rect(x - 25, 40, 50, 216, C.paper, C.orange, 2, r=20)
        f.text(x, 28, t, 20, True, color=C.orange)
    f.text(136, 28, 'person', 18, anchor='end', color=C.orange)
    for j in range(4):
        y = 67 + 54 * j
        f.text(136, y + 6, f'round {j + 1}', 18, True, 'end', C.teal)
        f.rect(148, y - 21, 188, 42, 'none', C.teal, 2, dash='7 5', r=18)
        for i in range(3):
            f.circle(176 + 66 * i, y, 13, C.peach).text(176 + 66 * i, y + 6, j + 1, 17, True)
    f.text(210, 284, 'Each dashed loop is 3 wings.', 18, color=C.teal)
    return f, 'ch04-rounds.svg'


def rope():
    f = Fig(420, 220)
    x0, w = 24, 372
    f.rect(x0, 14, w, 24, C.peach).text(210, 60, '20 feet', 18, True)
    f.text(210, 96, '4 equal pieces: how long is each?', 18, color=C.orange)
    for i in range(4):
        f.rect(x0 + w * i / 4 + 2, 106, w / 4 - 4, 24, C.peach).text(x0 + w * (i + .5) / 4, 125, '?', 18, True)
    f.text(210, 172, '4-foot pieces: how many are there?', 18, color=C.teal)
    for i in range(5):
        f.rect(x0 + w * i / 5 + 2, 182, w / 5 - 4, 24, C.mint).text(x0 + w * (i + .5) / 5, 201, '4', 18, True)
    return f, 'ch04-rope.svg'


def half_done():
    """28 stickers, stopped partway: 4 piles with 3, 3, 2, 2 and 18 left."""
    f = Fig(420, 226)
    f.rect(10, 8, 400, 82, '#EDEEF0', C.gray, 1.5, r=18)
    for k in range(18):
        x, y = 38 + 43 * (k % 9), 32 + 34 * (k // 9)
        f.poly(star(x, y, 13), C.gold, C.ink, 1.2)
    for i, c in enumerate((3, 3, 2, 2)):
        x = 60 + 100 * i
        f.rect(x - 44, 112, 88, 100, '#EFF6F7', C.teal, 2, r=12)
        for (dx, dy) in ((-20, -22), (20, 0), (-20, 24))[:c]:
            f.poly(star(x + dx, 162 + dy, 13), C.gold, C.ink, 1.2)
    return f, 'ch04-half-done.svg'


def star(x, y, r):
    import math
    return [(x + (r if k % 2 == 0 else r * .45) * math.sin(math.pi * k / 5), y - (r if k % 2 == 0 else r * .45) * math.cos(math.pi * k / 5)) for k in range(10)]


def loops():
    """1000 = 142 loops of 7, and 6 more."""
    f = Fig(420, 150)
    f.rect(12, 44, 226, 46, C.mint, C.teal, 1.6)
    for k in range(1, 8):
        f.line(12 + 14 * k, 44, 12 + 14 * k, 90, C.teal, .8).line(238 - 14 * k, 44, 238 - 14 * k, 90, C.teal, .8)
    f.rect(94, 52, 62, 30, C.white, C.white).text(125, 73, '...', 22, True)
    f.text(125, 30, '142 full loops of 7', 18, True, color=C.teal).text(125, 116, '994 tracks', 18, color=C.teal)
    for k in range(7):
        x = 252 + 22 * k
        f.rect(x, 44, 22, 46, C.peach if k < 6 else C.white, C.orange if k < 6 else C.gray, 1.6, dash=None if k < 6 else '4 3')
        if k < 6:
            f.text(x + 11, 73, k + 1, 17, True)
    f.text(318, 30, '6 more', 18, True, color=C.orange)
    f.arrow(373, 132, 373, 96, C.orange).text(360, 140, 'track 1000', 18, True, 'end', C.orange)
    return f, 'ch04-loops.svg'


def same_4r2():
    f = Fig(420, 214)
    for y, t, num, den in ((38, '14 brownies, 3 people: one share', 2, 3), (142, '22 brownies, 5 people: one share', 2, 5)):
        f.text(16, y - 14, t, 18, True, 'start')
        for k in range(4):
            f.rect(16 + 76 * k, y, 62, 56, C.peach, C.ink, 1.6)
        x = 16 + 76 * 4
        f.rect(x, y, 62, 56, C.white, C.gray, 1.3, dash='4 3').rect(x, y, 62 * num / den, 56, '#EBAE84', C.ink, 1.6)
    return f, 'ch04-same-4r2.svg'


def leftover_read():
    f = Fig(420, 176)
    for j in range(3):
        f.rect(46, 14 + 38 * j, 328, 32, C.paper, C.teal, 2, r=16)
        for i in range(8):
            f.circle(70 + 40 * i, 30 + 38 * j, 10, C.peach)
    for i in range(5):
        f.circle(70 + 40 * i, 150, 10, C.peach)
    return f, 'ch04-leftover-read.svg'


def beads():
    f = Fig(420, 70)
    f.line(4, 34, 396, 34, C.gray, 2)
    for k in range(10):
        x = 24 + 38 * k
        if k % 4 < 2:
            f.circle(x, 34, 14, C.peach)
        elif k % 4 == 2:
            f.rect(x - 13, 21, 26, 26, C.mint)
        else:
            f.poly([(x, 17), (x + 16, 34), (x, 51), (x - 16, 34)], C.white)
    f.text(408, 40, '...', 20, True)
    return f, 'ch04-beads.svg'


def longdiv(f, x, y, divisor, dividend, quotient, lines, notes=(), s=20, w=19, h=27, wipe=()):
    """A division record. lines: (text, last column) with columns counted from 0 at the dividend's first digit; a leading '-' marks a line to subtract."""
    n = len(dividend)
    X = lambda k: x + w * (k + .5)
    row = 0

    def put(t, last, yy, r, color=C.ink):
        for i, ch in enumerate(reversed(t)):
            if (r, last - i) in wipe:
                f.rect(X(last - i) - 8.5, yy - 17, 17, 21, '#8A8E94', C.ink, 1, r=5)
            else:
                f.text(X(last - i), yy, ch, s, True, color=color)
    put(quotient, n - 1, y, -1, C.orange)
    f.text(x - 14, y + h + 4, divisor, s, True, 'end').path(f'M{x - 9} {y + h + 11}q9 -15 0 -31H{x + w * n + 5}', sw=2)
    y += h + 4
    put(dividend, n - 1, y, 0)
    for t, last in lines:
        y += h; row += 1
        minus = t[0] == '-'
        put(t.lstrip('-'), last, y, row, C.teal if minus else C.ink)
        if minus:
            f.text(X(last - len(t) + 2) - 15, y, '\u2212', s, True, color=C.teal)
            f.line(x - 3, y + 6, x + w * n + 4, y + 6)
        for r, note in notes:
            if r == row:
                f.text(x + w * n + 12, y, note, 17, True, 'start', C.orange)
    return f


def two_records():
    f = Fig(420, 262)
    f.text(118, 22, 'every zero written', 18, True).text(330, 22, 'the shortcut', 18, True)
    longdiv(f, 40, 58, 4, '652', '163', [('-400', 2), ('252', 2), ('-240', 2), ('12', 2), ('-12', 2), ('0', 2)], [(1, '100 each'), (3, '60 each'), (5, '3 each')])
    longdiv(f, 302, 58, 4, '652', '163', [('-4', 0), ('25', 1), ('-24', 1), ('12', 2), ('-12', 2), ('0', 2)])
    f.line(232, 40, 232, 250, C.light, 2)
    return f, 'ch04-two-records.svg'


def scaffold():
    f = Fig(420, 236)
    longdiv(f, 120, 26, 29, '1972', '68', [('-1450', 3), ('522', 3), ('-290', 3), ('232', 3), ('-232', 3), ('0', 3)], [(1, '50 groups'), (3, '10 groups'), (5, '8 groups')])
    return f, 'ch04-scaffold.svg'


def spill():
    f = Fig(220, 236)
    longdiv(f, 90, 26, 6, '870', '145', [('-6', 0), ('27', 1), ('-24', 1), ('30', 2), ('-30', 2), ('0', 2)], wipe={(-1, 0), (-1, 1), (0, 0), (0, 2), (4, 2)})
    return f, 'ch04-spill.svg'


def zero_graph():
    """24 divided by 1, 2, 3, 4, 6 and 8."""
    f = Fig(420, 300)
    X, Y = lambda d: 60 + 41 * d, lambda c: 246 - 8.6 * c
    for c in range(0, 25, 4):
        f.line(60, Y(c), 400, Y(c), C.light, 1).text(50, Y(c) + 6, c, 17, anchor='end')
    f.line(60, 246, 404, 246).line(60, 30, 60, 246)
    for d in range(9):
        f.line(X(d), 246, X(d), 252).text(X(d), 270, d, 17)
    for d in (1, 2, 3, 4, 6, 8):
        f.circle(X(d), Y(24 / d), 7, C.teal)
    f.text(230, 293, 'length of each piece (feet)', 17, True).text(12, 20, 'number of pieces', 17, True, 'start')
    return f, 'ch04-zero-graph.svg'


ALL = [rounds, rope, half_done, loops, same_4r2, leftover_read, beads, two_records, scaffold, spill, zero_graph]
if __name__ == '__main__':
    for make in ALL:
        fig, name = make()
        fig.save(name)
        print(name)
