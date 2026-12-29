"""Recomputes the numbers and claims in Section 3.1 and checks that key values still appear in the source."""
import re, sys
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = (ROOT / 'source' / 'ch03' / 'groups-rows-rectangles.ptx').read_text(encoding='utf-8')
sys.path.insert(0, str(ROOT / 'assets' / 'img'))


def has(*xs):
    for x in xs:
        assert x in T, x


groups = lambda a, b: sum(1 for _ in range(a) for _ in range(b))       # count a groups of b one at a time

# the blur game
looks = [groups(4 * 2 ** k, 3 * 2 ** k) for k in range(5)]
assert looks == [12, 48, 192, 768, 3072] and all(b == 4 * a for a, b in zip(looks, looks[1:])); has('192, 768 and 3072', 'from 12 to 48')
pixels = 4032 * 3024
assert 12_000_000 < pixels < 12_500_000 and pixels / 86400 > 4 * 31; has('4032 rows and 3024')

for a in range(12):
    for b in range(12):
        assert groups(a, b) == groups(b, a) == sum([b] * a)
assert sum([5] * 3) == 15 and 15 - 5 == 10 and len(set(product('gys', 'jksc'))) == 12
assert 10 * 7 - 7 == 9 * 7 == 63 ; has('70-7=63')
# memory wipe: every fact is at most one adding or subtracting away from the ones, twos, fives and tens
KNOWN = (1, 2, 5, 10)
for a, b in product(range(1, 11), repeat=2):
    have = {k * b for k in KNOWN} | {k * a for k in KNOWN}
    assert a * b in have or any(a * b in (x + y, x - y) for x in have for y in have), (a, b)
for a, (x, y) in {3: (2, 1), 4: (5, -1), 6: (5, 1), 7: (5, 2), 8: (10, -2), 9: (10, -1)}.items():
    assert x + y == a and x in KNOWN and abs(y) in KNOWN
    for b in range(1, 11):
        assert groups(x, b) + (1 if y > 0 else -1) * groups(abs(y), b) == groups(a, b)
    has(f'<m>{a}={x}{y:+d}</m>')
assert set(range(1, 11)) - set(KNOWN) == {3, 4, 6, 7, 8, 9} and 5 + 2 + 2 == 9 and 2 + 2 == 4
assert (6 * 7, 8 * 7, 4 * 7) == (42, 56, 28); has('make 42', 'leave 56', 'For 28')
assert 24 + 24 == 48 == 40 + 8 == 8 * 6 and len(set(product(range(3), range(5)))) == 15

# check yourself
assert groups(10, 10) == 100 and 80 - 8 == 72 == 9 * 8 and 80 - 9 == 71 and 80 - 10 == 70 == 10 * 7; has('answer="100"', 'answer="8"')

# practice
import figs_ch03a  # noqa: E402  (the napkin really covers 3 rows of 4)
f, _ = figs_ch03a.covered()
dots = [(float(x), float(y)) for x, y in re.findall(r'cx="([\d.]+)" cy="([\d.]+)"', ''.join(f.o))]
pts = [tuple(map(float, p.split(','))) for p in re.search(r'polygon points="([^"]+)"', ''.join(f.o)).group(1).split()]


def inside(p):
    c = [(b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) for a, b in zip(pts, pts[1:] + pts[:1])]
    return all(v > 0 for v in c) or all(v < 0 for v in c)


hid = [d for d in dots if inside(d)]
assert len(dots) == 63 == 7 * 9 and len(hid) == 12 and len({y for _, y in hid}) == 3 and 63 - 12 == 51; has('63 on the tray and 12 hidden', 'count the 51')
assert 3 * 14 == 42 and 42 - 14 == 28; has('42 songs, which is 28 more')
assert len(set(product(range(4), range(5), range(3)))) == 60
F = range(1, 11)
assert len({tuple(sorted(p)) for p in product(F, F)}) == 55 and len({tuple(sorted(p)) for p in product((3, 4, 6, 7, 8, 9), repeat=2)}) == 21; has('(a) 55; (b) 21')
assert 4 + 4 + 5 + 3 + 4 == 20
assert 64 * 50 == 3200 == 40 * 80


def deal(bags):
    out = []
    while any(bags):
        out.append(sum(b > 0 for b in bags)); bags = [max(0, b - 1) for b in bags]
    return out


assert deal([5, 4, 2]) == [3, 3, 2, 2, 1] and deal([3, 3, 2, 2, 1]) == [5, 4, 2]; has('3, 3, 2, 2, 1')
for t in product(range(1, 6), repeat=4):
    assert deal(deal(list(t))) == sorted(t, reverse=True)

# Praxis
assert len(set(product(range(3), range(2), range(4)))) == 24; has('answer="24"')
assert 5 * 8 == 40 and 6 * 8 == 48
print('groups-rows-rectangles: math ok')
