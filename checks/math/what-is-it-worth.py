"""Recomputes the numbers and claims in What Is It Worth?"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch11' / 'what-is-it-worth.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def ev(pairs):
    pairs = [(F(v), F(p)) for v, p in pairs]
    assert sum(p for _, p in pairs) == 1
    return sum(v * p for v, p in pairs)


# the committee's wheel
wheel = [20] + [3] * 8 + [0] * 11
assert len(wheel) == 20 and sum(wheel) == 44 and wheel.count(0) > 10
assert F(sum(wheel), 20) == F(22, 10) == ev([(20, F(1, 20)), (3, F(8, 20)), (0, F(11, 20))]) and 500 * (2 - F(22, 10)) == -100 and 500 // 20 == 25
assert 20 * F(1, 20) == 1 and 3 * F(8, 20) == F(12, 10)
# one night: spread is hundreds of dollars, and the school is ahead now and then
d = {0: 1.0}
for _ in range(500):
    n = {}
    for k, v in d.items():
        for pay, q in ((20, .05), (3, .40), (0, .55)):
            n[k + 2 - pay] = n.get(k + 2 - pay, 0) + v * q
    d = {k: v for k, v in n.items() if v > 1e-14}
ahead = sum(v for k, v in d.items() if k > 0)
assert .10 < ahead < .20 and abs(sum(k * v for k, v in d.items()) + 100) < .01
assert sum(v for k, v in d.items() if k < -200) > .1

# designs
a = [20] + [1] * 8
assert 25 * (40 - sum(a)) == 300 and F(9, 20) == F(45, 100)
b = [20] + [3] * 9
assert 60 - sum(b) == 13 and sum(b) == 47 and 25 * 13 == 325 and len(b) / 20 >= .4
assert ev([(2, F(3, 5)), (5, F(2, 5))]) == F(32, 10)

# beanbag game
hit, miss = 60 * F(2, 5), 60 * F(3, 5)
k = (hit * F(1, 4), hit * F(3, 4), miss * F(1, 3), miss * F(2, 3))
assert (hit, miss) + k == (24, 36, 6, 18, 12, 24) and F(2, 5) * F(1, 4) == F(1, 10) == F(6, 60)
assert F(24 + 12, 60) == F(3, 5) and k[0] * 12 + k[1] * 2 + k[2] == 120
assert ev([(12, F(1, 10)), (2, F(3, 10)), (1, F(1, 5)), (0, F(2, 5))]) == 2

# raffle, warranty
assert F(500 + 5 * 20, 400) == F(3, 2) and 5 - F(3, 2) == F(7, 2) and 20 * F(3, 2) == 30 and 100 - 30 == 70
assert F(6, 100) * 250 == 15 and 39 - 15 == 24

# lens
assert 7.5 < 23 / 3 < 8 and 6 * F(1, 6) == 1 and F(1, 2) * F(1, 2) == F(1, 4)

# check yourself
assert F(0 + 0 + 2 + 6, 4) == 2 and 2.6 < 8 / 3 < 2.7; has('answer="2"')
assert F(21, 6) == F(7, 2) and F(500, 250) == 2
assert F(1, 2) * F(3, 5) == F(30, 100) and 50 + 60 == 110; has('answer="30"')
assert [F(6, 2), F(50, 10), 4, F(600, 100), F(10, 5)] == [3, 5, 4, 6, 2]

# practice
assert 200 * (4 - F(7, 2)) == 100
w = [10, 0, 2, 0, 0, 2, 0, 0, 2, 0]
assert len(w) == 10 and sum(w) == 16 and F(16, 10) + F(9, 10) == F(5, 2) and sum(x > 0 for x in w) == 4
p = F(8, 10)
assert (p * p, 2 * p * (1 - p), (1 - p)**2) == (F(64, 100), F(32, 100), F(4, 100)) and 2 * p * p + 2 * p * (1 - p) == F(16, 10)
assert F(7, 10) * 120 + F(3, 10) * 40 == 96 and 96 * 5 == 480
assert 24 * 8 == 192 and F(2, 10) * 240 == 48 and 192 < 240
dbl = F(sum(x == y for x, y in product(range(6), repeat=2)), 36)
assert dbl == F(1, 6) and 5 * dbl == F(5, 6) and 6 * dbl == 1


def worth(rolls):
    """best expected value with this many rolls allowed, and the faces to keep on the first one"""
    if rolls == 1:
        return F(7, 2), None
    later = worth(rolls - 1)[0]
    return sum(max(F(x), later) for x in range(1, 7)) / 6, [x for x in range(1, 7) if x > later]


assert worth(2) == (F(17, 4), [4, 5, 6]) and worth(3)[1] == [5, 6] and round(float(worth(3)[0]), 2) == 4.67
assert worth(3)[0] == F(1, 3) * F(11, 2) + F(2, 3) * F(17, 4)

# Praxis
assert 100 * (F(2, 10) * 10 - 3) == -100
assert F(6, 10) * F(3, 10) == F(18, 100); has('answer="18"')
o = list(product('HT', range(1, 7)))
assert F(sum(c == 'H' and x < 3 for c, x in o), 12) == F(1, 6) and F(sum(c == 'H' and x <= 3 for c, x in o), 12) == F(1, 4) and F(1, 2) + F(1, 3) == F(5, 6)
assert F(10, 5) == 2
print('what-is-it-worth: math ok')
