"""Recomputes the trick, the areas and the claims in Section 14.1 from the pictures' own coordinates, and checks that key values still appear in the source."""
import math, sys
from fractions import Fraction as Fr
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch14a as g

T = (ROOT / 'source' / 'ch14' / 'same-area-new-shape.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def area(p):
    return abs(sum(Fr(p[i - 1][0]) * Fr(p[i][1]) - Fr(p[i][0]) * Fr(p[i - 1][1]) for i in range(len(p)))) / 2


def shift(p, dx, dy):
    return [(x + dx, y + dy) for x, y in p]


def trick(w, H, low=2):
    """one round, by moving polygons: returns the pieces' areas and the new height"""
    k = Fr(1, w); cut = lambda x: low + k * x
    L = [(0, 0), (w, 0), (w, cut(w)), (0, cut(0))]
    A = [(0, cut(0)), (1, cut(1)), (1, H), (0, H)]
    B = [(1, cut(1)), (w, cut(w)), (w, H), (1, H)]
    assert area(L) + area(A) + area(B) == w * H
    A2, B2 = shift(A, w - 1, 1 - k), shift(B, -1, -k)
    for p in A2[:2] + B2[:2]:
        assert p[1] == cut(p[0])                                              # both rest on the cut again
    assert A2[2][1] - B2[2][1] == 1                                           # A sticks up by exactly one square
    return B2[2][1]


assert trick(g.BAR_W, g.BAR_H, g.CUT_LOW) == 6 - Fr(1, 5) == Fr(29, 5); has(r'5\tfrac45', r'5\times 5\tfrac45=25+4=29')
for w in (3, 5, 8, 10, 12):
    H = Fr(6)
    for r in range(1, w + 1):
        H = trick(w, H); assert H == 6 - Fr(r, w) and w * H == 6 * w - r
    assert H == 5                                                             # exactly one row gone
assert trick(10, 4) == Fr(39, 10) and 4 - Fr(1, 4) == Fr(15, 4); has('answer="3.9"', 'value="3.75"')
# where the loss sits after one round: row 3 is 2 to 2.8 in columns 1 to 4, and two squares share 2 to 3.8 in column 5
assert 4 * (1 - Fr(4, 5)) + (2 - Fr(9, 5)) == 1; has('two squares share the loss')
x = Fr(5)
for _ in range(3): x = trick(12, x)
assert x == Fr(19, 4) and 12 * x == 57; has(r'4\tfrac34', r'12\times 4\tfrac34=57')

# tiles
tw, th = map(Fr, g.TILE); W, H = map(Fr, g.TILED)
assert (W, H) == (Fr(5, 2), Fr(7, 4)) and W / tw == 5 and H / th == 7 and (1 / tw) * (1 / th) == 8 and W * H == Fr(35, 8) == 4 + Fr(3, 8); has(r'\tfrac{35}8=4\tfrac38')

# the room, three ways, and the double layer
assert area(g.ROOM) == 120 == 14 * 6 + 9 * 4 == 9 * 10 + 5 * 6 == 14 * 10 - 5 * 4 == 9 * 4 + 9 * 6 + 5 * 6
assert 14 * 6 + 9 * 10 == 174 == 120 + 9 * 6 and 14 * 10 - 9 * 6 != 120; has('174-54=120')
sides = {abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(g.ROOM, g.ROOM[1:] + g.ROOM[:1])}; assert sides == {14, 6, 5, 4, 9, 10}

# the tilted shape
assert area(g.SLANT) == 18 and (max(x for x, _ in g.SLANT), max(y for _, y in g.SLANT)) == (6, 5) and [Fr(a * b, 2) for a, b in ((4, 1), (2, 3), (5, 2), (1, 4))] == [2, 3, 5, 2]
has('30-12=18', '4 by 1, 2 by 3, 5 by 2 and 1 by 4')

# lens
assert Fr(5, 2) * Fr(3, 2) == Fr(15, 4) == 2 + 1 + Fr(1, 2) + Fr(1, 4) and 2 + Fr(1, 4) == Fr(9, 4)

# check yourself
d = Fr
assert d('3.5') * d('2.4') == d('8.4') and 3 * 2 + d('.5') * d('.4') == d('6.2') and 2 * (d('3.5') + d('2.4')) == d('11.8') and d('3.5') + d('2.4') == d('5.9')
for a, b, c in ((Fr(1, 2), Fr(1, 3), Fr(1, 6)), (Fr(3, 2), Fr(3, 2), Fr(9, 4)), (Fr(3, 4), 4, 3), (Fr(5, 2), 2, 5), (Fr(3, 2), Fr(1, 2), Fr(3, 4))): assert a * b == c
assert 4 * (9 + Fr(1, 4)) == 37 == 6 * 6 + 1

# practice
assert Fr(9, 4) * Fr(4, 3) == 3 and d('.6') * d('.5') == d('.3')
assert area(g.STAGE) == 60 == 12 * 4 + 4 * 3 == 12 * 7 - 2 * 4 * 3 == 5 * 12
assert {k: area(p) for k, p in g.ODD.items()} == {'A': 6, 'B': 6, 'C': 5, 'D': 6}
assert (8 + 3) * (5 + 3) - 40 == 48; has('88-40=48')
assert 8 - Fr(3 * 1, 2) == Fr(13, 2)
# 64 = 65: same pieces (same areas and side lengths), and the gap is a parallelogram of area 1
sq = lambda p: sorted((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 for a, b in zip(p, p[1:] + p[:1]))
for p, q in zip(g.SQ8, g.BOX13): assert area(p) == area(q) and sq(p) == sq(q)
assert sum(map(area, g.SQ8)) == 64 and all(0 <= x <= 13 and 0 <= y <= 5 for p in g.BOX13 for x, y in p)
gap = [(0, 0), (8, 3), (13, 5), (5, 2)]; assert area(gap) == 1 and 13 < math.dist((0, 0), (13, 5)) < 14
thick = max(min(Fr(2, 5) * x if x <= 5 else 2 + Fr(3, 8) * (x - 5), 5) - (Fr(3, 8) * x if x <= 8 else 3 + Fr(2, 5) * (x - 8)) for x in (Fr(i, 10) for i in range(131)))
assert thick == Fr(1, 8) and thick * 13 / math.dist((0, 0), (13, 5)) > .11; has(r'only about <m>\tfrac18</m> of a square')
def inside(q, p):
    s = [(p[i][0] - p[i - 1][0]) * (q[1] - p[i - 1][1]) - (p[i][1] - p[i - 1][1]) * (q[0] - p[i - 1][0]) for i in range(len(p))]
    return all(v > 0 for v in s) or all(v < 0 for v in s)
for shapes, W, H, extra in ((g.SQ8, 8, 8, None), (g.BOX13, 13, 5, gap)):      # an exact cover, no overlaps
    for i, j in product(range(W * 7), range(H * 7)):
        q = (Fr(i, 7) + Fr(1, 97), Fr(j, 7) + Fr(1, 89)); assert sum(inside(q, p) for p in shapes + ([extra] if extra else [])) == 1

# praxis
L, W = Fr(7, 2), Fr(8, 3)
assert L * W == Fr(28, 3) and 3 * 2 + Fr(1, 2) * Fr(2, 3) == Fr(19, 3) and 2 * (L + W) == Fr(37, 3) and L + W == Fr(37, 6)
assert 60 - 2 * d('2.25') == d('55.5') and 60 - d('2.25') == d('57.75') and 60 - 4 * d('2.25') == 51 and 60 - 2 * 3 == 54 and 60 - 3 == 57
assert (2 / Fr(1, 4)) * (Fr(3, 2) / Fr(1, 4)) == 48 and 2 * Fr(3, 2) == 3
print('same-area-new-shape: math ok')
