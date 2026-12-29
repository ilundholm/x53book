"""Recomputes the numbers and claims in Section 6.3 and checks that key values still appear in the source."""
from fractions import Fraction as F
from math import lcm
from pathlib import Path

R = Path(__file__).resolve().parents[2]
T = (R / 'source' / 'ch06' / 'how-many-fit.ptx').read_text(encoding='utf-8')
W = (R / 'assets' / 'widgets' / 'how-many-fit.html').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def fit(v, c):
    """lay copies of c along v: whole groups, the leftover in units, and the leftover as a part of a group"""
    v, c = F(v), F(c)
    n = 0
    while (n + 1) * c <= v:
        n += 1
    left = v - n * c
    bits = lcm(v.denominator, c.denominator)
    part = F(int(left * bits), int(c * bits))                                    # counted in equal bits
    assert (n + part) * c == v and n + part == v / c == v * F(c.denominator, c.numerator)
    return n, left, part


# the five videos
assert '[[[6, 1], [3, 4]], [[3, 1], [2, 3]], [[5, 4], [1, 2]], [[2, 1], [3, 5]], [[1, 2], [3, 4]], null]' in W
assert fit(6, F(3, 4)) == (8, 0, 0)
assert fit(3, F(2, 3)) == (4, F(1, 3), F(1, 2)); has(r'4\frac12')
assert fit(F(5, 4), F(1, 2)) == (2, F(1, 4), F(1, 2))
assert fit(2, F(3, 5)) == (3, F(1, 5), F(1, 3)) and 2 / F(1, 5) == 10
assert fit(F(1, 2), F(3, 4)) == (0, F(1, 2), F(2, 3))
assert (18 / 3, 6 * F(2, 3)) == (6, 4)                                           # the paper version

# the theorems, over many fractions
for b in range(1, 7):
    for a in range(1, 13):
        for c in range(1, 9):
            assert F(a, b) / F(c, b) == F(a, c)
            for d in range(1, 7):
                assert F(a, b) / F(c, d) == F(a, b) * F(d, c) and 1 / F(c, d) == F(d, c)
                assert (F(a, b) / F(c, d)) * (F(c, d) / F(a, b)) == 1
                fit(F(a, b), F(c, d))
assert F(6, 7) / F(2, 7) == 3 and 6 / F(1, 4) == 24 and 24 / 3 == 8 == 6 * F(4, 3)
assert 6 / F(3, 4) == 8 == 6 / 3 * 4 and F(3, 2) / F(3, 5) == F(5, 2) and F(3, 2) / 3 == F(1, 2) and F(1, 2) / 3 == F(1, 6)

# lens
assert fit(2, F(3, 8)) == (5, F(1, 8), F(1, 3)) and 8 / F(1, 2) == 16
assert F(8, 15) / F(2, 5) == F(4, 3) == F(40, 30) and F(4, 3) * F(2, 5) == F(8, 15)
assert F(3, 4) / F(2, 5) == F(15, 8) and F(30, 40) == F(3, 4) and (30 / 2, 40 / 5) == (15, 8)
assert 5 / F(1, 2) == 10 and F(5, 2) == 2 + F(1, 2)

# check yourself
assert fit(4, F(2, 5)) == (10, 0, 0) and F(2, 5) * 4 == F(16, 10); has('answer="10"')
assert fit(3, F(4, 5)) == (3, F(3, 5), F(3, 4)) and F(4, 5) * 3 == 2 + F(2, 5)
assert all(10 / F(a, b) > 10 for b in range(2, 30) for a in range(1, b))
assert len({3 / F(1, 4), F(1, 4) / 3, 3 * F(1, 4), 3 - F(1, 4)}) == 4
assert 8 / F(2, 3) == 12 == 8 / 2 * 3 and 5.3 < 8 * 2 / 3 < 5.4; has('answer="12"')
q = F(3, 4) / F(2, 5)
assert [x == q for x in (F(3, 4) * F(5, 2), F(4, 3) * F(2, 5), F(15, 8), F(2, 5) / F(3, 4))] == [True, False, True, False] and F(2, 5) / F(3, 4) < 1

# practice
assert [5 / F(1, 3), F(1, 3) / 5, F(5, 6) / F(1, 4), F(9, 4) / F(3, 2)] == [15, F(1, 15), 3 + F(1, 3), F(3, 2)]
assert fit(F(5, 3), F(2, 3)) == (2, F(1, 3), F(1, 2)) and 4 / F(2, 3) == 6
assert fit(F(7, 4), F(1, 2)) == (3, F(1, 4), F(1, 2))
assert fit(F(1, 2), F(1, 3)) == (1, F(1, 6), F(1, 2)) and F(1, 2) * F(1, 3) == F(1, 6)
assert F(3, 4) / F(1, 2) == F(3, 2) and F(1, 2) / F(3, 4) == F(2, 3)
assert F(2, 3) / 4 == F(2, 12) == F(1, 6)
assert F(15, 2) / F(5, 8) == 12 and F(15, 2) / 5 == F(3, 2)
for n in [F(k) for k in range(2, 40)] + [F(3, 2), F(7, 3)]:
    x = n / ((n - 1) / n)
    assert x - n == x / n and x == n + 1 + 1 / (n - 1)
assert [n / F(n - 1, n) for n in (2, 3, 4, 5)] == [4, 4 + F(1, 2), 5 + F(1, 3), 6 + F(1, 4)] and F(9, 2) - F(3, 2) == 3 == F(9, 2) / F(3, 2)
# and it's the only number for each n: x - n = x/n has one solution
assert all([x for x in {F(a, b) for a in range(1, 80) for b in range(1, 9)} if x - 3 == x / 3] == [F(9, 2)] for _ in (0,))

# Praxis
assert 2 / F(1, 4) == 8 and F(2, 4) == F(1, 2)
assert fit(F(5, 4), F(1, 2)) == (2, F(1, 4), F(1, 2))
assert 9 / F(3, 4) == 12 and 9 * F(3, 4) == F(27, 4) == F('6.75') and 9 / 3 == 3 and 9 * 4 == 36
n = F(7); v = [n * F(2, 3), n / F(3, 2), n / F(2, 3), n]; assert max(v) == v[2] and v[0] == v[1] and v.count(max(v)) == 1
print('how-many-fit: math ok')
