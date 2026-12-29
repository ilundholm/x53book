"""Recomputes the numbers and claims in In the Long Run."""
import random
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch11' / 'in-the-long-run.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def once(p, n):
    return 1 - (1 - F(p))**n


def binom(n, k, p=F(1, 2)):
    return comb(n, k) * p**k * (1 - p)**(n - k)


near = lambda x, y, d: round(float(x), d) == y
c = F(1, 100)
assert near(1 - once(c, 100), .366, 3) and near(once(c, 100), .634, 3); has('0.366', '0.634', 'about 63%', 'about 37%')
assert 10000 * F(99, 100) == 9900 and 9900 * F(99, 100) == 9801
assert near(once(c, 200), .87, 2) and near(once(c, 300), .95, 2)
# more than a third get nothing; 2 or more balances them (average is exactly 1)
assert 1 - once(c, 100) > F(1, 3) and sum(k * binom(100, k, c) for k in range(101)) == 1
# "off by 100 or more" for a million boxes: one standard deviation is about 99.5
assert 99 < (10**6 * .01 * .99)**.5 < 100

# the run in the table (same generator as the picture)
r, h, got = random.Random(4), 0, []
first = None
for i in range(1, 10**6 + 1):
    h += r.random() < .5
    if i in (10, 100, 10**4, 10**6):
        got.append((i, h, h - i // 2))
assert got == [(10, 7, 2), (100, 54, 4), (10000, 5051, 51), (1000000, 500243, 243)]
has('<cell>7</cell><cell>70%</cell><cell>2</cell>', '5,051</cell><cell>50.51%</cell><cell>51<', '500,243</cell><cell>50.02%</cell><cell>243<')
assert round(100 * 500243 / 10**6, 2) == 50.02


def start(seed):
    q = random.Random(seed)
    s = [q.random() < .5 for _ in range(10000)]
    return s[:7], sum(s)


assert all(start(4)[0][:6]) and not any(start(5)[0][:6]) and len(set(start(2)[0][:6])) == 2
assert all(abs(start(s)[1] / 100 - 50) < 1 for s in (2, 4, 5))

assert near(sum(binom(10, k) for k in range(6, 11)), .38, 2) and near(sum(binom(100, k) for k in range(60, 101)), .03, 2)


def streak(n, L):
    """probability that the longest run in n fair flips is at least L"""
    st = {1: F(1)}
    for _ in range(n - 1):
        new = {}
        for k, v in st.items():
            new[1] = new.get(1, 0) + v / 2
            if k + 1 < L:
                new[k + 1] = new.get(k + 1, 0) + v / 2
        st = new
    return 1 - sum(st.values())


brute = F(sum(any(a[i:i + 3] in ((0,) * 3, (1,) * 3) for i in range(6)) for a in product((0, 1), repeat=8)), 2**8)
# a fair coin switches sides on half of the chances to switch, on average
assert F(sum(sum(a[i] != a[i + 1] for i in range(7)) for a in product((0, 1), repeat=8)), 7 * 2**8) == F(1, 2); has('switches only about half of the time')
assert near(once(c, 50), .39, 2); has('only gets you to about 39%')
assert streak(8, 3) == brute and near(streak(50, 5), .82, 2)
assert 10 + 990 // 2 == 505
assert once(F(1, 3), 4) == F(65, 81) and near(F(65, 81), .80, 2)

# lens
assert near(F(5, 6)**8, .23, 2) and near(binom(10, 5), .25, 2) and near(binom(5, 4) + binom(5, 5), .19, 2)

# check yourself
assert F(6, 20) == F(30, 100); has('answer="30"')
assert F(1, 2)**6 == F(1, 64) and comb(6, 3) == 20 and 8 - 2 == 6
assert once(F(1, 10), 2) == F(19, 100) and F(1, 10)**2 == F(1, 100); has('answer="19"')
assert near(sum(binom(10, k) for k in range(7, 11)), .17, 2) and sum(binom(100, k) for k in range(70, 101)) < F(1, 20000)
D2 = list(product(range(1, 7), repeat=2))
assert (F(3, 6), F(2, 6), F(1, 4), F(sum(a == b for a, b in D2), 36), F(sum(a + b == 12 for a, b in D2), 36)) == (F(1, 2), F(1, 3), F(1, 4), F(1, 6), F(1, 36))

# practice
f = [8, 12, 9, 11, 7, 13]
assert sum(f) == 60 and near(F(13, 60), .22, 2) and f[1] + f[3] + f[5] == 36 and F(36, 60) == F(3, 5)
assert near(1 - once(F(1, 20), 20), .358, 3) and near(once(F(1, 20), 20), .64, 2) and once(F(1, 20), 20) > once(c, 100)
assert min(n for n in range(200) if once(c, n) > F(1, 2)) == 69 and near(1 - once(c, 68), .505, 3) and near(1 - once(c, 69), .4998, 4)
assert near(once(c, 50), .395, 3)
lop = 2 * (binom(10, 9) + binom(10, 10))
assert near(lop, .0215, 4) and near(1 - (1 - lop)**24, .41, 2) and near(1 - .9785**24, .41, 2)
three = 1 - sum(binom(8, k, F(1, 4)) for k in range(3))
assert near(three, .32, 2)
sd = float(three * (1 - three) / 20)**.5
assert .10 < float(three) - 2 * sd < .13 and .52 < float(three) + 2 * sd < .56
vals = [float(once(F(1, n), n)) for n in (2, 6, 20, 100, 1000)]
assert [round(100 * v, 1) for v in vals] == [75, 66.5, 64.2, 63.4, 63.2] and vals == sorted(vals, reverse=True) and vals[-1] > 1 - 1 / 2.718281828 > .632
assert near(1 - (1 - 1e-6)**10**6, .6321, 4)

# Praxis
assert F(12, 40) == F(3, 10) and round(100 * 12 / 28) == 43 and 18 + 12 + 10 == 40
assert F(2, 6) * 300 == 100; has('answer="100"')
assert F(8, 10) * F(7, 10) == F(56, 100) and F(2, 10) * F(3, 10) == F(6, 100)
print('in-the-long-run: math ok')
