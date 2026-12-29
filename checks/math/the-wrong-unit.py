"""Recomputes the numbers, claims and pictures in Section 13.2 and checks that key values still appear in the source."""
import re, sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch13 as g

T = (ROOT / 'source' / 'ch13' / 'the-wrong-unit.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


IN = {'in': F(1), 'ft': F(12), 'yd': F(36), 'mi': F(63360), 'cm': 1 / F(254, 100), 'mm': 1 / F(254, 10), 'm': 100 / F(254, 100), 'km': 100000 / F(254, 100)}
CUP = {'floz': F(1, 8), 'c': F(1), 'pt': F(2), 'qt': F(4), 'gal': F(16)}
conv = lambda v, a, b, S=IN: F(v) * S[a] / S[b]

assert conv(5, 'yd', 'in') == 180 and conv(3, 'gal', 'c', CUP) == 48 and F(352, 16) == 22; has('180 inches', '48 cups', '22 pounds')
wrong = lambda k: F(k) * k                                  # multiplying when you should divide, or the reverse
assert wrong(3) == 9 and wrong(12) == 144 and wrong(2000) == 4000000; has('four million')
assert conv(2, 'yd', 'ft') == 6 and conv(2, 'yd', 'in') == 72
assert F(760, 16) == F(95, 2) and F(95, 2) - 45 == F(5, 2); has('760\\div 16=47.5')
ftps = F(30 * 5280, 3600)
assert ftps == 44 and 3 * ftps == 132; has('3\\times 44=132')
assert 12 * 12 == 144 and 3 ** 2 == 9 and 3 ** 3 == 27 and 12 ** 3 == 1728 and 100 ** 2 == 10000 and 100 ** 3 == 10 ** 6
assert 1.05 < 1 / .946353 < 1.06 and abs(1 / .45359237 - 2.2) < .01 and abs(1.609344 - 1.6) < .01 and abs(4.4482216 - 4.45) < .002
# teacher's lens
assert 48 // 12 == 4 and F(36, 9) == 4 and F(36, 3) == 12 == 3 * 4 and F(4, 12) == F(1, 3) and round(6 + 1 / 3, 2) == 6.33 and 6.11 < 6.4 < 6 + 11 / 12
# check yourself
assert 13 * 12 == 156 and 13 + 12 == 25 and 13 * 3 == 39; has('answer="156"')
assert F(45, 12) == F(15, 4); has('3.75 feet per hour')
ABBR = {'centimeter': 'cm', 'inch': 'in', 'foot': 'ft', 'meter': 'm', 'kilometer': 'km', 'mile': 'mi'}
order = [ABBR[w] for w in re.findall(r'<block order="\d"><p>1 (\w+)</p></block>', T)]
assert len(order) == 6 and order == sorted(order, key=IN.get)
assert F(2, 4) == F(1, 2) and conv(2, 'qt', 'c', CUP) == 8 and 8 / F(1, 2) == 16; has('answer="0.5"', 'answer="16"')
# practice
assert F(7, 2) * 12 == 42 and 96 // 16 == 6 and F(650, 1000) == F(65, 100) and F(9, 4) * 60 == 135; has('42 inches', '0.65 liter', '135 minutes')
assert (40 + 8) // 16 == 3 and 4 * 2 * 2 == 16
assert len(g.SHADE) == 15 and sum(i < 3 for i, j in g.SHADE) == 9 and F(15, 9) == F(5, 3) and 15 * 144 == 2160; has('2160 square inches', '1\\tfrac23')
s = g.svg('ch13-stage.svg'); assert s.count(f'width="50" height="50" rx="0" fill="{g.C.peach}"') == 15
assert F(100, 10) * 3600 == 36000 and 25 * 1.6 == 40 > 36
assert round(100 * 4.45) == 445 and 30 * 12 == 360 == 144 * F(5, 2) and F(30, 12) == F(5, 2)
assert F(81, 27) == 3 and F(81, 3) == 27 == 9 * 3
assert 3 * 100 + 5 == 305 and 3 + F(5, 100) == F(305, 100)
f = lambda c: F(9, 5) * c + 32
assert (f(0), f(100), f(10), f(20)) == (32, 212, 50, 68)
# praxis
assert F(9, 4) * 5280 == 11880 and 2 * 5280 == 10560 and F(9, 4) * 1760 == 3960 and F(21, 10) * 5280 == 11088; has('answer="11880"')
assert 126 // 9 == 14 and 126 // 3 == 42 and 126 * 3 == 378 and 126 * 9 == 1134 and F(45 * 5280, 60) == 3960; has('3,960 feet per minute', '1,134')
assert 4000 * 1000 == 4000000
# picture: three equal bars
s = g.svg('ch13-opposite.svg')
for k, fill in ((2, g.C.peach), (6, g.C.mint), (72, g.GOLD)):
    b = [r for r in re.findall(r'<rect [^>]*>', s) if f'fill="{fill}"' in r]
    assert len(b) == k and abs(sum(g._num(r, 'width') for r in b) - 270) < .2
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('the-wrong-unit: math ok')
