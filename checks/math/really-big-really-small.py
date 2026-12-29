"""Recomputes the numbers and claims in Section 3.5, and checks that key values still appear in the source."""
import re, sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch03b as g

T = (ROOT / 'source' / 'ch03' / 'really-big-really-small.ptx').read_text(encoding='utf-8')
T = re.sub(r'(<block[^>]*>\s*(?:<p>)?\s*<m>)\{([^<]+)\}(</m>)', r'\1\2\3', T)       # the braces only keep a block on one line
W = (ROOT / 'assets' / 'widgets' / 'really-big-really-small.html').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


P = lambda n: F(10) ** n
near = lambda a, b, tol: abs(F(a) - F(b)) <= F(str(tol)) * F(b)

# seconds
day, year = 86400, F(1461, 4) * 86400
assert 60 * 60 * 24 == day and 11 * day + 13 * 3600 + 46 * 60 + 40 == 10 ** 6
y = P(9) / year; assert F(31) + F(8, 12) < y < F(31) + F(8, 12) + F(1, 24)         # 31 years 8 months, and less than half a month
assert abs((P(9) - (31 * year + 8 * year / 12)) / day - 8) < 1; has('31 years, 8 months and about 8 days')
assert near(3.2e7, year, .02) and 20 * F('3.2e7') == F('6.4e8') and round(P(12) / year / 1000) == 32
assert 10 ** 6 / 1000 == 1000 and 2.7 < 1000 / 365.25 < 3 and 2700 < 10 ** 6 / 365.25 < 2800 and 16.5 < 1000 / 60 < 17
has('11 days, 13 hours, 46 minutes and 40 seconds', '31 years and 8 months', 'about 32,000 years', 'more than 2700 years')

# the steps, the theorem, the examples
assert 21 - -10 == 31 and 1 - -10 == 11 and 21 - 1 == 20 and P(9) / P(4) == 100000 and P(9) == 1000 * P(6) and 40 * 25 == 1000
for a in range(-12, 13):
    v = F(1)
    for _ in range(abs(a)):
        v = v * 10 if a > 0 else v / 10
    assert v == P(a) > 0
    for b in range(-12, 13):
        assert P(a) * P(b) == P(a + b)
assert P(5) * P(-2) == P(3) and F('9.5e20') == 950 * P(18) and '950,000,000,000,000,000,000' in T and F('0.000008') == 8 * P(-6) and 2 * P(5) > 9 * P(4)
assert 3 * F('3.2') == F('9.6') and 8 + 7 == 15 and near(299792458 * float(year), 9.46e15, .001) and near(3e8, 299792458, .001)
assert 2 * P(11) / (4 * P(6)) == 50000 == 5 * P(4)

# the things in the interactive, against measured sizes in meters (see the report for sources)
AU, LY = 1.496e11, 9.4607e15
REAL = {'a hydrogen atom': 1.06e-10, 'a strand of DNA': 2e-9, 'a coronavirus': 1e-7, 'a red blood cell': 7.5e-6, 'the width of a human hair': 7e-5, 'an ant': 5e-3, 'you': 1.7,
        'a basketball court': 94 * .3048, 'the Eiffel Tower': 330, 'Mount Everest': 8849, 'the Moon': 3.475e6, 'Earth': 1.2756e7, 'the Moon\u2019s path around Earth': 2 * 3.844e8,
        'the Sun': 1.39e9, 'Earth\u2019s path around the Sun': 2 * AU, 'Neptune\u2019s path around the Sun': 2 * 4.515e12, 'the trip to the next star': 4.24 * LY,
        'our galaxy, the Milky Way': 1e5 * LY}
found = {n.replace('\\u2019', '\u2019'): float(f'{m}e{e}') for n, m, e in re.findall(r"\{ name: '([^']+)', m: ([\d.]+), e: (-?\d+)", W)}
assert set(found) == set(REAL)
for k, v in found.items():
    assert abs(v / REAL[k] - 1) < .08, (k, v, REAL[k])
box = lambda v: next(n for n in range(-10, 30) if F(v) <= P(n) * (1 + F(1, 10 ** 9)))
quest = ['a red blood cell', 'the width of a human hair', 'Mount Everest', 'Earth', 'the Moon\u2019s path around Earth', 'the trip to the next star', 'our galaxy, the Milky Way']
assert [box(found[q]) for q in quest] == [-5, -4, 4, 8, 9, 17, 21]
has(r'<m>10^{-5}</m>, <m>10^{-4}</m>, <m>10^{4}</m>, <m>10^{8}</m>, <m>10^{9}</m>, <m>10^{17}</m> and <m>10^{21}</m>')
assert box(found['you']) == 1

# check yourself
assert P(7) / P(4) == 1000 and P(7) - P(4) == 9990000 and P(-3) == F('0.001')
assert [F('4.5') * P(k) for k in (6, 4, -2, -4)] == [4500000, 45000, F('0.045'), F('0.00045')]
assert 8 - 3 == 5 and 8 * -3 == -24
b = re.findall(r'<block order="\d"><p><m>(\d)\\times 10\^\{(-?\d)\}</m>', T)
v = [int(a) * P(int(n)) for a, n in b]; assert len(v) == 5 and v == sorted(v)
assert 62 * P(3) == F('6.2') * P(4) == F('0.62') * P(5) == 6200 * 10 == 62000

# practice
assert F('5.3e6') == 5300000 and F('6.2e-4') == F('0.00062') and F('4.07e5') == 407000 and 9 * P(-3) == F('0.009')
assert 2 * P(5) * 4 * P(3) == 8 * P(8) and 5 * P(6) * 6 * P(2) == 3 * P(9) == 30 * P(8) and 8 * P(9) / (2 * P(4)) == 4 * P(5)
assert g.MARKS['A'] == .001 and [round(g.MARKS[k] * 1000) for k in 'BCD'] == [100, 333, 500] and 328 * .001 < 1
assert P(9) / P(6) == 1000 and round(3.8e8 / 1.3e7) == 29 and 29 * 24 == 696 and round(384400 / 12756 * .24, 1) == 7.2 and F('4.2') * 1000 == 4200
assert 2 * 16 + 1 * 4 + 3 == 39 == int('213', 4) and [4 ** k for k in (3, 2, 1, 0)] == [64, 16, 4, 1]
assert P(20) / 2 == 5 * P(19) and P(5) / P(-10) == P(15) == P(20) / P(5) and P(5) / 1000 == 100

# praxis
assert F('4.7') * P(-4) == F('0.00047') and F('4.7') * P(4) == 47000 and F('4.7') * P(-3) == F('0.0047') and F('4.7') * P(-5) == F('0.000047')
assert 6 * P(8) / (6 * P(4)) == 10000 and 8 * P(4) < 3 * P(5) and 507300 // 1000 % 10 == 7 and 8 * 4 == 32 and 3 * 5 == 15
print('really-big-really-small: math ok')
