"""Recomputes the numbers and claims in Every Shade of Orange."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch07' / 'every-shade-of-orange.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


red = lambda r, y: F(r) / (F(r) + F(y))                     # the fraction that's red
same = lambda a, b: red(*a) == red(*b)


def fewest(target, cup, top=60):
    return min((r + y, r - cup[0], y - cup[1]) for r in range(cup[0], top) for y in range(cup[1], top) if r + y and same((r, y), target))


# play: levels 3 and 4 of the interactive
W = (Path(__file__).resolve().parents[2] / 'assets' / 'widgets' / 'every-shade-of-orange.html').read_text(encoding='utf-8')
assert '[[1, 2, 0, 0], [3, 2, 0, 0], [2, 3, 4, 3], [3, 4, 4, 4], null]' in W
assert fewest((2, 3), (4, 3)) == (10, 0, 3) and fewest((3, 4), (4, 4)) == (14, 2, 4)
for a, b in ((1, 2), (3, 2), (2, 3), (3, 4)):
    for k in range(1, 5):
        assert not same((k * a + 1, k * b + 1), (a, b)) and same((2 * k * a, 2 * k * b), (a, b))
assert red(4, 10) < red(2, 3) and 4 > 2 and F(10, 4) > F(3, 2)      # paler, more red, on a steeper line

# ratio
assert same((4, 6), (2, 3)) and red(2, 3) == F(2, 5)
assert [(4 * k, 6 * k) for k in (1, 2, 10, 12)] == [(4, 6), (8, 12), (40, 60), (48, 72)] and 11 + 1 == 12
assert same((14, 21), (2, 3)) and 24 + 36 == 60 and same((24, 36), (2, 3))

# adding and pouring
assert not same((6, 8), (2, 3)) and red(2, 3) < red(6, 8) < red(8, 10) < F(1, 2)
R = range(0, 9)
for a, b, c, d in product(R, repeat=4):
    if a + b and c + d:
        lo, hi, mix = min(red(a, b), red(c, d)), max(red(a, b), red(c, d)), red(a + c, b + d)
        assert (lo < mix < hi) if lo < hi else mix == lo
    if a + b and c:
        assert same((a + c, b + c), (a, b)) == (a == b)

# jugs
A, B = F(1, 3), F(3, 4)
mix_of = lambda p, q: red(p * A + q * B, p * (1 - A) + q * (1 - B))
assert (12 * A, 12 * (1 - A), 12 * B, 12 * (1 - B)) == (4, 8, 9, 3)
for size in (1, 12, 24, 7):
    assert same((size * (A + B), size * (2 - A - B)), (13, 11))
assert red(4, 3) > red(13, 11)
assert (3 * A + 4 * B, 3 * (1 - A) + 4 * (1 - B)) == (4, 3)
works = [(p, q) for p in range(1, 13) for q in range(1, 13) if same((p * A + q * B, p * (1 - A) + q * (1 - B)), (4, 3))]
assert works == [(3, 4), (6, 8), (9, 12)]

# Pat reads the labels: always between, and different for different names of the same jug
pat = lambda p, q: red(p[0] + q[0], p[1] + q[1])
assert same((10, 20), (1, 2)); has('13 cups of red and 11 of yellow', '{13:21}', '3 cups of A and 4 cups of B')
assert pat((1, 2), (3, 1)) == red(4, 3) == F(4, 7) and A < F(4, 7) < B
assert pat((10, 20), (3, 1)) == red(13, 21) < F(1, 2) < red(4, 3)
said = [pat((1, 2), (3 * k, k)) for k in range(1, 2000)]
assert said == sorted(said) and all(v < B for v in said) and B - said[-1] < F(1, 1000)
assert mix_of(3, 4) == red(4, 3) and mix_of(30, 4) == red(13, 21)
assert all(F(2 * k, 2 * k + 3 * k) == F(2, 5) for k in (F(1, 2), 10, F(7, 3)))      # bigger or smaller boxes, still 2 of 5

# lens
assert same((6, 15), (2, 5)) and not same((6, 9), (2, 5)) and 5 - 2 == 9 - 6 == 3
assert red(3, 7) == F(3, 10)
assert red(3, 4) == F(3, 7) == F(36, 84) > red(5, 7) == F(5, 12) == F(35, 84) and (6 - 5, 8 - 7) == (1, 1)
assert red(1, 2) < red(5, 7)

# check yourself
assert red(3, 5) == F(3, 8)
assert same((20, 35), (4, 7)) and 20 - 4 + 7 == 23 and 20 + 35 == 55; has('answer="35"')
assert same((10, 15), (6, 9)) and same((1, F(3, 2)), (6, 9)) and not same((7, 10), (6, 9)) and not same((9, 6), (6, 9))
o = [(1, 4), (2, 5), (3, 6), (4, 7), (5, 5)]
assert sorted(o, key=lambda p: red(*p)) == o and len({red(*p) for p in o}) == 5
assert red(8, 13) > red(3, 8)
assert red(1, 3) == F(1, 4) and red(1, 2) == F(1, 3) and 1 - red(2, 1) == F(1, 3)

# practice
assert all(same(p, (3, 4)) for p in ((6, 8), (3, 4), (15, 20)))
assert 40 * F(3, 5) == 24 and 18 / F(3, 5) == 30
assert red(5, 8) > red(3, 5) and same((3, 5), (15, 25)) and same((5, 8), (15, 24)) and red(2, 3) > red(3, 5)
assert (18 + 6, 12 + 4) == (24, 16) and same((24, 16), (3, 2)) and red(18 + 5, 12 + 5) < red(3, 2) and same((18, 12), (3, 2)) and 18 + 12 == 30
assert F(90, 15) * 2 == 12 and F(75, 15) * 2 == 10 and 12 - 1 == 11 and 90 - 11 == 79
assert fewest((2, 3), (5, 4)) == (15, 1, 5)
assert [1440 * F(k, 12) for k in (3, 4, 5)] == [360, 480, 600] and 1440 / 3 == 480
assert (20 * F(2, 5) + 16 * F(5, 8), 20 * F(3, 5) + 16 * F(3, 8)) == (18, 18) and F(20, 5) == 4 and F(16, 8) == 2
mix = lambda p, q: red(p * A + q * B, p * (1 - A) + q * (1 - B))
assert mix(3, 2) == F(1, 2) and mix(1, 4) == F(2, 3) and red(4, 1) > B and red(1, 3) < A
assert 4 + 4 * 9 == 40 and 8 + 4 * 3 == 20 and 9 - 3 == 6 and 8 - 4 == 4

# praxis
assert 36 * F(4, 9) == 16; has('answer="16"')
assert not same((8, 10), (5, 7)) and 8 - 5 == 10 - 7
assert F(3, 2 + 3 + 7) == F(1, 4)
p = {(2, 6): F(1, 4), (4, 11): F(4, 15), (2, 5): F(2, 7), (1, 4): F(1, 5)}
assert all(red(*k) == v for k, v in p.items()) and max(p, key=p.get) == (2, 5)
print('every-shade-of-orange: math ok')
