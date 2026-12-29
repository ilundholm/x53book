"""Recomputes the numbers and claims in the Chapter 10 Boss Level, The Smudged Report."""
import random
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch10b as P
T = (ROOT / 'source' / 'ch10' / 'boss-level.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def median(l):
    l = sorted(l)
    return F(l[(len(l) - 1) // 2] + l[len(l) // 2], 2)


def five(l):
    l = sorted(l)
    n = len(l)
    return l[0], median(l[:n // 2]), median(l), median(l[(n + 1) // 2:]), l[-1]


def mean(l): return F(sum(l), len(l))
def bins(l): return [sum(a <= v < a + 5 for v in l) for a in (0, 5, 10, 15)]


M, N = P.MEMBERS, P.OTHERS
has('1, 2, 12, 13, 14, 14, 16, 17 and 19 books', '1, 2, 2, 3, 3, 4, 6, 16 and 17 books', '1, 7, 14, 16.5 and 19')

# rescue the list: every list of nine whole numbers that fits the clues
fits = [d for d in cwr(range(1, 20), 9) if d[0] == 1 and d[4] == 14 and d[8] == 19 and sum(d) == 108 and five(d) == (1, 7, 14, F(33, 2), 19) and bins(d) == [2, 0, 4, 3]]
assert len(fits) == 8 and [d for d in fits if 12 in d and 17 in d] == [tuple(M)]
assert five(M) == (1, 7, 14, F(33, 2), 19) and bins(M) == [2, 0, 4, 3] and mean(M) == 12
assert 1 + 14 + 14 + 14 + 33 + 19 == 95 and 108 - 95 == 13

# the flyer
assert sum(N) == 54 and mean(N) == 6 and median(M) == 14 and median(N) == 3 and 4 < F(14, 3) < 5
assert not any(3 <= v <= 11 for v in M) and N.count(6) == 1

# the missing column
g = {(k, s): [v for v in l if (v > 10) == (s == 2)] for k, l in (('m', M), ('n', N)) for s in (2, 5)}
assert [len(g[q]) for q in (('m', 2), ('m', 5), ('n', 2), ('n', 5))] == [7, 2, 2, 7]
assert [sum(g[q]) for q in (('m', 2), ('m', 5), ('n', 2), ('n', 5))] == [105, 3, 33, 21]
assert mean(g['m', 2]) == 15 and mean(g['n', 2]) == F(33, 2) and mean(g['m', 5]) == F(3, 2) and mean(g['n', 5]) == 3
assert 2 * 15 + 7 * F(3, 2) == F(81, 2) and F(81, 2) / 9 == F(9, 2) < 6

# the club that does nothing
m = lambda a: F(15 * a + 5 * (10 - a), 10)
assert all(m(a) == 5 + a for a in range(11))
assert [(a, b) for b in range(11) for a in range(11) if m(a) == 2 * m(b)] == [(5, 0), (7, 1), (9, 2)] and max(m(a) / m(b) for a in range(11) for b in range(11)) == 3
has('5 and 0, 7 and 1, or 9 and 2')

# mixed practice
s = [12, 15, 18, 20, 23, 23, 27, 31, 34, 59]
has('<cell>2 5 8</cell>', '<cell>0 3 3 7</cell>', '<cell>1 4</cell>', '12, 15, 18, 20, 23, 23, 27, 31, 34 and 59')
assert five(s) == (12, 18, 23, 31, 59) and 59 - 12 == 47 and 31 - 18 == 13 and mean(s) == F(262, 10)
assert 5 * 150 == 750 and 4 * 140 == 560 and 750 - 560 == 190 == 150 + 4 * 10
assert [z for z in range(52) if 54 - z == 2 * (52 - z)] == [50] and round(54 / 52, 2) == 1.04
assert 2500 - 299 == 2201 and round(100 * 2201 / 2500) == 88 and F(9, 12) == F(3, 4)
r, hit = random.Random(1), 0
while hit < 3000:                                                        # two rooms with a median of 10
    a, b = ([r.randint(0, 20) for _ in range(r.randint(1, 6))] for _ in range(2))
    if median(a) == median(b) == 10:
        hit += 1
        assert median(a + b) == 10
a, b = [2, 10, 10], [10, 10, 18]
assert median(a) == median(b) == 10 and max(a) - min(a) == max(b) - min(b) == 8 and max(a + b) - min(a + b) == 16


def fours(d):
    c = Counter(d)
    top = max(c.values())
    f = five(d)
    return sum(d) == 4 * len(d) and f[2] == 4 and f[4] - f[0] == 4 and f[3] - f[1] == 4 and top > 1 and [k for k in c if c[k] == top] == [4]


assert [[d for d in cwr(range(0, 9), n) if fours(d)] for n in range(2, 8)] == [[]] * 5 + [[(2, 2, 4, 4, 4, 6, 6)]]
has('2, 2, 4, 4, 4, 6, 6')

# Praxis
assert F(35, 100) * 240 == 84 and F(20, 100) * 240 == 48 and 84 - 48 == 36 and 84 + 48 == 132
has('answer="36"')
assert (6 * 15 - 20) / 5 == 14 and 90 / 5 == 18
print('boss-10: math ok')
