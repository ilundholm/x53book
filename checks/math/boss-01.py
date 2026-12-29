"""Recomputes the numbers and claims on Chapter 1's Boss Level page, and checks that key values still appear in the source."""
import re, sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = (ROOT / 'source' / 'ch01' / 'boss-level.ptx').read_text(encoding='utf-8')
FIG = (ROOT / 'assets' / 'img' / 'figs_ch01.py').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def base(n, b):
    s = ''
    while n:
        s, n = str(n % b) + s, n // b
    return s or '0'


SYM = {'0': '\\square', '1': '\\triangle', '2': '\\lozenge', '3': '{\\bowtie}'}
w = lambda s: ''.join('.' if c == '.' else SYM[c] for c in s)

# pages 1 and 2
page1 = eval(re.search(r'BASE4 = (\{.*?\})', FIG).group(1))
assert all(base(n, 4) == s for n, s in page1.items()) and sorted(page1) == [1, 2, 3, 4, 5, 7]
has(f'<m>{w(base(6, 4))}</m> and <m>{w(base(8, 4))}</m>', f'<m>{w("33")}</m>, which is 15', f'{w("100")}=16')
a, b = re.search(r"enumerate\(\('(\d+)', '(\d+)'\)\):\n    numeral\(f, 212", FIG).groups()
assert (int(a, 4), int(b, 4)) == (45, 31) and base(76, 4) == '1030' and 64 + 12 == 76; has(f'<m>{w("1030")}</m>')

# page 3
t1, t2 = F(2, 4), F(1, 4) + F(3, 16)
assert t1 == F('0.5') and t2 == F('0.4375') and F(3, 16) == F('0.1875') and t2 < t1
frac4 = lambda s: sum(F(int(d), 4**(i + 1)) for i, d in enumerate(s))
between = [s for s in (base(n, 4).zfill(3) for n in range(64)) if t2 < frac4(s) < t1]
assert between == ['131', '132', '133']
has(*[w('0.' + s) for s in between])

# the estimate
assert 3 * 24 * 60 * 3 == 12960 and 3 * 60 * 24 == 4320 == 3600 + 720 and 200 * 25 * 3 == 15000

# page 4
hand = eval(re.search(r'HAND = (\[.*?\])', FIG).group(1))
rows = [base(int(r, 2), 4).zfill(4) for r in hand]
assert rows == ['0220', '2222', '2222', '2222', '3332', '3332', '1330', '0320'] and int(hand[0], 2) == 40 == 32 + 8
for n in range(256):
    assert ''.join(format(int(d), '02b') for d in base(n, 4).zfill(4)) == format(n, '08b')
has('00101000, then 10101010 three times, then 11111110 twice, then 01111100 and 00111000')
assert hand == ['00101000'] + ['10101010'] * 3 + ['11111110'] * 2 + ['01111100', '00111000']
assert base(10, 4) == '22'

# mixed practice
line = list(range(1, 13))
assert len([p for p in line if p > 5]) == 7 and line[::-1].index(5) + 1 == 8
assert 3 + F(14, 10) + F(25, 100) == F('4.65')
assert int('243', 5) == 73 and base(74, 5) == '244' and base(75, 5) == '300'
o = ['0.0699', '0.68', '0.7', '0.706']
assert sorted(o, key=F) == o and F('0.7') < F('0.703') < F('0.706') and F('0.0699') < F('0.1') < F('0.5') < F('0.68'); has(', '.join(o))
assert 1000000 // 500 * 2 == 4000 and 333 < 4000 / 12 < 334
r = [n for n in range(400, 600) if (n + 5) // 10 == 50]
assert (r[0], r[-1], len(r)) == (495, 504, 10)
total = pages = 0
while total < 1005:
    pages += 1; total += len(str(pages))
assert total == 1005 and pages == 371 and 1005 - 189 == 816 == 3 * 272; has('371 pages')

# Praxis
assert 70 + 16 + F('0.5') == F('86.5') and 70 + 16 + 5 == 91; has('answer="86.5"')
assert 50 + F('0.3') + F('0.007') == F('50.307')
assert F('0.6') / F('0.006') == 100
assert -(-3915 // 52) == 76 and 8 * 52 == 416
assert [(n + 50) // 100 * 100 for n in (2549, 2651, 2551, 2695)] == [2500, 2700, 2600, 2700]
print('boss-01: math ok')
