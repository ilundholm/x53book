"""Recomputes the numbers and claims in Spread Out."""
import random
import re
import sys
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch10b as P
T = (ROOT / 'source' / 'ch10' / 'spread-out.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def nums(s):
    return [int(v) for v in re.findall(r'\d+', s)]


def median(l):
    l = sorted(l)
    n = len(l)
    return F(l[(n - 1) // 2] + l[n // 2], 2)


def five(l):
    l = sorted(l)
    n = len(l)
    return l[0], median(l[:n // 2]), median(l), median(l[(n + 1) // 2:]), l[-1]


def iqr(l): return five(l)[3] - five(l)[1]
def rng(l): return max(l) - min(l)
def mean(l): return F(sum(l), len(l))


# the pictures use the same rule
r = random.Random(3)
for _ in range(500):
    d = [r.randint(0, 20) for _ in range(r.randint(4, 15))]
    assert tuple(P.five(d)) == five(d)

# opening
S, W = ([v + 1 for v, k in enumerate(n) for _ in range(k)] for n in P.STARS.values())
assert len(S) == len(W) == 20 and mean(S) == mean(W) == 4
has('2 fives, 16 fours, 2 threes', '15 fives and 5 ones')

# the play challenges, with 8 dots from 0 to 10
A, B = [5] * 8, [0, 0, 1, 1, 9, 9, 10, 10]
assert mean(A) == mean(B) == 5 and iqr(A) == 0 and iqr(B) == 9
C = [0] + [5] * 6 + [10]
assert mean(C) == 5 and iqr(C) == 0 and rng(C) == 10
# "one isn't enough": with at most one person below 3 or at most one above 7... a box 8 wide with mean 5 needs two at each end
for d in cwr(range(11), 8):
    if sum(d) == 40 and iqr(d) >= 8:
        assert d[2] <= 2 and d[5] >= 8 or d[1] + d[2] <= 4 and d[5] + d[6] >= 16
T1, T2 = P.TWIN
assert T1 == nums('0, 2, 2, 5, 5, 8, 8, 10') and T2 == nums('0, 1, 3, 3, 7, 7, 9, 10') and five(T1) == five(T2) == (0, 2, 5, 8, 10)
has('0, 2, 2, 5, 5, 8, 8, 10', '0, 1, 3, 3, 7, 7, 9, 10', 'Box plot 0, 2, 5, 8, 10')
assert T1.count(5) == 2 and not any(4 <= v <= 6 for v in T2)
# eight values: the five-number summary fixes the mean
for d in cwr(range(8), 8):
    a, q, m, u, z = five(d)
    assert mean(d) == (a + 2 * q + 2 * m + 2 * u + z) / 8

# commute
H, K = P.HIGHWAY, P.BACK
has('Highway: ' + ', '.join(map(str, H)), 'Back roads: ' + ', '.join(map(str, K)))
assert mean(H) == mean(K) == 22 and len(H) == len(K) == 11
assert five(H) == (12, 14, 16, 35, 40) and five(K) == (19, 21, 22, 23, 25)
assert (rng(H), iqr(H), rng(K), iqr(K)) == (28, 21, 6, 2)
assert sum(v > 25 for v in H) == 4 and all(v <= 25 for v in K) and sum(v <= 20 for v in K) == 2 and sum(v <= 20 for v in H) == 7
assert 9 < F(35 - 16, 16 - 14) < 10

# theorem: six or more values, a larger largest value
for _ in range(3000):
    d = sorted(r.randint(0, 30) for _ in range(r.randint(6, 15)))
    e = d[:-1] + [d[-1] + r.randint(1, 500)]
    assert iqr(e) == iqr(d) and median(e) == median(d) and rng(e) - rng(d) == e[-1] - d[-1] and mean(e) > mean(d)
assert iqr([1, 2, 3, 4, 50]) != iqr([1, 2, 3, 4, 5])                 # five values aren't enough
# quarters: each part holds n/4 of the places in line, within one
for n in range(4, 60):
    d = list(range(n))
    a, q, m, u, z = five(d)
    parts = [sum(lo <= v <= hi for v in d) for lo, hi in ((a, q), (q, m), (m, u), (u, z))]
    assert all(abs(p - F(n, 4)) <= F(5, 4) for p in parts) and (n % 4 or parts == [n // 4] * 4)

assert T.index('<em>Extra.</em>') < T.index('def-percentile') < T.index('spread-out-lens') and T.count('<xref ref="def-percentile"/>') == 3
assert F(12, 40) == F(30, 100) and F(1800, 2000) == F(90, 100)

# lens
R = [0, 1, 2, 2, 3, 5, 6, 40]
has('0, 1, 2, 2, 3, 5, 6 and 40')
assert rng(R) == 40 and five(R)[1:4] == (F(3, 2), F(5, 2), F(11, 2)) and [sum(a <= v < a + 10.001 for v in R if v >= a) for a in (0, 10, 20, 30)] == [7, 0, 0, 1]
hats = [0] + [1] * 8 + [6]
assert len(hats) == 10 and iqr(hats) == 0 and five(hats)[1] == five(hats)[3] == 1

# check yourself
s = [9, 3, 15, 6, 8, 12, 5]
has('9, 3, 15, 6, 8, 12 and 5')
assert five(s) == (3, 5, 8, 12, 15) and iqr(s) == 7 and rng(s) == 12
o = sorted(s)
assert median(o[3:]) - median(o[:4]) == 5                             # middle value kept in both halves
assert s[5] - s[1] == 9 and s[3] == 6 and 15 in s[:3]                 # never put in order
w = [10, 12, 14, 16, 22]
assert 22 - 16 == 3 * (12 - 10) and 22 != 30
con = [1, 2, 3, 5, 8, 9, 11, 15, 20, 40]
big = con[:-1] + [400]
assert mean(big) - mean(con) == 36 and rng(big) - rng(con) == 360 and median(big) == median(con) and iqr(big) == iqr(con)

# practice
m = [8, 2, 31, 0, 6, 3, 14, 2, 9, 5]
has('8, 2, 31, 0, 6, 3, 14, 2, 9, 5')
assert five(m) == (0, 2, F(11, 2), 9, 31) and rng(m) == 31 and iqr(m) == 7
hp = P.HEADPHONES
assert max(hp, key=lambda k: hp[k][2]) == 'Bravo' and hp['Bravo'][1] == 20 and F(3, 4) * 60 == 45
assert hp['Cello'][0] == 20 and min(hp, key=lambda k: hp[k][2]) == 'Cello' and hp['Bravo'][3] > 30 and hp['Alto'][4] == 30 and hp['Cello'][4] < 30
M = P.MATCH
assert all(len(v) == 12 and rng(v) == 8 for v in M.values()) and P.LETTER == {'P': '3', 'Q': '1', 'R': '2'}
assert mean(M['1']) == median(M['1']) == mean(M['2']) == median(M['2']) == 5 and round(float(mean(M['3'])), 1) == 3.3 and median(M['3']) == F(5, 2)
assert iqr(M['1']) < iqr(M['3']) < iqr(M['2'])
for l, a, b in (([10] * 6, 0, 0), ([0, 10, 10, 10, 10, 20], 20, 0), ([0, 0, 0, 20, 20, 20], 20, 20), ([0, 0, 7, 13, 20, 20], 20, 20)):
    assert mean(l) == 10 and rng(l) == a and iqr(l) == b
w = [11, 12, 12, 13, 14, 16, 20]
f4 = lambda l: (mean(l), median(l), rng(l), iqr(l))
assert f4(w) == (14, 13, 9, 4) and f4([v + 2 for v in w]) == (16, 15, 9, 4)
assert f4([v * F(11, 10) for v in w]) == (F(154, 10), F(143, 10), F(99, 10), F(44, 10))
kira, dev = [20, 21, 22, 22, 23, 24], [8, 12, 19, 25, 32, 36]
assert mean(kira) == mean(dev) == 22 and rng(kira) == 4 and rng(dev) == 28 and all(v >= 18 for v in kira) and sum(v >= 18 for v in dev) == 4 and sum(v > max(kira) for v in dev) == 3
assert F(38, 40) == F(95, 100)
assert iqr([0, 0, 10, 10]) == 10 and iqr([0, 0, 10, 10] + [5] * 8) == 0
G = (2, 6, 10, 15, 24)
for l in ([2, 6, 6, 10, 10, 15, 15, 24], [2, 5, 7, 8, 12, 14, 16, 24]):
    has(', '.join(map(str, l)))
    assert five(l) == G and sum(l) == 88 and mean(l) == 11
for l, t in (([2, 2, 6, 6, 6, 10, 10, 10, 15, 15, 15, 24], 121), ([2, 6, 6, 6, 10, 10, 10, 15, 15, 15, 24, 24], 143)):
    has(', '.join(map(str, l)))
    assert len(l) == 12 and five(l) == G and sum(l) == t

# Praxis
assert P.RIDE == (4, 10, 14, 26, 40) and F(3, 4) * 120 == 90 and F(30, 36) * 120 == 100
q = [14, 30, 9, 21, 12, 25, 18, 16]
has('14, 30, 9, 21, 12, 25, 18, 16', 'answer="10"')
assert five(q) == (9, 13, 17, 23, 30) and iqr(q) == 10 and rng(q) == 21
assert F(q[5] + q[6], 2) - F(q[1] + q[2], 2) == 2                     # never put in order
print('spread-out: math ok')
