"""Pictures for Chapter 12, Shapes, sections 1 to 3.   python assets/img/figs_ch12a.py

Every angle and length is computed from the numbers in P, so the checks can import this file and measure the pictures.
Angles are in degrees, counterclockwise from the right, with y pointing up; screen points have y pointing down.
"""
import math
from figkit import Fig, C, n

cos, sin = (lambda a: math.cos(math.radians(a))), (lambda a: math.sin(math.radians(a)))
GOLD = '#F3D690'


def at(p, a, r):
    """the point r units from p at angle a"""
    return (p[0] + r * cos(a), p[1] - r * sin(a))


def heading(p, q):
    return math.degrees(math.atan2(p[1] - q[1], q[0] - p[0])) % 360


def angle(a, v, b):
    """size of the angle a-v-b, turning counterclockwise from ray va to ray vb"""
    return (heading(v, b) - heading(v, a)) % 360


def wedge(f, v, a0, a1, r, fill=C.peach, stroke=C.orange, sw=2, label=None, size=18, out=None, color=C.ink):
    """the angle at v from direction a0 counterclockwise to a1"""
    p, q = at(v, a0, r), at(v, a1, r)
    big = int((a1 - a0) % 360 > 180)
    f.path(f'M{n(v[0])} {n(v[1])}L{n(p[0])} {n(p[1])}A{r} {r} 0 {big} 0 {n(q[0])} {n(q[1])}Z', fill, 'none', 0)
    f.path(f'M{n(p[0])} {n(p[1])}A{r} {r} 0 {big} 0 {n(q[0])} {n(q[1])}', 'none', stroke, sw)
    if label:
        m = at(v, a0 + ((a1 - a0) % 360) / 2, out or r + 18)
        f.text(m[0], m[1] + size * .36, label, size, True, color=color)


def square_mark(f, v, a, s=11):
    p, q = at(v, a, s), at(v, a + 90, s)
    r = at(p, a + 90, s)
    f.poly([p, r, q], close=False)


def ray(f, v, a, r, sw=2.4):
    e = at(v, a, r)
    f.arrow(*v, *e, stroke=C.ink, sw=sw)


def dot(f, p, r=4.2):
    f.circle(*p, r, C.ink)


def by_angles(p, base, A, B):
    """triangle standing on a level base that starts at p, with angle A at p and angle B at the other end"""
    c = base * sin(B) / sin(A + B)
    return [p, (p[0] + base, p[1]), at(p, A, c)]


def by_sides(p, c, b, a):
    """triangle with level base c starting at p; b is the side from p, a is the side from the other end"""
    x = (b * b + c * c - a * a) / (2 * c)
    return [p, (p[0] + c, p[1]), (p[0] + x, p[1] - math.sqrt(b * b - x * x))]


def ticks(f, p, q, k, size=6):
    """k small marks across the middle of pq (equal sides get equal marks)"""
    h = heading(p, q)
    for i in range(k):
        m = at(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), h, (i - (k - 1) / 2) * 5)
        f.line(*at(m, h + 90, size), *at(m, h - 90, size), sw=1.8)


# ---------------------------------------------------------------- Turn Around
KINDS = [('acute', 40), ('right', 90), ('obtuse', 125), ('straight', 180), ('reflex', 250)]
CROSS = 50                                  # the two crossing lines
STREETS = 62                                # the avenue crosses both parallel streets at this angle
WALK_TRI = by_angles((95, 205), 210, 50, 60)            # inside angles 50, 60 and 70
HEX = [(60, 200), (190, 228), (330, 190), (360, 95), (235, 32), (95, 70)]
LONG = (40, 165, 55, 75)                    # Milo: angle and arm length, twice
PROTRACTOR = 50
READ = 68


def dart():
    """a dented four-sided shape with inside angles 30 (left), 20 (right), 40 (top) and 270 (dent)"""
    A, B = (0, 0), (200, 0)
    # At A the sides leave at angles u and u+30, at B the sides leave at 180-v and 180-v-20; the dent is where the lower sides meet.
    # dent: 180-u-v = 90 (so 270 on the inside); top: 180-(u+30)-(v+20) = 40; both say u+v = 90.
    u, v = 35, 55
    d = 200 * sin(v) / sin(u + v)
    c = 200 * sin(v + 20) / sin(u + 30 + v + 20)
    return [A, at(A, u, d), B, at(A, u + 30, c)]       # left, dent, right, top


DART = [(95 + x, 288 + y) for x, y in dart()]


def turn_around():
    f = Fig(420, 250)
    f.text(70, 24, 'point P', 17, True).text(210, 24, 'segment AB', 17, True).text(350, 24, 'ray CD', 17, True)
    dot(f, (70, 72)); f.text(70, 104, 'P', 17)
    f.line(160, 85, 260, 60, sw=2.6); dot(f, (160, 85)); dot(f, (260, 60)); f.text(160, 110, 'A', 17).text(260, 85, 'B', 17)
    c = (300, 88); h = 18; ray(f, c, h, 105); dot(f, c); d = at(c, h, 60); dot(f, d); f.text(c[0], 113, 'C', 17).text(d[0] + 2, d[1] + 25, 'D', 17)
    f.line(0, 125, 420, 125, C.light, 1.2).line(140, 8, 140, 242, C.light, 1.2).line(280, 8, 280, 242, C.light, 1.2)
    f.text(70, 150, 'line EF', 17, True).text(210, 150, 'parallel', 17, True).text(350, 150, 'perpendicular', 17, True)
    m = (70, 192)
    for s in (0, 180):
        ray(f, m, 160 + s, 55)
    for r in (-26, 26):
        dot(f, at(m, 160, r))
    e, g = at(m, 160, 26), at(m, 160, -26); f.text(e[0], e[1] + 24, 'E', 17).text(g[0], g[1] + 24, 'F', 17)
    for dy in (0, 36):
        for s in (0, 180):
            ray(f, (210, 178 + dy), 10 + s, 54)
    v = (350, 197)
    for a in (20, 110, 200, 290):
        ray(f, v, a, 42 if a % 180 == 110 else 54)
    square_mark(f, v, 20)
    f.save('ch12-words.svg')

    f = Fig(420, 285)
    for (name, a), v, r in zip(KINDS, ((28, 110), (178, 110), (330, 110), (110, 215), (310, 205)), (88, 88, 78, 82, 66)):
        wedge(f, v, 0, a, 24)
        ray(f, v, 0, r); ray(f, v, a, r); dot(f, v)
        x, y = {'acute': (70, 138), 'right': (212, 138), 'obtuse': (340, 138), 'straight': (110, 245), 'reflex': (345, 278)}[name]
        f.text(x, y, f'{name}, {a}\u00b0', 17, True)
    f.save('ch12-kinds.svg')

    f = Fig(400, 190)
    v, t = (200, 98), 17
    a0 = -t
    wedge(f, v, a0, a0 + CROSS, 44, C.peach, C.orange, 2, 'a', 20, 62)
    wedge(f, v, a0 + CROSS, a0 + 180, 30, C.white, C.teal, 2, 'b', 20, 48)
    wedge(f, v, a0 + 180, a0 + 180 + CROSS, 44, C.peach, C.orange, 2, 'c', 20, 62)
    wedge(f, v, a0 + 180 + CROSS, a0 + 360, 30, C.white, C.teal, 2, 'd', 20, 48)
    for a in (a0, a0 + CROSS):
        for s in (0, 180):
            ray(f, v, a + s, 140 if a > 0 else 170)
    f.save('ch12-crossing.svg')

    f = Fig(400, 260)
    y1, y2 = 185, 80
    p = (150, y1); q = at(p, STREETS, (y1 - y2) / sin(STREETS))
    for v in (p, q):
        wedge(f, v, 0, STREETS, 34, C.peach, C.orange, 2.5, f'{STREETS}\u00b0', 18, 62)
        ray(f, v, 0, 385 - v[0]); ray(f, v, 180, v[0] - 15)
    ray(f, p, STREETS, 192); ray(f, p, STREETS + 180, 66)
    f.text(330, y1 + 26, '1st Street', 17).text(330, y2 + 26, '2nd Street', 17)
    f.save('ch12-streets.svg')

    f = Fig(400, 262)
    T = WALK_TRI
    f.poly(T, C.paper, C.ink, 2.4)
    names = (('130\u00b0', '50\u00b0'), ('120\u00b0', '60\u00b0'), ('110\u00b0', '70\u00b0'))
    for i, v in enumerate(T):
        prev, nxt = T[i - 1], T[(i + 1) % 3]
        a, b = heading(prev, v), heading(v, nxt)
        wedge(f, v, a, b, 26, C.mint, C.teal, 2.6, names[i][0], 18, 50, C.teal)
        e = at(v, a, 62); f.line(*v, *e, C.gray, 1.8, '5 4')
        back = heading(v, prev)
        m = at(v, b + ((back - b) % 360) / 2, 36); f.text(m[0], m[1] + 6, names[i][1], 17, True, color=C.orange)
    f.poly(T, 'none', C.ink, 2.4)
    f.save('ch12-triangle-walk.svg')

    f = Fig(420, 250)
    fills = (C.peach, C.white, C.mint, C.white)
    for i in range(1, 5):
        f.poly([HEX[0], HEX[i], HEX[i + 1]], fills[i - 1], C.gray, 1.5, '5 4')
        g = [sum(p[k] for p in (HEX[0], HEX[i], HEX[i + 1])) / 3 for k in (0, 1)]
        f.text(g[0] + 14, g[1] + 6, i, 19, True)
    f.poly(HEX, 'none', C.ink, 2.6)
    dot(f, HEX[0], 5)
    f.save('ch12-fan.svg')

    f = Fig(400, 180)
    for k, (v, (a, r)) in enumerate((((25, 145), LONG[:2]), ((275, 145), LONG[2:]))):
        ray(f, v, 0, r); ray(f, v, a, r); dot(f, v)
        f.text(v[0] + 45, 172, 'AB'[k], 18, True)
    f.save('ch12-long-arms.svg')

    f = Fig(420, 250)
    v, R = (210, 210), 175
    f.path(f'M{v[0] - R} {v[1]}A{R} {R} 0 0 1 {v[0] + R} {v[1]}Z', C.paper, C.ink, 1.6)
    for d in range(0, 181, 5):
        f.line(*at(v, d, R), *at(v, d, R - (12 if d % 10 == 0 else 7)), C.ink, 1.1)
    for d in range(0, 181, 30):
        o, i = at(v, d, R - 26), at(v, d, R - 58)
        lift = -4 if d in (0, 180) else 6
        f.text(o[0], o[1] + lift, 180 - d, 16, color=C.ink).text(i[0], i[1] + lift, d, 16, color=C.orange)
    ray(f, v, 0, 200, 3); ray(f, v, PROTRACTOR, 222, 3); dot(f, v, 5)
    f.save('ch12-protractor.svg')

    f = Fig(400, 260)
    y1, y2 = 185, 80
    lean = 180 - READ                       # the crossing line leans to the left
    p = (250, y1); q = at(p, lean, (y1 - y2) / sin(lean))
    for v in (p, q):
        ray(f, v, 0, 385 - v[0]); ray(f, v, 180, v[0] - 15)
    ray(f, p, lean, 195); ray(f, p, lean + 180, 62)
    wedge(f, q, lean, 180, 30, C.peach, C.orange, 2.4, f'{READ}\u00b0', 19, 54)
    wedge(f, q, 0, lean, 22, 'none', C.teal, 2, 'p', 20, 40)
    wedge(f, p, lean, 180, 30, 'none', C.teal, 2, 'q', 20, 46)
    wedge(f, p, 180, 180 + lean, 22, 'none', C.teal, 2, 'r', 20, 40)
    f.save('ch12-read-angles.svg')

    f = Fig(400, 330)
    f.poly(DART, C.paper, C.ink, 2.6)
    for i, (t, r, o) in enumerate((('30\u00b0', 40, 74), ('?', 22, 40), ('20\u00b0', 40, -26), ('40\u00b0', 34, 62))):
        a, b = heading(DART[i], DART[(i + 1) % 4]), heading(DART[i], DART[i - 1])
        wedge(f, DART[i], a, b, r, C.peach, C.orange, 2, t, 19, o)
    f.poly(DART, 'none', C.ink, 2.6)
    f.save('ch12-dart.svg')


# ---------------------------------------------------------------- Will It Close?
ARCS = ((10, 6, 7), (10, 3, 4))             # base, left arm, right arm, in cm
ARC_UNIT = 22
SEVEN = {                                   # base, side from the left, side from the right (to scale with each other inside a cell)
    ('acute', 'equilateral'): (4, 4, 4), ('acute', 'isosceles'): (3, 4.5, 4.5), ('acute', 'scalene'): (5, 4, 4.6),
    ('right', 'isosceles'): (4, 4, 32 ** .5), ('right', 'scalene'): (3, 4, 5),
    ('obtuse', 'isosceles'): (6, 3.5, 3.5), ('obtuse', 'scalene'): (5, 2.5, 3.4)}
FOLD = (6, 7, 7)
GRID3 = {'P': [(0, 1), (4, 1), (2, 4)], 'Q': [(6, 1), (9, 1), (6, 4)], 'R': [(1, 6), (3, 6), (6, 8)]}   # grid points, y up
FRAME = 78                                  # side of the frames, in picture units
LEAN = 60


def will_it_close():
    f = Fig(400, 330)
    u = ARC_UNIT
    for (c, b, a), y in zip(ARCS, (170, 285)):
        L, R = (90, y), (90 + c * u, y)
        meet = a + b > c
        if meet:
            t = by_sides(L, c * u, b * u, a * u)[2]
            hl, hr = heading(L, t), heading(R, t)
        for p, r, lo, hi, col in ((L, b, 0, 88, C.teal), (R, a, 92, 180, C.orange)):
            q0, q1 = at(p, lo, r * u), at(p, hi, r * u)
            f.path(f'M{n(q0[0])} {n(q0[1])}A{r * u} {r * u} 0 0 0 {n(q1[0])} {n(q1[1])}', 'none', col, 1.8, '6 5')
        if meet:
            f.line(*L, *t, C.teal, 6).line(*R, *t, C.orange, 6); dot(f, t, 5)
            f.text(118, 105, f'{b} cm', 18, True).text(282, 105, f'{a} cm', 18, True)
        else:
            f.line(L[0], y - 7, L[0] + b * u, y - 7, C.teal, 6).line(R[0], y - 7, R[0] - a * u, y - 7, C.orange, 6)
            f.text(L[0] + b * u / 2, y - 18, f'{b} cm', 18, True).text(R[0] - a * u / 2, y - 18, f'{a} cm', 18, True)
        f.line(*L, *R, C.ink, 5)
        f.text((L[0] + R[0]) / 2, y + 26, f'{c} cm', 18, True)
    f.save('ch12-arcs.svg')

    f = Fig(420, 372)
    X, Y = (118, 218, 330), (138, 244, 350)
    for x, t in zip(X, ('equilateral', 'isosceles', 'scalene')):
        f.text(x, 22, t, 17, True)
    for y, t in zip(Y, ('acute', 'right', 'obtuse')):
        f.text(8, y - 40, t, 17, True, anchor='start')
        f.line(4, y - 104, 416, y - 104, C.light, 1.2)
    for i, x in enumerate(X):
        for j, y in enumerate(Y):
            key = (('acute', 'right', 'obtuse')[j], ('equilateral', 'isosceles', 'scalene')[i])
            if key not in SEVEN:
                f.text(x, y - 38, 'never', 17, color=C.gray); continue
            c, b, a = SEVEN[key]
            s = min(17.5, 92 / c)
            t = by_sides((0, 0), c * s, b * s, a * s)
            lo, hi = min(p[0] for p in t), max(p[0] for p in t)
            t = [(p[0] + x - (lo + hi) / 2, p[1] + y - 10) for p in t]
            f.poly(t, C.peach, C.ink, 2)
            for p, q, v in ((t[0], t[1], c), (t[0], t[2], b), (t[2], t[1], a)):      # equal sides get a mark
                if [a, b, c].count(v) > 1:
                    ticks(f, p, q, 1)
            if key[0] == 'right':
                square_mark(f, t[0], 0, 9)
    f.save('ch12-seven.svg')

    f = Fig(400, 230)
    c, b, a = (v * 27 for v in FOLD)
    t = by_sides((119, 205), c, b, a)
    f.poly([t[0], ((t[0][0] + t[1][0]) / 2, t[0][1]), t[2]], C.peach, 'none', 0)
    wedge(f, t[0], 0, heading(t[0], t[2]), 30, C.white, C.orange, 2.4); wedge(f, t[1], heading(t[1], t[2]), 180, 30, C.white, C.orange, 2.4)
    f.line(200, t[2][1] - 14, 200, 222, C.teal, 2.4, '7 5')
    f.poly(t, 'none', C.ink, 2.6)
    ticks(f, t[0], t[2], 1, 8); ticks(f, t[1], t[2], 1, 8)
    f.text(212, 26, 'fold', 18, True, 'start', C.teal)
    f.save('ch12-fold.svg')

    f = Fig(420, 240)
    s = FRAME
    def frame(x, y, a, fill, brace=False):
        p = [(x, y), (x + s, y), at((x + s, y), a, s), at((x, y), a, s)]
        f.poly(p, fill, C.ink, 4)
        if brace:
            f.line(*p[0], *p[2], C.orange, 4)
        for q in p:
            f.circle(*q, 5, C.white, C.ink, 1.8)
    frame(24, 100, 90, C.mint); frame(138, 100, LEAN, C.mint); frame(268, 100, LEAN - 25, C.mint)
    frame(58, 216, 90, C.white, True)
    t = by_sides((230, 216), 100, 90, 70)
    f.poly(t, C.peach, C.ink, 4)
    for q in t:
        f.circle(*q, 5, C.white, C.ink, 1.8)
    f.save('ch12-wobble.svg')

    f = Fig(420, 370)
    u, X0, Y0 = 40, 30, 350
    P = lambda p: (X0 + u * p[0], Y0 - u * p[1])
    for i in range(10):
        f.line(*P((i, 0)), *P((i, 8.5)), C.light, 1)
    for j in range(9):
        f.line(*P((-.3, j)), *P((9.3, j)), C.light, 1)
    for k, v in GRID3.items():
        q = [P(p) for p in v]
        f.poly(q, C.peach, C.ink, 2.6)
        for p in q:
            dot(f, p, 3.5)
        m = P((4.3, 5.8)) if k == 'R' else (sum(p[0] for p in q) / 3, sum(p[1] for p in q) / 3)
        f.text(m[0], m[1] + 7, k, 19, True)
    f.save('ch12-grid-triangles.svg')

    f = Fig(330, 285)
    A, B, D = (165, 24), (25, 24 + 280 * sin(60)), (305, 24 + 280 * sin(60))
    mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    ab, bd, ad = mid(A, B), mid(B, D), mid(A, D)
    f.poly([A, B, D], C.white, C.ink, 2.4).poly([ab, bd, ad], C.mint, C.ink, 2.4)
    f.text(A[0], 17, 'A', 18, True).text(10, B[1] + 6, 'B', 18, True).text(320, D[1] + 6, 'C', 18, True)
    for (x, y), t in (((165, 118), 'A too long'), ((95, 239), 'B too long'), ((235, 239), 'C too long'), ((165, 188), 'closes')):
        f.text(x, y, t, 17, t == 'closes')
    f.save('ch12-board.svg')


# ---------------------------------------------------------------- Is a Square a Rectangle?
def reg(c, r, k, a0=90):
    """a regular polygon with k sides centered at c"""
    return [at(c, a0 + 360 * i / k, r) for i in range(k)]


FAMILY = {                                  # name: (box center, points of a small example, y up)
    'quadrilateral': ((210, 34), [(0, 0), (30, -4), (24, 20), (6, 24)]),
    'kite': ((98, 132), [(16, 0), (28, 20), (16, 30), (4, 20)]),
    'trapezoid': ((300, 132), [(0, 0), (36, 0), (24, 20), (8, 20)]),
    'parallelogram': ((300, 230), [(0, 0), (28, 0), (38, 20), (10, 20)]),
    'rhombus': ((100, 328), [(0, 0), (25, 0), (40, 20), (15, 20)]),
    'rectangle': ((310, 328), [(0, 0), (36, 0), (36, 20), (0, 20)]),
    'square': ((210, 426), [(0, 0), (24, 0), (24, 24), (0, 24)])}
ARROWS = [('quadrilateral', 'kite'), ('quadrilateral', 'trapezoid'), ('trapezoid', 'parallelogram'), ('kite', 'rhombus'),
          ('parallelogram', 'rhombus'), ('parallelogram', 'rectangle'), ('rhombus', 'square'), ('rectangle', 'square')]
GRID4 = {'E': [(0, 5), (2, 4), (4, 8), (2, 9)], 'F': [(5, 6), (8, 5), (9, 8), (6, 9)],
         'G': [(0, 1), (3, 0), (4, 2), (1, 3)], 'H': [(5, 0), (9, 0), (8, 3), (6, 3)]}      # y up
ELL = [(0, 0), (5, 0), (5, 2), (2, 2), (2, 4), (0, 4)]


def square_rectangle():
    f = Fig(420, 462)
    w, h = 172, 56
    for a, b in ARROWS:
        (x1, y1), (x2, y2) = FAMILY[a][0], FAMILY[b][0]
        s, t = x1 + max(-62, min(62, (x2 - x1) * .3)), x2 + max(-62, min(62, (x1 - x2) * .3))
        f.arrow(s, y1 + h / 2, t, y2 - h / 2 - 1, C.teal, 2)
    for name, (c, p) in FAMILY.items():
        f.rect(c[0] - w / 2, c[1] - h / 2, w, h, C.paper, C.ink, 1.5, r=10)
        lo, hi = min(y for _, y in p), max(y for _, y in p)
        f.poly([(c[0] - w / 2 + 8 + x, c[1] + (lo + hi) / 2 - y) for x, y in p], C.peach, C.ink, 1.8)
        f.text(c[0] + 23, c[1] + 6, name, 17, True)
    f.save('ch12-family.svg')

    f = Fig(420, 270)
    f.rect(6, 6, 408, 258, C.white, C.ink, 1.8, r=12)
    f.text(210, 32, 'parallelograms', 18, True)
    f.path('M145 60A115 88 0 1 0 145 236A115 88 0 1 0 145 60Z', C.peach, C.ink, 1.8, op=.75)
    f.path('M275 60A115 88 0 1 0 275 236A115 88 0 1 0 275 60Z', C.mint, C.ink, 1.8, op=.75)
    f.path('M145 60A115 88 0 1 0 145 236A115 88 0 1 0 145 60Z', 'none', C.ink, 1.8)
    f.text(98, 114, 'rectangles', 17, True).text(322, 114, 'rhombuses', 17, True).text(210, 124, 'squares', 17, True)
    f.poly([(55, 128), (123, 128), (123, 166), (55, 166)], C.white, C.ink, 2)
    f.poly([(194, 142), (226, 142), (226, 174), (194, 174)], C.white, C.ink, 2)
    r = [(285, 170), (325, 170), (325 + 40 * cos(55), 170 - 40 * sin(55)), (285 + 40 * cos(55), 170 - 40 * sin(55))]
    f.poly(r, C.white, C.ink, 2)
    f.save('ch12-venn.svg')

    f = Fig(420, 250)
    for (k, x, y), t in zip(((3, 72, 66), (5, 210, 62), (6, 348, 62)), ('triangle, 3', 'pentagon, 5', 'hexagon, 6')):
        f.poly(reg((x, y), 46, k), C.peach, C.ink, 2.4)
        f.text(x, 128, t, 17, True)
    f.poly(reg((72, 184), 40, 8, 22.5), C.peach, C.ink, 2.4); f.text(72, 244, 'octagon, 8', 17, True)
    f.poly([(172 + 15 * x, 218 - 15 * y) for x, y in ELL], C.white, C.ink, 2.4); f.text(210, 244, 'hexagon, 6', 17, True)
    f.poly([(305, 215), (392, 205), (372, 168), (398, 150), (312, 154)], C.white, C.ink, 2.4); f.text(348, 244, 'pentagon, 5', 17, True)
    f.save('ch12-polygons.svg')

    f = Fig(400, 150)
    f.poly([(70, 25), (150, 25), (150, 105), (70, 105)], C.peach, C.ink, 2.6)
    f.poly(reg((290, 65), 80 / 2 ** .5, 4), C.peach, C.ink, 2.6)
    f.text(110, 140, 'Card 1', 18, True).text(290, 140, 'Card 2', 18, True)
    f.save('ch12-turned.svg')

    f = Fig(420, 400)
    u, X0, Y0 = 40, 30, 380
    P = lambda p: (X0 + u * p[0], Y0 - u * p[1])
    for i in range(10):
        f.line(*P((i, 0)), *P((i, 9)), C.light, 1).line(*P((0, i)), *P((9, i)), C.light, 1)
    for k, v in GRID4.items():
        q = [P(p) for p in v]
        f.poly(q, C.peach, C.ink, 2.6)
        for p in q:
            dot(f, p, 3.5)
        f.text(sum(p[0] for p in q) / 4, sum(p[1] for p in q) / 4 + 7, k, 20, True)
    f.save('ch12-grid-quads.svg')


if __name__ == '__main__':
    turn_around()
    will_it_close()
    square_rectangle()
