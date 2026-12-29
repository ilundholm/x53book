"""Pictures for Chapter 15, Solids.   python assets/img/figs_ch15.py

Every solid is a list of 3D corners and faces, drawn with one projection (no perspective: equal lengths in the same direction stay equal).
x goes right, y goes back, z goes up. Every net is made by unfolding the solid itself (`unfold`), so it's right by construction, and
the checks import this file to measure it.
"""
import math
from figkit import Fig, C, n

AZ, EL = 28, 24                              # how far the solid is turned, and how far above it we are
GOLD = '#F3DDA6'


def view(p, az=AZ, el=EL):
    """(right, up, away) for a 3D point"""
    a, e = math.radians(az), math.radians(el)
    x, y = p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a)
    return x, p[2] * math.cos(e) + y * math.sin(e), y * math.cos(e) - p[2] * math.sin(e)


sub = lambda a, b: tuple(x - y for x, y in zip(a, b))
dot3 = lambda a, b: sum(x * y for x, y in zip(a, b))
cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


class Solid:
    def __init__(self, V, F):
        self.V, self.F = V, []
        mid = tuple(sum(v[i] for v in V) / len(V) for i in range(3))
        for f in F:                          # turn every face so that its corners go counterclockwise seen from outside
            nrm = cross(sub(V[f[1]], V[f[0]]), sub(V[f[2]], V[f[1]]))
            self.F.append(list(f) if dot3(nrm, sub(V[f[0]], mid)) > 0 else list(f)[::-1])
        self.E = sorted({tuple(sorted((f[i - 1], f[i]))) for f in self.F for i in range(len(f))})

    def normal(self, f):
        return cross(sub(self.V[f[1]], self.V[f[0]]), sub(self.V[f[2]], self.V[f[1]]))

    def put(self, p, c, s, az=AZ, el=EL):
        x, y, _ = view(p, az, el)
        return c[0] + s * x, c[1] - s * y

    def seen(self, f, az=AZ, el=EL):
        return view(self.normal(f), az, el)[2] < -1e-9

    def draw(self, f, c, s, fills=(C.peach, '#FBE3D1', C.white), hidden=True, az=AZ, el=EL, sw=1.9):
        """c is the screen place of (0, 0, 0). Fills: front/left, right, top, chosen by direction."""
        P = [self.put(v, c, s, az, el) for v in self.V]
        vis = [g for g in self.F if self.seen(g, az, el)]
        ve = {tuple(sorted((g[i - 1], g[i]))) for g in vis for i in range(len(g))}
        for g in vis:
            nx, up, _ = view(self.normal(g), az, el)
            k = 2 if self.normal(g)[2] > .5 * math.hypot(*self.normal(g)) else 1 if nx > 0 else 0
            f.poly([P[i] for i in g], fills[k], 'none', 0)
        for a, b in self.E:
            if (a, b) in ve:
                f.line(*P[a], *P[b], C.ink, sw)
            elif hidden:
                f.line(*P[a], *P[b], C.gray, 1.3, '4 4')
        return P


def prism(base, h):
    k = len(base)
    return Solid([(*p, 0) for p in base] + [(*p, h) for p in base], [range(k), range(k, 2 * k)] + [[i, (i + 1) % k, k + (i + 1) % k, k + i] for i in range(k)])


def lying(tri, d):
    """a prism whose base (x, z) stands up in front, d deep"""
    k = len(tri)
    return Solid([(x, 0, z) for x, z in tri] + [(x, d, z) for x, z in tri], [range(k), range(k, 2 * k)] + [[i, (i + 1) % k, k + (i + 1) % k, k + i] for i in range(k)])


def pyramid(base, tip):
    k = len(base)
    return Solid([(*p, 0) for p in base] + [tip], [range(k)] + [[i, (i + 1) % k, k] for i in range(k)])


ngon = lambda k, r, a0=0: [(r * math.cos(math.radians(a0 + 360 * i / k)), r * math.sin(math.radians(a0 + 360 * i / k))) for i in range(k)]
box = lambda a, b, h: prism([(0, 0), (a, 0), (a, b), (0, b)], h)


def unfold(S, root, tree, flip=False):
    """Flat outlines (y up) of the faces, printed side up. tree: list of (parent face, child face) in order."""
    flat = {}
    V, F = S.V, S.F
    f = F[root]
    u = sub(V[f[1]], V[f[0]]); L = math.hypot(*u); u = tuple(x / L for x in u)
    m = S.normal(f); L = math.hypot(*m); m = tuple(x / L for x in m); w = cross(m, u)
    flat[root] = {i: (dot3(sub(V[i], V[f[0]]), u), dot3(sub(V[i], V[f[0]]), w)) for i in f}
    for p, c in tree:
        g = F[c]
        a, b = next((g[i - 1], g[i]) for i in range(len(g)) if g[i - 1] in flat[p] and g[i] in flat[p])
        u = sub(V[b], V[a]); L = math.hypot(*u); u = tuple(x / L for x in u)
        m = S.normal(g); M = math.hypot(*m); m = tuple(x / M for x in m); w = cross(m, u)
        A, B = flat[p][a], flat[p][b]
        U = ((B[0] - A[0]) / L, (B[1] - A[1]) / L); W = (-U[1], U[0])
        flat[c] = {}
        for i in g:
            s, t = dot3(sub(V[i], V[a]), u), dot3(sub(V[i], V[a]), w)
            flat[c][i] = (A[0] + s * U[0] + t * W[0], A[1] + s * U[1] + t * W[1])
    return {k: [q[i] for i in F[k]] for k, q in flat.items()}


def turned(net, a):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    return {k: [(x * c - y * s, x * s + y * c) for x, y in p] for k, p in net.items()}


def lay(net, x, y, s):
    """screen points of a net, with its lower left at (x, y)"""
    x0, y0 = min(p[0] for q in net.values() for p in q), min(p[1] for q in net.values() for p in q)
    return {k: [(x + s * (p[0] - x0), y - s * (p[1] - y0)) for p in q] for k, q in net.items()}


def shared(polys):
    """fold lines: sides that two outlines have in common (screen or flat points)"""
    seen, out = {}, []
    for q in polys:
        for i in range(len(q)):
            a, b = q[i - 1], q[i]
            key = tuple(sorted([(round(a[0], 3), round(a[1], 3)), (round(b[0], 3), round(b[1], 3))]))
            if key in seen:
                out.append((a, b))
            seen[key] = 1
    return out, seen


def net_draw(f, polys, fill=C.peach):
    for q in polys:
        f.poly(q, fill, C.ink, 1.8)
    for a, b in shared(polys)[0]:            # fold lines are dashed
        f.line(*a, *b, fill if isinstance(fill, str) else C.white, 2.6).line(*a, *b, C.ink, 1.4, '5 4')


mean = lambda q: (sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q))


def ellipse(c, r, s, z=0, az=AZ, el=EL):
    return c[0], c[1] - s * z * math.cos(math.radians(el)), s * r, s * r * math.sin(math.radians(el))


def cylinder(f, c, r, h, s, fill=C.peach, top=C.white, el=EL, hidden=True):
    """c: center of the bottom circle on screen"""
    x, y, a, b = ellipse(c, r, s, 0, el=el)
    _, y2, _, _ = ellipse(c, r, s, h, el=el)
    f.path(f'M{n(x - a)} {n(y2)}L{n(x - a)} {n(y)}A{n(a)} {n(b)} 0 0 0 {n(x + a)} {n(y)}L{n(x + a)} {n(y2)}Z', fill, C.ink, 1.9)
    if hidden:
        f.path(f'M{n(x - a)} {n(y)}A{n(a)} {n(b)} 0 0 1 {n(x + a)} {n(y)}', 'none', C.gray, 1.3, '4 4')
    f.path(f'M{n(x - a)} {n(y2)}A{n(a)} {n(b)} 0 1 0 {n(x + a)} {n(y2)}A{n(a)} {n(b)} 0 1 0 {n(x - a)} {n(y2)}Z', top, C.ink, 1.9)


def cone(f, c, r, h, s, fill=C.peach, el=EL):
    x, y, a, b = ellipse(c, r, s, 0, el=el)
    ty = y - s * h * math.cos(math.radians(el))
    t = math.asin(min(1, b / (y - ty)))      # where the lines from the tip touch the ellipse
    px, py = a * math.cos(t), -b * math.sin(t)
    f.path(f'M{n(x)} {n(ty)}L{n(x - px)} {n(y + py)}A{n(a)} {n(b)} 0 1 0 {n(x + px)} {n(y + py)}Z', fill, C.ink, 1.9)
    f.path(f'M{n(x - px)} {n(y + py)}A{n(a)} {n(b)} 0 0 1 {n(x + px)} {n(y + py)}', 'none', C.gray, 1.3, '4 4')


def sphere(f, c, r, el=EL, fill=C.peach):
    f.circle(*c, r, fill, C.ink, 1.9)
    b = r * math.sin(math.radians(el))
    f.path(f'M{n(c[0] - r)} {n(c[1])}A{n(r)} {n(b)} 0 0 0 {n(c[0] + r)} {n(c[1])}', 'none', C.ink, 1.3)
    f.path(f'M{n(c[0] - r)} {n(c[1])}A{n(r)} {n(b)} 0 0 1 {n(c[0] + r)} {n(c[1])}', 'none', C.gray, 1.3, '4 4')


# ================================================================ Unfold It
CUBE = box(1, 1, 1)                          # faces: 0 bottom, 1 top, 2 front, 3 right, 4 back, 5 left
CROSS = [(1, 2), (1, 3), (1, 5), (1, 4), (4, 0)]
BAND_CUTS = [(4, 5), (4, 7), (5, 6), (0, 1), (0, 3), (2, 3)]                    # corners 0-3 go around the bottom from the front left, 4-7 are above them


def band_open(top=60, low=8):
    """the walls of the cube, with the top lid swung up on its back edge and the bottom lid swung out on its right edge"""
    a, b = math.radians(top), math.radians(low); y, z = 1 + math.cos(a), 1 + math.sin(a); x, d = 1 + math.cos(b), -math.sin(b)
    return [([(0, 1, 1), (1, 1, 1), (1, y, z), (0, y, z)], GOLD),
            ([(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)], C.white), ([(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], C.white),
            ([(1, 0, 0), (1, 1, 0), (x, 1, d), (x, 0, d)], GOLD),
            ([(0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1)], C.peach), ([(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)], '#FBE3D1')]


RAMP = lying([(0, 0), (4, 0), (0, 3)], 6)    # faces: 0 front triangle, 1 back triangle, 2 bottom (4 by 6), 3 slope (5 by 6), 4 back wall (3 by 6)
RAMP_TREE = [(3, 2), (3, 4), (3, 0), (3, 1)]
SQPYR = pyramid([(-3, -3), (3, -3), (3, 3), (-3, 3)], (0, 0, 4))                # slanted faces are 5 tall
CAN_R, CAN_H = 1.5, 4
PENTPR = prism(ngon(5, 1.1, 90), 1.5)
TETRA = pyramid(ngon(3, 1, 90), (0, 0, math.sqrt(2)))

HEXES = {'A': [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (2, 1)],                 # five in a row: no
         'B': [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)],                 # staircase: yes
         'C': [(0, 0), (1, 0), (2, 0), (3, 0), (1, 1), (2, 1)],                 # has a 2 by 2 block: no
         'D': [(0, 1), (1, 1), (2, 1), (3, 1), (0, 0), (2, 0)]}   # row of four, both extras on one side: no
DIE = [(0, 1, 'P'), (1, 1, 'Q'), (1, 2, 'R'), (2, 2, 'S'), (3, 2, 'T'), (3, 3, 'U')]


def cells(f, sq, x, y, u, fill=C.peach, names=None):
    """squares (col, row) with row counted up from the bottom; (x, y) is the lower left on screen"""
    for q in sq:
        f.rect(x + q[0] * u, y - (q[1] + 1) * u, u, u, fill, C.ink, 1.8)
        if len(q) > 2:
            f.text(x + (q[0] + .5) * u, y - (q[1] + .5) * u + 7, q[2], 20, True)


def unfold_it():
    f = Fig(420, 372)                                                            # the family portrait
    PENTPR.draw(f, (72, 118), 40)
    pyramid([(-1, -1), (1, -1), (1, 1), (-1, 1)], (0, 0, 2.1)).draw(f, (210, 114), 38)
    lying([(-.95, 0), (.95, 0), (0, 1.5)], 1.7).draw(f, (358, 128), 40)
    cylinder(f, (72, 300), 1, 2.2, 38)
    cone(f, (210, 300), 1.05, 2.3, 38)
    sphere(f, (346, 260), 45)
    for x, y, t in [(72, 170, ('pentagonal', 'prism')), (210, 170, ('square', 'pyramid')), (346, 170, ('triangular', 'prism')),
                    (72, 344, ('cylinder',)), (210, 344, ('cone',)), (346, 344, ('sphere',))]:
        for i, w in enumerate(t):
            f.text(x, y + 20 * i, w, 17)
    f.save('ch15-solids.svg')

    f = Fig(420, 190)                                                            # face, edge, vertex
    B = box(3, 1.7, 1.9); P = B.draw(f, (142, 158), 45)
    top = mean([P[i] for i in B.F[1]]); f.text(68, 32, 'face', 18, True, color=C.teal).arrow(90, 32, top[0] - 24, top[1] + 2)
    f
    v = P[5]; f.circle(*v, 5, C.teal, C.teal).text(374, 78, 'vertex', 18, True, color=C.teal).arrow(343, 76, v[0] + 9, v[1] + 1)
    e = ((P[0][0] + P[4][0]) / 2, (P[0][1] + P[4][1]) / 2); f.line(*P[0], *P[4], C.teal, 4).text(64, 116, 'edge', 18, True, color=C.teal).arrow(88, 112, e[0] - 5, e[1])
    f.save('ch15-parts.svg')

    f = Fig(420, 236)                                                            # cuts and folds on a cube, and its net
    s = 84; c = (62, 190); P = CUBE.draw(f, c, s)
    flat = unfold(CUBE, 1, CROSS); L = lay(flat, 236, 224, 53)
    fold = {tuple(sorted(set(CUBE.F[a]) & set(CUBE.F[b]))) for a, b in CROSS}
    vis = {tuple(sorted((g[i - 1], g[i]))) for g in CUBE.F if CUBE.seen(g) for i in range(4)}
    for a, b in CUBE.E:
        if (a, b) not in fold:
            f.line(*P[a], *P[b], C.orange, 5 if (a, b) in vis else 3.4, None if (a, b) in vis else '7 7')
    for p in P:
        f.circle(*p, 4.5, C.ink, C.ink, 1)
    for q in L.values():
        f.poly(q, '#FBE3D1', C.orange, 5)
    for a, b in shared(list(L.values()))[0]:
        f.line(*a, *b, '#FBE3D1', 6).line(*a, *b, C.ink, 1.8, '6 5')
    f.arrow(186, 118, 222, 118)
    f.save('ch15-cuts.svg')

    f = Fig(420, 240)                                                            # six cuts in two separate parts: the walls stay a closed band
    s = 80; c = (52, 212); P = CUBE.draw(f, c, s)
    for a, b in BAND_CUTS:
        f.line(*P[a], *P[b], C.orange, 5 if (a, b) in vis else 3.4, None if (a, b) in vis else '7 7')
    for p in P:
        f.circle(*p, 4.5, C.ink, C.ink, 1)
    f.arrow(142, 150, 176, 150)
    c = (232, 212); Q = lambda *p: CUBE.put(p, c, s)
    for q, fill in band_open():                                                  # from the back to the front
        f.poly([Q(*p) for p in q], fill, C.ink, 1.9)
    f.save('ch15-band.svg')

    f = Fig(420, 262)                                                            # the ramp and its net
    at = lambda i: RAMP.put(RAMP.V[i], (24, 200), 17, -32)
    RAMP.draw(f, (24, 200), 17, az=-32)
    P = [at(i) for i in range(6)]
    mid = lambda i, j: ((P[i][0] + P[j][0]) / 2, (P[i][1] + P[j][1]) / 2)
    f.text(mid(0, 1)[0] - 6, mid(0, 1)[1] + 20, '4', 17).text(P[0][0] - 11, mid(0, 2)[1] + 6, '3', 17)
    f.text(mid(1, 4)[0] + 12, mid(1, 4)[1] + 13, '6', 17).text(mid(1, 2)[0] + 11, mid(1, 2)[1] - 13, '5', 17)
    net = turned(unfold(RAMP, 3, RAMP_TREE), 0); L = lay(net, 0, 0, 1)
    w = max(p[0] for q in L.values() for p in q); h = -min(p[1] for q in L.values() for p in q)
    s = 19; L = lay(net, 408 - w * s, 14 + h * s, s); net_draw(f, list(L.values()))
    for k, t in [(2, '4 by 6'), (3, '5 by 6'), (4, '3 by 6')]:
        m = mean(L[k]); f.text(m[0], m[1] + 6, t, 17)
    f.save('ch15-ramp.svg')

    f = Fig(420, 250)                                                            # the can and its net
    s = 26; cylinder(f, (56, 178), CAN_R, CAN_H, s)
    w = 2 * math.pi * CAN_R * s * .92; s2 = s * .92; x0 = 408 - w; y0 = 125 - CAN_H * s2 / 2
    f.rect(x0, y0, w, CAN_H * s2, C.peach, C.ink, 1.9)
    r = CAN_R * s2; cx = x0 + w * .5
    f.circle(cx, y0 - r, r, C.white, C.ink, 1.9).circle(cx, y0 + CAN_H * s2 + r, r, C.white, C.ink, 1.9)
    f.text(x0 + w / 2, y0 + CAN_H * s2 / 2 + 6, 'the label', 18, True).text(x0 - 10, y0 + CAN_H * s2 / 2 + 6, '4', 18, anchor='end')
    f.text(x0 + w * .85, y0 - 10, 'how long?', 17, color=C.teal, bold=True)
    y = 178 - 4 * s * math.cos(math.radians(EL)); f.line(56, y, 56 + 1.5 * s, y, C.ink, 1.6).circle(56, y, 2.5, C.ink).text(76, 58, '1.5', 18)
    f.save('ch15-can.svg')

    f = Fig(420, 210)                                                            # four suspects
    for k, x, y in [('A', 14, 78), ('B', 262, 92), ('C', 22, 184), ('D', 262, 184)]:
        cells(f, HEXES[k], x + 26, y, 26); f.text(x + 6, y - 16, k, 19, True, color=C.teal)
    f.save('ch15-suspects.svg')

    f = Fig(300, 196)                                                            # opposite faces
    cells(f, DIE, 50, 226, 48); f.save('ch15-letters.svg')

    f = Fig(420, 212)                                                            # Milo's prism net: both ends on one side
    s, y = 30, 188
    for i in range(3):
        f.rect(90 + 80 * i, y - 100, 80, 100, C.peach, C.ink, 1.8)
    for i in (0, 2):
        f.poly([(90 + 80 * i, y - 100), (170 + 80 * i, y - 100), (130 + 80 * i, y - 100 - 40 * math.sqrt(3))], '#FBE3D1', C.ink, 1.8)
    for a, b in [((170, y), (170, y - 100)), ((250, y), (250, y - 100)), ((90, y - 100), (170, y - 100)), ((250, y - 100), (330, y - 100))]:
        f.line(*a, *b, C.peach, 2.8).line(*a, *b, C.ink, 1.4, '5 4')
    f.save('ch15-milo.svg')

    f = Fig(420, 300)                                                            # name these solids
    L = lay(unfold(SQPYR, 0, [(0, i) for i in range(1, 5)]), 34, 132, 7); net_draw(f, list(L.values())); f.text(16, 24, '1', 19, True, color=C.teal)
    H = prism(ngon(6, 1, 0), 1.6); net = unfold(H, 2, [(2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (3, 0), (4, 1)])
    a = net[2]; ang = math.degrees(math.atan2(a[1][1] - a[0][1], a[1][0] - a[0][0])); net = turned(net, -ang)
    L = lay(net, 212, 150, 27); net_draw(f, list(L.values())); f.text(200, 24, '2', 19, True, color=C.teal)
    T = prism(ngon(3, 1, 90), 1.6); L = lay(unfold(T, 3, [(3, 2), (3, 4), (2, 0), (4, 1)]), 40, 288, 21)
    net_draw(f, list(L.values())); f.text(16, 176, '3', 19, True, color=C.teal)
    P5 = pyramid(ngon(5, 1, 90), (0, 0, 1.3)); L = lay(unfold(P5, 0, [(0, i) for i in range(1, 6)]), 236, 296, 32); net_draw(f, list(L.values())); f.text(200, 176, '4', 19, True, color=C.teal)
    f.save('ch15-name-nets.svg')

    f = Fig(420, 128)                                                            # three ways to join four equilateral triangles
    h = math.sqrt(3) / 2; u = 52
    up = lambda x, y: [(x, y), (x + 1, y), (x + .5, y + h)]; dn = lambda x, y: [(x + .5, y + h), (x + 1.5, y + h), (x + 1, y)]
    for k, x in [('P', 18), ('Q', 142), ('R', 296)]:
        q = TETRIAMONDS[k]; L = lay({i: t for i, t in enumerate(q)}, x, 122 if k != 'Q' else 98, u if k != 'P' else 50); net_draw(f, list(L.values()))
        f.text(x + 4, 22, k, 19, True, color=C.teal)
    f.save('ch15-four-triangles.svg')


H3 = math.sqrt(3) / 2
_up = lambda x, y: [(x, y), (x + 1, y), (x + .5, y + H3)]
_dn = lambda x, y: [(x + .5, y + H3), (x + 1.5, y + H3), (x + 1, y)]
TETRIAMONDS = {'P': [_up(0, 0), _dn(0, 0), _up(1, 0), _up(.5, H3)],               # a big triangle
               'Q': [_up(0, 0), _dn(0, 0), _up(1, 0), _dn(1, 0)],                 # a strip
               'R': [_up(0, 0), _dn(0, 0), _up(1, 0), [(1, 0), (2, 0), (1.5, -H3)]]}   # four around one point

# ================================================================ Fill It or Wrap It
def shift(S, v):
    return Solid([tuple(a + b for a, b in zip(p, v)) for p in S.V], S.F)


def bricks(f, c, s, a, b, h, at=(0, 0, 0), size=1, fills=(C.peach, '#FBE3D1', C.white), sw=1.5):
    """the outside of an a by b by h pile of cubes, with every square drawn (front-left, front-right and top are what we see)"""
    X, Y, Z = at
    q = lambda x, y, z: CUBE.put((X + x * size, Y + y * size, Z + z * size), c, s)
    for y in range(b):
        for z in range(h):
            f.poly([q(0, y, z), q(0, y + 1, z), q(0, y + 1, z + 1), q(0, y, z + 1)], fills[0], C.ink, sw)
    for x in range(a):
        for z in range(h):
            f.poly([q(x, 0, z), q(x + 1, 0, z), q(x + 1, 0, z + 1), q(x, 0, z + 1)], fills[1], C.ink, sw)
    for x in range(a):
        for y in range(b):
            f.poly([q(x, y, h), q(x + 1, y, h), q(x + 1, y + 1, h), q(x, y + 1, h)], fills[2], C.ink, sw)
    return q


STAIR = [(0, 0), (6, 0), (6, 2), (3, 2), (3, 4), (0, 4)]              # side view: depth and height. The stairs are 4 wide.
P0, OPP3 = (1, 1, 1), [[(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)], [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)], [(0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1)]]


def fill_or_wrap():
    f = Fig(420, 150)                                                            # two cubes touch and hide two squares
    s = 54
    bricks(f, (54, 124), s, 1, 1, 1); q = lambda p, c: CUBE.put(p, c, s)
    c2 = (150, 140); bricks(f, c2, s, 1, 1, 1)
    f.poly([q(p, c2) for p in [(0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1)]], C.mint, C.teal, 2.6)
    f.arrow(232, 78, 270, 78)
    bricks(f, (306, 118), s, 2, 1, 1)
    f.save('ch15-touch.svg')

    f = Fig(420, 270)                                                            # three layers of 12
    for k in range(3):
        bricks(f, (112, 252 - 72 * k), 36, 4, 3, 1)
        f.text(292, 238 - 72 * k, '4 \u00d7 3 = 12', 19, anchor='start')
    f.save('ch15-layers.svg')

    f = Fig(420, 208)                                                            # a cube cut in half three ways
    s = 116; c = (76, 178); bricks(f, c, s, 2, 2, 2, size=.5)
    c2 = (270, 146); bricks(f, c2, s, 1, 1, 1, size=.5, fills=(C.mint, '#DCECEE', C.white), sw=2)
    q = lambda p: CUBE.put(p, c2, s)
    m = [(q(a)[0] + q(b)[0]) / 2 for a, b in [((0, 0, 0), (.5, 0, 0))]][0]; y = (q((0, 0, 0))[1] + q((.5, 0, 0))[1]) / 2
    f.frac(m + 6, y + 24, 1, 2, 17)
    m = (q((0, 0, 0))[0] + q((0, .5, 0))[0]) / 2; y = (q((0, 0, 0))[1] + q((0, .5, 0))[1]) / 2; f.frac(m - 9, y + 20, 1, 2, 17)
    f.frac(q((.5, 0, 0))[0] + 14, (q((.5, 0, 0))[1] + q((.5, 0, .5))[1]) / 2, 1, 2, 17)
    a = CUBE.put((0, 0, 0), c, s); b = CUBE.put((1, 0, 0), c, s); f.text((a[0] + b[0]) / 2 + 5, (a[1] + b[1]) / 2 + 24, '1', 19)
    b = CUBE.put((0, 1, 0), c, s); f.text((a[0] + b[0]) / 2 - 10, (a[1] + b[1]) / 2 + 18, '1', 19)
    b = CUBE.put((1, 0, 0), c, s); f.text(b[0] + 13, b[1] - 46, '1', 19)
    f.save('ch15-half.svg')

    f = Fig(420, 214)                                                            # one layer thick, any base
    for S, c, s in [(lambda h: box(1.7, 1.5, h), (52, 164), 42), (lambda h: prism([(0, 0), (2.1, 0), (.5, 1.7)], h), (184, 164), 42)]:
        S(2.4).draw(f, c, s, (C.white, C.white, C.white)); S(.6).draw(f, c, s, (C.peach, '#FBE3D1', '#FDEBDD'), sw=1.7)
    cylinder(f, (354, 158), .95, 2.4, 42, C.white, C.white); cylinder(f, (354, 158), .95, .6, 42, C.peach, '#FDEBDD', hidden=False)
    f.save('ch15-any-base.svg')

    f = Fig(420, 214)                                                            # Milo counts what he sees
    bricks(f, (138, 196), 46, 4, 3, 2); f.save('ch15-soap.svg')

    f = Fig(420, 246)                                                            # stairs, 4 wide
    S = 34; V = [(0, d, z) for d, z in STAIR] + [(4, d, z) for d, z in STAIR]
    c = (222, 226); q = lambda x, d, z: CUBE.put((x, d, z), c, S)               # the walker comes from the front (y = 0), so turn the profile around
    prof = [(6 - d, z) for d, z in STAIR]
    f.poly([q(0, d, z) for d, z in prof], C.peach, C.ink, 1.9)
    for (d1, z1), (d2, z2) in zip(prof, prof[1:] + prof[:1]):
        if z1 == z2 and z1 > 0:
            f.poly([q(0, d1, z1), q(4, d1, z1), q(4, d2, z2), q(0, d2, z2)], C.white, C.ink, 1.9)
        if d1 == d2 and d1 < 6:
            f.poly([q(0, d1, z1), q(4, d1, z1), q(4, d2, z2), q(0, d2, z2)], '#FBE3D1', C.ink, 1.9)
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    m = mid(q(0, 0, 0), q(4, 0, 0)); f.text(m[0] + 8, m[1] + 22, '4 ft', 18)
    m = mid(q(0, 0, 0), q(0, 6, 0)); f.text(m[0] - 20, m[1] + 18, '6 ft', 18)
    m = mid(q(0, 6, 0), q(0, 6, 4)); f.text(m[0] - 22, m[1] + 6, '4 ft', 18)
    m = mid(q(4, 0, 0), q(4, 0, 2)); f.text(m[0] + 22, m[1] + 6, '2 ft', 18)
    m = mid(q(4, 0, 2), q(4, 3, 2)); f.text(m[0] + 38, m[1] + 8, '3 ft', 18)
    f.save('ch15-stairs.svg')

    f = Fig(420, 176)                                                            # three equal pyramids in a cube
    s = 62; c = (58, 142); Pc = CUBE.draw(f, c, s, (C.white, C.white, C.white))
    f.circle(*Pc[6], 5.5, C.teal, C.teal)
    for c, base, fl in [((186, 160), OPP3[0], (C.peach, '#FBE3D1', C.white)), ((268, 142), OPP3[1], (C.peach, '#FBE3D1', C.white)), ((366, 142), OPP3[2], (C.peach, '#FBE3D1', C.white))]:
        T = Solid(base + [P0], [range(4)] + [[i, (i + 1) % 4, 4] for i in range(4)]); q = T.draw(f, c, s, fl); f.circle(*q[4], 5.5, C.teal, C.teal)
    f.save('ch15-three.svg')


# ================================================================ Twice as Big
MAN = [(0, 0), (2, 0), (0, 1), (2, 1), (0, 2), (1, 2), (2, 2), (0, 3), (1, 3), (2, 3), (1, 4)]        # (across, up): the statue, 11 blocks


def statue(f, c, s, k):
    """the block statue at a whole-number scale, in blocks of size s"""
    def slab(x, z, a, h):
        bricks(f, c, s, a * k, k, h * k, at=(x * k, 0, z * k), sw=max(.8, 1.5 - .25 * k))
    slab(0, 0, 1, 2); slab(2, 0, 1, 2); slab(0, 2, 3, 2); slab(1, 4, 1, 1)
    for x in (1.32, 1.68):
        p = CUBE.put((x * k, 0, 4.6 * k), c, s); f.circle(*p, .07 * k * s, C.ink, C.ink, 1)


def twice_as_big():
    f = Fig(420, 262)                                                            # the statue, and one twice as tall
    statue(f, (56, 238), 21, 1); statue(f, (214, 246), 21, 2)
    f.save('ch15-statue.svg')

    f = Fig(420, 360)                                                            # segment, square, cube, scaled by 1, 2 and 3
    u = 25
    for j, (k, x) in enumerate([(1, 104), (2, 180), (3, 298)]):
        f.text(x + k * u / 2, 26, f'\u00d7{k}', 19, True, color=C.teal)
        for i in range(k):
            f.line(x + i * u, 56, x + (i + 1) * u, 56, C.orange, 5)
        for i in range(k + 1):
            f.line(x + i * u, 49, x + i * u, 63, C.ink, 2)
        f.text(x + k * u / 2, 86, str(k), 18)
        f.grid(x, 184 - k * u, k, k, u, sw=1.2); f.text(x + k * u / 2, 206, str(k * k), 18)
        bricks(f, (x + 10 * k - 4, 328), u * .94, k, k, k, sw=1.2); f.text(x + k * u / 2 + 2, 352, str(k ** 3), 18)
    for y, t in [(62, 'length'), (166, 'area'), (300, 'volume')]:
        f.text(12, y, t, 18, anchor='start')
    f.save('ch15-powers.svg')

    f = Fig(420, 236)                                                            # popcorn tubs
    s = 34
    for x, r, h, t in [(60, 1, 2, 'small'), (174, 1, 4, 'twice as tall'), (322, 2, 2, 'twice as wide')]:
        cylinder(f, (x, 190 if r < 2 else 184), r, h, s); f.text(x, 230, t, 18)
    f.save('ch15-tubs.svg')

    f = Fig(420, 210)                                                            # a triangle made of copies of itself
    A, B, D = (0, 0), (1, 0), (.28, .8)
    tri = lambda i, j, up: [(i + a + (j + b) * D[0], (j + b) * D[1]) for a, b in ([(0, 0), (1, 0), (0, 1)] if up else [(1, 0), (0, 1), (1, 1)])]
    for k, x in [(1, 14), (2, 92), (3, 226)]:
        s = 62
        for j in range(k):
            for i in range(k - j):
                f.poly([(x + s * a, 186 - s * b) for a, b in tri(i, j, True)], C.peach, C.ink, 1.6)
                if i + j < k - 1:
                    f.poly([(x + s * a, 186 - s * b) for a, b in tri(i, j, False)], C.white, C.ink, 1.6)
    f.save('ch15-triangles.svg')


# ================================================================ Boss Level: The Disappearing Cube
def sponge(level):
    """the small cubes that are left, as (x, y, z) in a grid 3**level wide"""
    s = {(0, 0, 0)}
    for _ in range(level):
        s = {(3 * x + a, 3 * y + b, 3 * z + c) for x, y, z in s for a in range(3) for b in range(3) for c in range(3) if (a == 1) + (b == 1) + (c == 1) < 2}
    return s


def draw_cubes(f, s, c, u, sw):
    """far cubes first; only the squares that show"""
    q = lambda x, y, z: CUBE.put((x, y, z), c, u)
    for x, y, z in sorted(s, key=lambda p: (-p[1], -p[0], p[2])):
        if (x - 1, y, z) not in s:
            f.poly([q(x, y, z), q(x, y + 1, z), q(x, y + 1, z + 1), q(x, y, z + 1)], C.peach, C.ink, sw)
        if (x, y - 1, z) not in s:
            f.poly([q(x, y, z), q(x + 1, y, z), q(x + 1, y, z + 1), q(x, y, z + 1)], '#FBE3D1', C.ink, sw)
        if (x, y, z + 1) not in s:
            f.poly([q(x, y, z + 1), q(x + 1, y, z + 1), q(x + 1, y + 1, z + 1), q(x, y + 1, z + 1)], C.white, C.ink, sw)


R2, R6 = math.sqrt(2), math.sqrt(6)
flat = lambda p: ((p[1] - p[0]) / R2, (2 * p[2] - p[0] - p[1]) / R6)              # a point on the plane x + y + z = 1.5, seen straight on
MIDDLE = [(1, .5, 0), (.5, 1, 0), (0, 1, .5), (0, .5, 1), (.5, 0, 1), (1, 0, .5)]  # where the middle cut crosses the cube's edges


def star(center, r):
    """a six-pointed star with one tip straight up"""
    return [(center[0] + (r if i % 2 == 0 else r / math.sqrt(3)) * math.sin(math.radians(30 * i)), center[1] + (r if i % 2 == 0 else r / math.sqrt(3)) * math.cos(math.radians(30 * i))) for i in range(12)]


SMALL = [(x, y, z) for x in range(3) for y in range(3) for z in range(3) if x + y + z == 3 and (x, y, z) != (1, 1, 1)]
HOUSE = [(0, 0), (8, 0), (8, 5), (4, 8), (0, 5)]                                  # the front of the playhouse (across, up); it's 6 feet deep


def boss():
    f = Fig(420, 214)                                                            # drilled once, and twice
    draw_cubes(f, sponge(1), (70, 200), 43, 1.4); draw_cubes(f, sponge(2), (280, 200), 43 / 3, .7)
    f.save('ch15-sponge.svg')

    f = Fig(420, 214)                                                            # the middle cut, drilled once and twice
    s = 138
    for lev, cx in [(1, 106), (2, 314)]:
        to = lambda p: (cx + s * p[0], 107 - s * p[1])
        f.poly([to(flat(p)) for p in MIDDLE], C.teal, C.ink, 1.6)
        f.poly([to(p) for p in star((0, 0), 1 / R6)], C.white, C.ink, 1.3)
        if lev == 2:
            for a in SMALL:
                m = flat(tuple((v + .5) / 3 for v in a)); f.poly([to(p) for p in star(m, 1 / R6 / 3)], C.white, C.ink, 1)
    f.save('ch15-star-cut.svg')

    f = Fig(420, 250)                                                            # the playhouse
    H = lying(HOUSE, 6); c = (84, 200); s = 18; az = -30
    P = H.draw(f, c, s, (C.peach, '#FBE3D1', C.white), az=az)
    m = lambda i, j: ((P[i][0] + P[j][0]) / 2, (P[i][1] + P[j][1]) / 2)
    f.text(m(0, 1)[0] - 8, m(0, 1)[1] + 22, '8 ft', 18).text(m(1, 6)[0] + 20, m(1, 6)[1] + 14, '6 ft', 18).text(m(0, 4)[0] - 20, m(0, 4)[1] + 6, '5 ft', 18)
    top, mid = H.put((4, 0, 8), c, s, az), H.put((4, 0, 5), c, s, az); f.line(*top, *mid, C.teal, 2, '5 4').line(*P[4], *P[2], C.teal, 1.3, '5 4').text(mid[0] - 20, (top[1] + mid[1]) / 2 + 15, '3 ft', 17)
    f.text(m(3, 4)[0] - 20, m(3, 4)[1] - 2, '5 ft', 18)
    f.save('ch15-playhouse.svg')

    f = Fig(420, 200)                                                            # a picture frame
    O, I = [(0, 0), (4, 0), (4, 3.4), (0, 3.4)], [(1, .9), (3, .9), (3, 2.5), (1, 2.5)]
    c, s, d = (134, 184), 41, .8; q = lambda x, y, z: CUBE.put((x, y, z), c, s)
    f.poly([q(0, 0, 0), q(0, d, 0), q(0, d, 3.4), q(0, 0, 3.4)], C.peach, C.ink, 1.8)
    f.poly([q(0, 0, 3.4), q(4, 0, 3.4), q(4, d, 3.4), q(0, d, 3.4)], C.white, C.ink, 1.8)
    for i in range(4):
        a, b, e, g = O[i], O[(i + 1) % 4], I[(i + 1) % 4], I[i]
        f.poly([q(x, 0, z) for x, z in (a, b, e, g)], '#FBE3D1', C.ink, 1.8)
    # through the window we can see the inside right wall and the inside bottom
    a, b, e, g = q(1, 0, .9), q(3, 0, .9), q(3, 0, 2.5), q(1, 0, 2.5); back = q(3, d, .9); up = (b[1] - a[1]) / (b[0] - a[0])
    f.poly([b, back, (back[0], e[1] + up * (back[0] - e[0])), e], C.peach, C.ink, 1.5)
    f.line(*back, a[0], back[1] + up * (a[0] - back[0]), C.ink, 1.5)
    f.save('ch15-frame.svg')


if __name__ == '__main__':
    unfold_it()
    fill_or_wrap()
    twice_as_big()
    boss()
