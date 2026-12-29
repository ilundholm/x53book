"""Recomputes the numbers and claims in About Average."""
import random
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
T = (ROOT / 'source' / 'ch10' / 'about-average.ptx').read_text(encoding='utf-8')
from figs_ch10a import STACKS, PETS, FRIENDS, DEAL


def has(*xs):
    for x in xs:
        assert x in T, x


mean = lambda d: F(sum(d), len(d))


def median(d):
    d, n = sorted(d), len(d)
    return F(d[(n - 1) // 2] + d[n // 2], 2)


def modes(d):
    c = Counter(d)
    return sorted(k for k, v in c.items() if v == max(c.values()) and v > 1)


up = lambda d, m: sum(x - m for x in d if x > m)
down = lambda d, m: sum(m - x for x in d if x < m)

# the friends
assert len(FRIENDS) == 9 and mean(FRIENDS) == 30 == median(FRIENDS) and sum(DEAL) == 1440 and mean(DEAL) == 160 and median(DEAL) == 31
assert sum(x < 160 for x in DEAL) == 8 and 160 - 30 == 130
for deal in (100, 100000):
    assert median([deal if x == 30 else x for x in FRIENDS]) == 31
has('$1,440,000', 'average</em> income at the table is $160,000', '26, 27, 28, 29, <em>31</em>, 32, 33, 34 and 1200')

# the beam
a = [2, 2, 2, 2, 10, 12, 12]
assert mean(a) == 6 and median(a) == 2
b = [1] * 6 + [12]
assert round(float(mean(b)), 1) == 2.6 and sum(x < mean(b) for x in b) == 6

# oranges
assert STACKS == [3, 8, 2, 5, 7] and sum(STACKS) == 25 and mean(STACKS) == 5 and up(STACKS, 5) == 5 == down(STACKS, 5)
assert mean([5] * 5 + [11]) == 6 == mean(STACKS + [11])
# the balance theorem: true at the mean and nowhere else
r = random.Random(3)
for _ in range(400):
    d = [r.randint(0, 12) for _ in range(r.randint(1, 9))]
    m = mean(d)
    assert up(d, m) == down(d, m) and min(d) <= m <= max(d)
    for k in range(0, 121):
        if F(k, 10) != m:
            assert up(d, F(k, 10)) != down(d, F(k, 10))
    v = r.randint(0, 30)
    assert mean(d + [v]) == m + F(v - m) / (len(d) + 1)         # the newcomer's extra is shared by everyone

# tips, tacos
assert 4 * 62 == 248 and 5 * 70 == 350 and 350 - 248 == 102 == 70 + 4 * 8 and mean([62] * 4 + [102]) == 70 and 2.5 * 40 == 100

# lens
assert mean([3, 0, 4, 1]) == 2 and sum([3, 0, 4, 1]) == 8
t = [0] * 3 + [1] * 6 + [2] * 4
assert modes(t) == [1] and len(t) == 13; has('0, 0, 0, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2')
assert round(float(mean([4, 4, 5])), 1) == 4.3 and 4.3 * 10 == 43
assert mean([1, 10, 10, 10, 10]) == F(82, 10)
for d in product(range(5), repeat=5):
    assert sum(x < median(d) for x in d) * 2 <= 5 and sum(x > median(d) for x in d) * 2 <= 5

# check yourself
d = [3, 9, 0, 7, 6]
assert mean(d) == 5 and median(d) == 6 and d[2] == 0 and F(25, 4) == F('6.25')
d = [12, 5, 9, 21, 8, 10]
assert median(d) == F('9.5') and F(d[2] + d[3], 2) == 15 and 10.8 < float(mean(d)) < 10.9
d2 = [x + 2 for x in d]
assert mean(d2) == mean(d) + 2 and median(d2) == median(d) + 2 and max(d2) - min(d2) == max(d) - min(d)
late = [0] * 99 + [100]
assert mean(late) == 1 and sum(x < 1 for x in late) == 99
assert mean([2, 9, 5, 8]) == 6 and 2 + 9 + 5 == 16 and 18 - 16 == 2 and 5.3 < 16 / 3 < 5.4

# practice
p = [v for v, k in PETS.items() for _ in range(k)]
assert len(p) == 12 and sum(p) == 21 and mean(p) == F('1.75') and median(p) == 1 and modes(p) == [1] and max(p) - min(p) == 5 and sorted(p)[5:7] == [1, 1]
q = [6, 1, 4, 5]
assert mean(q) == 4 and up(q, 4) == 3 == down(q, 4)
for d in combinations_with_replacement(range(0, 31), 5):
    if sum(d) == 30 and median(d) == 4 and modes(d) == [3]:
        assert d[:3] == (3, 3, 4) and d[3] + d[4] == 20 and d[3] != d[4] and d[3] > 4
assert mean([3, 3, 4, 9, 11]) == 6 and modes([3, 3, 4, 9, 11]) == [3]
rent = [700, 720, 740, 750, 760, 780, 2400]
assert sum(rent) == 6850 and round(6850 / 7) == 979 and median(rent) == 750 and sum(x < mean(rent) for x in rent) == 6 and sum(x < median(rent) for x in rent) == 3 and sorted(rent)[5] < mean(rent)
has('Six of the seven rents are below $979', 'Only three are below the median')
assert 10 * 24 + 46 == 286 and F(286, 11) == 26 and (46 - 24) / 11 == 2
assert F(10 * 7 + 30 * 5, 40) == F('5.5') and 70 + 150 == 220
assert mean([4, 9, 5, 6]) == 6 and mean([4, 10, 5, 6]) == F(25, 4)
for _ in range(500):                                             # one change moves the middle by at most one place
    d = sorted(r.randint(0, 100) for _ in range(11))
    e = d[:]
    e[r.randrange(11)] = r.randint(-1000, 1000)
    assert d[4] <= median(e) <= d[6]
A, B = [18, 20, 22], [30, 50, 70]
assert (mean(A), mean(B), mean(A + [30]), mean([50, 70]), mean(A + B)) == (20, 50, F('22.5'), 60, 35)
for _ in range(500):
    A, B = [r.randint(0, 40) for _ in range(4)], [r.randint(0, 40) for _ in range(4)]
    x = B[0]
    assert (mean(A + [x]) > mean(A) and mean(B[1:]) > mean(B)) == (mean(A) < x < mean(B))

# Praxis
s = [0] * 4 + [1] * 6 + [2] * 7 + [3] * 3
assert len(s) == 20 and sum(s) == 29 and mean(s) == F('1.45') and mean([0, 1, 2, 3]) == F('1.5') and F(29, 4) == F('7.25') and F(20, 4) == 5
d = [14, 9, 26, 9, 17]
assert max(d) - min(d) == 17 and d[-1] - d[0] == 3 and median(d) == 14 and mean(d) == 15 and modes(d) == [9]
c = [3, 4, 4, 5, 6, 7, 8, 11]
assert mean(c) == 6 and mean(c + [60]) == 12 and median(c) == F('5.5') and median(c + [60]) == 6 and modes(c) == [4] == modes(c + [60]) and 60 - 6 == 54
d = [3, 8, 7, 2, 5]
assert median(d) == 5 and d[2] == 7 and sum(x < 7 for x in d) == 3 and sum(x > 7 for x in d) == 1
print('about-average: math ok')
