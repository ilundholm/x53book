"""Pictures for Chapter 14, Perimeter and Area, sections 4 and 5 and the Boss Level.   python assets/img/figs_ch14b.py

The shapes live in the constants below (in real units, y pointing up), and every picture is drawn from them, so the checks can import this file and measure.
"""
import math
from figkit import Fig, C, n
from figs_ch12a import at, square_mark, dot, ticks, heading
from figs_ch12b import put, gridlines, Plane, cos, sin


def arc(p, q, r, sweep, big=0, start=True):
    return (f'M{n(float(p[0]))} {n(float(p[1]))}' if start else '') + f'A{n(float(r))} {n(float(r))} 0 {big} {sweep} {n(float(q[0]))} {n(float(q[1]))}'


def arrow2(f, p, q, stroke=C.teal, sw=2):
    """a measuring arrow with a head at both ends"""
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    f.arrow(*m, *p, stroke, sw).arrow(*m, *q, stroke, sw)


# ---------------------------------------------------------------- Unrolling a Circle
def circle_wedges(k, r=1.0):
    """k wedges of a circle with radius r, as (tip, corner, corner), going around from the right"""
    a = 360 / k
    return [((0.0, 0.0), (r * cos(i * a), r * sin(i * a)), (r * cos((i + 1) * a), r * sin((i + 1) * a))) for i in range(k)]


def row_wedges(k, r=1.0):
    """the same wedges in a row that starts at (0, 0): tips up and tips down in turn"""
    c, h = 2 * r * sin(180 / k), r * cos(180 / k)
    up = [((i * c + c / 2, h), (i * c, 0.0), (i * c + c, 0.0)) for i in range(k // 2)]
    down = [((i * c + c, 0.0), (i * c + c / 2, h), (i * c + 1.5 * c, h)) for i in range(k // 2)]
    return up, down


def draw_wedge(f, w, c, s, r, fill, below, sw=1.3):
    t, a, b = put(w, c, s)
    f.path(f'M{n(t[0])} {n(t[1])}L{n(a[0])} {n(a[1])}' + arc(a, b, r * s, below, start=False) + 'Z', fill, C.ink, sw)


CUT = 16                                    # wedges in the big picture
RING = 12                                   # wedges in the ring picture
BIG, SMALL, CRUST = 9, 6, 1                 # pizza radii and the width of the crust, in inches
WINDOW = (6, 7)                             # a window 6 feet wide, with straight sides 7 feet tall, and a half circle on top


def unrolling():
    f = Fig(400, 300)                                                          # a hexagon inside and a square outside
    c, r = (200, 150), 122
    f.rect(c[0] - r, c[1] - r, 2 * r, 2 * r, C.white, C.teal, 3)
    f.circle(*c, r, C.peach, C.ink, 2.6)
    H = [at(c, a, r) for a in range(0, 360, 60)]
    f.poly(H, C.white, C.orange, 3)
    for p in H:
        f.line(*c, *p, C.gray, 1.4, '5 4')
    dot(f, c); f.text(c[0] + r / 2, c[1] + 21, 'r', 21, True, italic=True)
    m = at(c, 30, r * cos(30) - 17); f.text(m[0], m[1] + 6, 'r', 21, True, italic=True, color=C.orange)
    f.save('ch14b-hexagon.svg')

    f = Fig(420, 372)                                                          # the circle and its row
    s = 107                                                                    # both drawn at the same scale
    for i, w in enumerate(circle_wedges(CUT)):
        draw_wedge(f, w, (122, 115), s, 1, C.mint if i < CUT // 2 else C.peach, 0)
    p0 = (122, 115); q = at(p0, 0, s)
    f.line(*p0, *q, C.ink, 3.4)
    f.text(330, 74, f'{CUT} wedges,', 19, True).text(330, 98, 'cut and unrolled', 19, True)
    f.path('M262 142C292 148 306 162 306 194', 'none', C.teal, 2.6).poly([(306, 206), (300, 194), (312, 194)], C.teal, C.teal, 1)
    up, down = row_wedges(CUT)
    o, s2 = (34, 334), 107
    for w in up:
        draw_wedge(f, w, o, s2, 1, C.peach, 0)
    for w in down:
        draw_wedge(f, w, o, s2, 1, C.mint, 1)
    L = CUT / 2 * 2 * sin(180 / CUT) * s2
    arrow2(f, (o[0], 348), (o[0] + L, 348)); f.text(o[0] + L / 2, 367, 'half of the circumference', 18, True, color=C.teal)
    h = cos(180 / CUT) * s2
    arrow2(f, (17, o[1] - h), (17, o[1])); f.text(6, o[1] - h / 2 + 5, 'r', 20, True, italic=True, color=C.teal)
    f.save('ch14b-row.svg')

    f = Fig(420, 260)                                                          # the bumps live in a thin ring
    c, r = (124, 130), 116
    ri = r * cos(180 / RING)
    f.circle(*c, r, C.bright, C.ink, 1.6).circle(*c, ri, C.white, C.ink, 1.2, '4 3')
    P = [at(c, i * 360 / RING, r) for i in range(RING)]
    f.poly(P, C.peach, C.ink, 1.8)
    for p in P:
        f.line(*c, *p, C.ink, 1.3)
    f.circle(*c, ri, 'none', C.ink, 1.2, '4 3')
    s3 = 440                                                                   # one bump, magnified
    a = 180 / RING
    o = (338, 60 + s3)
    A, B = at(o, 90 + a * .62, s3), at(o, 90 - a * .62, s3)
    f.add('<clipPath id="z"><circle cx="338" cy="98" r="74"/></clipPath>')
    f.circle(338, 98, 74, C.white, 'none', 0)
    f.add('<g clip-path="url(#z)">')
    f.circle(*o, s3, C.bright, C.ink, 2.4)
    hh = s3 * cos(a)
    f.rect(250, o[1] - hh, 180, 200, C.peach, C.ink, 2.2)
    f.add('</g>')
    f.circle(338, 98, 74, 'none', C.gray, 3)
    f.line(*at(c, 24, r + 4), 265, 100, C.gray, 2, '5 4')
    f.text(338, 200, 'one bump,', 18, True).text(338, 222, 'close up', 18, True)
    f.save('ch14b-ring.svg')

    f = Fig(420, 236)                                                          # squares on the radius
    c, r = (118, 118), 100
    f.rect(c[0] - r, c[1] - r, 2 * r, 2 * r, C.white, C.ink, 1.8, '6 4')
    f.circle(*c, r, C.peach, C.ink, 2.6)
    f.rect(c[0], c[1] - r, r, r, C.teal, C.teal, 2.6, op=.35)
    f.line(c[0] - r, c[1], c[0] + r, c[1], C.ink, 1.6, '6 4').line(c[0], c[1] - r, c[0], c[1] + r, C.ink, 1.6, '6 4')
    f.line(*c, c[0] + r, c[1], C.ink, 3.4)
    f.text(c[0] + r / 2, c[1] + 21, 'r', 21, True, italic=True)
    f.text(240, 60, 'The dark square', 18, True, 'start').text(240, 84, 'is one r-square.', 18, True, 'start')
    f.text(240, 134, '4 are too many.', 18, anchor='start').text(240, 162, 'How many', 18, anchor='start').text(240, 186, 'does it take?', 18, anchor='start')
    f.save('ch14b-r-squares.svg')

    f = Fig(420, 290)                                                          # one 18-inch pizza and two 12-inch pizzas
    s = 11.2
    for x, y, R, t in ((110, 145, BIG, '18 in.'), (326, 74, SMALL, '12 in.'), (326, 216, SMALL, '12 in.')):
        f.circle(x, y, R * s, C.gold, C.ink, 2.2).circle(x, y, (R - CRUST) * s, C.peach, C.ink, 1.4)
        arrow2(f, (x - R * s, y), (x + R * s, y), C.ink, 1.8)
        f.text(x, y - 8, t, 19, True)
    f.save('ch14b-pizzas.svg')

    f = Fig(300, 330)                                                          # a window to read
    s, (w, h) = 24, WINDOW
    x0, y0 = 78, 290
    x1, y1 = x0 + w * s, y0 - h * s
    f.path(f'M{x0} {y0}V{y1}' + arc((x0, y1), (x1, y1), w * s / 2, 1, start=False) + f'V{y0}Z', C.mint, C.ink, 3)
    f.line(x0, y1, x1, y1, C.ink, 1.6, '6 4')
    arrow2(f, (x0, y0 + 14), (x1, y0 + 14)); f.text((x0 + x1) / 2, y0 + 34, f'{w} ft', 20, True, color=C.teal)
    arrow2(f, (x0 - 15, y0), (x0 - 15, y1)); f.text(x0 - 26, (y0 + y1) / 2 + 6, f'{h} ft', 20, True, 'end', C.teal)
    square_mark(f, (x0, y0), 0); square_mark(f, (x1, y0), 90)
    f.save('ch14b-window.svg')

    f = Fig(420, 210)                                                          # one lid or nine, cut from the same square
    for x, k in ((14, 1), (226, 3)):
        f.rect(x, 14, 180, 180, C.light, C.ink, 2.2)
        d = 180 / k
        for i in range(k * k):
            f.circle(x + d * (i % k + .5), 14 + d * (i // k + .5), d / 2, C.white, C.ink, 1.8)
    f.save('ch14b-lids.svg')


# ---------------------------------------------------------------- Squares on a Triangle
A_, B_ = 3, 4                               # the legs in the tray picture
LAWN = (80, 60)                             # yards
STAIRS = (2, 4, 8)                          # zigzag walks with this many turns to the right
ROPE = (3, 4, 5)
GRID = ((-3, -1), (4, 2))                   # the worked distance example
CHAIN = (9, 12, 8)                          # legs 9 and 12, and then a leg of 8 on the long side
TILTED = [(1, 0), (4, 1), (3, 4), (0, 3)]
HALF = (3, 4)                               # legs for the half circles


def tray(a, b, two):
    """the four triangles and the empty squares in a tray that is a + b on each side"""
    T = [[(0, 0), (a, 0), (0, b)], [(b, 0), (b, a), (0, 0)], [(a, b), (0, b), (a, 0)], [(0, a), (0, 0), (b, a)]]
    P = [(0, 0), (a, b), (0, 0), (a, b)] if two else [(0, 0), (a, 0), (b, a), (0, b)]
    tri = [[(x + p[0], y + p[1]) for x, y in t] for t, p in zip(T, P)]
    s = a + b
    gaps = [[(0, b), (a, b), (a, s), (0, s)], [(a, 0), (s, 0), (s, b), (a, b)]] if two else [[(a, 0), (s, a), (b, s), (0, b)]]
    return tri, gaps


def outward(p, q, r):
    """the square on side pq, on the side away from r"""
    dx, dy = q[0] - p[0], q[1] - p[1]
    k = 1 if dx * (r[1] - p[1]) - dy * (r[0] - p[0]) < 0 else -1
    return [p, q, (q[0] - k * dy, q[1] + k * dx), (p[0] - k * dy, p[1] + k * dx)]


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def squares():
    f = Fig(420, 232)                                                          # the two trays
    s = 26
    for x0, two in ((10, False), (228, True)):
        c = (x0, 192)
        tri, gaps = tray(A_, B_, two)
        for g in gaps:
            f.poly(put(g, c, s), '#F3D690', C.ink, 2.4)
        for i, t in enumerate(tri):
            f.poly(put(t, c, s), C.mint if i % 2 else C.peach, C.ink, 2.2)
        f.rect(x0, 192 - 7 * s, 7 * s, 7 * s, 'none', C.ink, 3)
        w = [('a', A_, 0), ('b', B_, A_)]
        for t, L, o in w:
            f.text(x0 + (o + L / 2) * s, 211, t, 19, True, italic=True)
        names = [('a', gaps[0]), ('b', gaps[1])] if two else [('c', gaps[0])]
        for t, g in names:
            m = put([((g[0][0] + g[2][0]) / 2, (g[0][1] + g[2][1]) / 2)], c, s)[0]
            f.add(f'<text x="{n(m[0])}" y="{n(m[1] + 9)}" font-size="26" font-weight="700" font-style="italic" text-anchor="middle" fill="{C.ink}">{t}<tspan font-size="17" dy="-10" font-style="normal">2</tspan></text>')
    f.save('ch14b-trays.svg')

    f = Fig(420, 330)                                                          # three squares on a 3-4-5 triangle
    s = 26; c = (152, 206)
    R, P, Q = (0, 0), (A_, 0), (0, B_)
    for p, q, r, fill, t in ((R, P, Q, C.peach, 'a'), (R, Q, P, C.mint, 'b'), (P, Q, R, '#F3D690', 'c')):
        g = outward(p, q, r)
        f.poly(put(g, c, s), fill, C.ink, 2.2)
        m = put([mid(g[0], g[2])], c, s)[0]
        f.add(f'<text x="{n(m[0])}" y="{n(m[1] + 9)}" font-size="26" font-weight="700" font-style="italic" text-anchor="middle" fill="{C.ink}">{t}<tspan font-size="17" dy="-10" font-style="normal">2</tspan></text>')
    f.poly(put([R, P, Q], c, s), C.white, C.ink, 3); square_mark(f, c, 0, 13)
    f.text(330, 270, 'long side:', 18, True).text(330, 293, 'hypotenuse', 18, True)
    m = put([mid(P, Q)], c, s)[0]
    f.arrow(300, 252, m[0] + 3, m[1] + 6, C.teal, 2.4)
    f.save('ch14b-squares.svg')

    f = Fig(420, 326)                                                          # across the grass
    w, h = LAWN; s = 4.1; c = (52, 284)
    f.rect(c[0], c[1] - h * s, w * s, h * s, C.mint, C.ink, 2.4)
    A, Bq, D = put([(0, 0), (w, h), (w, 0)], c, s)
    f.line(*A, *D, C.ink, 6).line(*D, *Bq, C.ink, 6).line(*A, *Bq, C.orange, 5, '12 8')
    dot(f, A, 7); dot(f, Bq, 7); square_mark(f, D, 90, 15)
    f.text((A[0] + D[0]) / 2, 312, f'{w} yd', 20, True).text(D[0] - 12, (Bq[1] + D[1]) / 2 + 26, f'{h} yd', 20, True, 'end')
    f.text(A[0] - 6, A[1] - 14, 'you', 19, True, 'end').text(Bq[0], Bq[1] - 14, 'class', 19, True, 'end')
    f.save('ch14b-lawn.svg')

    f = Fig(420, 150)                                                          # zigzags across the lawn
    s = 1.52
    for k, m in enumerate(STAIRS):
        c = (8 + 140 * k, 112)
        f.rect(c[0], c[1] - h * s, w * s, h * s, C.mint, C.gray, 1.4)
        f.poly(put(zigzag(m), c, s), 'none', C.ink, 2.6, close=False)
        f.line(*put([(0, 0)], c, s)[0], *put([(w, h)], c, s)[0], C.orange, 2, '6 5')
        f.text(c[0] + w * s / 2, 138, f'{m} steps', 18, True)
    f.save('ch14b-zigzag.svg')

    f = Fig(420, 250)                                                          # a rope with 12 equal spaces
    a, b, _ = ROPE; s = 50; c = (96, 214)
    P = [(0, 0), (b, 0), (0, a)]
    f.poly(put(P, c, s), C.paper, C.orange, 5)
    for p, q, L in ((P[0], P[1], b), (P[1], P[2], 5), (P[2], P[0], a)):
        for i in range(L):
            x = put([(p[0] + (q[0] - p[0]) * i / L, p[1] + (q[1] - p[1]) * i / L)], c, s)[0]
            f.circle(*x, 6.5, C.ink)
    f.text(c[0] + 2 * s, 243, '4 spaces', 19, True).text(c[0] - 14, c[1] - 1.5 * s + 7, '3 spaces', 19, True, 'end').text(c[0] + 2 * s + 24, c[1] - 1.5 * s - 12, '5 spaces', 19, True, 'start')
    f.text(c[0] + 24, c[1] - 18, '?', 24, True, color=C.teal)
    f.save('ch14b-rope.svg')

    f = Fig(420, 250)                                                          # distance on the grid
    pl = Plane(f, -4, -2, 5, 3, 40, 188, 150)
    (x1, y1), (x2, y2) = GRID
    pl.poly([(x1, y1), (x2, y1), (x2, y2)], C.peach, C.ink, 2.4)
    square_mark(f, pl.p(x2, y1), 90, 12)
    f.line(*pl.p(x1, y1), *pl.p(x2, y2), C.orange, 4)
    pl.nums(); pl.dot(x1, y1, 'P', -12, -8); pl.dot(x2, y2, 'Q', 12, -8)
    q = pl.p(.5, y1); f.text(q[0] + 22, q[1] + 23, '7', 21, True, color=C.teal)
    q = pl.p(x2, .5); f.text(q[0] + 15, q[1] - 6, '3', 21, True, color=C.teal)
    f.save('ch14b-distance.svg')

    f = Fig(400, 300)                                                          # two right triangles, one on the other
    a, b, e = CHAIN; s = 17
    P = [(0, 0), (b, 0), (0, a)]
    ux, uy = a / 15, b / 15                                                    # a unit step square to the long side, away from the corner
    W = (b + ux * e, uy * e)
    c = (72, 262)
    f.poly(put(P, c, s), C.peach, C.ink, 2.6).poly(put([P[1], W, P[2]], c, s), C.mint, C.ink, 2.6)
    square_mark(f, c, 0, 14); v = put([P[1]], c, s)[0]; square_mark(f, v, heading(v, put([W], c, s)[0]), 14)
    f.text(c[0] + b / 2 * s, 286, b, 21, True).text(c[0] - 12, c[1] - a / 2 * s + 7, a, 21, True, 'end')
    m = put([mid(P[1], W)], c, s)[0]; f.text(m[0] + 14, m[1] + 12, e, 21, True, 'start')
    m = put([mid(P[1], P[2])], c, s)[0]; f.text(m[0] - 6, m[1] + 24, 'm', 21, True, 'end', C.teal, True)
    m = put([mid(P[2], W)], c, s)[0]; f.text(m[0], m[1] - 10, 'n', 21, True, color=C.teal, italic=True)
    f.save('ch14b-chain.svg')

    f = Fig(360, 250)                                                          # Garfield's trapezoid
    a, b = A_, B_; s = 36; c = (54, 206)
    t1, t2, m3 = garfield(a, b)
    f.poly(put(t1, c, s), C.peach, C.ink, 2.4).poly(put(t2, c, s), C.mint, C.ink, 2.4).poly(put(m3, c, s), '#F3D690', C.ink, 2.4)
    square_mark(f, c, 0, 13); square_mark(f, put([(a + b, 0)], c, s)[0], 90, 13)
    for x, y, t, dx, dy in ((a / 2, 0, 'a', 0, 26), (a + b / 2, 0, 'b', 0, 26), (0, b / 2, 'b', -14, 6), (a + b, a / 2, 'a', 16, 6), (a / 2, b / 2, 'c', 14, -4), (a + b / 2, a / 2, 'c', -12, -6)):
        q = put([(x, y)], c, s)[0]; f.text(q[0] + dx, q[1] + dy, t, 22, True, italic=True)
    f.save('ch14b-garfield.svg')

    f = Fig(420, 250)                                                          # half circles on the sides
    s = 33; c = (150, 178); a, b = HALF
    P = put([(0, 0), (a, 0), (0, b)], c, s)
    f.path(arc(P[0], P[1], a * s / 2, 0) + 'Z', C.peach, C.ink, 2.4)
    f.path(arc(P[0], P[2], b * s / 2, 1) + 'Z', C.mint, C.ink, 2.4)
    f.path(arc(P[2], P[1], 5 * s / 2, 1) + 'Z', '#F3D690', C.ink, 2.4)
    f.poly(P, C.white, C.ink, 3); square_mark(f, P[0], 0, 13)
    f.text(P[0][0] + a * s / 2, P[0][1] + 30, 'S', 21, True).text(P[0][0] - 30, P[0][1] - b * s / 2 + 7, 'M', 21, True)
    m = mid(P[1], P[2]); f.text(m[0] + 34, m[1] - 20, 'L', 21, True)
    f.save('ch14b-halves.svg')


def garfield(a, b):
    P, L, Q, S, R = (0, 0), (0, b), (a, 0), (a + b, 0), (a + b, a)
    return [P, Q, L], [Q, S, R], [L, Q, R]


def zigzag(m, w=None, h=None):
    """a walk across the lawn with m steps right and m steps up"""
    w, h = w or LAWN[0], h or LAWN[1]
    out = [(0, 0)]
    for i in range(m):
        out += [((i + 1) * w / m, i * h / m), ((i + 1) * w / m, (i + 1) * h / m)]
    return out


# ---------------------------------------------------------------- the Boss Level: moons
MOON = (8, 6)                               # legs along the x-axis and the y-axis; the right angle is at the origin
RECT = (15, 8)                              # the rectangle with four moons
FIELD = (80, 50)                            # meters, with a half circle on each 50-meter end
TRAP = [(0, 0), (10, 0), (7, 4), (0, 4)]


def moon_on(p, q, k):
    """svg path (screen points) of the moon on side pq of a shape whose corners lie on a circle with center k. p to q goes around clockwise on the screen."""
    return arc(p, q, math.dist(p, q) / 2, 1) + arc(q, p, math.dist(p, k), 0, start=False) + 'Z'


def boss():
    a, b = MOON; c0 = math.hypot(a, b)
    f = Fig(420, 230)                                                          # the triangle and its moons, standing on the long side
    s = 28; k = (210, 214)                                                     # k is the middle of the long side
    x = c0 / 2 - b * b / c0; y = a * b / c0                                    # the corner; b = 6 is the leg on the right
    L, Rr, K_ = put([(-c0 / 2, 0), (c0 / 2, 0), (x, y)], k, s)
    f.path(arc(L, Rr, c0 / 2 * s, 1) + 'Z', C.white, C.gray, 1.6, '6 5')
    f.path(moon_on(L, K_, k), C.gold, C.ink, 2.4).path(moon_on(K_, Rr, k), C.gold, C.ink, 2.4)
    f.poly([L, Rr, K_], C.mint, C.ink, 2.6); square_mark(f, K_, heading(K_, L), 14)
    m = mid(L, K_); f.text(m[0] + 12, m[1] + 22, a, 22, True); m = mid(K_, Rr); f.text(m[0] - 14, m[1] + 16, b, 22, True)
    f.save('ch14b-moons.svg')

    f = Fig(420, 210)                                                          # what minus what
    s = 12.6
    for x0, big in ((118, False), (322, True)):
        k = (x0, 136)
        L, Rr, K_ = put([(-c0 / 2, 0), (c0 / 2, 0), (x, y)], k, s)
        if big:
            f.path(arc(L, Rr, c0 / 2 * s, 1) + 'Z', '#F3D690', C.ink, 2.4)
        else:
            f.path(arc(L, K_, a / 2 * s, 1) + 'Z', C.peach, C.ink, 2.4).path(arc(K_, Rr, b / 2 * s, 1) + 'Z', C.peach, C.ink, 2.4)
        f.poly([L, Rr, K_], C.mint if not big else 'none', C.ink, 2 if not big else 1.2, None if not big else '5 4')
    f.text(222, 122, '\u2212', 34, True)
    f.text(118, 166, 'triangle and two', 17, True).text(118, 187, 'half circles', 17, True).text(322, 166, 'big half', 17, True).text(322, 187, 'circle', 17, True)
    f.save('ch14b-moon-parts.svg')

    f = Fig(420, 360)                                                          # on the map
    pl = Plane(f, -4, -5, 9, 7, 27, 128, 212, numbers=2, size=15)
    O, X_, Y_ = pl.p(0, 0), pl.p(a, 0), pl.p(0, b); k = pl.p(a / 2, b / 2)
    f.path(moon_on(O, Y_, k), C.gold, C.ink, 2.2, op=.8).path(moon_on(X_, O, k), C.gold, C.ink, 2.2, op=.8)
    f.poly([O, X_, Y_], C.mint, C.ink, 2.4, op=.75)
    f.line(*O, *k, C.orange, 3); pl.nums(); pl.dot(a / 2, b / 2, '(4, 3)', 14, -10, anchor='start')
    pl.dot(a, 0); pl.dot(0, b); pl.dot(0, 0)
    f.save('ch14b-moon-map.svg')

    f = Fig(420, 330)                                                          # four moons on a rectangle
    w, h = RECT; s = 13.6; k = (210, 165)
    P = put([(-w / 2, -h / 2), (-w / 2, h / 2), (w / 2, h / 2), (w / 2, -h / 2)], k, s)
    f.circle(*k, math.hypot(w, h) / 2 * s, C.white, C.gray, 1.4, '5 4')
    for i in range(4):
        f.path(moon_on(P[i], P[(i + 1) % 4], k), C.gold, C.ink, 2.4)
    f.poly(P, C.mint, C.ink, 2.6)
    f.save('ch14b-four-moons.svg')

    f = Fig(420, 220)                                                          # field with half circles on the ends
    w, h = FIELD; s = 2.6; x0, y0 = 106, 28
    f.path(f'M{x0} {y0}H{x0 + w * s}' + arc((0, 0), (x0 + w * s, y0 + h * s), h * s / 2, 1, start=False) + f'H{x0}' + arc((0, 0), (x0, y0), h * s / 2, 1, start=False) + 'Z', C.mint, C.ink, 2.6)
    f.line(x0, y0, x0, y0 + h * s, C.ink, 1.6, '6 4').line(x0 + w * s, y0, x0 + w * s, y0 + h * s, C.ink, 1.6, '6 4')
    arrow2(f, (x0, y0 + h * s + 16), (x0 + w * s, y0 + h * s + 16)); f.text(x0 + w * s / 2, y0 + h * s + 40, f'{w} m', 20, True, color=C.teal)
    arrow2(f, (x0 + 18, y0), (x0 + 18, y0 + h * s)); f.text(x0 + 30, y0 + h * s / 2 + 7, f'{h} m', 20, True, 'start', C.teal)
    f.save('ch14b-field.svg')

    f = Fig(300, 300)                                                          # a ring-shaped path and the longest straight board
    s = 21; Ro, half = 13 / 2, 5; ri = math.sqrt(Ro ** 2 - half ** 2)
    f.circle(150, 146, Ro * s, C.peach, C.ink, 2.4).circle(150, 146, ri * s, C.mint, C.ink, 2.4)
    yb = 146 - ri * s
    f.line(150 - half * s, yb, 150 + half * s, yb, C.ink, 5)
    f.text(150, yb - 9, '10 m', 20, True).text(150, 153, 'water', 19, True)
    f.save('ch14b-ring-path.svg')


if __name__ == '__main__':
    unrolling()
    squares()
    boss()
