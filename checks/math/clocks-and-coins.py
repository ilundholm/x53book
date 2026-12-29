"""Recomputes the numbers, claims and pictures in Section 13.3 and checks that key values still appear in the source."""
import re, sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch13 as g

T = (ROOT / 'source' / 'ch13' / 'clocks-and-coins.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


M = lambda h, m=0: 60 * h + m
hm = lambda d: divmod(d, 60)

# the alarm
assert M(1, 30) + 45 + 35 == M(2, 50) and M(6, 10) - M(2, 50) == M(3, 20) and F(610 - 250, 100) == F(36, 10); has('3:20 a.m.', '3.60')
# jumps
few = lambda d: min(h + abs(t) + abs(d - 60 * h - 10 * t) for h in range(20) for t in range(-9, 10))
assert hm(M(14, 38) - M(10, 50)) == (3, 48) and few(M(3, 48)) == 7 == 4 + 1 + 2 and M(4) - 10 - 2 == M(3, 48)
assert hm(M(30, 20) - M(22, 52)) == (7, 28) and few(M(7, 28)) == 12
# borrowing: same digits, money and time; the mistake is always exactly 40 minutes
assert 515 - 240 == 275 and hm(M(5, 15) - M(2, 40)) == (2, 35) and 115 - 40 == 75 and 75 - 40 == 35
for a, b in product(range(0, 720, 7), repeat=2):
    if a > b:
        d = (a // 60 * 100 + a % 60) - (b // 60 * 100 + b % 60)
        wrong = d // 100 * 60 + d % 100
        assert wrong - (a - b) == (40 if a % 60 < b % 60 else 0)
assert hm(M(6, 50) - M(2, 10)) == (4, 40)
half = sum(a < b for a in range(60) for b in range(60)) / 3600; assert .45 < half < .5
assert hm(M(13, 35) - M(9, 20)) == (4, 15) and 40 + 35 == 75 and M(3) + 75 == M(4, 15); has('4 hours and 15 minutes')
# zones: minutes behind Eastern
Z = {'E': 0, 'C': 60, 'M': 120, 'P': 180}
E = lambda t, z: t + Z[z]
assert E(M(12, 55), 'C') - E(M(13, 5), 'E') == 50 and M(13, 30) + 50 + 60 == M(15, 20) and M(12, 55) - M(13, 5) == -10 and M(15, 20) - M(13, 30) == 110
# money
coins = lambda d, c: min((sum(n) for n in product(*[range(d // k + 1) for k in c]) if sum(a * b for a, b in zip(n, c)) == d), default=None)
assert 2000 - 1335 == 665 == 5 + 10 + 25 + 25 + 100 + 500 and [1340, 1350, 1375, 1400, 1500, 2000][-1] == 2000
assert coins(68, (25, 10, 5, 1)) == 7 == len([25, 25, 10, 5, 1, 1, 1]) and sum([25, 25, 10, 5, 1, 1, 1]) == 68
assert coins(30, (25, 10, 1)) == 3 and 1 + 5 == 6
for d in range(1, 100):                                    # largest first is best in the U.S., for every amount
    n, r = 0, d
    for k in (25, 10, 5, 1): n, r = n + r // k, r % k
    assert coins(d, (25, 10, 5, 1)) == n
assert max(p + 5 * n + 10 * d for p in range(5) for n in range(2) for d in range(3) if not (n == 1 and d == 2)) == 24
# teacher's lens
assert hm(M(3, 10) - M(1, 45)) == (1, 25) and 110 - 45 == 65 and hm(M(1, 45) + M(2, 5)) == (3, 50) and M(1, 65) == M(2, 5)
# check yourself
assert hm(M(13, 10) - M(8, 25)) == (4, 45) and M(8, 25) + 300 == M(13, 25); has('answer="4"', 'answer="45"')
assert 58 - 40 == 18 and M(20, 40) - 180 == M(17, 40)
steps = re.findall(r'\$(\d+(?:\.\d\d)?)\b(?=[.<, ])', ' '.join(re.findall(r'<block order="\d"><p>(.*?)</p></block>', T)))
assert [round(100 * float(s)) for s in steps] == [640, 650, 700, 1000] and 635 + 5 + 10 + 50 + 300 == 1000
assert (7, 35, 70, 175) == tuple(7 * k for k in (1, 5, 10, 25)); has('$0.07', '$0.35', '$0.70', '$1.75')
# practice
assert hm(M(11, 5) - M(7, 48)) == (3, 17) and hm(M(30, 15) - M(21, 35)) == (8, 40) and M(10, 40) + M(2, 35) == M(13, 15) and M(16, 20) - M(1, 50) == M(14, 30)
assert g.read_clocks('ch13-two-clocks.svg') == g.CLOCKS == [(1, 52), (4, 7)] and hm(M(4, 7) - M(1, 52)) == (2, 15); has('2 hours 15 minutes')
assert divmod(14 * 220, 60) == (51, 20) and 14 * 340 == 4760 and divmod(560, 60) == (9, 20) and M(52) - (M(51) + 20) == 40 and F(220, 60) == 3 + F(2, 3)
assert 720 - 355 == 365 and hm(M(7, 20) - M(3, 55)) == (3, 25)
a, b = max(M(19, 30), M(17) + 180), min(M(21, 15), M(18, 30) + 180); assert (a, b) == (M(20), M(21, 15)) and hm(b - a) == (1, 15)
assert 512 - 462 == 50 and 500 - 462 == 38 == 25 + 10 + 3
assert 100 / F(1, 2) == 200 and hm(M(11, 45) - M(9, 15)) == (2, 30) and hm(M(13, 10) - M(10, 45)) == (2, 25)


def pays(n):
    s = {0}
    for k, c in zip(n, (1, 5, 10, 25)):
        s = {x + c * j for x in s for j in range(k + 1)}
    return s >= set(range(1, 100))


sets = [n for n in product(range(11), repeat=4) if sum(n) <= 10 and pays(n)]
assert min(map(sum, sets)) == 10 and (4, 1, 2, 3) in sets; has('<m>4+3+3=10</m>', '4 pennies, 1 nickel, 2 dimes and 3 quarters')
# praxis
assert hm(85 + 20 + 55) == (2, 40) and M(6, 45) + 160 == M(9, 25) and M(6, 45) + 140 == M(9, 5) and M(6, 45) + 180 == M(9, 45)
assert 620 - 235 == 385 and hm(M(6, 20) - M(2, 35)) == (3, 45)
assert 5 * 25 + 4 * 10 + 6 * 5 + 9 == 204 and 125 + 40 + 60 + 9 == 234; has('answer="2.04"')
assert hm(M(18, 35) + 120 - M(16, 50)) == (3, 45) and hm(M(18, 35) - M(16, 50)) == (1, 45)
# pictures: the marks on the time lines are to scale
for name, want in (('ch13-flight.svg', [M(3, 20), M(3, 55), M(4, 40), M(6, 10)]), ('ch13-class-time.svg', [M(9, 20), M(10), M(13), M(13, 35)])):
    x = [g._num(t, 'x1') for t in re.findall(r'<line [^>]*>', g.svg(name)) if g._num(t, 'x1') == g._num(t, 'x2')]
    assert len(x) == 4 and all(abs((x[i] - x[0]) / (x[3] - x[0]) - (want[i] - want[0]) / (want[3] - want[0])) < 1e-3 for i in range(4))
assert [t for _, t in g.ZONES] == ['9:00', '10:00', '11:00', '12:00']
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('clocks-and-coins: math ok')
