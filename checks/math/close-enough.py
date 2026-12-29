"""Recomputes the numbers and claims in Close Enough, and checks that key values still appear in the source."""
import re
from fractions import Fraction as F
from math import floor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = (ROOT / 'source' / 'ch01' / 'close-enough.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def rnd(x, unit):
    """nearest multiple of unit, with the middle going up"""
    q = F(x) / F(unit)
    return (floor(q) + (q - floor(q) >= F(1, 2))) * F(unit)


def pat(t):
    """round one place at a time down to tenths"""
    x = F(t)
    for k in range(len(t.split('.')[1]) - 1, 0, -1):
        x = rnd(x, F(1, 10**k))
    return x


# rounding
assert rnd(3728, 100) == 3700 and rnd('2.997', '0.01') == 3 and F('2.995') < F('2.997')
assert [rnd('8.3467', u) for u in ('0.001', '0.01', '0.1')] == [F('8.347'), F('8.35'), F('8.3')] and rnd('8.347', '0.01') == F('8.35') and rnd('8.35', '0.1') == F('8.4') and pat('8.3467') == F('8.4')

# friendly numbers
assert F('38.95') + F('21.49') + F('8.25') == F('68.69') < 80
assert 1500 * 500 == 750000 and 20 * 24 == 480 and 480 * 1461 == 701280 and 4 * 365 + 1 == 1461; has('701,280')
assert rnd(358, 10) == 360 and 350 == 7 * 50 and 360 % 7; has('350\\div 7=50')
pay = [F('23.95'), F('24.50'), F('13.75')]                        # Can you pay? (three 20s)
assert sum(pay) == F('62.20') > 60 and [rnd(p, 10) for p in pay] == [20, 20, 10] and all(rnd(p, 10) < p for p in pay)
assert sum(pay) - 50 == F('12.20') > 12; has('$23.95, $24.50 and $13.75', 'total is $62.20', 'Dev got 50, Priya got 63, and Wen got 64')
front = [p // 10 * 10 for p in pay]
assert front == [20, 20, 10] and [rnd(p - f, 1) for p, f in zip(pay, front)] == [4, 5, 4] and sum(front) + 13 == 63; has('4+5+4=13')
assert [rnd(p, 5) for p in pay[:2]] == [25, 25] and rnd(pay[2], 1) == 14 and 25 + 25 + 14 == 64
mild = [F('38.95'), F('21.49'), F('8.25')]                        # some up, some down
assert {rnd(p, 10) > p for p in mild} == {True, False} and sum(rnd(p, 10) for p in mild) == 70; has('it gives 70')

# lens
assert 512 + 289 == 801 < 600 + 300 == 900 and F(27, 8) == F('3.375') and 3 * 8 == 24
assert 24 * 6 * F('3.75') == 540 and 25 * 24 == 600

# check yourself
assert rnd(6512, 1000) == 7000 and rnd(6512, 100) == 6500; has('answer="7000"')
assert 612 * 39 == 23868
assert rnd('2.46', 1) == 2 and pat('2.46') == F('2.5')
assert [rnd(x, '0.1') == F('8.3') for x in ('8.24', '8.25', '8.2999', '8.349', '8.35')] == [False, True, True, True, False]
assert F('19.8') * F('5.1') == F('100.98') and 58 * 41 == 2378 and 402 - 197 == 205 and F('7.9') + F('0.49') == F('8.39')

# practice
x = '7495.638'
assert [rnd(x, u) for u in (1000, 100, 10, 1, '0.1', '0.01')] == [7000, 7500, 7500, 7496, F('7495.6'), F('7495.64')]
assert rnd(rnd(rnd(x, 10), 100), 1000) == 8000
for unit, lo, hi in ((100, 350, 449), (10, 395, 404)):
    s = [n for n in range(1000) if rnd(n, unit) == 400]
    assert (s[0], s[-1]) == (lo, hi)
svg = (ROOT / 'assets' / 'img' / 'ch01-crowd.svg').read_text(encoding='utf-8')
box = {}
for a, b in re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)"', svg):
    i = int((float(b) - 9) // 100) * 4 + int((float(a) - 10) // 100)
    box['ABCDEFGHIJKL'[i]] = box.get('ABCDEFGHIJKL'[i], 0) + 1
assert sum(box.values()) == 148 and box['A'] == 8 and box['C'] == 19 and [box[k] for k in 'BHIK'] == [13, 17, 8, 11]
assert 12 * 8 == 96 and 12 * 19 == 228 and 13 + 17 + 8 + 11 == 49 and 12 * F(49, 4) == 147
assert 40 * 1500 == 60000 and 2 * 15 * 1500 == 45000
assert 47 * 68 < 50 * 70 and 38 * 52 == 1976 and 812 - 389 == 423
assert 298 + 403 == 701 and 300 + 403 == 703 and 3 * F('2.40') == F('7.20') and rnd('7.20', 1) == 7 and 3 * rnd('2.40', 1) == 6 and 3 * F('0.40') == F('1.20')
b = 15 * 60 * 16 * 365
assert b == 5256000 and 15000 * 400 == 6000000 and 10 < 60e6 / b < 12
for places, want in ((4, '8.3445'), (5, '8.34445'), (6, '8.344445')):
    n = 10**places
    lo = next(k for k in range(83 * n // 10, 84 * n // 10) if pat(f'{k // n}.{k % n:0{places}d}') == F('8.4'))
    assert F(lo, n) == F(want)
for k in range(83000, 84000):                                     # Pat is wrong exactly between 8.3444... and 8.35
    t = f'{k // 10000}.{k % 10000:04d}'
    assert (pat(t) != rnd(t, '0.1')) == (F(751, 90) < F(t) < F('8.35'))
assert F(751, 90) == F('8.34') + F(4, 900)                        # 8.3444...

# Praxis
tot = 4 * F('2.89') + 3 * F('1.15') + F('31.49')
assert tot == F('46.50') and min((36, 47, 53, 60), key=lambda v: abs(v - tot)) == 47 and F('2.89') + F('1.15') + F('31.49') == F('35.53') and 12 + 9 + 32 == 53
assert rnd('3.0964', '0.01') == F('3.10') and rnd('3.0964', '0.001') == F('3.096')
assert F('0.48') * 61 == F('29.28') and F('0.48') * 5 == F('2.4')
assert 43 * 78 < 45 * 80 < 50 * 80 and 40 * 80 < 43 * 78 and 40 * 75 < 43 * 78
print('close-enough: math ok')
