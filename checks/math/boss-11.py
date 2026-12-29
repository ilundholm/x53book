"""Recomputes the numbers and claims in Chapter 11's Boss Level."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch11' / 'boss-level.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def share(i, c, p=F(1, 2)):
    """chance that Imani wins from i rounds to c, first to 4"""
    return F(1) if i == 4 else F(0) if c == 4 else p * share(i + 1, c, p) + (1 - p) * share(i, c + 1, p)


grid = [[64 * share(i, c) for c in (3, 2, 1, 0)] for i in (3, 2, 1, 0)]
assert grid == [[32, 48, 56, 60], [16, 32, 44, 52], [8, 20, 32, 42], [4, 12, 22, 32]]
for i, row in zip((3, 2, 1, 0), grid):
    has(f'<cell>Imani {i}</cell>' + ''.join(f'<cell>{v}</cell>' for v in row))

# from 2 to 1: 16 stories of 4 flips, 11 for Imani; and the extra flips never change the winner
s = list(product('HT', repeat=4))
assert len(s) == 16 and sum(x.count('H') >= 2 for x in s) == 11 == comb(4, 2) + comb(4, 3) + 1 and F(11, 16) * 64 == 44 and round(100 * 11 / 16) == 69


def real_game(x):
    i, c = 2, 1
    for k, ch in enumerate(x):
        i, c = i + (ch == 'H'), c + (ch == 'T')
        if 4 in (i, c):
            return i == 4, k + 1


assert all(real_game(x)[0] == (x.count('H') >= 2) for x in s) and max(real_game(x)[1] for x in s) == 4
assert not any(x.count('H') >= 2 and x.count('T') >= 3 for x in s)
# 20 games: between 50% and 90% nearly always
assert sum(comb(20, k) * (11 / 16)**k * (5 / 16)**(20 - k) for k in range(10, 19)) > .95
assert 64 * share(1, 0) - 32 == 10 and 64 - 64 * share(3, 3) == 32

p = F(3, 5)
want = {(3, 3): '0.6', (3, 2): '0.84', (3, 1): '0.936', (2, 3): '0.36', (2, 2): '0.648', (2, 1): '0.8208'}
for (i, c), v in want.items():
    assert share(i, c, p) == F(v), (i, c)
    has(v)
assert round(float(64 * share(3, 3, p))) == 38 and round(float(64 * share(2, 1, p))) == 53

# mixed practice
assert F(35, 100) * 20 == 7
tiles = list(permutations('O' * 7 + 'T' * 13, 2))
assert F(sum(x == ('O', 'O') for x in tiles), len(tiles)) == F(21, 190) and round(2100 / 190) == 11
assert 2 * 6 * 4 == 48 and F(2, 48) == F(1, 24) == F(1, 6) * F(1, 4)
die = range(1, 7)
w, l, t = (F(sum(e(x) for x in die), 6) for e in (lambda x: x > 3, lambda x: x < 3, lambda x: x == 3))
assert (w, l, t, w / (w + l)) == (F(1, 2), F(1, 3), F(1, 6), F(3, 5))
assert 62 + 11 + 7 == 80 and F(62, 80) == F(775, 1000) and F(775, 1000) * 500 == F(775, 2)
q = list(product('RW', repeat=5))
assert (len(q), sum('R' in x for x in q), sum(x.count('R') == 3 for x in q)) == (32, 31, 10)
assert comb(50, 6) > 15 * 10**6
m = [n for n in range(1, 11) if n % 4 == 0]
assert m == [4, 8] and F(2, 10) * 3 == F(6, 10) and 150 * F(4, 10) == 60 and F(2, 10) * 5 == 1
length = {k: F(0) for k in range(4, 8)}
for x in product('AB', repeat=7):
    a = b = 0
    for k, ch in enumerate(x):
        a, b = a + (ch == 'A'), b + (ch == 'B')
        if 4 in (a, b):
            length[k + 1] += F(1, 2**7)
            break
assert length[7] == length[6] == F(5, 16) and sum(length.values()) == 1 and comb(6, 3) == 20 and 2 * comb(5, 2) == 20

# Praxis
assert 5 + 4 + 3 == 12 and 1 - F(4, 12) == F(2, 3)
assert 5 * 10 * 10 == 500 and 5 * 10 * 9 == 450 and 5 * 9 * 9 == 405 and 5 + 10 + 10 == 25
has('answer="500"')
beads = list(combinations('GGGGGYYY', 2))
assert F(sum(x == ('Y', 'Y') for x in beads), len(beads)) == F(3, 28) and F(3, 8)**2 == F(9, 64) and F(3, 8) * F(2, 8) == F(3, 32)
inside = {n: sum(comb(n, k) for k in range(n + 1) if 45 * n <= 100 * k <= 55 * n) / 2**n for n in (10, 50, 500)}
assert inside[10] < inside[50] < inside[500] and round(inside[10], 2) == .25 and inside[500] > .97
assert F(1, 2) * 1 + F(1, 4) * 4 + F(1, 4) * 8 == F(7, 2) and round(13 / 3, 2) == 4.33
print('boss-11: math ok')
