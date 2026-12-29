"""Recomputes Section 4.4 with exact fractions, and checks that key values still appear in the source."""
import re, sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch04 as g

T = (ROOT / 'source' / 'ch04' / 'dividing-by-nothing.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def machine(n, d, limit=10 ** 5):      # subtract d until nothing is left; None if it never ends
    n, d, c = F(n), F(d), 0
    while n > 0 and c < limit:
        n -= d; c += 1
    return c if n == 0 else None


assert [machine(12, d) for d in (6, 4, 3, 2, 1, '0.5', '0.25', '0.1', '0.01', '0.001')] == [2, 3, 4, 6, 12, 24, 48, 120, 1200, 12000] and machine(12, 0) is None and machine(0, 3) == 0
has('The counts are 24 and 48', 'the count would be 12,000')
pool = [F(a, b) for a in range(-40, 41) for b in (1, 2, 3, 4)]
fits = lambda n, d: {x for x in pool if x * d == n}
assert fits(0, 5) == {0} and fits(5, 0) == set() and fits(0, 0) == set(pool) and fits(7, 7) == {1}
assert F(12) / F('0.00001') == 1200000; has('1,200,000')

# solve it or send it back
assert 3 * 5 * 14 == 210 and F(3 * 84 + 45, 5) == F(594, 10) and 6 * 40 * 30 == 7200 and 6 * 40 / 30 == 8; has('59.40 dollars', '210 dollars')
assert 56 / 8 == 7

# check yourself
assert machine(5, '0.25') == 20 and 5 * F('0.25') == F('1.25') and 5 - F('0.25') == F('4.75') and F(4 * 13 + 8, 6) == 10 and F(4 * 21, 6) == 14 and F(21, 6) == F(7, 2) and divmod(90, 8) == (11, 2)
has('answer="20"', 'answer="10"', 'answer="4"')

# practice
o = ''.join(g.zero_graph()[0].o)
pts = [(round((float(x) - 60) / 41, 3), round((246 - float(y)) / 8.6, 3)) for x, y in re.findall(r'cx="([\d.]+)" cy="([\d.]+)"', o)]
assert pts == [(d, 24 / d) for d in (1, 2, 3, 4, 6, 8)] and machine(24, '0.5') == 48
assert (8 * 24 - 12) / 9 == 20 and 8 * 24 == 192 and 300 / 25 == 12 and 40 - 33 == 7
assert F(12) / F('0.0000000001') == 12 * 10 ** 10 == 120 * 10 ** 9 > 10 ** 10 and '0.0000000001'.count('0') == 10
for n in (7, 99, 10 ** 10, 987654321987):
    k = len(str(n)); assert 12 * 10 ** k > n

# Praxis
assert divmod(135 + 15, 48) == (3, 6) and 3 * 48 == 144 >= 135 and 4 * 400 == 1600
print('dividing-by-nothing: math ok')
