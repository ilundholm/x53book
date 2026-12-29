"""Recomputes the scaling facts, prices and traps in Section 15.3, and checks that key values still appear in the source."""
import math, sys
from fractions import Fraction as Fr
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch15 as g

T = (ROOT / 'source' / 'ch15' / 'twice-as-big.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


DIR = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
skin = lambda s: sum((x + i, y + j, z + k) not in s for x, y, z in s for i, j, k in DIR)
grow = lambda s, k: {(x * k + a, y * k + b, z * k + c) for x, y, z in s for a, b, c in product(range(k), repeat=3)}
sa = lambda a, b, c: 2 * (a * b + a * c + b * c)

# the statue, block by block
man = {(x, 0, z) for x, z in g.MAN}; assert len(man) == 11
for k in (2, 3, 4):
    b = grow(man, k); assert len(b) == 11 * k ** 3 and skin(b) == skin(man) * k * k and sum(z == 0 for _, _, z in b) == 2 * k * k
assert 11 * 8 == 88 and 11 * 27 == 297 and 22 == 2 * 11; has('88 blocks and 297 blocks', 'budgeted for 22 blocks')
# how tall before cracking: the load per square foot may be 4 times the original's (5.5)
load = lambda k, m: (7 * k ** 3 + 4 * k ** 3 * m * m) / (2 * k * k * m * m)
q = [Fr(i, 4) for i in range(4, 33)]
assert load(Fr(1), Fr(1)) == Fr(11, 2) and max(k for k in q if load(k, Fr(1)) <= 22) * 5 == 20 and max(k for k in q if load(k, Fr(3, 2)) <= 22) * 5 == 30
has('20 feet with the usual legs, and 30 feet with the widest ones', r'64\div 16=4')
W = (ROOT / 'assets' / 'widgets' / 'twice-as-big.html').read_text(encoding='utf-8'); assert 'LIMIT = 4' in W and 'max="1.5"' in W

assert 8 * 12 == 96 == 4 * 24 and 16 * 16 == 256 == 4 * 64 and 2 * 64 == 128 and round(math.sqrt(128), 1) == 11.3; has('128 square inches of pan, not 256', '11.3')
assert 24 ** 2 == 576 and 24 ** 3 == 13824; has(r'\tfrac1{576}', '13,824')
assert 10 ** 3 / 10 ** 2 == 10
assert Fr(9, 10) ** 3 == Fr(729, 1000) and 20 * 10 * 5 == 1000 and Fr(18 * 9 * 9, 2) == 729; has('27.1% less')
assert Fr(5, 4) ** 3 == Fr(1953125, 1000000); has('1.953125', '95% more')
assert 2 * 3 * 4 == 24 and [48, 96, 192] == [24 * 2 ** i for i in (1, 2, 3)]; has('take it to 96 and then 192')
# triangles made of copies: areas
assert all(sum(2 * (k - 1 - j) + 1 for j in range(k)) == k * k for k in range(1, 6))
# Check Yourself
assert 5 ** 3 == 125 and 5 * 9 == 45 and 5 * 3 == 15 and 225 == 15 ** 2 and 5 * 27 == 135 and 64 // 8 == 8 and Fr(6 ** 3, 6 ** 2) == 6
has('answer="125"', 'answer="45"')
# Practice
assert 3 * 4 * 5 == 60 and sa(3, 4, 5) == 94 and 6 * 8 * 10 == 480 and sa(6, 8, 10) == 376; has('376 square inches')
L = {(0, 0), (1, 0), (0, 1)}; big = {(2 * x + a, 2 * y + b) for x, y in L for a in (0, 1) for b in (0, 1)}; mid = {(1, 1), (2, 1), (1, 2)}
assert len(big) == 12 and mid <= big
isL = lambda s: len(s) == 3 and max(x for x, _ in s) - min(x for x, _ in s) == 1 == max(y for _, y in s) - min(y for _, y in s)
assert isL(mid) and all(isL({(2 * x + a, 2 * y + b) for a in (0, 1) for b in (0, 1)} - mid) for x, y in L)
assert 8 * 24 == 192 == 16 * 12 and 2 * 24 ** 3 == 27648 == 16 * 1728; has('27{,}648')
assert 27 / 9 == 3 and Fr(6, 3) * 5 == 10 and 4 ** 2 == 16 and 4 ** 3 == 64 and 3 ** 3 == 27 and 9 * 40 == 360; has('360 square inches')
assert Fr(12, 6) ** 2 * 12 == 48 and 36 < 48; has('$48')
assert 1.25 ** 3 < 2 < 1.26 ** 3 and round(1.25 ** 3, 3) == 1.953 and round(1.26 ** 3, 4) == 2.0004 and math.floor(2 ** (1 / 3) * 10 ** 4) == 12599 and 8 / 2 == 4
has('1.2599', r'1.26^3\approx 2.0004')
# Praxis
assert 2 * (4 + 6) == 20 and 4 * 6 == 24 and 2 * (2 + 3) == 10 and 2 * 3 == 6 and 3 ** 2 == 9 and sa(8, 8, 8) == 4 * sa(4, 4, 4) and 8 ** 3 == 512 and 4 ** 4 == 256
has('answer="9"', '8^3=512')
print('twice-as-big: math ok')
