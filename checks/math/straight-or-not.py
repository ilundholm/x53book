"""Recomputes the numbers and claims in Section 9.7."""
import re, sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
from figs_ch09b import CANDLE, TANK

T = (ROOT / 'source' / 'ch09' / 'straight-or-not.ptx').read_text(encoding='utf-8')
W = (ROOT / 'assets' / 'widgets' / 'straight-or-not.html').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def diff(l):
    return [b - a for a, b in zip(l, l[1:])]


def rates(x, y):
    return [F(b, a) for a, b in zip(diff(x), diff(y))]


# the offers, in cents, added up day by day
A, B, C, payB, payC = [50000], [0], [0], 1000, 1
pays = []
for n in range(1, 31):
    A.append(A[-1] + 10000); B.append(B[-1] + payB); C.append(C[-1] + payC); pays.append(payC)
    if n > 1:
        assert payC == C[n - 1] + 1                    # one more penny than all the earlier days
    payB += 2000; payC *= 2
lead = ''.join(max((A[n], 'A'), (B[n], 'B'), (C[n], 'C'))[1] for n in range(1, 31))
assert lead == 'A' * 13 + 'B' * 5 + 'C' * 12 and [lead[n - 1] for n in (10, 15, 18, 20, 25)] == list('ABBCC')
assert all(B[n] == 1000 * n * n and C[n] == 2 ** n - 1 for n in range(31)) and 'JOBS = [10, 15, 18, 20, 25]' in W
assert B[25] == 625000 and C[25] > 33500000 and pays[4] == 16 and C[4] == 15
assert C[10] == 1023 and C[20] == 1048575 and C[30] == 1073741823 and 2 ** 10 > 1000; has('$10,485.75', '$10,737,418.23', '$10.23', '$335,000', '$6,250')
assert all(C[n] < min(A[n], B[n]) for n in range(1, 18))                     # slowest for more than two weeks
assert C[13] < C[14] < A[1] and C[14] == 16383
# lines
assert all(F((2*b + 3) - (2*a + 3), b - a) == 2 for a in range(-5, 5) for b in range(a + 1, 6))
assert F(640 - 310, 50 - 20) == 11 and 11*20 + 90 == 310 and 11*50 + 90 == 640 and 11*20 == 220
assert rates([0, 2, 5, 9], [4, 10, 19, 31]) == [3, 3, 3] and diff([4, 10, 19, 31]) == [6, 9, 12] and all(3*x + 4 == y for x, y in zip([0, 2, 5, 9], [4, 10, 19, 31]))
assert A[0] == 50000 and all(A[n] == 100 * (100*n + 500) for n in range(31)); has('y=100x+500', 'the slope is 100 <em>dollars per day</em>', 'the $500 you get before')
# differences
b = [10*n*n for n in range(1, 6)]
assert b == [10, 40, 90, 160, 250] and diff(b) == [30, 50, 70, 90] and diff(diff(b)) == [20] * 3
assert diff([4, 11, 18, 25, 32]) == [7] * 4 and [2*n*n for n in range(1, 6)] == [2, 8, 18, 32, 50] and diff([2, 8, 18, 32, 50]) == [6, 10, 14, 18] and diff([6, 10, 14, 18]) == [4] * 3
d = [1, 2, 4, 8, 16, 32]; assert diff(d) == d[:-1] and diff(diff(d)) == d[:-2]
assert [sum(max(c, r) == m for c in range(5) for r in range(5)) for m in range(5)] == [1, 3, 5, 7, 9]
# lens
assert all(3*x + 4 == y for x, y in ((1, 7), (2, 10), (3, 13))) and 3*1 + 7 == 10
assert diff([5, 7, 11, 17]) == [2, 4, 6] and rates([0, 1, 3, 6], [5, 7, 11, 17]) == [2, 2, 2] and all(2*x + 5 == y for x, y in zip([0, 1, 3, 6], [5, 7, 11, 17]))
assert 100 * 12 == 1200 and [100 * 2**k for k in range(4)] == [100, 200, 400, 800]
# check yourself
assert TANK == [(0, 30), (6, 90)] and F(60, 6) == 10 and F(90, 6) == 15 and F(60, 3) == 20; has('answer="10"')
assert 12 + 45 == 57
assert diff([5, 9, 13, 17, 21]) == [4] * 4 and diff([20, 17, 14, 11, 8]) == [-3] * 4 and diff(diff([2, 5, 10, 17, 26])) == [2] * 3 and [5 * 2**k for k in range(5)] == [5, 10, 20, 40, 80]
assert diff([2, 8, 12, 22]) == [6, 4, 10] and all(2*x + 2 == y for x, y in zip([0, 3, 5, 10], [2, 8, 12, 22]))
assert F(23 - 11, 4) == 3 and 11 - 6 == 5 and 3*6 + 5 == 23 and 11 - 24 == -13 and 11 - 3 == 8; has('answer="5"')
# practice
assert [65*h for h in (1, 2, 3, 4)] == [65, 130, 195, 260] and F(CANDLE[1][1] - CANDLE[0][1], CANDLE[1][0]) == F(-3, 2) and 20 - F(3, 2)*4 == 14
assert 20 / F(3, 2) == 13 + F(1, 3) and 20 - F(3, 2)*16 == -4 and F(1, 3)*60 == 20
assert [6, 15, 24, 33] == [6 + 9*k for k in range(4)] and [6, 12, 24, 48] == [6 * 2**k for k in range(4)] and 12 < 15 and 48 > 33
assert [n for n in range(31) if B[n] == 5000*n] == [0, 5] and 5000*2 == 10000 and B[2] == 4000 and B[5] == 25000 and all(B[n] > 5000*n for n in range(6, 31))
t = [n*(n + 1)//2 for n in range(1, 8)]
assert t == [1, 3, 6, 10, 15, 21, 28] and diff(t[:5]) == [2, 3, 4, 5] and diff(diff(t[:5])) == [1, 1, 1]
h = [F(31, 10), F(5), F(71, 10), F(89, 10), F(11)]
assert diff(h) == [F(19, 10), F(21, 10), F(18, 10), F(21, 10)] and h[0] + 365 * F(79, 80) > 300
assert [2**n for n in (1, 3, 10, 20)] == [2, 8, 1024, 1048576] and F(2**20, 10) == F(1048576, 10) and round(2**20 / 10 / 1000) == 105 and F(1024, 10) == F(512, 5)
assert 4 < F(2**20, 10000) - 100 < 5; has('taller than a 100-meter race is long', 'by almost 5 meters')      # millimeters to meters
off = lambda r: sum(10 + r*k for k in range(10))
assert min(r for r in range(100) if off(r) > 1500) == 32 and off(32) == 1540 and off(31) == 1495 and sum(range(10)) == 45 and 31.1 < 1400/45 < 31.2
tot = [sum(3**k for k in range(n)) for n in range(1, 25)]
assert tot[:5] == [1, 4, 13, 40, 121] and all(2*x + 1 == 3**(n + 1) and x == (3**(n + 1) - 1)//2 for n, x in enumerate(tot))
assert next(n + 1 for n, x in enumerate(tot) if x > 10**8) == 18 and 3**17 == 129140163 and 3**18 == 387420489
# Praxis
tab = [(2, 9), (4, 15), (6, 21)]
fits = [[m*x + k == y for x, y in tab] for m, k in ((6, -3), (2, 5), (3, 3), (3, 9))]
assert fits == [[True, False, False], [True, False, False], [True] * 3, [False] * 3]
assert F(-5 - 7, 3 + 1) == -3 and F(-12, 2) == -6 and F(-2, 4) == F(-1, 2); has('answer="-3"')
assert diff([2, 4, 8, 16]) == [2, 4, 8]

labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))

# the steps in the table, and the picture of offer B in squares
cells = lambda *r: ''.join(f'<cell>{x}</cell>' for x in r)
sB, sC = [10 + 20*k for k in range(6)], [2**k for k in range(6)]
assert diff(B[:7]) == [100 * x for x in sB] and pays[:6] == sC and diff(A[:7]) == [10000] * 6 and diff(sB) == [20] * 5
has(cells(*[100] * 5), cells(*sB[:5]), cells(*sC[:5])); assert sB[5] == 110 and sC[5] == 32; has('B adds $110', 'C adds 32 cents')
assert B[12] == 144000 and 10 * 144 == 1440 and B[10] == 100 * 1000; has('$1,440', '<m>10\\times 144=1440</m>')
assert all(sum(sB[k] if k < 6 else 10 + 20*k for k in range(n)) == 10*n*n for n in range(1, 40))
print('straight-or-not: math ok')
