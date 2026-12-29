"""Recomputes the volumes, surface areas and claims in Section 15.2, mostly by building piles of little cubes and counting."""
import math, sys
from fractions import Fraction as Fr
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch15 as g

T = (ROOT / 'source' / 'ch15' / 'fill-it-or-wrap-it.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


DIR = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
box = lambda a, b, c: set(product(range(a), range(b), range(c)))
skin = lambda s: sum((x + i, y + j, z + k) not in s for x, y, z in s for i, j, k in DIR)
touch = lambda s: sum((x + i, y + j, z + k) in s for x, y, z in s for i, j, k in DIR) // 2
boxes = lambda n: [(a, b, n // a // b) for a in range(1, n + 1) for b in range(a, n + 1) if n % (a * b) == 0 and n // a // b >= b]


def sa(a, b, c):
    return 2 * (a * b + a * c + b * c)


for n in (24, 64, 36, 72, 27):
    for b in boxes(n):
        s = box(*b); assert skin(s) == sa(*b) == 6 * n - 2 * touch(s)
best = lambda n: (min(boxes(n), key=lambda b: sa(*b)), max(boxes(n), key=lambda b: sa(*b)))
assert boxes(24) == [(1, 1, 24), (1, 2, 12), (1, 3, 8), (1, 4, 6), (2, 2, 6), (2, 3, 4)] and best(24) == ((2, 3, 4), (1, 1, 24)) and sa(2, 3, 4) == 52 and sa(1, 1, 24) == 98
assert best(64) == ((4, 4, 4), (1, 1, 64)) and sa(4, 4, 4) == 96 and sa(1, 1, 64) == 258
assert best(36) == ((3, 3, 4), (1, 1, 36)) and sa(3, 3, 4) == 66 and sa(1, 1, 36) == 146
has('with 52 squares', 'with 98.', '(96)', '(258)', '(66)', '(146)', 'There are six.')
assert touch(box(1, 1, 24)) == 23 and touch(box(2, 3, 4)) == 46 == 6 * 3 + 8 * 2 + 12 and 144 - 52 == 92; has('the other 92', '18+16+12=46')
assert 98 / 52 > 1.88                                             # "almost twice as much"
assert sa(3, 3, 3) == 54 and [sa(*b) for b in [(2, 6, 6), (1, 8, 9), (3, 4, 6), (2, 4, 9)]] == [120, 178, 108, 124] and best(72)[0] == (3, 4, 6)
has('(120 squares)', '178 squares', '108 squares', '(124 of them)')
assert sa(1, 1, 5) == sa(1, 2, 3) == 22


# fractions: fill with little cubes of edge 1/n and count
def fill(*e):
    n = math.lcm(*(Fr(x).denominator for x in e)); return Fr(math.prod(int(Fr(x) * n) for x in e), n ** 3)


assert fill(Fr(5, 2), Fr(3, 2), 3) == Fr(45, 4) == Fr(90, 8) and 5 * 3 * 6 == 90; has(r'90\div 8=11\tfrac14')
assert fill(Fr(7, 2), 2, Fr(3, 2)) == Fr(21, 2) and sa(Fr(7, 2), 2, Fr(3, 2)) == Fr(61, 2) and 6 + Fr(1, 2) * Fr(1, 2) == Fr(25, 4); has('answer="10.5"', 'value="30.5"', 'value="6.25"')
assert fill(Fr(2, 3), Fr(4, 3), 2) == Fr(48, 27) == Fr(2, 3) * Fr(4, 3) * 2 and 2 * 4 * 6 == 48
assert fill(Fr(3, 4), 2, Fr(4, 3)) == 2 and Fr(3, 4) + 2 + Fr(4, 3) == 4 + Fr(1, 12) and Fr(3, 4) * 2 * Fr(3, 2) == Fr(9, 4)
assert 5 / (Fr(5, 2) * Fr(5, 4)) == Fr(8, 5); has(r'1\tfrac35')
assert Fr(4 * 3, 2) * 6 == 36 and Fr(3, 2) ** 2 * 4 == 9 and round(9 * math.pi, 1) == 28.3; has('28.3')

# Milo sees 26 squares; the box holds 24
assert 4 * 3 + 4 * 2 + 3 * 2 == 26 and len(box(4, 3, 2)) == 24
assert 5 * 4 * 3 == 60 and sa(5, 4, 3) == 94; has('94 square inches')
# the stairs, as a pile of foot cubes: x 0..3 wide, y depth, z height
st = {(x, y, z) for x in range(4) for y in range(6) for z in range(4) if z < (4 if y >= 3 else 2)}
assert len(st) == 72 and skin(st) - 24 == 92 and 36 + 24 + 16 + 16 == 92 and len(st) / 4 == 18; has('92 square feet')
sh = g.STAIR; assert abs(sum(sh[i - 1][0] * sh[i][1] - sh[i][0] * sh[i - 1][1] for i in range(len(sh)))) / 2 == 18
# two gift boxes
assert sa(6, 4, 2) == 88 and [sa(6, 4, 4), sa(6, 8, 2), sa(12, 4, 2)] == [128, 152, 160] and 176 - 48 == 128; has('152 with the 6 by 2', '160 with the 4 by 2')
assert abs(math.pi / 4 - .785) < .001 and round(100 * (1 - math.pi / 4)) == 21 and round(100 * math.pi / 4) == 79
assert 5 * 6 * 8 == 240 and 60 == 2 * 30
b = box(3, 3, 3); assert skin(b) == 54 == skin(b - {(0, 0, 0)}) and skin(b - {(1, 1, 0)}) == 58; has('goes up by 4, to 58')
# three pyramids: each point of the cube leaves through exactly one of the far faces, a third each; and the turn (x, y, z) -> (y, z, x) moves one to the next
N = 24; cnt = [0, 0, 0]
for p in product(range(N), repeat=3):
    q = [Fr(2 * v + 1, 2 * N) + Fr(k, 1000) for k, v in enumerate(p)]; far = [1 - v for v in q]; cnt[far.index(max(far))] += 1
assert max(cnt) - min(cnt) < .1 * sum(cnt)
cyc = lambda f: {(y, z, x) for x, y, z in f}
F = [set(f) for f in g.OPP3]; assert cyc({g.P0}) == {g.P0} and cyc(F[0]) in F[1:] and cyc(cyc(F[0])) in F[1:] and cyc(F[0]) != cyc(cyc(F[0]))
assert 216 // 3 == 72 == 36 * 6 // 3
# Praxis
assert sa(5, 5, 5) == 150 and 5 ** 3 == 125 and sa(10, 6, 4) == 248 and 248 - 60 == 188 and 10 * 6 * 4 == 240 and 80 + 48 == 128
assert 24 * 9 == 216 == 432 / 2 and (6 + 8 + 10) * 9 + 2 * 24 == 264; has('264')
print('fill-it-or-wrap-it: math ok')
