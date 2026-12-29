"""Recomputes Section 4.2 by walking loops one step at a time, and checks that key values still appear in the source."""
import re, sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch04 as g

T = (ROOT / 'source' / 'ch04' / 'track-1000.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def song(track, k):                     # walk there
    s = 1
    for _ in range(track - 1):
        s = 1 if s == k else s + 1
    return s


def div(n, d):                          # take away groups until you can't
    q = 0
    while n >= d:
        n -= d; q += 1
    return q, n


assert song(1000, 7) == 6 and [song(t, 7) for t in (71, 700, 703)] == [1, 7, 3] and song(1000, 6) == 4 and song(1000, 8) == 8
has('Song 6, <q>Quiet Hours.</q>', 'Song 1, song 7 and song 3', "it's song 4. With 8 songs, it's song 8")
w = (ROOT / 'assets' / 'widgets' / 'track-1000.html').read_text(encoding='utf-8')
assert re.findall(r"'([^']+)'", re.search(r'var SONG = \[(.*?)\]', w).group(1))[5] == 'Quiet Hours'
for j in (1, 3, 7, 10, 70, 100):
    assert all((song(t + j, 7) == song(t, 7)) == (j in (7, 70)) for t in range(1, 15))
assert song(4 + 10, 7) == song(4 + 3, 7) and div(1000, 7) == (142, 6) and 142 * 7 == 994 and div(1000, 6) == (166, 4) and 166 * 6 == 996 and 125 * 8 == 1000
assert str(1000 / 7).startswith('142.857142857') and 2.2 < 1000 * 3.5 / 60 / 24 < 2.6
assert div(100, 7) == (14, 2); D = 'Sun Mon Tue Wed Thu Fri Sat'.split()
after = lambda day, n: D[(D.index(day) + n) % 7]
assert after('Wed', 100) == 'Fri' and after('Sat', 60) == 'Wed' and after('Tue', 365) == 'Wed' and after('Tue', 366) == 'Thu' and div(60, 7) == (8, 4)
assert div(30, 4) == (7, 2) and F(30, 4) == F(15, 2) and div(29, 4) == (7, 1)
assert div(14, 3) == div(22, 5) == (4, 2) and F(14, 3) > F(22, 5)
assert div(31, 7) == (4, 3) and div(50, 6) == (8, 2) and 50 == 7 * 6 + 8 and div(500, 7) == (71, 3) and song(500, 7) == 3 and song(2000, 7) == 5 and 2000 == 284 * 7 + 12

# check yourself
assert div(90, 8) == (11, 2) and 90 - 80 == 10 and div(52, 8) == (6, 4) and F(52, 8) == F(13, 2) and max(div(n, 9)[1] for n in range(500)) == 8
assert div(7, 2) == div(13, 4) == (3, 1) and F(7, 2) == F(35, 10) and F(13, 4) == F(325, 100)
assert [t for t in (10, 30, 73, 103) if song(t, 7) == song(3, 7)] == [10, 73] and song(30, 7) == 2 and song(103, 7) == 5
has('answer="2"', 'answer="8"', 'answer="15"')

# practice
assert [div(*p) for p in ((47, 5), (100, 8), (365, 7), (1234, 10))] == [(9, 2), (12, 4), (52, 1), (123, 4)]
assert div(26, 4) == (6, 2) and F(26, 4) == F(13, 2) and div(29, 8) == (3, 5) and div(29, 3) == (9, 2)
o = ''.join(g.leftover_read()[0].o); assert o.count('<circle') == 29 and o.count('<rect') == 3
assert div(23, 4) == div(53, 10) == (5, 3) and F(23, 4) > F(53, 10)
assert f'{2000 / 23:.7f}' == '86.9565217' and div(2000, 23) == (86, 22) and 86 * 23 == 1978
beads = ('CCSD' * 30)[:75]; assert beads[-1] == 'S' and beads.count('C') == 38 and div(75, 4) == (18, 3); has('A square; 38 circles')
assert div(27, 4) == (6, 3) and 3 * 5 + 3 * 4 == 27
assert all(any((a[i] + a[j]) % 2 == 0 for i in range(3) for j in range(i)) for a in product(range(4), repeat=3))
assert not any((a + b) % 2 == 0 for a, b in [(1, 2)])
# 8 numbers, only their remainders by 7 matter: 7 can all differ, 8 can't
assert len(set(range(7))) == 7 and all(len(set(p)) < 4 for p in product(range(3), repeat=4))

# Praxis
assert div(170, 12) == (14, 2) and div(75, 8) == (9, 3) and div(38, 5) == (7, 3) and 38 - 30 == 8 and 12 * 9 + 5 == 113 and 12 * 5 + 9 == 69 and 9 * 17 == 153
# the picture: shares drawn to scale
o = [tuple(map(float, m)) for m in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', ''.join(g.same_4r2()[0].o))]
wid = [r[2] for r in o]; assert abs(wid[5] / wid[0] - 2 / 3) < .01 and abs(wid[11] / wid[6] - 2 / 5) < .01
print('track-1000: math ok')
