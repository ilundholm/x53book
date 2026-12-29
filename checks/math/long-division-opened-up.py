"""Recomputes Section 4.3 by really sharing hundreds, tens and ones, and checks that key values still appear in the source."""
import re, sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch04 as g

T = (ROOT / 'source' / 'ch04' / 'long-division-opened-up.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def share(n, d):
    """Biggest place first. Returns the steps (units in hand, given to each, left), the quotient and what's left in ones."""
    hand, q, steps = 0, 0, []
    for ch in str(n):
        hand = 10 * hand + int(ch); each = 0
        while hand >= d:
            hand -= d; each += 1
        steps.append((hand + each * d, each, hand)); q = 10 * q + each
    return steps, q, hand


assert share(652, 4) == ([(6, 1, 2), (25, 6, 1), (12, 3, 0)], 163, 0); has('163 dollars each', "Bring down the 5.", '20 tens')
assert share(618, 3) == ([(6, 2, 0), (1, 0, 1), (18, 6, 0)], 206, 0) and share(500, 3)[1:] == (166, 2) and 50000 % 3 == 2
assert 29 * 50 == 1450 == 2900 // 2 and 1972 - 1450 == 522 and 522 - 290 == 232 == 29 * 8 == 240 - 8 and 29 * 68 == 1972 and 60 + 8 == 20 * 3 + 8 == 68 and 30 * 60 == 1800 and 30 * 70 == 2100
assert share(634, 4)[1:] == (158, 2) and F(634, 4) == F(1585, 10) and 20 // 4 == 5; has('634\\div 4=158.5')
assert share(824, 8) == ([(8, 1, 0), (2, 0, 2), (24, 3, 0)], 103, 0) and share(735, 5) == ([(7, 1, 2), (23, 4, 3), (35, 7, 0)], 147, 0) and 652 // 2 == 326 and 326 // 2 == 163 and 326 % 3

# check yourself
assert share(852, 3) == ([(8, 2, 2), (25, 8, 1), (12, 4, 0)], 284, 0) and share(525, 5)[1] == 105 and 150 * 5 == 750
assert share(8712, 4)[0] == [(8, 2, 0), (7, 1, 3), (31, 7, 3), (32, 8, 0)] and share(435, 3)[0] == [(4, 1, 1), (13, 4, 1), (15, 5, 0)]
assert 24 * 30 == 720 and 1000 - 720 == 280 and 24 * 40 < 1000 and min((6, 40, 60, 600), key=lambda k: abs(k - F(2346, 38))) == 60 and F(27, 4) == F(675, 100) and 7 * 4 == 28
has('answer="105"', 'answer="6.75"', 'answer="605"')

# practice
assert [share(*p)[1:] for p in ((936, 4), (812, 7), (5418, 6))] == [(234, 0), (116, 0), (903, 0)] and F(22, 8) == F(275, 100)
assert 24 * 30 == 720 and 864 - 720 == 144 == 24 * 6 and 144 - 120 == 24 and 10 + 10 + 10 + 5 + 1 == 36 == 864 // 24
# the spill: search every dividend that fits what can still be read
fits = []
for n in range(100, 1000):
    st, q, left = share(n, 6)
    if str(n)[1] == '7' and q % 10 == 5 and left == 0 and st[0][1] * 6 == 6 and st[1][0] == 27 and st[1][1] * 6 == 24 and st[2][0] // 10 == 3 and st[2][1] * 6 == 30:
        fits.append((n, q, st[2][0]))
assert fits == [(870, 145, 30)]; has('870\\div 6=145')
assert 74 // 2 == 37 and 42 * 189 == 7938 and 7938 - 4200 == 3738 and 42 * 80 == 3360 and 3738 - 3360 == 378 == 42 * 9
assert 184 == 8 * 23 and 10 + 10 + 3 == 5 * 4 + 2 + 1 == 23
assert 48 * 20 == 960 and 1150 - 960 == 190 and 48 * 3 == 144 and 190 - 144 == 46 and divmod(1150, 48) == (23, 46); has('24 lots, with 2 empty spaces')
mid = [n for n in range(100, 1000) if n // 4 >= 100 and str(n // 4)[1] == '0']
assert mid == list(range(400, 440)) + list(range(800, 840)) and len(mid) == 80 and [n for n in range(1000) if n // 4 == 109] == [436, 437, 438, 439]; has('80 amounts: 400 to 439, and 800 to 839')

# Praxis
assert 3024 // 6 == 504 and share(3024, 6)[0][2:] == [(2, 0, 2), (24, 4, 0)] and 12 * 50 == 600 and 12 * 10 == 120 and 12 * 3 == 36 and 600 + 120 + 36 == 756 and 63 * 12 == 756
assert 4235 / 7 == 605 and 65 * 7 == 455 and 650 * 7 == 4550 and share(52, 4)[0] == [(5, 1, 1), (12, 3, 0)]
print('long-division-opened-up: math ok')
