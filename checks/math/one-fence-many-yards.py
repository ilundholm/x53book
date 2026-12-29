"""Recomputes the perimeters, areas and claims in Section 14.2, from the pictures' own coordinates where there's a picture, and checks that key values still appear."""
import math, sys
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch14a as g

T = (ROOT / 'source' / 'ch14' / 'one-fence-many-yards.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def area(p):
    return abs(sum(Fr(p[i - 1][0]) * Fr(p[i][1]) - Fr(p[i][0]) * Fr(p[i - 1][1]) for i in range(len(p)))) / 2


def around(p):                                                                # all sides level or upright
    t = 0
    for i in range(len(p)):
        dx, dy = abs(Fr(p[i][0]) - Fr(p[i - 1][0])), abs(Fr(p[i][1]) - Fr(p[i - 1][1])); assert dx == 0 or dy == 0
        t += dx + dy
    return t


R = lambda a, b: [(0, 0), (a, 0), (a, b), (0, b)]
half = [Fr(i, 2) for i in range(1, 40)]
# play
yards = {w: w * (20 - w) for w in half}
assert max(yards, key=yards.get) == 10 and yards[10] == 100 and min(yards.values()) == Fr(39, 4) < 10
need = {w: 2 * (w + 36 / w) for w in (Fr(i, 2) for i in range(4, 37))}
assert min(need, key=need.get) == 6 and need[6] == 24
assert [w for w in (Fr(i, 100) for i in range(1, 2000)) if w * (20 - w) == 36] == [2, 18]
assert 2 * (19 + 1) == 40 and 19 < 36 and 24 < 40
# half a mile long
w = Fr(36, 2640); assert .16 < float(w * 12) < .17 and 2 * (2640 + w) > 5280; has('about a sixth of an inch')
# the square wins, by exactly x times x
for s in range(1, 30):
    for i in range(1, 4 * s):
        x = Fr(i, 4); assert s * s - (s + x) * (s - x) == x * x
assert g.SQUARE == 10 and g.EXTRA == 3 and 13 * 7 == 91 == 100 - 9 and 100 - 11 * 9 == 1 and 100 - 19 == 81
assert 127 <= 40 ** 2 / (4 * math.pi) < 127.5; has('about 127 square feet')
# bites
P = {k: (around(p), area(p)) for k, p in g.BITES.items()}; assert P == {'A': (32, 60), 'B': (32, 54), 'C': (36, 54)}
has('Yard B: 32 feet, 54 square feet. Yard C: 36 feet, 54 square feet', '32+2+2=36')
assert (around(g.MISSING), area(g.MISSING)) == (56, 111) and 15 * 9 - 6 * 4 == 111 and 15 + 9 + 6 + 4 == 34; has(r'15+15+9+9+4+4=56', '135-24=111')
# doubling
assert [(around(R(*s)), area(R(*s))) for s in g.SCALES] == [(10, 6), (16, 12), (20, 24)]
for a in range(1, 12):
    for b in range(1, 12):
        assert around(R(2 * a, 2 * b)) == 2 * around(R(a, b)) and area(R(2 * a, 2 * b)) == 4 * area(R(a, b)) and area(R(2 * a, b)) == 2 * area(R(a, b)) and around(R(a, b)) < around(R(2 * a, b)) < 2 * around(R(a, b))
# the comb
assert (around(g.COMB), area(g.COMB)) == (62, 34) and 30 + 4 * 8 == 62 and max(y for _, y in g.COMB) == 5; has(r'4\times 8=32', '62 in all')
# check yourself
assert 2 * (17 + 7) == 48 and 144 - 119 == 25 == 5 * 5 and 17 * 7 == 119
assert (around(R(11, 5)), around(R(12, 4))) == (32, 32) and 55 > 48
cut = lambda a, b: [(0, 0), (10, 0), (10, 6 - b), (10 - a, 6 - b), (10 - a, 6), (0, 6)]
assert (around(cut(3, 2)), area(cut(3, 2))) == (around(cut(2, 3)), area(cut(2, 3))) == (32, 54)
pr = lambda a, b: (around(R(a, b)), area(R(a, b)))
assert pr(4, 3) < pr(6, 5) and pr(4, 3)[1] < pr(6, 5)[1] and pr(8, 2)[0] == pr(7, 3)[0] == 20 and pr(10, 1) == (22, 10) and pr(4, 4) == (16, 16) and pr(9, 4)[0] > pr(5, 4)[0] and pr(9, 4)[1] > pr(5, 4)[1]
pat = [(0, 0), (20, 0), (20, 12), (15, 12), (15, 9), (10, 9), (10, 12), (0, 12)]
assert (around(pat), area(pat)) == (70, 225) and 64 + 3 + 3 + 5 == 75
# practice
assert 42 / Fr(7, 2) == 12 and 2 * (12 + Fr(7, 2)) == 31 and 21 - Fr(17, 2) == Fr(25, 2) and Fr(25, 2) * Fr(17, 2) == Fr(425, 4) == 106 + Fr(1, 4)
L = [(a, 11 - a) for a in range(10, 5, -1)]; A = [a * b for a, b in L]
assert A == [10, 18, 24, 28, 30] and [b - a for a, b in zip(A, A[1:])] == [8, 6, 4, 2]
assert around(g.STAIRS) == 40 and 0 < area(g.STAIRS) < 96 and len({g.STAIRS[i][1] for i in range(len(g.STAIRS))}) == 5
def polys(n):                                                                  # every shape of n squares (fixed position)
    s = {frozenset([(0, 0)])}
    for _ in range(n - 1):
        t = set()
        for p in s:
            for x, y in p:
                for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if q not in p:
                        r = p | {q}; mx, my = min(a for a, _ in r), min(b for _, b in r); t.add(frozenset((a - mx, b - my) for a, b in r))
        s = t
    return s
ps = {4 * 10 - sum((q in p) for x, y in p for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))) for p in polys(10)}
assert (min(ps), max(ps)) == (14, 22) == (around(R(5, 2)), around(R(10, 1)))
assert 4 * 48 == 192 and 48 ** 2 == 2304
assert pr(6, 4) == (20, 24) and pr(18, 12) == (60, 216) and 5 * 60 // 20 == 15 and 3 * 216 // 24 == 27
w = Fr(36, 500); assert w == Fr('0.072') and 2 * (500 + w) == Fr('1000.144') and w * 12 < 1
assert all(2 * 2 * a > 2 * (a + Fr(36, a)) for a in range(7, 2000))
barn = {x: x * (40 - 2 * x) for x in (Fr(i, 4) for i in range(1, 80))}; best = max(barn, key=barn.get)
assert best == 10 == g.BARN[1] and barn[best] == 200 and 40 - 2 * best == 20 == g.BARN[0]
# praxis
assert [(l, w) for w in range(1, 15) for l in [2 * w] if 2 * (l + w) == 30] == [(10, 5)] and Fr(15, 2) ** 2 == Fr('56.25') and pr(6, 4)[0] == 20 and pr(12, 2)[0] == 28
assert 14 * 6 == 84 and 14 * 5 == 70
assert [2 * (a + 16 // a) for a in (1, 2, 4)] == [34, 20, 16]; has('34, 20 and 16')
print('one-fence-many-yards: math ok')
