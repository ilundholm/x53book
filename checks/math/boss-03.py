"""Recomputes the Chapter 3 Boss Level by really listing small slideshows, and checks that key values still appear in the source."""
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch03b as g

T = (ROOT / 'source' / 'ch03' / 'boss-level.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


YEAR = F(1461, 4) * 86400
num = lambda bits: sum(2 ** k for k, b in enumerate(bits) if b)
# every picture on small screens, listed; numbers run 0, 1, 2, ... with none missing; opposites add up to the last number
for px in (1, 2, 3, 4, 9):
    pics = list(product((0, 1), repeat=px)); assert len(set(pics)) == 2 ** px and sorted(map(num, pics)) == list(range(2 ** px))
    assert all(num(p) + num([1 - b for b in p]) == 2 ** px - 1 for p in pics)
    if px > 1:
        assert len(pics) == 2 * len(list(product((0, 1), repeat=px - 1)))
heart = [c == '#' for c in ''.join(g.HEART)]
assert num(heart) == 4685802 and round(4685802 / 86400) == 54 and 30 * 60 == 1800
has('picture number 4,685,802', 'about 54 days', 'only 1800 pictures')
# at 60 a second for half a minute, only pixels below 2^11 have changed: the first two rows and one pixel of the third, and the second row slowly
assert 2 ** 10 < 1800 < 2 ** 11

assert 2 ** 5 == 32 and 2 ** 10 == 1024 and 2 ** 25 == 1024 * 1024 * 32 == 33554432 and 24 * 24 == 576 and 1000 * 24 == 24000
assert 10 ** 6 + 2 * 24000 + 576 == 1048576 == 1024 ** 2 and 1048576 * 30 == 31457280 and 1048576 * 2 == 2097152 and 31457280 + 2097152 == 33554432
has('33,554,432 pictures', '1,048,576', r'31{,}457{,}280', r'2{,}097{,}152', 'add up to 33,554,431')
assert 389 < 33.6 * 11.6 < 391 and round(2 ** 25 / 86400) == 388 and 2 ** 11 == 2048 and 388 * 2048 == 794624 and 2150 < 2 ** 36 / YEAR < 2200 and 36 - 25 == 11
assert 2 ** 5 * 5 == 160 == 32 * 5 and 2 ** (5 * 5) == 32 ** 5 == (2 ** 5) ** 5
n = 2 ** 100
assert n > 10 ** 30 and round(F(n, 10 ** 30), 2) == F('1.27') and round(F(10 ** 30, 3 * 10 ** 7) / 10 ** 22) == 3
assert 10 ** 12 < F(10 ** 30) / YEAR / F('1.4e10') < 10 ** 13 and 10 ** 12 < n / YEAR / F('1.4e10') < 10 ** 13             # trillions of times the age of the universe
assert 10 ** 30 // 10 ** 18 == 10 ** 12 and round(10 ** 12 / YEAR / 1000) == 32

# teach it
assert 2 ** 3 == 8 and 2 ** 2 == 4 and 3 * 8 == 8 * 3

# mixed practice
assert 4 * 6 == 24 and 24 * 3 == 72 and divmod(72, 5) == (14, 2)
(a, b), (c, d) = g.AREA
assert a * c == 600 and b * d == 24 and b == 6 and c * b == 120 == d * a and (a + b) * (c + d) == 864 == 600 + 120 + 120 + 24 and (c + d, a + b) == (24, 36)
assert 25 * 36 == 900 == 100 * 9 == 750 + 150 and 25 * 31 == 775 and all(31 % k for k in range(2, 31))


def ways(t):
    if len(t) == 1:
        return [t[0]]
    return [x + y if t[k] == '+' else x * y for k in range(1, len(t), 2) for x in ways(t[:k]) for y in ways(t[k + 1:])]


assert set(ways([2, '*', 3, '+', 4, '*', 5])) == {26, 46, 50, 70} and 2 * 3 + 4 * 5 == 26 and 2 * (3 + 4 * 5) == 46 and (2 * 3 + 4) * 5 == 50 and 2 * (3 + 4) * 5 == 70
assert 999 * 47 == 46953 == 47000 - 47
assert F(10) ** 6 * F(10) ** -4 == 100 and F(10) ** 9 * F(10) ** -4 == 10 ** 5 and 100 < 330 / 3 and 11 < 10 ** 5 / 8849 < 12
assert 10 ** 6 // 10 ** 4 == 100 and F(6, 4) == F(3, 2) and 2 * 3600 + 46 * 60 + 40 == 10000 and 40 * 60 == 2400 and 10 * 60 == 600

# praxis
assert 5 * 8 + 8 == 48 == 6 * 8 == 6 * 5 + 6 * 3 and 6 * 47 == 282 and 30 * 47 == 1410 and 282 + 1410 == 1692 == 36 * 47 and 3 * 47 == 141 and 30 * 40 == 1200
assert 6 + 2 * (5 - 2) ** 2 == 24 and (6 + 2) * 9 == 72 and 6 + 6 ** 2 == 42 and 6 + 2 * 6 == 18
assert F('3.08') * F(10) ** -2 == F('0.0308') == F('30.8') / 1000 and F('3.8') / 100 == F('0.038') and 4 * 6 == 4 * (2 * 3)
has('answer="24"', 'value="72"', 'value="42"')
print('boss-03: math ok')
