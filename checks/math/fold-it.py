"""Recomputes the numbers and claims in Fold It."""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch05' / 'fold-it.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


for a in range(0, 15):                                            # the Renaming Rule, and one simplest form each
    for b in range(1, 15):
        for n in range(1, 8):
            assert F(n * a, n * b) == F(a, b) == a * n * F(1, n * b)
            assert (F(n * a, n * b).numerator, F(n * a, n * b).denominator) == (a // gcd(a, b), b // gcd(a, b))
assert F(3, 4) != F(5, 6) and F(5, 6) > F(3, 4) and F(6, 8) == F(9, 12) == F(3, 4) == F(18, 24)
assert F(2, 3) == F(4, 6) == F(8, 12) and F(1, 2) == F(4000, 8000) == F(50, 100) == F(3, 6)

# creases
seen = set()
for k, new in ((1, 1), (2, 2), (3, 4), (4, 8)):
    now = {F(i, 2**k) for i in range(1, 2**k)}
    assert len(now) == 2**k - 1 and len(now - seen) == new and all(x.denominator == 2**k and x.numerator % 2 for x in now - seen)
    seen = now
assert all(2**k % 3 for k in range(1, 200)); has('1, 3, 7 and 15')

assert F(18, 24) == F(9, 12) == F(3, 4) and F(3, 4) == F(9, 12)
assert F(7, 10) == F(14, 20) and F(3, 4) == F(15, 20) and all(m % 3 == 0 == m % 4 for m in (12, 24, 36, 120))
assert F(5, 2) / 4 == F(5, 8)

# check yourself
assert F(3, 5) == F(12, 20) and 3 + 15 == 18
assert [F(x) == F(6, 9) for x in ('2/3', '3/6', '10/15', '8/11', '60/90')] == [True, False, True, False, True]
assert F(42, 56) == F(3, 4) and gcd(3, 4) == 1 and 42 // 2 == 21 and 56 // 2 == 28 and 42 // 7 == 6 and 56 // 7 == 8
assert [m % 6 == 0 == m % 8 for m in (24, 32, 48, 240)] == [True, False, True, True]
assert F(2, 5) == F(6, 15)

# practice
assert F(5, 7) == F(10, 14) == F(15, 21) == F(50, 70)
assert F(16, 24) == F(8, 12) == F(4, 6) == F(2, 3) == F(32, 48)
assert F(36, 48) == F(18, 24) == F(9, 12) == F(3, 4) and gcd(36, 48) == 12
assert lcm(4, 6, 10) == 60 and [F(3, 4) * 60, F(5, 6) * 60, F(7, 10) * 60] == [45, 50, 42] and 4 * 6 * 10 == 240
assert F(4, 6) == F(6, 9) == F(12, 18)
assert F(15, 600) == F(1, 40) == F(5, 200)
assert F(15, 20) == F(6, 8) and F(12, 16) == F(6, 8)
assert F(3, 5) == F(6, 10) == F(9, 15) == F(12, 20)
assert [n for n in range(1, 99) if 2 * n + 3 * n == 40] == [8] and F(16, 24) == F(2, 3)
hit = lambda t: [n for n in range(1, 500) if F(1 + n, 4 + n) == t]
assert (hit(F(1, 2)), hit(F(2, 3)), hit(F(9, 10)), hit(F(1))) == ([2], [5], [26], [])

# praxis
assert [F(x) == F(18, 30) for x in ('8/20', '9/20', '6/15', '21/35')] == [False, False, False, True] and F(18, 30) == F(3, 5)
assert F(35, 84) == F(5, 12) and F(35, 84).denominator == 12
assert (2 + 3, 5 + 3) == (5, 8) and (1 + 3, 7 + 3) == (4, 10) and (3 + 3, 8 + 3) == (6, 11) and F(9, 24) == F(3, 8)
print('fold-it: math ok')
