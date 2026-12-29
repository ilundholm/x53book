"""Recomputes the numbers, claims and pictures in Section 13.1 and checks that key values still appear in the source."""
import re, sys
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch13 as g

T = (ROOT / 'source' / 'ch13' / 'what-are-you-measuring.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


# phones: A tallest, B covers the most, C heaviest and bulkiest; the table matches the picture
P = g.PHONES
top = lambda k: max(P, key=k)
assert top(lambda p: P[p][0]) == 'A' and top(lambda p: P[p][0] * P[p][1]) == 'B' and top(lambda p: P[p][1]) == 'B'
assert top(lambda p: P[p][0] * P[p][1] * P[p][2]) == 'C' == top(lambda p: P[p][3]) == top(lambda p: P[p][2])
for k, (h, w, t, m) in P.items():
    has(f'<row><cell>{k}</cell><cell>{h} mm</cell><cell>{w} mm</cell><cell>{t} mm</cell><cell>{m} g</cell></row>')

# rulers with few marks
spans = lambda m: {b - a for a, b in combinations(m, 2)}
assert spans((1, 2, 5, 7)) == set(range(1, 7)) and len(list(combinations(range(4), 2))) == 6 == 3 + 2 + 1
pair = {b - a: (a, b) for a, b in combinations((1, 2, 5, 7), 2)}
assert pair == {1: (1, 2), 2: (5, 7), 3: (2, 5), 4: (1, 5), 5: (2, 7), 6: (1, 7)}
six = [m for m in combinations(range(7), 4) if spans(m) == set(range(1, 7))]
assert six == [(0, 1, 4, 6), (0, 2, 5, 6)]; has('0, 1, 4 and 6', '0, 2, 5, 6')
nine = [(0,) + m + (9,) for m in combinations(range(1, 9), 3) if spans((0,) + m + (9,)) == set(range(1, 10))]
assert len(nine) == 4 and (0, 1, 2, 6, 9) in nine and (0, 1, 4, 7, 9) in nine and {tuple(sorted(9 - x for x in m)) for m in nine} == set(nine)
assert not [m for m in combinations(range(1, 9), 2) if spans((0,) + m + (9,)) == set(range(1, 10))] and len(list(combinations(range(5), 2))) == 10
has('There are four ways', '0, 1, 2, 6, 9 and 0, 1, 4, 7, 9')
for k in (2, 3, 5):
    assert spans((0, 1, k, 6)) != set(range(1, 7))

# pictures: rulers evenly marked, sticks where the text says
for name, (a, b, s, e) in g.BROKEN.items():
    (z, u, nums, _), = g.read_rulers(name)
    (x0, x1, _), = g.read_sticks(name)
    assert nums == list(range(a, b + 1)) and abs((x0 - z) / u - s) < .001 and abs((x1 - z) / u - e) < .001, name
assert g.BROKEN['ch13-broken-pencil.svg'][2:] == (3.5, 9) and F(9) - F(7, 2) == F(11, 2); has(r'5\tfrac12')
assert g.BROKEN['ch13-broken-praxis.svg'] == (4, 12, 5, 11.5) and 11.5 - 5 == 6.5 and 11.5 - 4 == 7.5; has('answer="6.5"')
assert g.BROKEN['ch13-milo-ruler.svg'][2:] == (1, 8); has("He'll use 7")
assert 6 * 60 == 360 and 3 * 58 < 360 and 7 * 43 + 58 <= 360
assert 11 - 4 == 7 and len(range(4, 12)) == 8 and 11 + 4 == 15; has('answer="7"')

# smaller unit, bigger number, in fluid ounces
oz = {'gallons': 128, 'quarts': 32, 'cups': 8, 'fluid ounces': 1}
order = re.findall(r'<block order="\d"><p>([^<]+)</p></block>', T)
assert order == sorted(oz, key=lambda k: F(1, oz[k])) and len(order) == 4
assert 3 * 4 == 12 and 8 // 2 == 4 and 4 * 24 == 96; has('96 spoonfuls')
assert 2 * 6 == 12 and 6 * 2 == 12 > 9
# estimates: 35 mL and 350 mL in cups (236.6 mL), liters in gallons (3.785)
assert 1.4 < 350 / 236.6 < 1.6 and 3.5 / 3.785 > .9 and 9 < 35 / 3.785 < 9.5 and 2 < 35 / 14.8 < 2.5
assert 400 * 63360 > 2.5e7                       # Memphis to Bristol, about 500 miles: tens of millions of inches
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('what-are-you-measuring: math ok')
