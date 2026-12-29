"""Pictures for Chapter 3, sections 1 to 3.   python assets/img/figs_ch03a.py"""
from figkit import Fig, C


def four_ways():
    f = Fig(420, 386)
    f.text(105, 22, 'groups', 18, True).text(315, 22, 'rows', 18, True)
    for i, cx in enumerate((38, 105, 172)):                       # 3 groups of 5
        f.circle(cx, 84, 31, C.paper, C.orange, 2)
        for dx, dy in ((0, 0), (-12, -12), (12, -12), (-12, 12), (12, 12)):
            f.circle(cx + dx, 84 + dy, 5.5, C.teal)
    for j in range(3):
        for i in range(5):
            f.circle(255 + 30 * i, 56 + 28 * j, 8, C.teal)
    f.line(12, 150, 408, 150, C.light, 1.5).line(210, 8, 210, 240, C.light, 1.5).line(12, 240, 408, 240, C.light, 1.5)
    f.text(105, 176, 'times as many', 18, True)
    f.rect(20, 186, 32, 12, C.mint)
    for i in range(3):
        f.rect(20 + 32 * i, 206, 32, 12, C.peach)
    f.text(60, 197, '5', 15, anchor='start').text(124, 217, '3 times that', 15, anchor='start')
    f.text(315, 172, 'jumps', 18, True)
    f.numberline(232, 398, 206, [(k / 15, k if k % 5 == 0 else None) for k in range(16)], arrows=False, tick=3, size=16)
    for k in range(3):
        f.arc_arrow(232 + 166 * k / 3, 232 + 166 * (k + 1) / 3, 203, 14)
    f.text(210, 264, 'a rectangle', 18, True)
    f.grid(135, 274, 5, 3, 30)
    f.text(120, 325, '3', 18, True, color=C.orange).text(210, 382, '5', 18, True, color=C.orange)
    return f, 'ch03-ways.svg'


def sharper():
    f = Fig(420, 262)
    f.grid(30, 74, 3, 4, 28)
    f.text(72, 210, '4 rows of 3', 18, True)
    f.arrow(132, 130, 178, 130)
    f.grid(210, 18, 6, 8, 28, sw=.7)
    f.line(294, 18, 294, 242, C.teal, 4).line(210, 130, 378, 130, C.teal, 4)
    f.text(294, 259, '8 rows of 6', 18, True)
    return f, 'ch03-sharper.svg'


def outfits():
    f = Fig(420, 226)
    tops, bottoms = ['green', 'gray', 'striped'], ['jeans', 'skirt', 'shorts', 'cords']
    for i, b in enumerate(bottoms):
        f.text(136 + 78 * i, 24, b, 18, True, color=C.teal)
    for j, t in enumerate(tops):
        f.text(84, 67 + 60 * j, t, 18, True, 'end', C.orange)
        f.rect(96, 36 + 60 * j, 314, 50, C.paper, C.orange, 2, r=12)
        for i, b in enumerate(bottoms):
            x, y = 136 + 78 * i, 61 + 60 * j
            f.rect(x - 11, y - 18, 22, 17, (C.teal, C.light, C.white)[j])
            if j == 2:
                f.line(x - 11, y - 12, x + 11, y - 12).line(x - 11, y - 6, x + 11, y - 6)
            if b == 'skirt':
                f.poly([(x - 8, y), (x + 8, y), (x + 14, y + 18), (x - 14, y + 18)], C.mint)
            else:
                h = 11 if b == 'shorts' else 20
                f.poly([(x - 9, y), (x + 9, y), (x + 9, y + h), (x + 2, y + h), (x, y + 6), (x - 2, y + h), (x - 9, y + h)], C.gold if b == 'cords' else C.mint)
    return f, 'ch03-outfits.svg'


def nine():
    f = Fig(420, 214)
    for j in range(10):
        for i in range(7):
            f.rect(90 + 24 * i, 8 + 18 * j, 24, 18, C.peach if j < 9 else C.white, C.orange if j < 9 else C.gray, .9, dash=None if j < 9 else '4 3')
    f.text(75, 94, '9', 20, True, color=C.orange).text(174, 210, '7', 20, True, color=C.orange)
    f.text(272, 94, '9 rows of 7', 18, True, 'start').text(272, 184, 'take away', 17, False, 'start').text(272, 204, 'one row of 7', 17, False, 'start')
    return f, 'ch03-nine.svg'


def covered():
    f = Fig(420, 262)
    for j in range(7):
        for i in range(9):
            f.circle(50 + 40 * i, 24 + 35 * j, 12, C.peach, C.orange, 1.5)
    f.poly([(108, 78), (276, 70), (282, 180), (112, 184)], C.mint, C.teal, 2)
    f.text(196, 138, 'napkin', 20, color=C.teal)
    return f, 'ch03-napkin.svg'


def train():
    f = Fig(420, 96)
    x = 22
    for k in (5, 4, 1):
        for i in range(k):
            f.rect(x + 32 * i, 12, 32, 32, C.peach, C.orange, 1.4)
        f.text(x + 16 * k, 72, k, 20, True, color=C.orange)
        x += 32 * k + 28
    f.text(196, 72, '\u00d7', 20).text(352, 72, '\u00d7', 20)
    return f, 'ch03-train.svg'


def seven():
    f = Fig(420, 176)
    for i in range(7):
        f.rect(16 + 32 * i, 10, 32, 32, C.peach, C.orange, 1.4)
    f.text(262, 32, 'one piece of 7', 18, anchor='start')
    for i in range(5):
        f.rect(16 + 32 * i, 90, 32, 32, C.peach, C.orange, 1.4)
        f.rect(16 + 32 * i, 128, 32, 32, C.mint, C.teal, 1.4)
    for i in (5, 6):
        f.rect(16 + 32 * i, 90, 32, 32, C.white, C.gray, 1.4, dash='5 4')
    f.text(262, 112, '2 blocks lost', 18, anchor='start', color=C.gray).text(196, 150, 'a new row of 5 gained', 18, anchor='start', color=C.teal)
    return f, 'ch03-seven.svg'


def cubes(f, x0, y0, cells, s=20, colors=(C.white, C.peach, '#EBAE84')):
    """Cubes at (right, back, up) positions, drawn from the back to the front. The shapes may have gaps."""
    dx, dy = .5 * s, .42 * s                                        # one step back moves this far right and up
    for r, b, u in sorted(cells, key=lambda c: (-c[1], c[2], c[0])):
        x, y = x0 + r * s + b * dx, y0 - u * s - b * dy
        f.poly([(x, y), (x + s, y), (x + s, y - s), (x, y - s)], colors[1], C.ink, 1)
        f.poly([(x, y - s), (x + s, y - s), (x + s + dx, y - s - dy), (x + dx, y - s - dy)], colors[0], C.ink, 1)
        f.poly([(x + s, y), (x + s + dx, y - dy), (x + s + dx, y - s - dy), (x + s, y - s)], colors[2], C.ink, 1)
    return f


def box():
    f = Fig(420, 196)
    cubes(f, 12, 150, [(1.45 * r, 1.45 * b, u) for r in range(3) for b in range(3) for u in range(4)], 22)
    cubes(f, 226, 150, [(r, 2.4 * b, u) for r in range(3) for b in range(3) for u in range(4)], 22)
    f.text(84, 182, '9 towers of 4', 18, True).text(312, 182, '3 walls of 12', 18, True)
    return f, 'ch03-box.svg'


def crate():
    f = cubes(Fig(420, 176), 118, 156, [(r, b, u) for r in range(5) for b in range(2) for u in range(3)], 34)
    f.text(203, 174, '5', 17, True, color=C.orange).text(100, 110, '3', 17, True, color=C.orange).text(316, 156, '2', 17, True, color=C.orange)
    return f, 'ch03-crate.svg'


def tiles(f, x, y, cols, rows, cell, fill, sw=.6):
    return f.grid(x, y, cols, rows, cell, fill, sw=sw, border=False)


def cut18():
    f = Fig(420, 178)
    s = 20
    tiles(f, 40, 34, 10, 7, s, C.peach)
    tiles(f, 252, 34, 8, 7, s, C.mint)
    f.rect(40, 34, 200, 140, 'none', C.ink, 1.6).rect(252, 34, 160, 140, 'none', C.ink, 1.6)
    f.text(140, 24, '10', 19, True, color=C.orange).text(332, 24, '8', 19, True, color=C.orange).text(22, 110, '7', 19, True, color=C.orange)
    for x, t in ((140, '7 \u00d7 10 = 70'), (332, '7 \u00d7 8 = 56')):
        f.rect(x - 62, 90, 124, 28, C.white, C.white, 1, r=6).text(x, 110, t, 18, True)
    return f, 'ch03-cut18.svg'


def nearly():
    f = Fig(420, 122)
    tiles(f, 34, 34, 49, 6, 7.2, C.peach, .4)
    for j in range(6):
        f.rect(34 + 49 * 7.2, 34 + 7.2 * j, 7.2, 7.2, C.white, C.teal, 1.2)
    f.rect(34, 34, 49 * 7.2, 43.2, 'none', C.ink, 1.6)
    f.text(210, 24, '49', 19, True, color=C.orange).text(18, 62, '6', 19, True, color=C.orange).text(390, 24, '1', 19, True, color=C.teal)
    f.text(210, 106, '6 rows of 50, take away 6 rows of 1', 18)
    return f, 'ch03-nearly.svg'


def four():
    f, s = Fig(420, 194), 6.4
    x, y, w, h = 50, 32, 47 * s, 23 * s
    for i, j, c, r, col in ((0, 0, 40, 20, C.peach), (40, 0, 7, 20, C.mint), (0, 20, 40, 3, '#F6E3A6'), (40, 20, 7, 3, C.light)):
        tiles(f, x + i * s, y + j * s, c, r, s, col, .3)
    f.rect(x, y, w, h, 'none', C.ink, 1.8).line(x + 40 * s, y, x + 40 * s, y + h, C.ink, 2.5).line(x, y + 20 * s, x + w, y + 20 * s, C.ink, 2.5)
    f.text(x + 20 * s, 23, '40', 19, True, color=C.orange).text(x + 43.5 * s, 23, '7', 19, True, color=C.orange)
    f.text(30, y + 10 * s + 6, '20', 19, True, color=C.orange).text(30, y + 21.5 * s + 7, '3', 19, True, color=C.orange)
    f.rect(x + 20 * s - 28, y + 10 * s - 14, 56, 28, C.white, C.white, 1, r=6).text(x + 20 * s, y + 10 * s + 7, '800', 20, True)
    f.rect(x + 20 * s - 22, y + 20.35 * s, 44, 15, C.white, C.white, .5, r=4).text(x + 20 * s, y + 20 * s + 16.4, '120', 18, True)
    f.text(x + w + 8, y + 10 * s + 7, '140', 20, True, 'start').text(x + w + 8, y + 21.5 * s + 7, '21', 20, True, 'start')
    return f, 'ch03-four.svg'


def algorithm():
    f = Fig(420, 262)
    for x, t in ((112, 'four pieces'), (338, 'two rows')):
        f.text(x, 22, t, 18, True, color=C.teal)
    for x in (170, 400):
        f.text(x, 54, '47', 22, anchor='end').text(x, 80, '\u00d7  23', 22, anchor='end').line(x - 74, 90, x + 4, 90)
    rows = [('3 \u00d7 7', '21', '#ECEDEE'), ('3 \u00d7 40', '120', '#F6E3A6'), ('20 \u00d7 7', '140', C.mint), ('20 \u00d7 40', '800', C.peach)]
    for i, (a, b, col) in enumerate(rows):
        y = 116 + 28 * i + (10 if i > 1 else 0)
        f.rect(8, y - 20, 168, 26, col, col, 1, r=5).text(16, y, a, 18, anchor='start').text(170, y, b, 22, anchor='end')
    for y, t, lab in ((130, '141', '3 \u00d7 47'), (196, '940', '20 \u00d7 47')):
        f.arrow(182, y - 7, 232, y - 7).text(246, y, lab, 18, anchor='start').text(400, y, t, 22, anchor='end')
    for x in (170, 400):
        f.line(x - 74, 222, x + 4, 222).text(x, 248, '1081', 22, True, 'end')
    return f, 'ch03-algorithm.svg'


def missed():
    f, s = Fig(420, 158), 5
    x, y = 44, 30
    f.rect(x, y, 51 * s, 21 * s, C.white, C.ink, 1.5)
    tiles(f, x, y, 50, 20, s, C.peach, .3)
    tiles(f, x + 50 * s, y + 20 * s, 1, 1, s, C.teal, .3)
    for j in range(20):
        f.rect(x + 50 * s, y + j * s, s, s, C.white, C.teal, .8)
    for i in range(50):
        f.rect(x + i * s, y + 20 * s, s, s, C.white, C.teal, .8)
    f.rect(x, y, 51 * s, 21 * s, 'none', C.ink, 1.6)
    f.text(x + 25.5 * s, 21, '51', 19, True, color=C.orange).text(24, y + 11.5 * s, '21', 19, True, color=C.orange)
    f.rect(x + 25 * s - 72, y + 10 * s - 16, 144, 30, C.white, C.white, 1, r=6).text(x + 25 * s, y + 10 * s + 5, '20 \u00d7 50 = 1000', 17, True)
    f.text(310, 62, '20 tiles', 18, True, 'start', C.teal).text(310, 82, 'not counted', 18, False, 'start', C.teal)
    f.text(310, 124, '50 tiles', 18, True, 'start', C.teal).text(310, 144, 'not counted', 18, False, 'start', C.teal)
    f.line(306, 134, 262, 134, C.teal, 1.3)
    return f, 'ch03-missed.svg'


def puzzle():
    f, s = Fig(420, 232), 13
    x, y = 58, 34
    for i, j, c, r, col in ((0, 0, 20, 10, C.peach), (20, 0, 6, 10, C.white), (0, 10, 20, 4, C.white), (20, 10, 6, 4, C.mint)):
        f.rect(x + i * s, y + j * s, c * s, r * s, col, C.ink, 2)
    f.text(x + 10 * s, 24, '20', 20, True, color=C.orange).text(x + 23 * s, 24, '?', 20, True, color=C.orange)
    f.text(36, y + 5 * s + 7, '?', 20, True, color=C.orange).text(36, y + 12 * s + 7, '4', 20, True, color=C.orange)
    f.text(x + 10 * s, y + 5 * s + 7, '200 tiles', 20, True).text(x + 23 * s, y + 12 * s + 7, '24 tiles', 18, True)
    f.text(x + 23 * s, y + 5 * s + 7, '?', 20, True).text(x + 10 * s, y + 12 * s + 7, '?', 20, True)
    return f, 'ch03-puzzle.svg'


ALL = [four_ways, sharper, outfits, nine, covered, train, seven, box, crate, cut18, nearly, four, algorithm, missed, puzzle]

if __name__ == '__main__':
    for fn in ALL:
        fig, name = fn()
        print(fig.save(name))
