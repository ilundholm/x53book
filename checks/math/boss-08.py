"""Recomputes the numbers and claims on Chapter 8's Boss Level page and checks that key values still appear in the source."""
import re
from fractions import Fraction as F
from math import isqrt, lcm, gcd
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch08' / 'boss-level.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


factors = lambda n: [d for d in range(1, n + 1) if n % d == 0]
words = lambda xs: ', '.join(map(str, xs[:-1])) + f' and {xs[-1]}'
issq = lambda n: isqrt(n)**2 == n


def dec(q):
    r, d, seen, out = q.numerator % q.denominator, q.denominator, {}, ''
    while r and r not in seen:
        seen[r] = len(out); r *= 10; out += str(r // d); r %= d
    return (out, '') if not r else (out[:seen[r]], out[seen[r]:])


# the show
has('Lamps ' + words(factors(12)), 'seconds ' + words([n for n in range(1, 25) if len(factors(n)) == 2]))
most = {n: len(factors(n)) for n in range(1, 121)}
assert max(most.values()) == 16 and [n for n in most if most[n] == 16] == [120] and most[30] == 8
assert [n for n in most if most[n] == 12] == [60, 72, 84, 90, 96, 108] and 2 * 3 * 5 * 7 == 210
bell = [n for n in range(1, 61) if len(factors(n)) % 2]
assert bell == [n for n in range(1, 61) if issq(n)]; has('seconds ' + words(bell))
sure = set.intersection(*[set(factors(n)) for n in range(1, 2000) if n % 12 == 0 and n % 18 == 0])
assert lcm(12, 18) == 36; has('Lamps ' + words(sorted(sure - {12, 18})))
assert lcm(*range(1, 11)) == 2520 == 42 * 60 and lcm(2520, 11) == 27720 == 7 * 3600 + 42 * 60 and lcm(27720, 12) == 27720 and lcm(27720, 13) == 360360 and 4 < 360360 / 86400 < 4.2
assert [n for n in range(5000, 6000) if n // 10 % 10 == 4 and all(n % k == 0 for k in (8, 9, 11))] == [5544]
assert [100 * x + 40 + 9 - x for x in (9, 7, 5, 3, 1)] == [940, 742, 544, 346, 148] and [v for v in (940, 742, 544, 346, 148) if v % 8 == 0] == [544] and 544 == 8 * 68
assert [t for t in (0, 9, 18) if (t - 9) % 11 == 0] == [9]
assert dec(F(1, 99)) == ('', '01') and dec(F(1, 999)) == ('', '001') and dec(F(11101, 999999)) == ('', '011101')
assert ''.join('1' if n % 2 == 0 or n % 3 == 0 else '0' for n in range(1, 13)) == '011101' * 2
has('0.' + ''.join('1' if issq(n) else '0' for n in range(1, 19)) + '\\ldots')
assert [b * b - a * a for a, b in zip(range(1, 5), range(2, 6))] == [3, 5, 7, 9]
assert [n for n in range(1, 25) if sum(n % k == 0 for k in range(1, 13)) == 1] == [1, 13, 17, 19, 23]

# mixed practice
n = 2**2 * 3 * 11
assert len(factors(n)) == 12 and [k for k in (6, 8, 33, 44) if n % k == 0] == [6, 33, 44] and not issq(n)
assert all(sum(range(k, k + 3)) % 3 == 0 and sum(range(k, k + 4)) % 4 == 2 for k in range(500))
assert gcd(84, 90) == 6 and lcm(84, 90) == 1260 and F(84, 90) == F(14, 15) and dec(F(14, 15)) == ('9', '3')
first = lambda c: next(k for k in range(1, 999) if len(factors(k)) == c)
assert first(9) == 36 and first(7) == 64 and len(factors(256)) == 9
assert lcm(9, 6) == 18 and lcm(18, 7) == 126 == 18 * 7
assert [k for k in range(6000, 7000) if k // 10 % 10 == 3 and k % 45 == 0] == [6030, 6435, 6930]; has('6,030, 6,930 and 6,435')
assert [bool(dec(F(k, 6))[1]) for k in range(1, 6)] == [True, True, False, True, True]
for k in range(1, 600):
    p = k * (k + 1) * (k + 2)
    assert p % 6 == 0 and (p % 24 == 0) == (k % 2 == 0 or (k + 1) % 8 == 0)
assert 7 * 8 * 9 == 504 == 24 * 21

# Praxis
assert [len(factors(k)) for k in (49, 54, 75, 97)] == [3, 8, 6, 2]
assert lcm(45, 60) == 180 and gcd(45, 60) == 15 and 540 % 45 == 540 % 60 == 0 and 105 % 45 and 105 % 60
assert [d for d in (2, 3, 8, 6) if (5304 + 10 * d) % 12 == 0] == [6]
assert lcm(9, 12) == 36 and [dec(q) for q in (F(7, 40), F(9, 60), F(13, 125))] == [('175', ''), ('15', ''), ('104', '')] and dec(F(5, 24))[1]
assert {lcm(a, 300 // a) for a in factors(300) if gcd(a, 300 // a) == 5} == {60} and 15 * 20 == 300
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('boss-08: math ok')
