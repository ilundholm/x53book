"""Pictures for Chapter 12, Shapes, sections 4 to 6 and the Boss Level.   python assets/img/figs_ch12b.py

The shapes live in the constants below (y pointing up), and every picture is drawn from them, so the checks can import this file and measure.
"""
import math
from figkit import Fig, C, n
from figs_ch12a import GOLD as GOLD_, at, wedge, ticks, square_mark, dot, reg, heading

cos, sin = (lambda a: math.cos(math.radians(a))), (lambda a: math.sin(math.radians(a)))
turn = lambda p, a: (p[0] * cos(a) - p[1] * sin(a), p[0] * sin(a) + p[1] * cos(a))        # turn a point about (0, 0)
flip = lambda p, a: (p[0] * cos(2 * a) + p[1] * sin(2 * a), p[0] * sin(2 * a) - p[1] * cos(2 * a))   # flip it across the line at angle a


def put(pts, c, s=1):
    """math points (y up) to screen points, with (0, 0) at c and s pixels per unit"""
    return [(c[0] + s * x, c[1] - s * y) for x, y in pts]


def fold_line(f, c, a, r, sw=2.4):
    f.line(*at(c, a, r), *at(c, a + 180, r), C.teal, sw, '7 5')


def pin(f, c, r=6):
    f.circle(*c, r, C.white, C.teal, 2.4).circle(*c, 1.8, C.teal, C.teal, 1)


# ---------------------------------------------------------------- Fold and Match
MIRROR = 65                                 # the slanted fold line
FISH = [(-1.0, 1.6), (-3.2, 2.0), (-4.2, .4), (-3.0, -1.4), (-2.0, -.2)]       # left of the line
LEAN = [(-2.75, -1.5), (1.25, -1.5), (2.75, 1.5), (-1.25, 1.5)]                # a leaning parallelogram, centered
FLAG = [(0, 0), (0, 4), (3, 4), (3, 2), (1, 2), (1, 0)]                        # not symmetric at all
BLADE = [(0, 0), (0, 3), (1.6, 1.5), (.9, .52)]
LOGOS = {
    'A': [[turn(p, -25) for p in [(0, 3), (2.4, .2), (1, .2), (1.5, -2.6), (0, -1.6), (-1.5, -2.6), (-1, .2), (-2.4, .2)]]],
    'B': [[turn(p, a) for p in BLADE] for a in (0, 120, 240)],
    'C': [[(-3, -2), (0, -.8), (3, -2), (3, 2), (0, .8), (-3, 2)]],
    'D': [[(-2.6, 2.4), (1.4, 2.4), (.5, .5), (2.6, -2.4), (-1.4, -2.4), (-.5, -.5)]]}
SHADED = {(0, 0), (1, 1), (2, 1), (4, 3), (2, 2)}                              # (column, row) in a 5 by 5 grid
MILO = [(-3, 0), (-1, 0), (-1, 1), (-2, 1), (-2, 3), (-3, 3)]                  # his left half; the right half is the same thing slid over 3
MOVE_A, MOVE_B = (-5, -4), (5, -1)                                             # which move? A is FLAG here; B is FLAG after a quarter turn left


def gridlines(f, x0, y0, cols, rows, u):
    for i in range(cols + 1):
        f.line(x0 + i * u, y0, x0 + i * u, y0 + rows * u, C.light, 1)
    for j in range(rows + 1):
        f.line(x0, y0 + j * u, x0 + cols * u, y0 + j * u, C.light, 1)


def fold_and_match():
    f = Fig(400, 270)                                                          # partners across a slanted line
    c, s = (205, 140), 34
    A = put(FISH, c, s); B = put([flip(p, MIRROR) for p in FISH], c, s)
    f.poly(A, C.peach, C.ink, 2.4).poly(B, C.white, C.ink, 2.4)
    fold_line(f, c, MIRROR, 138, 3)
    for k, name in ((2, 'P'), (0, 'Q')):
        p, q = A[k], B[k]
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        f.line(*p, *q, C.orange, 2.4)
        square_mark(f, m, MIRROR, 11)
        ticks(f, p, m, 1 if k == 2 else 2, 8); ticks(f, m, q, 1 if k == 2 else 2, 8)
        dot(f, p, 5); dot(f, q, 5)
        f.text(p[0] - 13, p[1] + (-6 if k == 2 else -10), name, 20, True).text(q[0] + (24 if k == 0 else 15), q[1] + (6 if k == 0 else 18), name + '\u2032', 20, True)
    f.save('ch12b-partners.svg')

    f = Fig(420, 330)                                                          # the leaning parallelogram: two folds and a turn
    s = 34
    for (x, y), a, t in (((110, 85), 90, 'fold down the middle'), ((310, 85), heading((0, 0), (LEAN[2][0], -LEAN[2][1])), 'fold corner to corner')):
        f.poly(put(LEAN, (x, y), s), C.peach, C.ink, 2.4)
        f.poly(put([flip(p, a) for p in LEAN], (x, y), s), 'none', C.orange, 2.2, '4 4')
        fold_line(f, (x, y), a, 72 if a == 90 else 112, 2.6)
        f.text(x, 176, t, 17, True)
    f.poly(put(LEAN, (210, 245), s), C.mint, C.ink, 2.4)
    pin(f, (210, 245), 8)
    for a in (15, 195):
        c, r = (210, 245), 34
        p, q = at(c, a, r), at(c, a + 140, r)
        f.path(f'M{n(p[0])} {n(p[1])}A{r} {r} 0 0 0 {n(q[0])} {n(q[1])}', 'none', C.teal, 2.6)
        f.poly([at(q, a + 233, 9), at(c, a + 140, r - 7), at(c, a + 140, r + 7)], C.teal, C.teal, 1)
    f.text(210, 322, 'half turn around the pin', 17, True)
    f.save('ch12b-parallelogram.svg')

    f = Fig(420, 380)                                                          # regular polygons and their fold lines
    for k, (x, y) in zip((3, 4, 5, 6), ((108, 100), (312, 100), (108, 286), (312, 286))):
        c = (x, y + (12 if k == 3 else 0))
        f.poly(reg(c, 66, k, 45 if k == 4 else 90), C.peach, C.ink, 2.4)
        a0 = 45 if k == 4 else 90
        for i in range(k):
            fold_line(f, c, a0 + 180 * i / k, 78, 2)
        f.text(x, y + 88 + (4 if k > 4 else 0), f'{k} fold lines', 17, True)
    f.save('ch12b-regular.svg')

    f = Fig(400, 330)                                                          # flip, then flip again
    c, s = (200, 158), 26
    F1 = [(x - 4, y + 1) for x, y in FLAG]
    F2 = [flip(p, 90) for p in F1]; F3 = [flip(p, 0) for p in F2]
    for F, col, t in ((F1, C.peach, '1'), (F2, C.white, '2'), (F3, C.peach, '3')):
        f.poly(put(F, c, s), col, C.ink, 2.4)
        g = put([F[0], F[2]], c, s)
        q = put([((F[1][0] + F[4][0]) / 2, (F[2][1] + F[3][1]) / 2)], c, s)[0]
        f.text(q[0], q[1] + 7, t, 20, True)
    fold_line(f, c, 90, 150); fold_line(f, c, 0, 180); pin(f, c, 8)
    p = put([(-2.6, 5.4), (2.6, 5.4)], c, s)
    f.arc_arrow(158, 242, 24, 8, None, C.orange, 2.4)
    f.path('M330 128Q352 158 332 188', 'none', C.orange, 2.4).poly([(330, 192), (331, 181), (341, 186)], C.orange, C.orange, 1)
    f.text(200, 325, 'From 1 straight to 3 is a half turn', 17, True)
    f.save('ch12b-two-flips.svg')

    f = Fig(420, 372)                                                          # slide, turn, flip
    u, X0, Y0 = 30, 0, 330
    gridlines(f, 0, 0, 14, 11, u)
    P = lambda F: [(X0 + u * x, Y0 - u * y) for x, y in F]
    base = [(x + 1, y + 6) for x, y in FLAG]
    slide = [(x + 9, y - 1) for x, y in base]
    flp = [(10 - (x - 1) - 1, y) for x, y in [(p[0], p[1]) for p in base]]     # across the line x = 5
    trn = [(5 - y, x) for x, y in FLAG]                                        # a quarter turn left
    f.poly(P(base), C.orange, C.ink, 2.4)
    for F, t, (tx, ty) in ((slide, 'slide', (11.4, 4.1)), (flp, 'flip', (8.4, 5.1)), (trn, 'turn', (3.2, 3.4))):
        f.poly(P(F), C.peach, C.ink, 2.4)
        x, y = P([(tx, ty)])[0]
        f.rect(x - 24, y - 16, 48, 22, C.white, 'none', 0).text(x, y, t, 18, True)
    x, y = P([(2.6, 5.1)])[0]; f.rect(x - 24, y - 16, 48, 22, C.white, 'none', 0).text(x, y, 'start', 18, True)
    f.line(5 * u, 0.4 * u, 5 * u, 5.4 * u, C.teal, 2.6, '7 5')
    f.text(210, 358, 'Four congruent flags', 17, True)
    f.save('ch12b-moves.svg')

    f = Fig(420, 380)                                                          # Practice: four invented logos
    for (k, polys), (x, y) in zip(LOGOS.items(), ((108, 88), (312, 92), (108, 272), (312, 272))):
        for p in polys:
            f.poly(put(p, (x, y), 25 if k != 'B' else 26), C.peach, C.ink if k != 'B' else C.ink, 2.4)
        f.text(x - 86, y - 58, k, 20, True)
    f.save('ch12b-logos.svg')

    f = Fig(300, 210)                                                          # Milo's logo: he slid it
    u, c = 30, (150, 180)
    gridlines(f, 60, 60, 6, 4, u)
    f.poly(put(MILO, c, u), C.orange, C.ink, 2.4).poly(put([(x + 3, y) for x, y in MILO], c, u), C.peach, C.ink, 2.4)
    f.line(150, 40, 150, 200, C.teal, 2.8, '7 5')
    f.text(90, 45, 'given', 17, True).text(212, 45, 'Milo\u2019s half', 17, True)
    f.save('ch12b-milo.svg')

    f = Fig(400, 210)                                                          # Rosa's rectangle, folded corner to corner
    w, h, s = 6, 3.6, 30
    R = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    a = heading((0, 0), (w, -h))
    c = (200, 104)
    f.poly(put(R, c, s), C.paper, C.ink, 2.4)
    f.poly(put([R[0], R[2], flip(R[3], a)], c, s), C.peach, C.orange, 2.4)
    f.poly(put([R[0], R[1], R[2]], c, s), 'none', C.ink, 2.4)
    fold_line(f, c, a, 128, 2.8)
    f.save('ch12b-rosa.svg')

    f = Fig(300, 290)                                                          # Practice: shade the fewest squares
    f.grid(35, 25, 5, 5, 46, C.peach, SHADED, stroke=C.gray, sw=1)
    f.line(150, 6, 150, 274, C.teal, 2.8, '7 5').line(14, 140, 286, 140, C.teal, 2.8, '7 5')
    f.save('ch12b-shade.svg')

    f = Fig(420, 250)                                                          # Check Yourself: which move?
    u = 30; c = (210, 150)
    gridlines(f, 0, 0, 14, 8, u)
    A = [(x - 6, y - 2) for x, y in FLAG]; B = [(5.0 + turn(p, 90)[0], turn(p, 90)[1]) for p in FLAG]
    for F, t in ((A, 'A'), (B, 'B')):
        q = put(F, c, u); f.poly(q, C.peach, C.ink, 2.4)
        m = ((q[1][0] + q[4][0]) / 2, (q[1][1] + q[4][1]) / 2)
        f.text(m[0], m[1] + 7, t, 20, True)
    f.save('ch12b-which-move.svg')


# ---------------------------------------------------------------- Treasure Map
class Plane:
    """a coordinate plane from (x0, y0) to (x1, y1); p(x, y) is a screen point"""

    def __init__(self, f, x0, y0, x1, y1, u, ox, oy, numbers=1, size=16):
        self.f, self.u, self.ox, self.oy = f, u, ox, oy
        for i in range(x0, x1 + 1):
            f.line(*self.p(i, y0), *self.p(i, y1), C.light, 1.1)
        for j in range(y0, y1 + 1):
            f.line(*self.p(x0, j), *self.p(x1, j), C.light, 1.1)
        (a, b), (c, d) = self.p(x0, 0), self.p(x1, 0)
        f.line(a - (8 if x0 else 0), b, c + 12, d, sw=2).poly([(c + 16, d), (c + 7, d - 4), (c + 7, d + 4)], C.ink, C.ink, 1)
        (a, b), (c, d) = self.p(0, y0), self.p(0, y1)
        f.line(a, b + (8 if y0 else 0), c, d - 12, sw=2).poly([(c, d - 16), (c - 4, d - 7), (c + 4, d - 7)], C.ink, C.ink, 1)
        q = self.p(x1, 0); f.text(q[0] + 8, q[1] - 9, 'x', size + 2, True, italic=True)
        q = self.p(0, y1); f.text(q[0] + 14, q[1] - 6, 'y', size + 2, True, italic=True)
        self.rng, self.numbers, self.size = (x0, x1, y0, y1), numbers, size

    def nums(self, ys=True):
        """the numbers on the axes, drawn last, with a white edge so that nothing runs through them"""
        x0, x1, y0, y1 = self.rng
        spots = [(i, *self.p(i, 0), 0, self.size + 2, 'middle') for i in range(x0, x1 + 1)] + [(j, *self.p(0, j), -7, self.size * .35, 'end') for j in range(y0, y1 + 1) if ys]
        for v, x, y, dx, dy, anchor in spots:
            if v and v % self.numbers == 0:
                self.f.add(f'<text x="{n(x + dx)}" y="{n(y + dy)}" font-size="{self.size}" text-anchor="{anchor}" fill="{C.ink}" stroke="#fff" stroke-width="3.5" paint-order="stroke">{str(v).replace("-", chr(0x2212))}</text>')

    def p(self, x, y):
        return (self.ox + self.u * x, self.oy - self.u * y)

    def poly(self, pts, *a, **k):
        self.f.poly([self.p(*q) for q in pts], *a, **k)

    def dot(self, x, y, label=None, dx=0, dy=-10, size=17, anchor='middle'):
        q = self.p(x, y); dot(self.f, q, 5)
        if label:
            self.f.text(q[0] + dx, q[1] + dy, label, size, True, anchor)


POINTS = {'P': (3, 2), 'Q': (-4, 3), 'R': (-2, -3), 'S': (4, -2)}
TRADE = (5, 2)
SIGNS = (4, 3)
STEPS = (-3, 4, 2)                          # from (-3, 2) to (4, 2)
BOX = [(1, 1), (7, 2), (3, 5)]
KITE = [(-4, 1), (-1, 4), (2, 1), (-1, -4)]
QUAD = [(0, 2), (3, 0), (6, 3), (2, 5)]
pair = lambda p: f'({p[0]}, {p[1]})'.replace('-', '\u2212')


def treasure_map():
    f = Fig(420, 420)
    g = Plane(f, -5, -5, 5, 5, 36, 206, 216)
    for t, x, y in (('I', 4.5, 4.4), ('II', -4.5, 4.4), ('III', -4.5, -4.6), ('IV', 4.5, -4.6)):
        q = g.p(x, y); f.text(q[0], q[1], t, 22, True, color=C.orange)
    a, b, c = g.p(0, 0), g.p(3, 0), g.p(3, 2)
    f.line(*a, *b, C.teal, 5).arrow(*b, c[0], c[1] + 5, C.teal, 5)
    for k, v in POINTS.items():
        g.dot(*v, f'{k} {pair(v)}', 6 if v[0] > 0 else 4, -11)
    g.nums()
    f.save('ch12b-plane.svg')

    f = Fig(400, 350)
    g = Plane(f, 0, 0, 7, 6, 48, 38, 312, 1, 17)
    f.line(*g.p(0, 0), *g.p(6.2, 6.2), C.gray, 2.2, '7 5')
    for (x, y), col in ((TRADE, C.orange), (TRADE[::-1], C.teal)):
        if x > y:
            f.line(*g.p(0, 0), *g.p(x, 0), col, 5).line(*g.p(x, 0), *g.p(x, y), col, 5)
        else:
            f.line(*g.p(0, 0), *g.p(0, y), col, 5).line(*g.p(0, y), *g.p(x, y), col, 5)
        g.dot(x, y, pair((x, y)), 32, -8, 19)
    f.line(*g.p(*TRADE), *g.p(*TRADE[::-1]), C.gray, 1.6)
    m = (sum(TRADE) / 2, ) * 2
    square_mark(f, g.p(*m), 45, 11)
    g.nums()
    f.save('ch12b-trade.svg')

    f = Fig(420, 330)
    g = Plane(f, -5, -4, 5, 4, 36, 206, 168)
    a, b = SIGNS
    g.poly([(a, b), (-a, b), (-a, -b), (a, -b)], 'none', C.orange, 2.4, '6 5')
    for x, y in ((a, b), (-a, b), (-a, -b), (a, -b)):
        g.dot(x, y, pair((x, y)), 0, -11 if y > 0 else 24, 18)
    g.nums()
    f.save('ch12b-signs.svg')

    f = Fig(420, 190)
    x0, x1, y = STEPS
    g = Plane(f, -5, -1, 5, 3, 36, 206, 136)
    for k, i in enumerate(range(x0, x1)):
        a, b = g.p(i, y), g.p(i + 1, y)
        f.arc_arrow(a[0], b[0], a[1] - 5, 9, None, C.teal, 1.8).text((a[0] + b[0]) / 2, a[1] - 20, k + 1, 17, True, color=C.teal)
    f.line(*g.p(x0, y), *g.p(x1, y), C.orange, 5)
    g.dot(x0, y, pair((x0, y)), -6, 23, 17); g.dot(x1, y, pair((x1, y)), 4, 23, 17)
    g.nums(ys=False)
    f.save('ch12b-steps.svg')

    f = Fig(410, 325)
    g = Plane(f, 0, 0, 8, 6, 44, 34, 295, 1, 17)
    x0, x1, y0, y1 = min(p[0] for p in BOX), max(p[0] for p in BOX), min(p[1] for p in BOX), max(p[1] for p in BOX)
    g.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], C.white, C.teal, 2.6, '7 5')
    g.poly(BOX, C.peach, C.ink, 2.6)
    for t, x, y in (('1', 5.9, 1.12), ('2', 5.75, 4), ('3', 1.6, 3.9)):
        q = g.p(x, y); f.text(q[0], q[1] + (0 if t == '1' else 6), t, 20, True, color=C.teal)
    for p, (dx, dy) in zip(BOX, ((-4, 24), (32, 6), (0, -10))):
        g.dot(*p, pair(p), dx, dy)
    g.nums()
    f.save('ch12b-box.svg')

    f = Fig(400, 420)
    g = Plane(f, -5, -5, 4, 5, 38, 212, 214)
    g.poly(KITE, C.peach, 'none', 0, op=.75); g.poly(KITE, 'none', C.ink, 2.6)
    for p, k, d in zip(KITE, 'ABCD', ((-14, 6), (0, -10), (14, 6), (-14, 10))):
        g.dot(*p, k, *d, 19)
    g.nums()
    f.save('ch12b-kite.svg')

    f = Fig(360, 325)
    g = Plane(f, 0, 0, 7, 6, 44, 34, 295, 1, 17)
    g.poly(QUAD, C.peach, C.ink, 2.6)
    for p in QUAD:
        g.dot(*p)
    g.nums()
    f.save('ch12b-quad.svg')


# ---------------------------------------------------------------- Take It Apart
R2 = math.sqrt(2)
TANGRAM = {                                 # the square, 4 by 4 (y up). Small triangle legs are R2 in these units.
    'A': [(0, 4), (4, 4), (2, 2)], 'B': [(0, 4), (0, 0), (2, 2)], 'C': [(4, 0), (4, 2), (2, 0)], 'D': [(4, 4), (4, 2), (3, 3)],
    'E': [(3, 3), (4, 2), (3, 1), (2, 2)], 'F': [(2, 2), (3, 1), (1, 1)], 'G': [(0, 0), (2, 0), (3, 1), (1, 1)]}
TAN_FILL = {'A': C.peach, 'B': C.peach, 'C': GOLD_, 'D': C.mint, 'F': C.mint, 'E': C.white, 'G': '#A9CDD1'}
HALF = [(0, 0), (4, 0), (0, 4)]             # half of the square (its legs are 4)
CHUNKS = {'square': [HALF, [(4, 4), (0, 4), (4, 0)]], 'triangle': [HALF, [(0, 0), (-4, 0), (0, 4)]], 'parallelogram': [HALF, [(0, 0), (0, 4), (-4, 4)]]}
CUBE = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
SLICES = {                                  # corners of each slice, in order
    'square': [(0, 0, .55), (1, 0, .55), (1, 1, .55), (0, 1, .55)], 'rectangle': [(1, 0, 0), (1, 0, 1), (0, 1, 1), (0, 1, 0)],
    'triangle': [(.6, 0, 1), (0, .6, 1), (0, 0, .4)], 'hexagon': [(.5, 0, 0), (1, 0, .5), (1, .5, 1), (.5, 1, 1), (0, 1, .5), (0, .5, 0)]}
STACK = [[3, 2, 1], [1, 1, 0]]              # heights: back row, then front row, left to right
HEXR = reg((0, 0), 1, 6, 0)
ELL3 = [(0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2)]


def look(p, a=28, e=24):
    """a straight-on (orthographic) view of a point in space, from the front left and above; z is up"""
    x, y, z = p
    u, v = x * cos(a) - y * sin(a), x * sin(a) + y * cos(a)          # turn around the upright axis
    return (u, z * cos(e) + v * sin(e))


def take_it_apart():
    f = Fig(400, 400)
    for k, q in TANGRAM.items():
        f.poly(put(q, (24, 376), 88), TAN_FILL[k], C.ink, 2.6)
        m = (sum(x for x, _ in q) / len(q), sum(y for _, y in q) / len(q))
        (x, y), = put([m], (24, 376), 88)
        f.text(x, y + 8, k, 24, True)
    f.save('ch12b-tangram.svg')

    f = Fig(420, 300)
    s = 25
    for name, c in (('square', (24, 124)), ('triangle', (300, 124)), ('parallelogram', (212, 264))):
        for h, col in zip(CHUNKS[name], (C.peach, C.mint)):
            f.poly(put(h, c, s), col, C.ink, 2.6)
    f.text(74, 148, 'square', 18, True).text(300, 148, 'triangle', 18, True).text(212, 290, 'parallelogram', 18, True)
    f.save('ch12b-chunks.svg')

    f = Fig(420, 260)
    s = 42
    tri = [(-R2, 0), (R2, 0), (0, R2)]
    f.poly(put(tri, (90, 92), s), C.gold, C.ink, 2.4); fold_line(f, (90, 62), 90, 48)
    f.poly(put(reg((0, 0), R2, 4), (90, 190), s * .75), C.peach, C.ink, 2.4)
    for a in (0, 45, 90, 135):
        fold_line(f, (90, 190), a, 56, 1.9)
    par = [(-1.5, -.5), (.5, -.5), (1.5, .5), (-.5, .5)]
    f.poly(put(par, (300, 62), 52), '#A9CDD1', C.ink, 2.4)
    f.poly(put([(-x, y) for x, y in par], (300, 172), 52), C.white, C.ink, 2.4)
    f.text(300, 112, 'front', 18, True).text(300, 222, 'back', 18, True)
    f.save('ch12b-sides.svg')

    f = Fig(420, 420)
    s = 108
    for (name, q), (cx, cy) in zip(SLICES.items(), ((108, 104), (314, 104), (108, 304), (314, 304))):
        o = look((.5, .5, .5))
        P = lambda v: (cx + s * (look(v)[0] - o[0]), cy - s * (look(v)[1] - o[1]))
        hid = (1, 1, 0)                                          # the one corner you can't see from here
        far = [(a, b) for a in CUBE for b in CUBE if a < b and sum(i != j for i, j in zip(a, b)) == 1]
        for a, b in far:
            back = hid in (a, b)
            if back:
                f.line(*P(a), *P(b), C.gray, 1.5, '4 5')
        f.poly([P(v) for v in q], C.bright, C.orange, 2.4, op=.8)
        for a, b in far:
            if hid not in (a, b):
                f.line(*P(a), *P(b), C.ink, 2.2)
        f.text(cx, cy + 96, name, 18, True)
    f.save('ch12b-slices.svg')

    f = Fig(420, 160)
    s = 58
    for i, c in enumerate(((72, 70), (210, 70), (348, 70))):
        f.poly(put(HEXR, c, s), C.peach if i == 0 else C.mint if i == 1 else GOLD_, C.ink, 2.6)
        o = put([(0, 0)], c, s)[0]
        for j in ((0, 1, 2, 3, 4, 5), (0, 3), (0, 2, 4))[i]:
            f.line(*o, *put([HEXR[j]], c, s)[0], C.ink, 2.2)
        f.text(c[0], 148, ('6 triangles', '2 trapezoids', '3 rhombuses')[i], 17, True)
    f.save('ch12b-hexagons.svg')

    f = Fig(360, 300)                                            # a stack of cubes, seen from the front left
    s = 62
    Q = lambda x, y, z: (52 + s * look((x, y, z), 30, 30)[0] + 30, 262 - s * look((x, y, z), 30, 30)[1])
    for row, hs in enumerate(STACK):
        y = 1 - row                                              # back row first
        for x in (2, 1, 0):
            for z in range(hs[x]):
                f.poly([Q(x, y, z + 1), Q(x + 1, y, z + 1), Q(x + 1, y + 1, z + 1), Q(x, y + 1, z + 1)], C.white, C.ink, 2)
                f.poly([Q(x, y, z), Q(x + 1, y, z), Q(x + 1, y, z + 1), Q(x, y, z + 1)], C.peach, C.ink, 2)
                f.poly([Q(x, y, z), Q(x, y + 1, z), Q(x, y + 1, z + 1), Q(x, y, z + 1)], C.mint, C.ink, 2)
    f.save('ch12b-stack.svg')

    f = Fig(300, 260)
    f.poly(put(ELL3, (50, 235), 105), C.white, C.ink, 2.8)
    f.save('ch12b-ell.svg')

    f = Fig(300, 260)
    f.poly(put(ELL3, (50, 235), 105), C.white, C.ink, 2.8)
    for k, q in enumerate(ELL_CUT):
        f.poly(put(q, (50, 235), 105), (C.peach, C.mint, GOLD_, C.white)[k], C.ink, 2.4)
    f.save('ch12b-ell-cut.svg')


ELL_CUT = [[(x / 2 + .5, y / 2 + .5) for x, y in ELL3], [(x / 2, y / 2) for x, y in ELL3], [(2 - x / 2, y / 2) for x, y in ELL3], [(x / 2, 2 - y / 2) for x, y in ELL3]]


# ---------------------------------------------------------------- Boss Level: One Snip
def unfold(n, a, r=1.0):
    """n fold lines through a point. The cut meets one fold at distance r and angle a. Returns the opened shape and the two distances."""
    w = 180 / n
    b = 180 - w - a
    q = r * sin(a) / sin(b)                 # the angle across from the other distance
    pts = [((r if i % 2 == 0 else q) * cos(90 + w * i), (r if i % 2 == 0 else q) * sin(90 + w * i)) for i in range(2 * n)]
    return pts, r, q


FIVE = (('thin star', 18), ('decagon', 72), ('pentagon', 54))        # angle of the snip where it meets the first fold
STARMAP = [(6, 0), (2, 2), (0, 6), (-2, 2), (-6, 0), (-2, -2), (0, -6), (2, -2)]
SHEET = (4, 3)                                                       # half width and half height of the sheet
RECT = (3, 1.6)                                                      # half width and half height of the rectangle to cut out


def one_snip():
    f = Fig(420, 330)                                                # fold, fold, snip
    f.rect(20, 30, 160, 120, C.paper, C.ink, 2); f.line(100, 22, 100, 158, C.teal, 2.4, '7 5')
    f.rect(270, 30, 80, 120, C.peach, C.ink, 2); f.line(270, 30, 270, 150, C.teal, 5); f.line(262, 90, 358, 90, C.teal, 2.4, '7 5')
    f.arrow(195, 90, 240, 90)
    f.rect(150, 210, 80, 60, C.peach, C.ink, 2); f.line(150, 210, 150, 270, C.teal, 5).line(150, 270, 230, 270, C.teal, 5)
    f.line(140, 220, 212, 280, C.orange, 3.2, '9 6')
    dot(f, (150, 270), 5)
    f.text(100, 180, '1. Fold', 18, True).text(310, 180, '2. Fold again', 18, True).text(250, 312, '3. Snip off the folded corner', 18, True)
    f.save('ch12b-snip-steps.svg')

    f = Fig(420, 240)                                                # five folds from a half sheet
    c, R = (210, 196), 190
    f.rect(20, 26, 380, 170, C.paper, C.ink, 2)
    f.line(20, 196, 400, 196, C.teal, 5)
    for i in range(1, 5):
        a = 36 * i
        t = min(170 / sin(a), 190 / abs(cos(a)))
        f.line(*c, *at(c, a, t), C.teal, 2.4, '7 5')
    for i in range(5):
        m = at(c, 36 * i + 18, 74); f.text(m[0], m[1] + 6, '36\u00b0', 17, True)
    dot(f, c, 5)
    f.text(210, 228, 'the first fold', 17, True)
    f.save('ch12b-five-folds.svg')

    f = Fig(420, 400)                                                # the five-fold family
    for (name, a), (x, y), r in zip(FIVE, ((108, 108), (312, 108), (210, 290)), (94, 84, 90)):
        pts, r1, r2 = unfold(5, a, r)
        q = [(x + u, y - v) for u, v in pts]
        f.poly(q, C.peach, C.ink, 2.6)
        f.poly([(x, y), q[0], q[1]], C.mint, 'none', 0)
        for i in range(5):
            fold_line(f, (x, y), 90 + 36 * i, 97 if y < 200 else 92, 1.5)
        f.poly(q, 'none', C.ink, 2.6)
        f.text(x, y + (106 if y < 200 else 96), name, 18, True)
    f.save('ch12b-five-family.svg')

    f = Fig(420, 420)
    g = Plane(f, -6, -6, 6, 6, 31, 206, 214, 2)
    f.line(*g.p(-6, -6), *g.p(6, 6), C.teal, 1.8, '7 5').line(*g.p(-6, 6), *g.p(6, -6), C.teal, 1.8, '7 5')
    g.poly(STARMAP, C.peach, 'none', 0, op=.75)
    g.poly([(0, 0), (6, 0), (2, 2)], C.mint, 'none', 0)
    g.poly(STARMAP, 'none', C.ink, 2.6)
    for q in STARMAP:
        g.dot(*q)
    g.nums()
    f.save('ch12b-star-map.svg')

    f = Fig(420, 356)                                                # a rectangle in one snip: the quarter sheet, then one more fold
    s, (W, H), (w, h) = 44, SHEET, RECT
    P = lambda x, y, c: (c[0] + s * x, c[1] - s * y)
    c = (22, 158)
    f.poly([P(0, 0, c), P(W, 0, c), P(W, H, c), P(0, H, c)], C.paper, C.ink, 2)
    f.poly([P(0, 0, c), P(w, 0, c), P(w, h, c), P(0, h, c)], C.peach, C.orange, 3)
    f.line(*P(0, 0, c), *P(W, 0, c), C.teal, 5).line(*P(0, 0, c), *P(0, H, c), C.teal, 5)
    k0, k1 = w - h, min(W, w - h + H)
    f.line(*P(k0, 0, c), *P(k1, k1 - k0, c), C.teal, 2.6, '7 5')
    f.text(300, 60, 'The sheet, folded', 18, True).text(300, 82, 'in quarters. Next,', 18, True).text(300, 104, 'fold on the slant.', 18, True)
    c = (22, 340)
    m = lambda p: (p[1] + k0, p[0] - k0)                             # flip across the slanted line y = x - k0
    keep = [(0, 0), (k0, 0), (k1, k1 - k0)] + ([(k1, H)] if k1 < W else [(W, H)] if W - k0 < H else []) + [(0, H)]
    flap = [m(p) for p in ([(k0, 0), (W, 0), (W, min(H, W - k0))] + ([(k1, H)] if k1 < W else []))]
    f.poly([P(*p, c) for p in keep], C.paper, C.ink, 2)
    f.poly([P(*p, c) for p in flap], C.paper, C.ink, 2)
    f.poly([P(0, 0, c), P(k0, 0, c), P(w, h, c), P(0, h, c)], C.peach, 'none', 0)
    f.line(*P(0, 0, c), *P(k0, 0, c), C.teal, 5).line(*P(0, 0, c), *P(0, H, c), C.teal, 5)
    f.line(*P(-.35, h, c), *P(k1 + .4, h, c), C.orange, 3.4, '9 6')
    f.text(300, 262, 'Both outside edges', 18, True).text(300, 284, 'are on one line.', 18, True).text(300, 306, 'Snip there.', 18, True)
    f.save('ch12b-rect-snip.svg')



def corners():
    """the two kinds of corner, and the half turn, for the proof that a leaning parallelogram has no fold line"""
    f = Fig(440, 176)
    A, B, D, E = (20, 132), (160, 132), (206, 42), (66, 42)              # A and D are sharp, B and E are wide
    f.poly([A, B, D, E], C.peach, C.ink, 2)
    f.line(*A, *D, C.teal, 2.2, '6 4').line(*B, *E, C.teal, 2.2, '6 4')
    for (x, y), t in (((A[0] - 2, A[1] + 22), 'sharp'), ((B[0] + 6, B[1] + 22), 'wide'), ((D[0] - 6, D[1] - 12), 'sharp'), ((E[0] - 4, E[1] - 12), 'wide')):
        f.text(max(x, 24), y, t, 16, True, anchor='middle')
    s = 218
    P = [(x + s, y) for x, y in (A, B, D, E)]
    f.poly(P, C.paper, C.ink, 2)
    m = ((P[0][0] + P[2][0]) / 2, (P[0][1] + P[2][1]) / 2)
    f.line(*P[0], *P[2], C.teal, 2.2, '6 4').circle(*m, 5, C.orange, C.ink, 1.4)
    f.circle(*P[0], 5, C.teal, C.ink, 1.2).circle(*P[2], 5, C.teal, C.ink, 1.2)
    f.text(P[0][0] + 78, 164, 'a half turn trades the two dots', 15, True, anchor='middle')
    f.save('ch12b-corners.svg')


if __name__ == '__main__':
    corners()
    fold_and_match()
    treasure_map()
    take_it_apart()
    one_snip()
