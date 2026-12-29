"""Recomputes the numbers and claims in Boss Level: Fifty-Two Hoodies."""
from fractions import Fraction as F
from itertools import product
from math import ceil
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch07' / 'boss-level.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


D = F
# pour
P, Q = (12 * F(1, 3), 12 * F(2, 3)), (8 * F(5, 8), 8 * F(3, 8))
assert P == (4, 8) and Q == (5, 3)
r, y = P[0] + Q[0], P[1] + Q[1]
assert (r, y) == (9, 11) and F(9, 20) > F(2, 5) and F(12, 3) == 4 and F(8, 8) == 1 and F(6, 11) != F(9, 20)
need = r * F(3, 2)
assert need == D('13.5') and need - y == D('2.5') and r + need == D('22.5')
assert D('22.5') / F(3, 8) == 60 and D('22.5') - 52 * F(3, 8) == 3 == 8 * F(3, 8)
# least addition: adding red as well only costs more
assert all((r + a) * F(3, 2) - y + a >= D('2.5') for a in (F(k, 10) for k in range(50)))

# buy
packs = {5: 61, 12: 150, 20: 230}
assert [F(v, k) for k, v in packs.items()] == [D('12.2'), D('12.5'), D('11.5')]
opts = sorted({(61 * a + 150 * b + 230 * c, a, b, c) for a, b, c in product(range(13), range(7), range(5)) if 5 * a + 12 * b + 20 * c >= 52})
assert opts[0] == (610, 0, 1, 2) and opts[1][0] == 624 and 3 * 230 == 690

# work
tot = lambda n: 40 + F(104, n)
assert 52 * 2 == 104 and (tot(4), tot(8)) == (66, 53) and F(104, 4) == 26 and F(104, 8) == 13 and 66 - 53 == 13
assert F(104, 5) == D('20.8') and ceil(F(104, 5)) == 21 and tot(21) <= 45 < tot(20) and all(tot(n) > 40 for n in range(1, 999))

# price and sale
assert F(610 + 14, 52) == 12 and 12 / D('0.6') == 20 and 20 - 12 == 8 == F(40, 100) * 20 and D('1.4') * 12 == D('16.8')
assert abs(D('4.8') / D('16.8') - D('0.286')) < D('0.0005')
assert D('0.8') * D('0.75') == D('0.6') and D('0.6') * 20 == 12 and 20 * D('0.55') == 11
money, gift = 40 * 20 + 12 * 12, 40 * 8
assert money == 944 and gift == 320 == money - 624 and round(gift / money * 100, 1) == 33.9 and 0 < F(gift, money) < F(40, 100) and F(gift, money) > F(20, 100)
total = 624 / D('0.65')
p = (total - 800) / 12
assert total == 960 and p == 13 + F(1, 3) and 1 - p / 20 == F(1, 3) and F(960 - 624, 960) == D('0.35') and 960 - 624 == 336

# mixed
assert D('10.5') / 3 * 2 == 7 and F(7, 4) == D('1.75') and F(2, 4) * 60 == 30 and D('1.75') * 60 == 105
assert F(15, 6) * 4 == 10 and F(15, 12) * 4 == 5
assert D('1.08') * D('0.65') == D('0.702') and D('0.702') * 120 == D('84.24') and 1 - D('0.702') == D('0.298')
assert 90 / D('1.2') == 75 and 90 * D('0.8') == 72 and F(90, 6) == 15
kai, lou = (lambda w: 25 * w), (lambda w: 40 + 15 * w)
assert kai(4) == lou(4) == 100 and (kai(8), lou(8)) == (200, 160)
assert F(4, 5) * 8 == D('6.4') and 4 + 3 == 7 and 4 + 5 == 9 and F(4, 5) * 10 == 8
assert F(2, 5) == D('0.4') and round(200 / 3) == 67 and F(3 - 2, 2) == F(1, 2)
j = F(4)
seen = []
for _ in range(2):
    j -= j * F(2, 10)
    seen.append(j / 10 * 100)
assert seen == [32, D('25.6')] and 40 - 32 == 8 and 32 - D('25.6') == D('6.4')

# praxis
assert 40 * F(7, 10) == 28; has('answer="28"')
assert D('7') / D('2.5') * 4 == D('11.2') and D('7') / D('2.5') == D('2.8') and 7 + D('1.5') == D('8.5')
assert F(26, 40) * 100 == 65 and D('0.26') * 40 == D('10.4') and 40 - 26 == 14; has('answer="65"')
assert 40 * D('1.5') == 60 and 60 / 2 == 30
assert F(20, 8) == D('2.5') == F(10, 4) != F(21, 9)
print('boss-07: math ok')
