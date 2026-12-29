"""Recomputes the numbers and claims in Section 3.3 and checks that key values still appear in the source."""
from itertools import product
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch03' / 'cut-the-rectangle.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def places(n):
    return [int(d) * 10 ** k for k, d in reversed(list(enumerate(reversed(str(n)))))]


def pieces(a, b):
    """partial products by place value; checked against the count of tiles"""
    p = [x * y for x in places(a) for y in places(b)]
    assert sum(p) == sum(b for _ in range(a))
    return p


# play and text
assert 7 * 10 + 7 * 8 == 126 == 63 + 63 and 7 * 5 + 7 * 13 == 126
assert pieces(21, 51) == [1000, 20, 50, 1] and 1001 + 70 == 1071 == 21 * 51; has('1001+70=1071')
for a, b, c in product(range(8), repeat=3):
    assert a * (b + c) == a * b + a * c
assert 300 - 6 == 294 == 6 * 49; has('300-6=294')
assert 8 * (45 + 7) == 8 * 52 == 416 == 360 + 56; has('8\\times 52=416')
assert pieces(23, 47) == [800, 140, 120, 21] and 23 * 47 == 1081 and 3 * 47 == 141 and 20 * 47 == 940; has('800+140+120+21=1081')
assert 141 + 94 == 235 and 21 + 120 == 141 and 140 + 800 == 940

# lens
assert pieces(24, 53) == [1000, 60, 200, 12] and 1000 + 12 + 260 == 1272 == 24 * 53 and 24 + 53 == 77; has('1012+260=1272')
assert 140 - 2 == 138 and 140 - 14 == 126

# check yourself
assert pieces(36, 52) == [1500, 60, 300, 12] and 36 * 52 == 1872 and 1500 + 60 + 300 == 1860; has('answer="12"')
assert [x == 8 * 27 for x in (8 * 20 + 8 * 7, 8 * 20 + 7, 8 * 30 - 8 * 3, 8 * 30 - 3, 5 * 27 + 3 * 27)] == [True, False, True, False, True]
assert 60 * 38 == 2280 and 6 * 38 == 228
assert (90 + 18, 500 - 5, 80 + 24, 180 - 6) == (9 * 12, 5 * 99, 4 * 26, 3 * 58) and len({9 * 12, 5 * 99, 4 * 26, 3 * 58}) == 4
assert 48 * 61 * 10 == 29280 and 48 * 61 % 10 == 8
assert 5 * (6 * 7) == 210 and (5 * 6) * (5 * 7) == 1050

# practice
assert [8 * 23, 6 * 98, 15 * 14, 21 * 35] == [184, 588, 210, 735] == [160 + 24, 600 - 12, 140 + 70, 700 + 35]; has('(a) 184; (b) 588; (c) 210; (d) 735')
sol = [(x, r) for x in range(1, 60) for r in range(1, 60) if r * 20 == 200 and 4 * x == 24]
assert sol == [(6, 10)] and pieces(14, 26) == [200, 60, 80, 24] and 14 * 26 == 364; has('=364')
assert pieces(34, 26) == [600, 180, 80, 24] and 34 * 26 == 884 == 104 + 780
assert 40 * 60 == 2400 and 50 * 60 == 3000
assert 2 * 38 == 76 and 5 * 38 == 190 and 76 + 190 == 266 and 76 + 1900 == 1976 == 52 * 38; has('52\\times 38')
assert 12 * 35 == 420 and 12 * 4 == 48 and 12 * 39 == 468
assert pieces(21, 132) == [2000, 600, 40, 100, 30, 2] and 21 * 132 == 2772; has('2772')
assert 280 - 7 == 273 == 7 * 39 == 210 + 63 and 40 * 7 - 42 == 7 * 34
rev = lambda n: n % 10 * 10 + n // 10
for m, n in product([x for x in range(11, 100) if x % 10], repeat=2):           # the backward twins rule, for every pair
    assert (m * n == rev(m) * rev(n)) == ((m // 10) * (n // 10) == (m % 10) * (n % 10))
assert 12 * 42 == 504 == 21 * 24 and 13 * 42 == 546 and 31 * 24 == 744 and 13 * 62 == 806 == 31 * 26 and 24 * 63 == 1512 == 42 * 36
assert pieces(12, 42) == [400, 20, 80, 4] and pieces(21, 24) == [400, 80, 20, 4]; has('400, 20, 80 and 4', '400, 80, 20 and 4')

# Praxis
assert pieces(45, 27) == [800, 280, 100, 35] and (40 + 7, 5 + 20) == (47, 25); has("800, 47, 25, 35"); has('800, 280, 100, 35')
assert 60 * 30 + 2 * 1 == 1802 and 62 * 31 == 1922 and 62 + 186 == 248 and 62 + 31 == 93
assert 450 - 18 == 432 == 9 * 48; has('answer="18"')
print('cut-the-rectangle: math ok')
