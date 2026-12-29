"""Pictures for Chapter 9, sections 1 to 4.   python assets/img/figs_ch09a.py"""
from figkit import Fig, C

INK = {'A': (C.peach, C.ink), 'B': (C.teal, C.white), 'C': (C.gold, C.ink), 'D': (C.gray, C.white)}


def tiles(f, x, y, cells, u=22, size=13):
    """cells: {(col, row): letter, '' for a plain tile, or lower-case letter for a tile that isn't really there}"""
    for (c, r), k in cells.items():
        if k == '':
            f.rect(x + c * u, y + r * u, u, u, '#EDEEF0', C.ink, 1.3)
        elif k.islower():
            f.rect(x + c * u + 1, y + r * u + 1, u - 2, u - 2, C.white, C.orange, 1.6, dash='4 3').text(x + (c + .5) * u, y + (r + .5) * u + 5, k.upper(), size, True, color=C.gray)
        else:
            f.rect(x + c * u, y + r * u, u, u, INK[k][0], C.ink, 1.3).text(x + (c + .5) * u, y + (r + .5) * u + 5, k, size, True, color=INK[k][1])


def arch(n, see=lambda c, r: ''):
    return {(c, r): see(c, r) for r in range(n + 1) for c in range(n + 2) if r == 0 or c in (0, n + 1)}


def see_it_grow():
    f = Fig(400, 122)
    x = 14
    for n in (1, 2, 3):
        tiles(f, x, 96 - 22 * (n + 1), arch(n))
        f.text(x + 11 * (n + 2), 114, f'size {n}', 14)
        x += 22 * (n + 2) + 52
    f.save('ch09-arch-sizes.svg')

    f = Fig(330, 270)
    n = 3
    ways = [(lambda c, r: 'D' if r == 0 and c in (0, n + 1) else 'A' if c == 0 else 'B' if c == n + 1 else 'C', '3n + 2', {}),
            (lambda c, r: 'A' if c == 0 else 'B' if c == n + 1 else 'C', '2(n + 1) + n', {}),
            (lambda c, r: 'C' if r == 0 else 'A' if c == 0 else 'B', '2n + (n + 2)', {}),
            (lambda c, r: 'A', '(n + 1)(n + 2) \u2212 n\u00b2', {(c, r): 'a' for r in range(1, n + 1) for c in range(1, n + 1)})]
    for i, (see, t, ghosts) in enumerate(ways):
        x, y = 25 + 165 * (i % 2), 10 + 135 * (i // 2)
        tiles(f, x, y, {**arch(n, see), **ghosts})
        f.text(x + 55, y + 108, t, 15, True)
    f.save('ch09-arch-ways.svg')

    f = Fig(400, 122)
    x = 14
    for n in (1, 2, 3):
        cells = {(c, 2): '' for c in range(2 * n + 1)}
        cells.update({(2 * i, r): '' for i in range(n + 1) for r in range(2)})
        tiles(f, x, 22, cells, 20)
        f.text(x + 10 * (2 * n + 1), 102, f'size {n}', 14)
        x += 20 * (2 * n + 1) + 38
    f.save('ch09-comb.svg')

    f = Fig(420, 160)                      # the bite: slide the bottom row up to make a rectangle
    n = 4
    tiles(f, 10, 12, {(c, r): 'B' if r == 0 else 'A' for r in range(n + 1) for c in range(n + 1) if not (r == 0 and c == n)}, 24)
    f.arrow(150, 72, 196, 72)
    tiles(f, 215, 12 + 24, {(c, r): 'B' if c == n + 1 else 'A' for r in range(n) for c in range(n + 2)}, 24)
    f.text(70, 150, 'n + 1', 14).text(287, 150, 'n + 2', 14).text(382, 88, 'n', 14)
    f.save('ch09-bite-slide.svg')

    f = Fig(420, 78)                       # a repeating pattern: triangle, triangle, circle, square
    for i in range(10):
        x, k = 26 + 41 * i, i % 4
        if k < 2:
            f.poly([(x - 14, 42), (x + 14, 42), (x, 16)], C.peach)
        elif k == 2:
            f.circle(x, 29, 13, C.mint)
        else:
            f.rect(x - 12, 17, 25, 25, C.gold)
        f.text(x, 66, i + 1, 14)
    f.save('ch09-repeat.svg')


def balance(f, cx, y, left, right, label, s=1.0):
    """A level balance: left and right are (bags, blocks)."""
    d, h = 62 * s, 92 * s
    f.path(f'M{cx} {y}L{cx - 4 * s} {y + h + 22 * s}h{8 * s}z', C.gray, C.gray, 1).rect(cx - 28 * s, y + h + 20 * s, 56 * s, 6 * s, C.gray, C.gray, 1)
    f.line(cx - d, y, cx + d, y, C.ink, 4 * s).circle(cx, y, 4 * s, C.orange)
    for sx, (bags, ones) in ((-1, left), (1, right)):
        px, w, u = cx + sx * d, 17 * s, 11 * s
        f.path(f'M{px - 50 * s} {y + h}L{px} {y}L{px + 50 * s} {y + h}', stroke=C.gray, sw=1).rect(px - 54 * s, y + h, 108 * s, 6 * s, C.light, C.ink, 1.2)
        cols = min(ones, max(3, int((100 * s - bags * w) / u))) if ones else 0
        x = px - (bags * w + cols * u) / 2
        for i in range(bags):
            bx = x + i * w
            f.path(f'M{bx + 1:.1f} {y + h:.1f}q{-1 * s} {-14 * s} {5 * s} {-18 * s}l{-2 * s} {-5 * s}h{(w / s - 8) * s:.1f}l{-2 * s} {5 * s}q{6 * s} {4 * s} {5 * s} {18 * s}z', C.peach, C.orange, 1.2)
            f.text(bx + w / 2, y + h - 4 * s, 'b', 12 * s, True, italic=True)
        for i in range(ones):
            f.rect(x + bags * w + (i % cols) * u, y + h - (i // cols + 1) * u, u - 1, u - 1, C.teal, C.white, .6)
    f.text(cx, y + h + 46 * s, label, 15, True)


def the_balance():
    f = Fig(490, 330)
    for i, (l, r, t) in enumerate([((3, 2), (1, 10), '3b + 2 = b + 10'), ((2, 2), (0, 10), '2b + 2 = 10'), ((2, 0), (0, 8), '2b = 8'), ((1, 0), (0, 4), 'b = 4')]):
        balance(f, 118 + 254 * (i % 2), 14 + 162 * (i // 2), l, r, t)
    f.save('ch09-balance-steps.svg')
    f = Fig(330, 190)
    balance(f, 165, 16, (4, 3), (2, 9), '', 1.3)
    f.save('ch09-balance-read.svg')


def tile_rect(f, x, y, cols, rows, u=24, X=62):
    """Algebra tiles in rows: cols and rows are strings of 'x' and '1'."""
    yy = y
    for r in rows:
        xx, h = x, X if r == 'x' else u
        for c in cols:
            w = X if c == 'x' else u
            t = {'xx': 'x\u00b2', '11': '1'}.get(c + r, 'x')
            f.rect(xx, yy, w, h, {'x\u00b2': C.mint, '1': C.gold}.get(t, C.peach), C.ink, 1.3).text(xx + w / 2, yy + h / 2 + 5, t, 14, True, italic=t != '1')
            xx += w
        yy += h
    return xx, yy


def same_thing():
    f = Fig(360, 150)                      # 3(x + 4) in two pieces
    x, X, u = 50, 96, 34
    for j in range(3):
        f.rect(x, 34 + j * u, X, u, C.peach, C.ink, 1.3).text(x + X / 2, 34 + (j + .5) * u + 5, 'x', 15, True, italic=True)
        for i in range(4):
            f.rect(x + X + 16 + i * u, 34 + j * u, u, u, C.gold, C.ink, 1.3).text(x + X + 16 + (i + .5) * u, 34 + (j + .5) * u + 5, '1', 14, True)
    f.text(x + X / 2, 24, 'x', 16, True, italic=True).text(x + X + 16 + 2 * u, 24, '4', 16, True).text(30, 34 + 1.5 * u + 6, '3', 16, True)
    f.save('ch09-distribute.svg')

    f = Fig(300, 130)                      # practice: 3 rows of 2x + 1
    tile_rect(f, 50, 26, 'xx1', '111', 26, 86)
    f.save('ch09-tiles-read.svg')

    f = Fig(360, 132)                      # anatomy of 5x + 2(x + 3) + 8
    for x, t in ((92, '5x'), (123, '+'), (187, '2(x + 3)'), (250, '+'), (279, '8')):
        f.text(x, 74, t, 26, True)
    for x0, x1, t in ((76, 108, 'term'), (137, 237, 'term'), (269, 289, 'constant term')):
        f.path(f'M{x0} 86v8h{x1 - x0}v-8', stroke=C.teal, sw=1.8).text((x0 + x1) / 2, 113, t, 14, color=C.teal)
    f.arrow(76, 30, 82, 48, C.orange).text(72, 22, 'coefficient', 14, color=C.orange)
    f.arrow(161, 30, 149, 48, C.orange).arrow(181, 30, 194, 46, C.orange).text(171, 22, 'factors', 14, color=C.orange)
    f.save('ch09-terms.svg')


def strip(f, x, y, w, pieces, extra=0, k=1.0, h=30, label=None, lab=None):
    """pieces of width w labeled n, then an extra piece (or a dashed cut) of extra * k"""
    if label:
        f.text(x, y - 7, label, 14, anchor='start')
    for i in range(pieces):
        f.rect(x + i * w, y, w, h, C.peach, C.ink, 1.3)
        if not (extra < 0 and i == pieces - 1 and w / 2 < 8 - extra * k):
            f.text(x + (i + .5) * w, y + h / 2 + 5, lab or 'n', 15, True, italic=True)
    x += pieces * w
    if extra > 0:
        f.rect(x, y, extra * k, h, C.teal, C.ink, 1.3).text(x + extra * k / 2, y + h / 2 + 5, extra, 14, True, color=C.white)
    if extra < 0:
        f.rect(x + extra * k, y, -extra * k, h, C.white, C.orange, 1.8, dash='4 3').text(x + extra * k / 2, y + h / 2 + 5, f'\u2212{-extra}', 14, True, color=C.orange)
    return x + extra * k


def say_it():
    k = 4.2                                # 24 + 60 = 84 tickets, to scale
    f = Fig(400, 150)
    strip(f, 14, 26, 24 * k, 1, label='Priya')
    x = strip(f, 14, 88, 24 * k, 2, 12, k, label='Marcus')
    f.path(f'M{x + 10} 28h8v88h-8', stroke=C.teal, sw=2).text(x + 30, 78, '84 in all', 16, True, 'start', C.teal)
    f.save('ch09-strip-tickets.svg')

    k = 5.4                                # practice: n + 3n - 6 = 50, n = 14
    f = Fig(400, 150)
    strip(f, 14, 26, 14 * k, 1, label='Lunch')
    x = strip(f, 14, 88, 14 * k, 3, -6, k, label='Dinner')
    f.path(f'M{x + 44} 28h8v88h-8', stroke=C.teal, sw=2).text(x + 60, 78, '50 in all', 16, True, 'start', C.teal)
    f.save('ch09-strip-read.svg')

    f = Fig(400, 128)
    strip(f, 14, 26, 58, 1, label='Professors', lab='P')
    strip(f, 14, 82, 58, 6, label='Students', lab='P')
    f.save('ch09-strip-professors.svg')


if __name__ == '__main__':
    say_it()
    same_thing()
    see_it_grow()
    the_balance()
