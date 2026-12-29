"""Recomputes the numbers and claims in The Better Buy."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = (ROOT / 'source' / 'ch07' / 'the-better-buy.ptx').read_text(encoding='utf-8')
W = (ROOT / 'assets' / 'widgets' / 'the-better-buy.html').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


D = lambda s: F(s)
# coffees
S, M, L = (12, D('3')), (16, D('3.2')), (24, D('5.4'))
assert "[['S', 12, 3], ['M', 16, 3.2], ['L', 24, 5.4]]" in W
cents = lambda k: 100 * k[1] / k[0]
oz = lambda k: k[0] / k[1]
assert (cents(S), cents(M), cents(L)) == (25, 20, D('22.5')) and (oz(S), oz(M)) == (4, 5) and abs(oz(L) - D('4.4')) < D('0.05')
land = lambda rate, k: oz(rate) * k[1] - k[0]                    # how far a tag is past its pole
assert land(M, L) == 3 and land(M, S) == 3 and oz(M) * L[1] == 27 and oz(M) * S[1] == 15
assert land(S, M) < 0 and land(S, L) < 0 and land(L, S) > 0 > land(L, M)
assert M[1] - S[1] == D('0.2')
assert D('3.2') / 2 == D('1.6') and D('1.6') / 2 == D('0.8') and 6 * D('0.8') == D('4.8') < L[1] and 24 / 4 == 6
assert F(16) / D('3.2') == F(24) / D('4.8')

# trips and lectures
assert F(72 * 40, 45) == 64 and (45 / 5, 40 / 5) == (9, 8) and 40 + 27 == 67 and 45 * 64 == 2880 == 40 * 72
assert F(45, 40) > 1
assert [60 / D(s) for s in ('1.25', '1.5', '2', '3')] == [48, 40, 30, 20]
assert (60 - 40, 40 - 30) == (20, 10) and 60 / D('2') == 60 / 2 and [1 / D(s) for s in ('1', '1.5', '2')] == [1, F(2, 3), F(1, 2)]
has('48, 40, 30 and 20 minutes', '20 minutes, and then only 10')
assert '[[\'\', 10, 15]], ask: 60, guess: [30, 40, 45, 50]' in W and F(10, 15) * 60 == 40

# stickers
assert 7 * 7 == 49 and 12 * 4 == 48 and 4 * 7 == 28 and F(7, 4) > F(12, 7)
for a, b, c, d in product(range(1, 9), repeat=4):
    assert (F(a, b) == F(c, d)) == (a * d == c * b) and (F(a, b) > F(c, d)) == (a * d > c * b)

# lens
assert 12 * 4 == 48 and 16 / D('3.2') == 5
assert (12 - 7, 7 - 4) == (5, 3) and F(5, 3) * 12 == 20 and F(7, 4) * 12 == 21
assert abs(F(40, 3) - D('13.33')) < D('0.01') and F(3, 4) * 10 == D('7.5')

# check yourself
assert D('4.5') / 18 == D('0.25') and 18 / D('4.5') == 4 and 18 * D('4.5') == 81; has('answer="25"')
b = {4: '1.76', 6: '2.7', 10: '4.2', 15: '6.6'}
assert [100 * D(v) / k for k, v in b.items()] == [44, 45, 42, 44]
assert (48 / 12, 48 / 12, 12 / 8, 12 / 8) == (4, 4, 1.5, 1.5)
assert F(35, 14) * 50 == 125 and 35 + 36 == 71 and F(14, 35) * 50 == 20 and F(35, 14) == D('2.5'); has('answer="125"')

# practice
assert (D('6.5') / 25, D('9.6') / 40, D('14.72') / 64) == (D('0.26'), D('0.24'), D('0.23'))
assert F(24, 45) * 60 == 32 and F(45, 24) * 40 == 75 and F(45, 24) == D('1.875') and F(24, 45) == F(8, 15) == F(5, 10) + F(1, 30)
assert F(9, 40) * 60 == D('13.5') < 14 and 9 * 60 == 540 and 14 * 40 == 560 and 40 * 60 == 2400 and F(540, 2400) == F(9, 40) and F(560, 2400) == F(14, 60)
assert F(3, 5) == F(12, 20) and F(3, 12) == F(5, 20) and F(3, 5) != F(20, 12)
assert D('4.48') / 16 == D('0.28') and 16 * D('0.3') == D('4.8')
assert F(95, 10) == D('9.5') and round(95 / 7, 2) == 13.57 and 7 * 12 == 84 < 95 < 8 * 12 == 96
t1, t2 = 30 + F(30, 2), 60 / F(3, 2)
assert t1 == 45 and 60 / t1 == F(4, 3) and t2 == 40 and 20 * 1 + 20 * 2 == 60

# praxis
assert 165 / 3 == 55 and 440 / 55 == 8 and 9 * 55 == 495 and 440 / 11 == 40
u = D('7.5') / 6
assert u == D('1.25') and 10 * u == 5 * D('2.5') == D('7.5') * F(10, 6) == D('12.5') != D('11.5')
assert F(90, 6) * 60 == 900 and 15 / 60 == .25 and 90 * 6 == 540; has('answer="900"')
print('the-better-buy: math ok')
