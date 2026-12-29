"""Recomputes the shapes, angles, areas and answers on the Chapter 12 Boss Level page."""
import math, sys
from fractions import Fraction as Fr
from itertools import combinations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch12b as g

T = (ROOT / 'source' / 'ch12' / 'boss-level.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def corners(p):
    """inside angles of a polygon given counterclockwise, measured from its coordinates (to 6 places)"""
    out = []
    for i in range(len(p)):
        a, b, c = p[i - 1], p[i], p[(i + 1) % len(p)]
        t = math.degrees(math.atan2(a[1] - b[1], a[0] - b[0]) - math.atan2(c[1] - b[1], c[0] - b[0])) % 360
        out.append(round(t, 6))
    return out


def lengths(p): return [round(math.dist(p[i - 1], p[i]), 9) for i in range(len(p))]
def drop_flat(p): return [v for v, t in zip(p, corners(p)) if abs(t - 180) > 1e-6]
def area(p): return abs(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p)))) / Fr(2)


# snip and open, by reflecting the cut across every fold line, one at a time
def opened(n, a):
    w = 180 / n; b = 180 - w - a; A = (1.0, 0.0); q = g.sin(a) / g.sin(b); B = (q * g.cos(w), q * g.sin(w))
    key = lambda p: (round(p[0], 6) + 0.0, round(p[1], 6) + 0.0)
    P = {key(A): A, key(B): B}
    for _ in range(n):
        for p in list(P.values()):
            for k in range(n):
                r = g.flip(p, w * k); P.setdefault(key(r), r)
    return sorted(P.values(), key=lambda p: round(math.atan2(p[1], p[0]) % (2 * math.pi), 6) % 6.283185)


for n in range(2, 7):
    for a in range(5, int(176 - 180 / n), 7):
        p = opened(n, a); assert len(p) == 2 * n and max(lengths(p)) - min(lengths(p)) < 1e-6
        c = corners(p); b = 180 - 180 / n - a
        assert all(abs(x - 2 * (a if i % 2 == 0 else b)) < 1e-4 for i, x in enumerate(c)) and abs(sum(c) - (2 * n - 2) * 180) < 1e-3
def regular(p, k): c = corners(p); L = lengths(p); return len(p) == k and max(c) - min(c) < 1e-4 and max(L) - min(L) < 1e-6
flat = lambda n, a: [v for v, t in zip(opened(n, a), corners(opened(n, a))) if abs(t - 180) > 1e-4]
assert regular(flat(2, 45), 4) and regular(flat(4, 67.5), 8) and regular(flat(4, 90), 4) and regular(flat(4, 45), 4)
assert regular(flat(5, 54), 5) and regular(flat(5, 90), 5) and regular(flat(5, 72), 10) and regular(flat(3, 60), 6) and regular(flat(3, 30), 3)
star = corners(opened(5, 18)); assert [round(x) for x in star] == [36, 252] * 5 and 5 * 36 + 5 * 252 == 1440 == 8 * 180
# it's the even star: its ten edges lie along the five strokes of the driver's star, turn 144
tips = [p for p, t in zip(opened(5, 18), star) if t < 90]
for i in range(5):
    a, b = tips[i], tips[(i + 2) % 5]
    on = [p for p in opened(5, 18) if abs((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])) < 1e-6]; assert len(on) == 4
assert {len(flat(3, a)) for a in range(5, 116)} == {3, 6}; assert any(t > 180 for t in corners(opened(3, 20)))
has(r'180^\circ-36^\circ-18^\circ=126^\circ', r'a=b=67.5^\circ', r'5\times 36+5\times 252=1440', r'<m>b=90^\circ</m> and <m>a=54^\circ</m>', r'a=b=72^\circ')
for (name, a), k in zip(g.FIVE, (10, 10, 5)): assert len([1 for t in corners(g.unfold(5, a)[0]) if abs(t - 180) > 1e-4]) == k
# on the map
S = g.STARMAP; assert set(S) == {q for x, y in ((6, 0), (2, 2)) for u, v in ((x, y), (y, x)) for q in ((u, v), (-u, v), (u, -v), (-u, -v))}
assert area(S) == 48 == Fr(144, 3) and area([(0, 0), (6, 0), (2, 2)]) == 6 == 12 - 2 - 4 and all(f'({x}, {y})' in T for x, y in S) and max(corners(S)) > 180
# the rectangle: fold the quarter sheet across y = x - (w - h); the two outside edges end up on the line y = h, everything kept is below it, everything else above
(w, h), (W, H) = g.RECT, g.SHEET; k = w - h; land = lambda p: p if p[1] >= p[0] - k else (p[1] + k, p[0] - k)
for t in range(1, 50):
    assert abs(land((w, h * t / 50))[1] - h) < 1e-9 and abs(land((w * t / 50, h))[1] - h) < 1e-9
for i, j in product(range(1, 60), range(1, 45)):
    p = (W * i / 60, H * j / 45); assert (land(p)[1] < h) == (p[0] < w and p[1] < h) or abs(land(p)[1] - h) < 1e-9

# mixed practice
assert 360 / 12 == 30 and 12 * 150 == 1800 == 10 * 180
ok = [c for c in range(1, 40) if 2 * max(6, 11, c) < 17 + c]; assert ok == list(range(6, 17)) and len(ok) == 11 and [c for c in ok if c in (6, 11)] == [6, 11]
tri = [(1, 1), (5, 1), (5, 4)]; assert [(-(-x), -y) for x, y in tri] == [(1, -1), (5, -1), (5, -4)]
assert area([(-3, 0), (3, 0), (3, 4), (0, 7), (-3, 4)]) == 33
P = [4, 4, 2, 2, 2, 1, 1]; sp = [c for r in range(1, 7) for c in combinations(range(7), r) if sum(P[i] for i in c) == 8]
assert sum(P) == 16 and (0, 2, 3) in sp and (0, 2, 5, 6) in sp and (1, 4, 5, 6) in sp
# praxis
assert [a for a in range(1, 100) if a + 2 * a + 30 == 180] == [50]; has('answer="50"', 'answer="5"', '<m>(-2, 3)</m>')
P, Q, R = (-4, -1), (1, -1), (3, 3); assert (P[0] + R[0] - Q[0], P[1] + R[1] - Q[1]) == (-2, 3) and (Q[0] + R[0] - P[0], Q[1] + R[1] - P[1]) == (8, 3)
assert 8 // 2 + 1 == 5 and 120 + 30 + 30 == 180
print('boss-12: math ok')
