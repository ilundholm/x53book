"""Recomputes the numbers and claims in Section 6.5 and checks that key values still appear in the source."""
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path

R = Path(__file__).resolve().parents[2]
T = (R / 'source' / 'ch06' / 'the-movie-runs-backward.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def level(t, r):
    """run the film one minute at a time from level 0, forward or backward"""
    lv = F(0)
    for _ in range(abs(t)):
        lv = lv + r if t > 0 else lv - r
    return lv


for t in range(-9, 10):
    for r in range(-9, 10):
        assert level(t, r) == t * r
assert [level(t, -2) for t in range(3, -4, -1)] == [-6, -4, -2, 0, 2, 4, 6]
kinds = {(w, d): w * d for w in (1, -1) for d in (1, -1)}                    # faucet or drain, forward or backward
assert all(sum(v == s for v in kinds.values()) == 2 for s in (1, -1))         # always two that look the same

# the corner
assert 100 - 30 - 20 == 50 and 50 + 6 == 56 == 7 * 8 and 100 - 20 - 30 - 6 == 44
sq = [(i, j) for i in range(10) for j in range(10)]
assert sum(i >= 7 and j >= 8 for i, j in sq) == 6 and sum(i < 7 and j < 8 for i, j in sq) == 56
assert F('-1.5') * F('-0.4') == F('0.6')
assert 12 / F(-3) == -4 and F(-12) / -3 == 4 and F(-12) / 3 == -4
assert prod((-1, -2, -5)) == -10 and prod((-1, -2, -5, -1)) == 10 and -3 - 5 == -8

# check yourself
assert -4 * -6 == 24 and -4 + -6 == -10; has('answer="24"')
assert [-12 // 3, -12 // -3, -12 * -3, -12 + -3, -12 - -3] == [-4, 4, 36, -15, -9]
assert [v > 0 for v in (-7 + -2, -7 * -2, -7 - -9, -14 // 7)] == [False, True, True, False]
assert all(a * b * c < 0 for a, b, c in product(range(-6, 0), repeat=3))

# practice
assert [-9 * 6, -8 * -7, F(45, -5), F(-63, -9), F(-2, 3) * F(3, 4), F('-0.6') * F('-0.5'), -3 * -2 * -7] == [-54, 56, -9, 7, F(-1, 2), F('0.3'), -42]
assert -1 * -3 == 3 and 2 * -3 == -6 and 3 * -3 == -9
assert [-4 * k for k in range(3, -4, -1)] == [-12, -8, -4, 0, 4, 8, 12]
assert -4 * F('-1.5') == 6 and 9 / F('-1.5') == -6 and -6 / F('-1.5') == 4
assert 400 - 80 - 20 + 4 == 304 == 19 * 16
assert sum((-6, 3, -4, -1)) == -8 and F(-8, 4) == -2 and -8 + 8 == 0
Z = range(-30, 31)
pairs = lambda p, s: {tuple(sorted((a, b))) for a in Z for b in Z if a * b == p and a + b == s}
assert pairs(24, -10) == {(-6, -4)} and pairs(-24, 5) == {(-3, 8)} and pairs(-24, -5) == {(-8, 3)}


def grids(m, n, row, col):
    k = 0
    for g in product((1, -1), repeat=m * n):
        k += all(prod(g[i * n:i * n + n]) == row for i in range(m)) and all(prod(g[j::n]) == col for j in range(n))
    return k


assert grids(3, 3, -1, 1) == 0 and grids(3, 3, -1, -1) > 0 and grids(3, 4, -1, -1) == 0
assert all(prod(-1 if i == j else 1 for j in range(3)) == -1 for i in range(3))

# Praxis
N, P = range(-6, 0), range(1, 7)
exprs = [lambda a, b: a + b, lambda a, b: a - b, lambda a, b: F(b, a), lambda a, b: -a * b]
assert [all(e(a, b) > 0 for a in N for b in P) for e in exprs] == [False, False, False, True]
assert F(-48, -6) + -10 == -2 and -8 - 10 == -18 and F(-48, -6 + -10) == 3; has('answer="-2"')
print('the-movie-runs-backward: math ok')
