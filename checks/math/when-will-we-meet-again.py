"""Recomputes the numbers and claims in Section 8.5 and checks that key values still appear in the source."""
import re
from fractions import Fraction as F
from math import prod
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch08' / 'when-will-we-meet-again.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


factors = lambda n: [d for d in range(1, n + 1) if n % d == 0]
gcf = lambda *n: max(set.intersection(*[set(factors(k)) for k in n]))


def lcm(*n):
    k = max(n)
    while any(k % x for x in n):
        k += max(n)
    return k


# play
assert lcm(4, 6) == 12 and [lcm(*p) for p in ((8, 9), (5, 7), (8, 12), (6, 9), (5, 10))] == [72, 35, 24, 18, 10]
assert [lcm(k, 12) for k in range(7, 12)] == [84, 24, 36, 60, 132]; has('132 beats')
for a in range(1, 40):
    for b in range(1, 40):
        m, g = lcm(a, b), gcf(a, b)
        assert g * m == a * b and gcf(m // a, m // b) == 1 and (m == a * b) == (g == 1)
        assert all(k % m == 0 for k in range(1, 3 * m + 1) if k % a == 0 and k % b == 0)
        if a != b:
            assert g == gcf(a, abs(a - b)) and all((a - b) % d == 0 for d in factors(a) if b % d == 0)
            if a < 17 and b < 17:
                A, B = range(a, 2 * m + 1, a), range(b, 2 * m + 1, b)
                assert min(abs(x - y) for x in A for y in B if x != y) == g
            if a < b:
                assert (m == b) == (b % a == 0)

# text
assert F(5, 8) + F(1, 12) == F(17, 24) and lcm(8, 12) == 24 and F(15, 24) == F(5, 8)
assert len(factors(48)) == 10 and len(factors(60)) == 12 and 48 % 5 and gcf(48, 60) == 12 and lcm(48, 60) == 240 and F(48, 60) == F(4, 5)
assert 2**4 * 3 == 48 and 2**2 * 3 * 5 == 60 and 12 * 240 == 48 * 60 == 2880
assert lcm(13, 17) == 221 and 2024 + 221 == 2245 and 2024 - 221 == 1803
assert [lcm(12, k) for k in (2, 3, 4, 5, 6)] == [12, 12, 12, 60, 12] and [lcm(13, k) for k in (2, 3, 4, 5, 6)] == [26, 39, 52, 65, 78]
has('12, 12, 12, 60 and 12', '26, 39, 52, 65 and 78', '2245', '1803')

# lens
assert lcm(6, 10) == 30 and lcm(3, 5) == 15 and lcm(4, 7) == 28 and lcm(8, 12) == 24 and gcf(8, 12) == 4
assert [d for d in factors(12) if 18 % d == 0] == [1, 2, 3, 6] and gcf(7, 9) == 1 and gcf(5, 20) == 5

# check yourself
assert lcm(9, 12) == 36 == 4 * 9 == 3 * 12 and [lcm(*p) for p in ((6, 9), (7, 14), (5, 8), (10, 12))] == [18, 14, 40, 60] and gcf(4, 12) == 4
a, b = 2**3 * 3 * 7, 2**2 * 3**2
assert gcf(a, b) == 2**2 * 3 and lcm(a, b) == 2**3 * 3**2 * 7 and a * b == 2**5 * 3**3 * 7

# practice
got = [(gcf(*p), lcm(*p)) for p in ((18, 24), (14, 15), (9, 36), (120, 108))]
assert got == [(6, 72), (1, 210), (9, 36), (12, 1080)] and 2**3 * 3 * 5 == 120 and 2**2 * 3**3 == 108; has('1,080')
assert (lcm(6, 8), gcf(84, 60), lcm(10, 8), gcf(36, 27)) == (24, 12, 40, 9) and 40 == 4 * 10 == 5 * 8
assert 2 * 2 * 3 * 7 == 84 and 2 * 3 * 3 == 18 and (gcf(84, 18), lcm(84, 18), gcf(40, 28), lcm(40, 28)) == (6, 252, 4, 280)
assert [n for n in range(1, 500) if gcf(n, 24) == 4 and lcm(n, 24) == 120] == [20]
assert gcf(84, 126) == 42 and F(84, 126) == F(2, 3) and (84 // 6, 126 // 6) == (14, 21)
assert lcm(4, 6, 10) == 60 and gcf(4, 6, 10) == 2 and prod((4, 6, 10)) == 240
near = lambda a, b: min(abs(x - y) for x in range(a, 200, a) for y in range(b, 200, b) if x != y)
assert [near(*p) for p in ((6, 10), (5, 8), (8, 12), (9, 15))] == [2, 1, 4, 3]

# Praxis
assert gcf(36, 84) == 12 and lcm(36, 84) == 252 and gcf(72, 90) == 18 and lcm(72, 90) == 360 and (72 // 9, 90 // 9, 72 // 6, 90 // 6) == (8, 10, 12, 15)
assert lcm(4, 10) == 20 and gcf(4, 10) == 2 and lcm(6, 8, 9) == 72 and 6 * 8 * 9 == 432 and lcm(6, 8) == 24
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('when-will-we-meet-again: math ok')
