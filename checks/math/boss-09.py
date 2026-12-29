"""Recomputes the numbers and claims in the Chapter 9 Boss Level."""
import re
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = (ROOT / 'source' / 'ch09' / 'boss-level.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def count(w, l):
    """(border, inside), counted square by square"""
    edge = sum(r in (0, w - 1) or c in (0, l - 1) for r in range(w) for c in range(l))
    return edge, w * l - edge


def diff(l):
    return [b - a for a, b in zip(l, l[1:])]


# quilts, by brute force
assert count(5, 7) == (20, 15) and count(10, 10) == (36, 64) and count(4, 4) == (12, 4)
C = {(w, l): count(w, l) for w in range(1, 61) for l in range(w, 121)}
for (w, l), (e, i) in C.items():
    if w >= 3:
        assert i == (w - 2)*(l - 2) and e == 2*l + 2*(w - 2) == 2*l + 2*w - 4 == w*l - (w - 2)*(l - 2) and i - e == (w - 4)*(l - 4) - 8
assert [k for k, (e, i) in C.items() if e == i] == [(5, 12), (6, 8)] and C[5, 12] == (30, 30) and C[6, 8] == (24, 24)
assert [k for k, (e, i) in C.items() if i == 2*e] == [(7, 30), (8, 18), (9, 14), (10, 12)] and C[10, 12] == (40, 80)
assert all(3*(l - 2) == count(5, l)[1] and 2*l + 6 == count(5, l)[0] for l in range(3, 30)) and 3*(12 - 2) == 2*12 + 6 == 30
assert all(count(4, l) == (2*l + 4, 2*l - 4) and count(3, l) == (2*l + 2, l - 2) for l in range(3, 30)) and -4 - 2 == 2*-4 + 2
assert all(count(w, 4)[1] - count(w, 4)[0] == -8 for w in range(3, 40))
assert min(l for l in range(3, 50) if count(7, l)[1] >= count(7, l)[0]) == 7 and min(l for l in range(3, 50) if count(13, l)[1] >= count(13, l)[0]) == 5
assert 4 + F(8, 3) == 6 + F(2, 3) and 4 + F(8, 9) == F(44, 9)
assert all(((w - 2)*(l - 2) == 2*(2*w + 2*l - 4)) == ((w - 6)*(l - 6) == 24) == (w*l - 6*w - 6*l == -12) for w in range(-20, 40) for l in range(-20, 40))
# mixed practice
assert all(4*n + 1 == (n + 1) + 3*n for n in range(50)) and max(n for n in range(50) if 4*n + 1 <= 80) == 19 and 4*19 + 1 == 77
G = [F(k, 4) for k in range(-200, 201)]
assert [x for x in G if 4*(x - 1) == 2*x + 10] == [7] and all((7 - 2*x >= 15) == (x <= -4) and 3*x + 2 == 3*(x + 1) - 1 and x + 6 != x - 6 for x in G)
assert 24 - 2*8 == 8 == 18 - F(5, 4)*8 and F(18) / F(5, 4) == F(72, 5) and 24 / 2 == 12
assert all((n - 1) + n + (n + 1) == 3*n and sum(range(n - 2, n + 3)) == 5*n and sum(range(n, n + 4)) == 4*n + 6 == 4*(n + 1) + 2 for n in range(2, 60))
assert 5 + 9 + 10 + 6 == 30 and 9 // 3 * 2 == 6
assert [2*x + 1 for x in (3, 4, 5)] == [7, 9, 11] == [x + a for x, a in ((3, 4), (4, 5), (5, 6))]
assert min(p for p in range(60) if 45 + 12*p >= 320) == 23 and 45 + 12*23 == 321 and 22.9 < 275/12 < 23
assert [2**(n - 1) for n in range(1, 7)] == [1, 2, 4, 8, 16, 32] and [1 + n*(n - 1)//2 for n in range(1, 7)] == [1, 2, 4, 7, 11, 16] and diff(diff([1, 2, 4, 7, 11, 16])) == [1] * 4
# Praxis
assert [x for x in G if 3*(2*x - 5) == 4*x + 9] == [12] and 3*19 == 4*12 + 9 == 57 and [x for x in G if 6*x - 5 == 4*x + 9] == [7] and [x for x in G if 2*x == -6] == [-3]
opts = [lambda n: 3*n - 8, lambda n: 3*n - 4, lambda n: 3*n*n - 12*n, lambda n: 3*n + 8]
assert [all(o(n) == 5*n - 2*(n - 4) for n in range(9)) for o in opts] == [False] * 3 + [True]
assert [len(set(diff(l))) == 1 for l in ([3, 6, 12, 24], [2, 5, 10, 17], [10, 7, 4, 1], [1, 1, 2, 3])] == [False, False, True, False]
assert 7 + 29*6 == 181 == 6*30 + 1 and 7 + 30*6 == 187; has('answer="181"', 'answer="12"')
assert 3 == 2*3 - 3
assert 8 + 5 == 7 + 6 == 13 and 6 + 3 == 5 + 4 and 6 + 5 == 7 + 4

labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('boss-09: math ok')
