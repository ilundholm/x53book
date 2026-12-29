"""Recomputes the numbers and claims in Section 9.6."""
import re, sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
from figs_ch09b import BATTERY, BIKE, SENSOR, WASHER

T = (ROOT / 'source' / 'ch09' / 'graphs-tell-stories.ptx').read_text(encoding='utf-8')
W = (ROOT / 'assets' / 'widgets' / 'graphs-tell-stories.html').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def rates(p):
    return [F(b[1] - a[1], b[0] - a[0]) for a, b in zip(p, p[1:])]


# the walks
assert '[[0, 1], [4, 5], [7, 5], [10, 2]]' in W and '[[0, 1], [6.5, 3], [3.5, 5], [10, 7]]' in W and '7 - .24 * (t - 5) * (t - 5)' in W
z = [(F(0), F(1)), (F(13, 2), F(3)), (F(7, 2), F(5)), (F(10), F(7))]
places = sorted(a[1] + (b[1] - a[1]) * (5 - a[0]) / (b[0] - a[0]) for a, b in zip(z, z[1:]))
assert places[1] == 4 and abs(places[0] - F(5, 2)) < F(1, 20) and abs(places[2] - F(11, 2)) < F(1, 20)


def best():
    """The most of Graph 4 that a walk can cover: at each moment, the most branches within half a meter of one spot."""
    got = tot = 0
    for k in range(1000):
        t = F(2 * k + 1, 200)
        at = [a[1] + (b[1] - a[1]) * (t - a[0]) / (b[0] - a[0]) for a, b in zip(z, z[1:]) if min(a[0], b[0]) < t < max(a[0], b[0])]
        tot += len(at)
        got += max(sum(abs(x - y) <= 1 and x >= y for x in at) for y in at)
    return got / tot


assert .73 < best() < .77, best()          # "about three quarters"
# battery
assert BATTERY == [(0, 100), (4, 60), (6, 60), (9, 15), (11, 85), (16, 35)] and rates(BATTERY) == [-10, 0, -15, 35, -10]
assert 85 - 15 == 70 and 60 - 15 == 45 and 85 - 35 == 50
# boat
assert [4*h + 6 for h in range(1, 6)] == [10, 14, 18, 22, 26] and 4*100 + 6 == 406 and 4*-1 + 6 == 2
# walkers: Jo 4 -> 6, Sam 0 -> 8
assert F(2, 10) < F(8, 10) and 4 + F(2, 10)*3 > F(8, 10)*3 and 0 < F(4) / (F(8, 10) - F(2, 10)) < 10
# check yourself
f = lambda x: 3*x + 1
assert [f(2), f(5), f(9), f(12)] == [7, 16, 28, 37] and 28 + 12 == 40 and 28 + 3 == 31; has('answer="37"')
assert 14 * 30 == 420
# practice
assert rates(WASHER) == [10, 0, -20, 0, 10, 0, -20, 0] and [p[0] for p in WASHER] == [0, 4, 20, 22, 24, 28, 36, 38, 45]
assert [3*x + 5 for x in (0, 1, 2, 10, 4)] == [5, 8, 11, 35, 17] and [len(w) for w in ('ox', 'cat', 'giraffe', 'zebra')] == [2, 3, 7, 5]
lib = [(0, 0), (15, 3), (45, 3), (55, 1), (65, 1), (85, 0)]
assert min(abs(r) for r in rates(lib) if r) == F(1, 20) == abs(rates(lib)[-1]) and 15 + 30 == 45 and 45 + 10 + 10 + 20 == 85
assert [x for x in range(-99, 99) if 2*x == x + 4] == [4] and round(38, -1) == round(41, -1) == 40
assert SENSOR == [(0, 2), (3, 5), (6, 5), (8, 1), (10, 1)] and [8 - d for _, d in SENSOR] == [6, 3, 3, 7, 7] and rates(SENSOR)[0] == 1 and rates(SENSOR)[2] == -2
assert 2 + 1*2 == 4 and 5 - 2*F(1, 2) == 4 and 6 + F(1, 2) == F(13, 2)
# Praxis
assert BIKE == [(0, 0), (10, 2), (15, 2), (35, 4), (55, 0)] and rates(BIKE)[2] * 60 == 6 and rates(BIKE)[2] == F(1, 10) and F(4, 20) * 60 == 12; has('answer="6"')
sets = re.findall(r'<statement><p>((?:\(-?\d+, \d+\)(?:, )?)+)</p>', T)
assert len(sets) == 4
fun = []
for s in sets:
    p = re.findall(r'\((-?\d+), (\d+)\)', s)
    fun.append(len({a for a, _ in p}) == len(set(p)))
assert fun == [True, True, False, True]
ys = [3, 9, 19, 33]
for g, ok in ((lambda x: 6*x - 3, False), (lambda x: 3**x, False), (lambda x: x*x + 2, False), (lambda x: 2*x*x + 1, True)):
    assert ([g(x) for x in (1, 2, 3, 4)] == ys) is ok
assert 6*3 - 3 == 15 and 3**3 == 27 and [2*x*x for x in (1, 2, 3, 4)] == [2, 8, 18, 32]

labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('graphs-tell-stories: math ok')
