"""Recomputes the numbers and claims in Does One Cause the Other?"""
import json
import re
import sys
from fractions import Fraction as F
from itertools import combinations
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch10b as P
T = (ROOT / 'source' / 'ch10' / 'does-one-cause-the-other.ptx').read_text(encoding='utf-8')
W = (ROOT / 'assets' / 'widgets' / 'does-one-cause-the-other.html').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def least(p):
    """slope and intercept, exactly, from the normal equations"""
    p = [(F(str(x)), F(str(y))) for x, y in p]
    n, sx, sy = len(p), sum(x for x, _ in p), sum(y for _, y in p)
    sxx, sxy = sum(x * x for x, _ in p), sum(x * y for x, y in p)
    m = (n * sxy - sx * sy) / (n * sxx - sx * sx)
    return m, (sy - m * sx) / n


def miss(p, m, b):
    return sum(abs(F(str(y)) - m * F(str(x)) - b) for x, y in p) / len(p)


# the three cases, straight from the interactive
A, B, C = (json.loads(re.search(r'/\*' + k + r'\*/(.*?)/\*\*/', W).group(1)) for k in 'ABC')
for g in (A, B, C):
    assert [len(x) for x in g] == [8, 8, 8]
a, b, c = (least(sum(g, [])) for g in (A, B, C))
assert round(float(a[0]), 1) == .8 and round(float(miss(sum(A, []), *a)), 1) == 1.5 and round(10 * float(a[0])) == 8
assert all(abs(least(g)[0]) < F(2, 100) for g in A)
assert all(F(-21, 100) < least(g)[0] < F(-19, 100) for g in B) and F(15, 100) < b[0] < F(16, 100)      # 10 minutes: 2 fewer, or 1.5 to 1.6 more
assert all(abs(least(g)[0] - c[0]) < F(5, 100) for g in C) and c[0] > F(1, 2)
means = [(sum(x for x, _ in g) / 8, sum(y for _, y in g) / 8) for g in B]
assert means == sorted(means) and sorted(y for _, y in means) == [y for _, y in means]                 # harder: right and up

# the four little scatterplots say what they claim


def corr(p):
    n = len(p)
    mx, my = sum(x for x, _ in p) / n, sum(y for _, y in p) / n
    return sum((x - mx) * (y - my) for x, y in p) / (sum((x - mx)**2 for x, _ in p) * sum((y - my)**2 for _, y in p))**.5


t = dict(P.TRENDS)
assert corr(t['strong, positive']) > .95 and -.8 < corr(t['weak, negative']) < -.4 and abs(corr(t['no association'])) < .15 and abs(corr(t['strong, but curved'])) < .2
assert all(0 < y < 10 for p in t.values() for _, y in p)

# sunflower
S = P.SUNFLOWER
m, k = least(S)
assert round(float(m)) == 9 and all(abs(9 * x - 3 - y) <= 4 for x, y in S)
assert F(9) * F(11, 2) - 3 == F(93, 2) and dict(S)[5] == 43 and dict(S)[6] == 50 and 9 * 52 - 3 == 465 and 38.5 < 465 / 12 < 39 and 9 * 5 - 3 == 42
assert S[0] == (1, 7) and S[-1] == (8, 68)
has('46.5', '465', 'almost 39 feet', '(1, 7) to (8, 68)')

# cards
assert 20 + 6 == 26 and round(100 * sum(comb(26, r) * comb(26, 26 - r) for r in range(10, 17)) / comb(52, 26)) == 95
assert round(100 * 2 * comb(26, 4) / comb(52, 4)) == 11

# check yourself
s = F(44 - 20, 6 - 2)
assert s == 6 and 20 + 3 * s == 38 and 5 * s == 30 and 20 / 2 * 5 == 50 and (20 + 44) / 2 == 32
has('answer="38"')

# practice
L = [tuple(map(int, r)) for r in re.findall(r'<row><cell>(\d+)</cell><cell>(\d+)</cell></row>', T)]
assert len(L) == 8
m, k = least(L)
assert round(float(m), 1) == 2.0 and round(float(k), 1) == 1.3 and 15 <= 7 * m + k <= 16 and 6.7 < 200 * m / 60 < 7
D = P.LAPTOPS
rest = [p for p in D if p != (6, 610)]
assert len(D) == 12 and len(rest) == 11
m, k = least(rest)
assert abs(m + 80) < 1 and abs(k - 690) < 2 and 690 - 80 * F(5, 2) == 490 and 690 - 800 == -110 and corr(rest) < -.95
one = [(1, 1), (1, 3), (3, 1), (3, 3)]
assert least(one)[0] == 0 and round(float(least(one + [(12, 12)])[0]), 2) == .95
assert sum(1 for _ in combinations(range(20), 2)) == 190 == 20 * 19 // 2 and F(5, 100) * 190 == F(19, 2)


def pts(s):
    return [tuple(map(int, q)) for q in re.findall(r'\((\d+), (\d+)\)', s)]


for mark, sign in (('circles at (1, 3)', -1), ('circles at (1, 7)', 1)):
    p = pts(T[T.index(mark):T.index(mark) + 90])[:6]
    assert len(p) == 6 and all(sign * least(g)[0] > 0 for g in (p[:3], p[3:])) and sign * least(p)[0] < 0
# shifting the second group in only one direction can't flip the trend
for dx in range(0, 12):
    q = [(1, 3), (2, 2), (3, 1)]
    assert least(q + [(x + dx, y) for x, y in q])[0] < 0 and least(q + [(x, y + dx) for x, y in q])[0] < 0

# Praxis
K = P.BOOKS
has(', '.join(f'({x}, {y})' for x, y in K))
big, fast = {p for p in K if p[0] > 200}, {p for p in K if p[1] < 8}
assert len(big & fast) == 2 and len(big) == len(fast) == 6 and len(fast - big) == 4 == len(K) - len(big) and len(big | fast) == 10
assert F(5, 2) * 8 + 12 == 32 and (2.5 + 12) * 8 == 116 and 2.5 + 8 + 12 == 22.5
has('answer="32"')
print('does-one-cause-the-other: math ok')
