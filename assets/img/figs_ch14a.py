"""Pictures for Chapter 14, Perimeter and Area, sections 1 to 3.   python assets/img/figs_ch14a.py

The shapes live in the constants below (y pointing up, in squares or feet), and every picture is drawn from them, so the checks can import this file and measure.
"""
import math
from figkit import Fig, C, n
from figs_ch12a import GOLD, square_mark, dot
from figs_ch12b import put, gridlines

COCOA, CREAM = '#8A583B', '#F3DCC8'


def dim(f, p, q, label, side=1, off=20, size=19):
    """a labeled length: ticks at the ends of p to q, moved off to one side"""
    a = math.atan2(q[1] - p[1], q[0] - p[0]) + side * math.pi / 2
    dx, dy = off * math.cos(a), off * math.sin(a)
    p, q = (p[0] + dx, p[1] + dy), (q[0] + dx, q[1] + dy)
    f.line(*p, *q, C.teal, 1.8)
    for e in (p, q):
        f.line(e[0] - .3 * dx, e[1] - .3 * dy, e[0] + .3 * dx, e[1] + .3 * dy, C.teal, 1.8)
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    w = len(label) * size * .56 + 8
    f.rect(m[0] - w / 2, m[1] - size * .65, w, size * 1.3, C.white, 'none', 0)
    f.text(m[0], m[1] + size * .36, label, size, True)


def mid(*pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


# ---------------------------------------------------------------- Same Area, New Shape
BAR_W, BAR_H, CUT_LOW = 5, 6, 2                                              # the cut climbs from height 2 to height 3
TILE, TILED = (.5, .25), (2.5, 1.75)                                         # small tiles, and the rectangle they cover
ROOM = [(0, 0), (14, 0), (14, 6), (9, 6), (9, 10), (0, 10)]                  # feet
SLANT = [(0, 1), (4, 0), (6, 3), (1, 5)]                                     # on the grid, in a 6 by 5 box
ODD = {'A': [(0, 0), (4, 0), (0, 3)], 'B': [(5, 0), (7, 0), (9, 3), (7, 3)], 'C': [(0, 4), (2, 4), (2, 6), (1, 7), (0, 6)], 'D': [(4, 4), (8, 4), (8, 5), (6, 5), (6, 6), (4, 6)]}
STAGE = [(0, 0), (4, 0), (4, 3), (8, 3), (8, 7), (-4, 7), (-4, 3), (0, 3)]   # a T, feet
# 8 by 8 cut into two triangles and two trapezoids, and the same four pieces in a 5 by 13 box
SQ8 = [[(0, 0), (8, 0), (8, 3)], [(0, 0), (8, 3), (0, 3)], [(0, 3), (5, 3), (3, 8), (0, 8)], [(5, 3), (8, 3), (8, 8), (3, 8)]]
BOX13 = [[(0, 0), (8, 0), (8, 3)], [(13, 5), (5, 5), (5, 2)], [(8, 0), (13, 0), (13, 5), (8, 3)], [(5, 5), (0, 5), (0, 0), (5, 2)]]


def bar(f, x0, y0, u, rounds):
    """the bar after some rounds of the trick, drawn exactly as the interactive draws it"""
    d = rounds / BAR_W; h = BAR_H - d
    P = lambda x, y: (x0 + u * x, y0 - u * y)
    f.rect(x0, y0 - u * h, u * BAR_W, u * h, COCOA, 'none', 0)
    for i in range(1, BAR_W):
        f.line(*P(i, 0), *P(i, h), CREAM, 1.6)
    if not rounds:
        for j in range(1, BAR_H):
            f.line(*P(0, j), *P(BAR_W, j), CREAM, 1.6)
    else:
        for j in range(1, CUT_LOW + 1):
            f.line(*P(0, j), *P(BAR_W, j), CREAM, 1.6)
        for j in range(CUT_LOW + 1, BAR_H):
            f.line(*P(0, j - d), *P(min(BAR_W, (j - d - CUT_LOW) * BAR_W), j - d), CREAM, 1.6)
        f.line(*P(0, CUT_LOW), *P(BAR_W, CUT_LOW + 1), CREAM, 1.6)
    f.rect(x0, y0 - u * h, u * BAR_W, u * h, 'none', C.ink, 2)


def same_area():
    f = Fig(420, 260); u = 30                                                 # the lost strip
    bar(f, 34, 216, u, 0); bar(f, 226, 216, u, 1)
    f.rect(226, 216 - 6 * u, 5 * u, .2 * u, GOLD, C.ink, 1.4)
    f.rect(226 + 5 * u + 8, 216 - u, u, u, COCOA, C.ink, 2)
    f.line(184, 216 - 6 * u, 226, 216 - 6 * u, C.teal, 1.6, '5 4')
    f.text(109, 246, 'before', 18, True).text(301, 246, 'after', 18, True).text(301, 24, 'missing strip', 18, True)
    f.text(18, 132, '6', 18, True)
    f.save('ch14-choc.svg')

    f = Fig(420, 270); u = 128; x0, y0 = 16, 236                              # tiles of 1/2 by 1/4
    w, h = TILED
    for i in range(round(w / TILE[0])):
        for j in range(round(h / TILE[1])):
            one = i < 2 and j < 4
            f.rect(x0 + i * TILE[0] * u, y0 - (j + 1) * TILE[1] * u, TILE[0] * u, TILE[1] * u, C.peach if one else C.white, C.gray, 1.2)
    f.rect(x0, y0 - h * u, w * u, h * u, 'none', C.ink, 2.4).rect(x0, y0 - u, u, u, 'none', C.orange, 3.6)
    f.rect(x0 + 16, y0 - u / 2 - 15, u - 32, 28, C.white, C.orange, 1.2, r=5).text(x0 + u / 2, y0 - u / 2 + 5, '1 square', 18, True)
    f.text(x0 + w * u / 2, 262, '5 tiles across', 18, True).text(x0 + w * u + 12, y0 - h * u / 2 - 4, '7 tiles', 18, True, 'start').text(x0 + w * u + 12, y0 - h * u / 2 + 18, 'up', 18, True, 'start')
    f.save('ch14-tiles.svg')

    f = Fig(420, 298); u = 22; c = (56, 256)                                  # the L-shaped room
    p = put(ROOM, c, u)
    f.poly(p, C.peach, C.ink, 2.6)
    dim(f, p[0], p[1], '14 ft', 1, 26); dim(f, p[2], p[1], '6 ft', -1, 26); dim(f, p[2], p[3], '5 ft', 1, 22)
    dim(f, p[4], p[3], '4 ft', 1, 26); dim(f, p[5], p[4], '9 ft', -1, 18); dim(f, p[5], p[0], '10 ft', 1, 28)
    f.save('ch14-room.svg')

    f = Fig(420, 350); u = 54; c = (48, 312)                                  # a slanted shape in its box
    gridlines(f, c[0], c[1] - 5 * u, 6, 5, u)
    f.poly(put(SLANT, c, u), C.peach, C.ink, 2.8)
    f.rect(c[0], c[1] - 5 * u, 6 * u, 5 * u, 'none', C.teal, 2.6, '8 5')
    for q in SLANT:
        dot(f, put([q], c, u)[0], 5)
    f.text(c[0] + 3 * u, 338, '6', 19, True).text(28, c[1] - 2.5 * u + 7, '5', 19, True)
    f.save('ch14-slant.svg')

    f = Fig(420, 330); u = 42; c = (21, 312)                                  # which one is different?
    gridlines(f, c[0], c[1] - 7 * u, 9, 7, u)
    for k, q in ODD.items():
        f.poly(put(q, c, u), C.mint if k in 'BC' else C.peach, C.ink, 2.6)
    for k, (x, y) in {'A': (1.1, .9), 'B': (7, 1.4), 'C': (1, 5.1), 'D': (5, 4.85)}.items():
        q = put([(x, y)], c, u)[0]; f.text(q[0], q[1] + 7, k, 21, True)
    f.save('ch14-odd-one.svg')

    f = Fig(420, 290); u = 26; c = (156, 246)                                 # the T-shaped stage
    p = put(STAGE, c, u)
    f.poly(p, C.peach, C.ink, 2.6)
    dim(f, p[5], p[4], '12 ft', -1, 22); dim(f, p[4], p[3], '4 ft', -1, 28); dim(f, p[0], p[1], '4 ft', 1, 24); dim(f, p[2], p[1], '3 ft', -1, 28); dim(f, p[6], p[7], '4 ft', 1, 20)
    f.save('ch14-stage.svg')

    f = Fig(420, 420); u = 25                                                 # 64 = 65?
    fills = (C.peach, C.mint, GOLD, C.white)
    for shapes, c, W, H in ((SQ8, (110, 214), 8, 8), (BOX13, (47, 384), 13, 5)):
        gridlines(f, c[0], c[1] - H * u, W, H, u)
        for k, q in enumerate(shapes):
            f.poly(put(q, c, u), fills[k], C.ink, 2)
            m = put([mid(*q)], c, u)[0]; f.text(m[0], m[1] + 7, 'ABCD'[k], 20, True)
        for i in range(1, W):
            f.line(c[0] + i * u, c[1], c[0] + i * u, c[1] - H * u, '#0002', .7)
        for j in range(1, H):
            f.line(c[0], c[1] - j * u, c[0] + W * u, c[1] - j * u, '#0002', .7)
    f.text(362, 120, '8 by 8', 19, True).text(210, 408, '13 by 5', 19, True)
    f.save('ch14-sixty-five.svg')


# ---------------------------------------------------------------- One Fence, Many Yards
SQUARE, EXTRA = 10, 3                                                        # the yard 13 by 7 against the yard 10 by 10
BITES = {'A': [(0, 0), (10, 0), (10, 6), (0, 6)], 'B': [(0, 0), (10, 0), (10, 4), (7, 4), (7, 6), (0, 6)],
         'C': [(0, 0), (10, 0), (10, 6), (7, 6), (7, 4), (4, 4), (4, 6), (0, 6)]}
MISSING = [(0, 0), (15, 0), (15, 9), (11, 9), (11, 5), (5, 5), (5, 9), (0, 9)]
SCALES = [(3, 2), (6, 2), (6, 4)]
STAIRS = [(0, 0), (12, 0), (12, 1.5), (10, 1.5), (10, 4), (7, 4), (7, 5), (3, 5), (3, 8), (0, 8)]
BARN = (20, 10)                                                              # along the wall, out from the wall
COMB = [(0, 0), (10, 0), (10, 5)] + [q for x in (8, 6, 4, 2) for q in ((x, 5), (x, 1), (x - 1, 1), (x - 1, 5))] + [(0, 5)]


def one_fence():
    f = Fig(420, 214); u = 15                                                 # why the square wins
    a, h = SQUARE, SQUARE - EXTRA
    x, y = 14, 182
    f.rect(x, y - h * u, a * u, h * u, C.mint, C.ink, 2.2).rect(x + a * u, y - h * u, EXTRA * u, h * u, GOLD, C.ink, 2.2)
    f.text(x + a * u / 2, y - h * u / 2 + 6, '10 by 7', 18, True).text(x + (a + EXTRA / 2) * u, y - h * u / 2 - 14, '3', 17, True).text(x + (a + EXTRA / 2) * u, y - h * u / 2 + 6, 'by', 17, True).text(x + (a + EXTRA / 2) * u, y - h * u / 2 + 26, '7', 17, True)
    f.text(x + (a + EXTRA) * u / 2, 206, '13 by 7', 18, True)
    f.arrow(216, 110, 246, 110, C.teal, 3)
    x = 256
    f.rect(x, y - h * u, a * u, h * u, C.mint, C.ink, 2.2).rect(x, y - a * u, h * u, EXTRA * u, GOLD, C.ink, 2.2)
    f.rect(x + h * u, y - a * u, EXTRA * u, EXTRA * u, C.white, C.orange, 2.4, '5 4')
    f.text(x + a * u / 2, y - h * u / 2 + 6, '10 by 7', 18, True).text(x + h * u / 2, y - (h + EXTRA / 2) * u + 6, '7 by 3', 18, True).text(x + (h + EXTRA / 2) * u, y - (h + EXTRA / 2) * u + 7, '?', 20, True, color=C.orange)
    f.text(x + a * u / 2, 206, '10 by 10?', 18, True)
    f.save('ch14-square-wins.svg')

    f = Fig(420, 206); u = 17                                                 # two bites
    for k, c in (('B', (22, 118)), ('C', (228, 118))):
        gridlines(f, c[0], c[1] - 6 * u, 10, 6, u)
        f.poly(put(BITES[k], c, u), C.mint, C.ink, 2.8)
        f.text(c[0] + 5 * u, c[1] - 1.6 * u, 'Yard ' + k, 19, True)
        f.text(c[0] + 5 * u, 140, '10', 18, True)
    f.text(11, 118 - 3 * u + 6, '6', 18, True)
    f.text(210, 172, 'Each bite is 3 feet along', 18, True).text(210, 195, 'the top and 2 feet deep.', 18, True)
    f.save('ch14-bites.svg')

    f = Fig(420, 134); u = 17                                                 # slide the sides of the bite outward
    for k, c in (('B', (22, 118)), ('C', (228, 118))):
        f.poly(put(BITES[k], c, u), C.mint, 'none', 0)
        P = lambda x, y: put([(x, y)], c, u)[0]
        box = [(0, 6), (0, 0), (10, 0), (10, 4)] if k == 'B' else [(4, 6), (0, 6), (0, 0), (10, 0), (10, 6), (7, 6)]
        f.poly(put(box, c, u), 'none', C.ink, 2.8, close=False)
        if k == 'B':
            f.line(*P(0, 6), *P(7, 6), C.ink, 2.8)
            f.line(*P(7, 4), *P(7, 6), C.teal, 4).line(*P(7, 4), *P(10, 4), C.teal, 4)
            f.line(*P(10, 4), *P(10, 6), C.teal, 3, '6 5').line(*P(7, 6), *P(10, 6), C.teal, 3, '6 5')
            f.arrow(*P(7.2, 5.1), *P(8.5, 5.1), C.teal, 2).arrow(*P(9.3, 4.2), *P(9.3, 5.6), C.teal, 2)
        else:
            f.line(*P(4, 4), *P(7, 4), C.teal, 4).line(*P(4, 6), *P(7, 6), C.teal, 3, '6 5')
            f.arrow(*P(5.5, 4.2), *P(5.5, 5.8), C.teal, 2)
            f.line(*P(4, 4), *P(4, 6), C.orange, 5).line(*P(7, 4), *P(7, 6), C.orange, 5)
            f.text(*P(2.9, 4.7), '+2', 18, True, color=C.orange).text(*P(8.15, 4.7), '+2', 18, True, color=C.orange)
        f.text(c[0] + 5 * u, c[1] - 1.6 * u, 'Yard ' + k, 19, True)
    f.save('ch14-slide.svg')

    f = Fig(420, 290); u = 21; c = (64, 240)                                  # missing side lengths
    p = put(MISSING, c, u)
    f.poly(p, C.peach, C.ink, 2.6)
    dim(f, p[0], p[1], '15 ft', 1, 26); dim(f, p[7], p[0], '9 ft', 1, 30); dim(f, p[5], p[4], '6 ft', 1, 20); dim(f, p[3], p[4], '4 ft', 1, 32)
    f.save('ch14-missing.svg')

    f = Fig(420, 160); u = 21; x = 14                                         # one, two, four copies
    for w, h in SCALES:
        for i in range(w // 3):
            for j in range(h // 2):
                f.rect(x + i * 3 * u, 126 - (j + 1) * 2 * u, 3 * u, 2 * u, C.peach if i + j == 0 else C.white, C.gray, 1.3)
        f.rect(x, 126 - h * u, w * u, h * u, 'none', C.ink, 2.6)
        f.text(x + w * u / 2, 150, f'{w} by {h}', 18, True)
        x += w * u + 32
    f.save('ch14-double.svg')

    f = Fig(420, 270); u = 26; c = (70, 226)                                  # stairs
    p = put(STAIRS, c, u)
    f.poly(p, C.peach, C.ink, 2.6)
    dim(f, p[0], p[1], '12 ft', 1, 26); dim(f, p[-1], p[0], '8 ft', 1, 32)
    f.save('ch14-stairs.svg')

    f = Fig(420, 330); u = 14; x, y = 70, 160                                 # the barn and its mirror image
    w, h = BARN
    f.rect(x, y - h * u, w * u, h * u, C.white, C.teal, 2.4, '8 6')
    f.rect(x, y, w * u, h * u, C.mint, C.ink, 3)
    f.rect(20, y - 6, 380, 12, COCOA, C.ink, 1.6)
    f.text(210, y - 62, 'mirror image', 18, True, color=C.teal).text(210, y + 78, 'the real yard', 18, True).text(48, y - 14, 'wall', 18, True)
    f.save('ch14-barn.svg')


# ---------------------------------------------------------------- Half of Something
TWIN = [(0, 0), (7, 0), (2, 4)]                                              # and its half turn: (7, 0), (2, 4), (9, 4)
LEAN = [(0, 0), (7, 0), (10, 4), (3, 4)]                                     # sides 7 and 5, height 4
FRAMES = [((0, 5), 'upright'), ((3, 4), 'leaning'), ((4.8, 1.4), 'nearly flat')]   # where the 5-unit side ends
STEEP = [(0, 0), (3, 0), (7, 3), (4, 3)]                                     # leans so far that one cut won't do
OUTSIDE = [(0, 0), (4, 0), (7, 5)]
TRAP = [(0, 0), (8, 0), (5, 5), (1, 5)]                                      # bases 8 and 4, height 5
READ = {'P': [(0, 0), (4, 0), (3, 3)], 'Q': [(5, 0), (8, 1), (5, 4)], 'R': [(8, 5), (3, 5), (1, 7)]}
FIELD, BEND = (10, 6), [(4, 0), (6, 3), (3, 6)]                              # a bent boundary across a 10 by 6 field
STRAIGHT = [(6.5, 0), (3, 6)]


def level(f, c, u, x0, x1, y, stroke=C.gray):
    f.line(*put([(x0, y)], c, u)[0], *put([(x1, y)], c, u)[0], stroke, 1.6, '3 4')


def tall(f, c, u, x, h, label, side=1, y0=0, size=19):
    # a dashed height at x, with a square corner on the given side
    p, q = put([(x, y0), (x, y0 + h)], c, u)
    f.line(*p, *q, C.teal, 2.6, '7 5').poly([(p[0] + 10 * side, p[1]), (p[0] + 10 * side, p[1] - 10), (p[0], p[1] - 10)], 'none', C.teal, 1.8, close=False)
    f.text(p[0] + 14 * side, (p[1] + q[1]) / 2 + 6, label, size, True, color=C.teal)


def half_of():
    f = Fig(420, 220); u = 42; c = (20, 182)                                  # the triangle and its half turn
    A, B, R = TWIN; D = (B[0] + R[0] - A[0], R[1])
    f.poly(put([B, D, R], c, u), GOLD, C.ink, 2.4, '7 5').poly(put(TWIN, c, u), C.peach, C.ink, 2.8)
    tall(f, c, u, R[0], 4, 'h'); dot(f, put([mid(B, R)], c, u)[0], 6)
    f.text(c[0] + 3.5 * u, 208, 'b', 20, True).text(*put([(6, 2.5)], c, u)[0], 'copy', 19, True)
    f.save('ch14-twin.svg')

    f = Fig(420, 340); u = 32; x = 50                                         # cut and slide
    for c, moved in (((x, 146), 0), ((x, 322), 1)):
        if moved:
            f.poly(put([(3, 0), (10, 0), (10, 4), (3, 4)], c, u), C.mint, C.ink, 2.6)
            f.poly(put([(7, 0), (10, 0), (10, 4)], c, u), GOLD, C.ink, 2.4)
            f.poly(put([(0, 0), (3, 0), (3, 4)], c, u), 'none', C.gray, 1.8, '5 5')
            f.arrow(*put([(3.6, 1)], c, u)[0], *put([(6.6, 1)], c, u)[0], C.teal, 3)
        else:
            f.poly(put(LEAN, c, u), C.mint, C.ink, 2.6).poly(put([(0, 0), (3, 0), (3, 4)], c, u), GOLD, C.ink, 2.4)
            f.text(*put([(1, 2.1)], c, u)[0], '5', 19, True).text(*put([(3.3, 1.8)], c, u)[0], '4', 19, True)
            f.text(*put([(3.5, -.6)], c, u)[0], '7', 19, True)
    f.save('ch14-cut-slide.svg')

    f = Fig(420, 132); u = 12.8; x = 10                                         # a frame of four straws leans over
    for (dx, h), name in FRAMES:
        c = (x, 84); p = put([(0, 0), (7, 0), (7 + dx, h), (dx, h)], c, u)
        f.poly(p, C.peach, C.ink, 4)
        for q in p:
            dot(f, q, 4.5)
        f.text(x + (7 + dx) * u / 2, 116, name, 17, True)
        x += (7 + dx) * u + (20 if dx == 0 else 10)
    f.save('ch14-frames.svg')

    f = Fig(420, 330); u = 40; x = 70                                         # the box
    for c, moved in (((x, 140), 0), ((x, 292), 1)):
        if moved:
            f.poly(put([(4, 0), (7, 0), (7, 3), (4, 3)], c, u), C.mint, C.ink, 2.6)
            f.poly(put([(0, 0), (4, 3), (0, 3)], c, u), GOLD, C.ink, 2.2).poly(put([(0, 0), (4, 0), (4, 3)], c, u), GOLD, C.ink, 2.2)
            f.text(*put([(5.5, 1.35)], c, u)[0], 'b by h', 19, True)
            f.text(*put([(5.5, -.55)], c, u)[0], 'b', 20, True)
        else:
            f.rect(x, c[1] - 3 * u, 7 * u, 3 * u, GOLD, C.ink, 2.2).poly(put(STEEP, c, u), C.mint, C.ink, 2.6)
            f.text(*put([(1.5, -.55)], c, u)[0], 'b', 20, True)
        f.text(*put([(-.45, 1.35)], c, u)[0], 'h', 20, True)
    f.save('ch14-box.svg')

    f = Fig(420, 290); u = 48; c = (30, 252)                                  # a height outside the triangle
    level(f, c, u, 4, 7.6, 0)
    f.poly(put(OUTSIDE, c, u), C.peach, C.ink, 2.8)
    tall(f, c, u, 7, 5, '5', -1); f.text(c[0] + 2 * u, 280, '4', 20, True).text(c[0] + 5.5 * u, 280, '3', 20, True)
    f.save('ch14-outside.svg')

    f = Fig(420, 366); u = 29                                                 # a trapezoid, two ways
    c = (24, 156); A, B, S, R = TRAP
    f.poly(put([B, (B[0] + S[0] - R[0], 0), (B[0] + S[0] - A[0], 5), S], c, u), GOLD, C.ink, 2.4, '7 5').poly(put(TRAP, c, u), C.peach, C.ink, 2.8)
    dot(f, put([mid(B, S)], c, u)[0], 6)
    for (x, y), t in {(4, -.75): '8', (3, 4.2): '4', (10, -.75): '4', (9, 4.2): '8'}.items():
        f.text(*put([(x, y)], c, u)[0], t, 19, True)
    c = (96, 352)
    f.poly(put([A, B, S], c, u), C.mint, C.ink, 2.6).poly(put([A, S, R], c, u), GOLD, C.ink, 2.6)
    f.text(*put([(4.5, 1.3)], c, u)[0], 'base 8', 19, True).text(*put([(2.35, 3.95)], c, u)[0], 'base 4', 18, True)
    f.save('ch14-trapezoid.svg')

    f = Fig(420, 370); u = 48; c = (18, 354)                                  # read three triangles
    gridlines(f, c[0], c[1] - 7 * u, 8, 7, u)
    for (k, q), fill in zip(READ.items(), (C.peach, C.mint, GOLD)):
        f.poly(put(q, c, u), fill, C.ink, 2.8)
    for k, x, y in (('P', 2.5, .75), ('Q', 6, 1.4), ('R', 4, 5.3)):
        f.text(*put([(x, y)], c, u)[0], k, 20, True)
    f.save('ch14-three-tri.svg')

    for name, line in (('ch14-bent.svg', 0), ('ch14-straight.svg', 1)):       # straighten the boundary
        f = Fig(420, 262); u = 38; c = (20, 244); W, H = FIELD
        P = lambda q: put([q], c, u)[0]
        cut = STRAIGHT if line else BEND
        f.poly(put([(0, 0)] + cut + [(0, H)], c, u), C.peach, 'none', 0).poly(put([(W, 0)] + cut + [(W, H)], c, u), C.mint, 'none', 0)
        f.rect(c[0], c[1] - H * u, W * u, H * u, 'none', C.ink, 2.6)
        if line:
            f.poly(put(BEND, c, u), 'none', C.ink, 1.8, '6 5', close=False)
            f.line(*P(BEND[0]), *P(BEND[2]), C.gray, 1.8, '2 4')
            f.arrow(*P(BEND[1]), *P(STRAIGHT[0]), C.teal, 2.8)
        f.poly(put(cut, c, u), 'none', C.orange, 4.5, close=False)
        f.text(*P((1.6, 2.8)), 'Kai', 20, True).text(*P((8.3, 2.8)), 'Lena', 20, True)
        f.save(name)


if __name__ == '__main__':
    same_area()
    one_fence()
    half_of()
