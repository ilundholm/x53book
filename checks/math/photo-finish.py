"""Recomputes the numbers and claims in Photo Finish, and checks that key values still appear in the source."""
import re
from fractions import Fraction as F
from itertools import permutations, product
from math import ceil
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch01' / 'photo-finish.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


asc = lambda *t: sorted(t, key=F)
shown = lambda t: F(ceil(F(t) * 100), 100)          # track rule: up to the next hundredth unless exact

# the final and the play
assert F('9.789') - F('9.784') == F(5, 1000) and shown('9.784') == shown('9.789') == F('9.79')
assert asc('11.4', '11.35', '11.342', '11.09') == ['11.09', '11.342', '11.35', '11.4']; has('Wes, Jo, Imani, Cruz')
assert asc('11.35', '11.345', '11.343', '11.3425', '11.3421', '11.342') == ['11.342', '11.3421', '11.3425', '11.343', '11.345', '11.35']
assert F('11.40') == F('11.4000') == F('11.4')
assert F('9.784') == 9 + F('0.7') + F('0.08') + F('0.004') == 9 + F(784, 1000)

# the First Difference Rule and the theorem about pairs, by brute force on decimals with up to 4 places
D = [''.join(p) for k in range(1, 5) for p in product('0123456789', repeat=k) if k < 4 or p[0] in '46']
import random
random.seed(1)
for _ in range(60000):
    a, b = random.choice(D), random.choice(D)
    n = max(len(a), len(b))
    x, y = a.ljust(n, '0'), b.ljust(n, '0')
    diff = [(p, q) for p, q in zip(x, y) if p != q]
    assert (F('0.' + a) > F('0.' + b)) == bool(diff and diff[0][0] > diff[0][1])
    if x != y:                                            # Always Room for One More
        assert abs(int(x + '0') - int(y + '0')) >= 10
E = [''.join(p) for k in range(1, 4) for p in product('0123456789', repeat=k)]
for a in E:                                               # no pair catches both judges
    for b in E:
        if len(a) < len(b) and F('0.' + a) != F('0.' + b) and int(a) != int(b):
            true = b if F('0.' + b) > F('0.' + a) else a
            milo, ada = (a if int(a) > int(b) else b), a
            assert milo == true or ada == true
for a, b in (('5', '50'),):                                # ...unless the two are equal: each judge picks one, and both are wrong
    assert F('0.' + a) == F('0.' + b) and int(b) > int(a) and len(a) < len(b); has('0.5 or 0.50')
assert F('0.009') < F('0.0099') < F('0.00999') < F('0.01')

# examples, lens
assert asc('50.6', '50.58', '50.603', '50.07') == ['50.07', '50.58', '50.6', '50.603']; has('50.07, 50.58, 50.6, 50.603')
assert F('9.7840') < F('9.7841') < F('9.7850')
assert asc('8.4', '8.35', '8.342', '8.09')[0] == '8.09' and F('0.09') == F(90, 1000)
assert [F(a) > F(b) for a, b in (('0.5', '0.62'), ('0.5', '0.38'), ('0.47', '0.61'))] == [False, True, False]

# check yourself
assert asc('0.0999', '0.409', '0.5', '0.48')[-1] == '0.5'
assert F('51.2') - F('51.18') == F(2, 100) and 120 - 118 == 2
place = {'40.1': 10, '14.2': 1, '3.42': F(1, 10), '0.047': F(1, 100), '0.504': F(1, 1000)}
for t, v in place.items():
    w, d = t.split('.')
    i = (w + d).index('4')
    assert F(10)**(len(w) - 1 - i) == v
assert [F('3.6') < F(t) < F('3.7') for t in ('3.6001', '3.07', '3.65', '3.71', '3.60')] == [True, False, True, False, False]
order = re.findall(r'<p>(12\.\d+)</p>', T)
assert order == asc(*order) and len(order) == 5
assert F(2, 10) + F(13, 100) == F('0.33'); has('answer="0.33"')

# practice
assert 20 + F('0.05') + F('0.006') == F('20.056') == F(20056, 1000)
assert [F(38, 100), F(38, 10), 38] == [F('0.38'), F('3.8'), 38]
assert asc('523.4', '523.38', '523.407', '523.06') == ['523.06', '523.38', '523.4', '523.407']; has('523.06, 523.38, 523.4, 523.407')
s = [t for t in range(9700, 9900) if shown(F(t, 1000)) == F('9.81')]
assert (s[0], s[-1], len(s)) == (9801, 9810, 10) and shown('9.800') == F('9.8') and shown('9.811') == F('9.82')
assert F('4.10') < F('4.9') and F('0.99') < F('0.995') < F('0.999') < 1
nums = [F(int(''.join(p)), 1000) for p in permutations('0267')]
best = lambda t: min(nums, key=lambda n: abs(n - t))
assert [best(t) for t in (2, 1, 7)] == [F('2.067'), F('0.762'), F('7.026')]
assert max(n for n in nums if n < 2) == F('0.762') and max(n for n in nums if n < 7) == F('6.720') and min(n for n in nums if n > 1) == F('2.067') and 1 - F('0.762') == F('0.238')
for k, c, new in ((2, 9, 9), (3, 99, 90), (6, 99999, 90000)):
    m = range(4 * 10**(k - 1) + 1, 5 * 10**(k - 1))
    assert len(m) == c and sum(x % 10 != 0 for x in m) == new
assert F(9, 99) == F(1, 11)

# Praxis
assert asc('2.7', '2.07', '2.65', '2.605') == ['2.07', '2.605', '2.65', '2.7']; has('2.07, 2.605, 2.65, 2.7')
assert 30 / F('0.003') == 10000
assert (F('2.3') + F('2.36')) / 2 == F('2.33') and (F('2.3') + F('2.4')) / 2 == F('2.35'); has('answer="2.33"')
assert F('0.6') > F('0.58') and F('0.6') < F('0.75')
print('photo-finish: math ok')
