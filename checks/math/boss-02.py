"""Recomputes the numbers and claims in the Chapter 2 Boss Level."""
from fractions import Fraction as F
from itertools import accumulate, product
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch02' / 'boss-level.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def leads(n):
    return {sum(s * k for s, k in zip(p, range(1, n + 1))) for p in product((1, -1), repeat=n)}


assert list(accumulate([1, -2, -3, 4, -5])) == [1, -1, -4, 0, -5] and 1 + 4 == 5 and 2 + 3 + 5 == 10
assert -5 - (-3) + 3 == 1 == 1 - 2 + 3 + 4 - 5
assert leads(3) == set(range(-6, 7, 2)) and leads(4) == set(range(-10, 11, 2)) and all(v % 2 for v in leads(5)) and max(leads(5)) == 15
assert [n for n in range(1, 15) if 0 in leads(n)] == [3, 4, 7, 8, 11, 12]
tot = [n * (n + 1) // 2 for n in range(1, 13)]
assert tot == [1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66, 78]; has('1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66 and 78')
assert [n for n, t in enumerate(tot, 1) if t % 2] == [1, 2, 5, 6, 9, 10]
sols = lambda t, d: [(a, t - a) for a in range(t + 1) if a - (t - a) == d]
assert sols(36, 10) == [(23, 13)] and sum(range(1, 41)) == 820 and sols(820, 304) == [(562, 258)] and 820 - 304 == 516
assert 3 == 1 + 2 and 1 + 4 == 2 + 3 and 1 + 6 + 7 == 2 + 3 + 4 + 5 == 14 and 8 + 1 + 7 + 2 == 6 + 3 + 5 + 4 == 18
assert all(k - (k + 1) - (k + 2) + (k + 3) == 0 for k in range(200)) and list(accumulate([5, -6, -7, 8])) == [5, -1, -8, 0]


def can_tie(n):                               # subset sums, for longer games
    t = n * (n + 1) // 2
    if t % 2:
        return False
    s = 1
    for k in range(1, n + 1):
        s |= s << k
    return bool(s >> (t // 2) & 1)


assert all(can_tie(n) == (n % 4 in (0, 3)) for n in range(1, 130)) and can_tie(100) and not can_tie(101)


def greedy(n, want):
    won = []
    for k in range(n, 0, -1):
        if k <= want:
            won.append(k); want -= k
    return won, want


assert greedy(10, 38) == ([10, 9, 8, 7, 4], 0) and 10 + 9 + 8 + 7 == 34
assert all(greedy(n, w)[1] == 0 for n in range(1, 25) for w in range(n * (n + 1) // 2 + 1))

# mixed practice
assert 47 + 38 == 85 and 63 - 18 == 45 and 52 - 27 == 25
assert 58 + 34 == 60 + 32 == 92 and 403 - 396 == 7 and 150 - 48 == 152 - 50 == 102 and F('7.95') + F('4.30') == 8 + F('4.25') == F('12.25')
assert 5002 - 1847 == 4999 - 1844 == 3155 and 4000 + 900 + 90 + 12 == 5002 and all(int(a) >= int(b) for a, b in zip('4999', '1844'))
assert [-13 + 8, -8 - -3, 4 - 11, abs(-6) - abs(-10)] == [-5, -5, -7, -4]
assert all(n + 25 - 17 - n == 8 for n in range(-50, 50)) and (-30 + 25, -5 - 17, -22 - -30) == (-5, -22, 8)
assert 62 - 38 == 24 == 30 - 6
assert F('4.79') + F('8.35') == F('13.14') == 5 + F('8.35') - F('0.21') and 20 - F('13.14') == F('6.86') and F('13.14') + F('.86') == 14; has('$6.86')
cats = [(p, o, j) for p in range(40) for o in range(40) for j in range(40) if p + o == 22 and o + j == 18 and p + j == 20]
assert cats == [(12, 10, 8)] and 22 + 18 + 20 == 60

# praxis
assert 31 - 14 == 17 and 52 - 20 == 32
assert 305 - 128 == 177 and (3 - 1, 10 - 2, 15 - 8) == (2, 8, 7) and 415 - 305 == 110 and 415 - 128 == 287 and (3 - 1, 2 - 0, 8 - 5) == (2, 2, 3)
assert 86 - 49 == 37 == 86 - 50 + 1 == 87 - 50 == 1 + 30 + 6 and 85 - 50 == 35
assert -6 + 15 == 9 and 9 - 20 == -11 and 6 + 15 - 20 == 1 and 9 + 20 == 29; has('answer="-11"')
assert 46 + 37 == 83 and F('4.6') + F('0.37') == F('4.97') and F('4.6') - F('0.37') == F('4.23')
print('boss-02: math ok')
