"""Recomputes the numbers and claims in Picture It."""
import re
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
T = (ROOT / 'source' / 'ch10' / 'picture-it.ptx').read_text(encoding='utf-8')
W = (ROOT / 'assets' / 'widgets' / 'picture-it.html').read_text(encoding='utf-8')
from figs_ch10a import SOLD, READY, SHAPES, SATURDAY, CLUBS, SHOPS, BOOKS


def has(*xs):
    for x in xs:
        assert x in T, x


looks = lambda a, b, start: F(b - start) / F(a - start)
bins = lambda d, e, w: [sum(a <= x < a + w for x in d) for a in e]

# ticket sales: the text, the picture and the interactive agree
assert SOLD == [412, 418, 425, 431, 440] and 'SOLD = [412, 418, 425, 431, 440]' in W; has('412, 418, 425, 431 and 440')
assert looks(412, 440, 384) == 2 and 440 - 384 == 56 and 412 - 384 == 28 and round(440 / 412, 2) == 1.07 and round(100 * 28 / 412) == 7
assert [s for s in range(0, 409, 4) if looks(412, 440, s) == 2] == [384]
assert 440 - 412 == 28 and looks(412, 440, 400) == F(40, 12) > 3 and 412 - 400 == 12
# the theorem, brute force, above and below 0
for a in range(1, 14):
    for b in range(a + 1, 15):
        for s in range(-6, a):
            assert (looks(a, b, s) > F(b, a)) == (s > 0) and (looks(a, b, s) < F(b, a)) == (s < 0)

# the songs
BPM = [int(x) for x in re.search(r'BPM = \[([^\]]*)\]', W)[1].split(',')]
assert len(BPM) == 40
assert bins(BPM, (70, 95, 120), 25) == [24, 14, 2]
assert bins(BPM, (55, 80, 105), 25) == [2, 24, 14]
assert bins(BPM, (60, 85, 110), 25) == [13, 14, 13]
shapes = [[x for x in bins(BPM, [45 + o + 25 * k for k in range(5)], 25) if x] for o in range(25)]
hills = [v for v in shapes if len(v) == 3 and v[0] < v[1] > v[2] and v != [13, 14, 13]]
assert len(hills) > 1
assert sum(x <= 91 for x in BPM) == 24 and sum(92 <= x < 109 for x in BPM) == 2 and min(BPM) == 74 and max(BPM) == 123
# the static version: 0/10/20 against 5/15
q = [4, 6, 8, 9, 11, 12, 21, 22, 23]; has('4, 6, 8, 9, 11, 12, 21, 22 and 23')
assert bins(q, (0, 10, 20), 10) != bins(q, (-5, 5, 15), 10)

# getting ready
assert len(READY) == 20 and READY == sorted(READY)
stem = {k: ' '.join(str(x % 10) for x in READY if x // 10 == k) for k in range(9)}
for k, v in stem.items():
    has(f'<cell halign="right" right="medium">{k}</cell><cell>{v}</cell>')
h = bins(READY, range(0, 90, 10), 10)
assert h == [1, 5, 7, 4, 2, 0, 0, 0, 1]; has('hold 1, 5, 7, 4, 2, 0, 0, 0 and 1')
assert sum(h[3:]) == 7 and sum(h[4:]) == 3 and sum(h[:3]) == 13 and h[3] + h[4] == 6 and READY.count(24) == 3 and READY[-2:] == [45, 84]
assert SHAPES['symmetric'] == SHAPES['symmetric'][::-1]

# Saturday
n = sum(v for _, v in SATURDAY)
assert n == 40 and [v * 360 // n for _, v in SATURDAY] == [162, 90, 72, 36] and [100 * v // n for _, v in SATURDAY] == [45, 25, 20, 10]
# lens
assert dict(BOOKS)['Grade 2'] == 14 == 4 + 4 + 4 + 2 and 80 + 55 + 40 == 175
# check yourself
assert F(12, 40) * 360 == 108 and 360 - 108 == 252 and F(12, 40) == F(3, 10) and F(12, 100) * 360 == F(432, 10) and looks(5, 10, 0) == 2 == looks(10, 11, 9)
# practice
assert CLUBS == {'Art': (24, 30), 'Chess': (18, 12), 'Drama': (28, 22), 'Robotics': (20, 36)}
assert sum(a for a, _ in CLUBS.values()) == 90 and sum(b for _, b in CLUBS.values()) == 100 and max(abs(a - b) for a, b in CLUBS.values()) == 16
walk = [12, 5, 24, 8, 15, 3, 31, 12, 19, 6, 11, 27, 14, 38, 22]
has('12, 5, 24, 8, 15, 3, 31, 12,', '19, 6, 11, 27, 14, 38, 22')
assert len(walk) == 15
for k in range(4):
    has(f'>{k}</cell><cell>' + ' '.join(str(x % 10) for x in sorted(walk) if x // 10 == k) + '</cell>')
assert looks(F(380, 100), F(395, 100), F(375, 100)) == 4 and round(3.95 / 3.80, 2) == 1.04
assert round(840 / 812, 2) == 1.03 and looks(412, 440, -400) == F(840, 812)
for d in ([0, 0, 0, 0, 10, 10, 20], [9, 9, 9, 9, 19, 19, 29], [1, 3, 6, 8, 12, 17, 25]):
    assert bins(d, (0, 10, 20), 10) == [4, 2, 1]
assert [15 * x for x in (8, 3, 4, 3, 6)] == [120, 45, 60, 45, 90] and 8 + 3 + 4 + 3 + 6 == 24
t = [9] * 6 + [10] * 6
assert bins(t, (0, 10), 10) == [6, 6] and bins(t, (5,), 10) == [12]
assert all(len({x // 10 for x in range(s, s + 10)}) <= 2 for s in range(-20, 40))
# Praxis
a, b = SHOPS['Corner Cup'], SHOPS['Bean There']
assert [x > y for x, y in zip(a, b)] == [False, False, False, True, True] and (a[2], b[2], a[3], b[3]) == (45, 55, 60, 50)
pts = [41, 48, 52, 52, 56, 59, 60, 63, 65, 67, 67, 74]
for k in range(4, 8):
    has(f'>{k}</cell><cell>' + ' '.join(str(x % 10) for x in pts if x // 10 == k) + '</cell>')
assert sum(x > 60 for x in pts) == 5 and sum(x >= 60 for x in pts) == 6
assert looks(48, 51, 47) == 4

# the two Saturday pictures and the circle's degrees
has('360\\div40=9', '18\\times9=162', '18, 10, 8 and 4 students')
assert [v for _, v in SATURDAY] == [18, 10, 8, 4] and 360 // 40 == 9 and 18 * 9 == 162 and 162 + 90 + 72 + 36 == 360 and 2 * 18 < 40
# the ticket drawn twice as wide and twice as tall
assert 2 * 200 == 400 and 2 * 2 == 4
print('picture-it: math ok')
