"""Recomputes the numbers, claims and pictures in Section 13.4 and checks that key values still appear in the source."""
import re, sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch13 as g

T = (ROOT / 'source' / 'ch13' / 'how-close.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


D = lambda s: F(s)
iv = lambda m, u: (D(m) - D(u) / 2, D(m) + D(u) / 2)

# the opening picture
assert len(g.TABLE) == 10 and min(g.TABLE) == 151.7 and max(g.TABLE) == 152.6 and max(set(g.TABLE), key=g.TABLE.count) == 152.1
dots = [(g._num(t, 'cx'), g._num(t, 'cy')) for t in re.findall(r'<circle [^>]*>', g.svg('ch13-ten-people.svg'))]
assert len(set(dots)) == 10 and sorted(round(151.5 + 1.5 * (x - 30) / 360, 1) for x, _ in dots) == sorted(g.TABLE)
# one 7 hides 11 readings in tenths
assert len([k for k in range(0, 200) if iv(7, 1)[0] <= F(k, 10) <= iv(7, 1)[1]]) == 11; has('11 possible readings')
assert iv(7, 1) == (F(13, 2), F(15, 2)) and iv(7, '0.1') == (D('6.95'), D('7.05'))
assert [(D(str(a)), D(str(b))) for _, a, b in g.PROMISE] == [iv(7, 1), iv(7, '0.1')]
assert iv(48, F(1, 4)) == (47 + F(7, 8), 48 + F(1, 8))
# rug
assert 7 * 4 == 28 and D('6.5') * D('3.5') == D('22.75') and D('7.5') * D('4.5') == D('33.75'); has('6.5\\times 3.5=22.75', '7.5\\times 4.5=33.75')
assert [F(x, 500) for x in (52,)] == [D('0.104')] and D('51.5') / 500 == D('0.103') and D('52.5') / 500 == D('0.105')
assert abs(5 * 1.609344 - 8.04672) < 1e-9 and abs(2 * 1.609344 - 3.218688) < 1e-9 and 1609.344 / 10 > 160
# believe it or not: nudge by half a unit each way
assert round(212 / 7.3, 4) == 29.0411; lo, hi = D('211.5') / D('7.35'), D('212.5') / D('7.25'); assert round(lo) == round(hi) == 29
assert D('28.8') < 212 / D('7.35') < D('28.9') and D('29.2') < 212 / D('7.25') < D('29.3'); has('29.0411', '28.8…', '29.2…')
assert F(152, 100) == D('1.52') and D('0.5') / 100 == D('0.005') and all(iv('1.52', '0.01')[0] <= x / 100 <= iv('1.52', '0.01')[1] for x in iv(152, 1)); has('152 millimeters', '1.52 millimeters', '0.005')
assert round(3_000_000 / 365) == 8219 and [round(x / 365, -2) for x in (2_500_000, 3_500_000)] == [6800, 9600]; has('8,219', '6,800 to 9,600')
# teacher's lens
assert 3 * 5280 == 15840 and F(5, 2) * 5280 == 13200 and F(7, 2) * 5280 == 18480 and 5280 // 2 == 2640; has('13{,}200', '18{,}480', '2,640')
# check yourself
assert iv(12, 1) == (D('11.5'), D('12.5')); has('answer="11.5"', 'answer="12.5"')
order = re.findall(r'<block order="\d"><p>([\d.]+) meters</p></block>', T)
assert [len(x.split('.')[1]) if '.' in x else 0 for x in order] == [0, 1, 2, 3]
assert all(round(2.134, k) == float(x) for k, x in enumerate(order))
assert all(iv('14.6', '0.1')[0] < D(x) < iv('14.6', '0.1')[1] for x in ('14.57', '14.63'))
for m, u, a, b in ((5, 1, '4.5', '5.5'), (5, '0.5', '4.75', '5.25'), (5, '0.1', '4.95', '5.05'), (5, '0.01', '4.995', '5.005')):
    assert iv(m, u) == (D(a), D(b)); has(f'>{a} to {b}</response>')
assert D('2.5') ** 2 == D('6.25') and abs(10 / 7 - 1.4285714) < 1e-7 and round(10 / 7, 1) == 1.4 and round(9.5 / 7, 2) == 1.36 and 10.5 / 7 == 1.5 and 8.207 < 5.1 * 1.609344 < 8.208
# practice
assert iv(23, 1) == (D('22.5'), D('23.5')) and iv('6.4', '0.1') == (D('6.35'), D('6.45')) and iv(F(13, 4), F(1, 4)) == (3 + F(1, 8), 3 + F(3, 8)) and iv(1200, 100) == (1150, 1250)
near = lambda x, u: round(F(x) / u) * u
rul, st = g.read_rulers('ch13-two-rulers.svg'), g.read_sticks('ch13-two-rulers.svg')
for (z, u, nums, _), (a, b, _) in zip(rul, st):
    assert nums == list(range(7)) and abs((a - z) / u) < .01 and abs((b - z) / u - g.TWO) < .01
assert near(D('4.7'), 1) == 5 and near(D('4.7'), F(1, 4)) == F(19, 4) and iv(F(19, 4), F(1, 4)) == (4 + F(5, 8), 4 + F(7, 8)) and iv(5, 1)[0] < 4 + F(5, 8)
assert 8 * D('2.4') == D('19.2') and [8 * x for x in iv('2.4', '0.1')] == [D('18.8'), D('19.6')]
assert F(40, 25) == D('1.6') and D('39.5') / 25 == D('1.58') and D('40.5') / 25 == D('1.62') and near(D('1.6'), 1) == 2
assert 8 * 19 == 152 and 8 * D('18.5') == 148 and 8 * D('19.5') == 156
assert 2 * (7 + 4) == 22 and 2 * (D('6.5') + D('3.5')) == 20 and 2 * (D('7.5') + D('4.5')) == 24
a, b = iv('5.2', '0.1'), iv('5.1', '0.1'); assert a[0] - b[1] == 0 and a[1] - b[0] == D('0.2') and D('0.05') / 20 == D('0.0025')
# praxis
assert [near(D(x), D('0.1')) == D('4.8') for x in ('4.73', '4.77', '4.86', '4.08')] == [False, True, False, False]
assert 12 * iv(6, '0.5')[1] == 75 and 12 * D('6.5') == 78; has('answer="75"')
r = [t for t in re.findall(r'<rect [^>]*>', g.svg('ch13-rectangle-range.svg'))][1:]
assert [(g._num(t, 'width') / 46, g._num(t, 'height') / 46) for t in r] == [(7.5, 4.5), (7, 4), (6.5, 3.5)]
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('how-close: math ok')
