"""Recomputes the numbers and claims in Fair or Not?"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch11' / 'fair-or-not.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


A, B, C = [3] * 5, [4, 1, 4, 1, 4], [2, 5, 2, 5, 2]
W = (Path(__file__).resolve().parents[2] / 'assets' / 'widgets' / 'fair-or-not.html').read_text(encoding='utf-8')
for s in (A, B, C):
    assert str(s) in W


def p(event, *spinners):
    o = list(product(*spinners))
    return F(sum(bool(event(*x)) for x in o), len(o))


gt = lambda x, y: x > y
assert (p(gt, B, A), p(gt, C, B), p(gt, A, C)) == (F(3, 5), F(16, 25), F(3, 5))
assert not any(x == y for s, t in ((A, B), (B, C), (A, C)) for x in s for y in t)      # no ties
has('Bolt beats Anchor 60% of the time, Comet beats Bolt 64% of the time, and Anchor beats Comet 60%', r'\tfrac{16}{25}', 'at least a 60%')
assert p(lambda x: x == 4, B) == F(3, 5) and 1 - F(3, 5) == F(2, 5)

# two coins
o = list(product('HT', repeat=2))
assert [F(sum(x.count('H') == k for x in o), 4) for k in (0, 1, 2)] == [F(1, 4), F(1, 2), F(1, 4)]
# bags
assert F(3, 4) > F(5, 9) > F(1, 2)

# check yourself
assert 100 * p(lambda x: x == 5, C) == 40; has('answer="40"')
base = F(4, 10)
ch = {'2,3': F(6, 15), 'double': F(8, 20), '1,1': F(5, 12), '1,2': F(5, 13)}
assert [k for k, v in ch.items() if v > base] == ['1,1'] and ch['2,3'] == ch['double'] == base and round(100 * float(F(5, 12))) == 42 and round(100 * float(F(5, 13))) == 38
D = range(1, 7)
assert [p(e, D) for e in (lambda x: x > 4, lambda x: x % 2 == 0, lambda x: x != 2, lambda x: x == 7, lambda x: x < 7)] == [F(1, 3), F(1, 2), F(5, 6), 0, 1]
assert [0 <= v <= 1 for v in (F(7, 100), F(5, 4), 0, F(11, 10), F(3, 8))] == [True, False, True, False, True]
assert 1 - F(45, 100) - F(3, 10) == F(1, 4) and 1 - F(45, 100) - F(3, 100) == F(52, 100); has('answer="0.25"')

# practice
assert (p(lambda x: x % 2 == 0, C), p(lambda x: x < 5, C), p(lambda x: x > 1, C)) == (F(3, 5), F(3, 5), 1)
assert F(4, 8) + F(2, 8) + F(1, 8) + F(1, 8) == 1
assert (F(4, 10) * 30, F(1, 3) * 30, 30 - 22, F(8, 30)) == (12, 10, 8, F(4, 15))
assert sum(x > y for x in A for y in C) == 15
assert [(2 * t, t, 8 - 3 * t) for t in range(1, 9) if 8 - 3 * t > 0] == [(2, 1, 5), (4, 2, 2)]
assert F(1, 6) / 3 == F(1, 18) and F(1, 6) / 5 == F(1, 30)
three = [p(lambda a, b, c, k=k: [a, b, c].index(max(a, b, c)) == k, A, B, C) for k in range(3)]
assert three == [F(6, 25), F(9, 25), F(10, 25)]
two = lambda s, t: p(lambda a, b, c, d: a + b > c + d, s, s, t, t)
tie = lambda s, t: p(lambda a, b, c, d: a + b == c + d, s, s, t, t)
assert (two(B, A), two(C, A), two(C, B)) == (F(9, 25), F(16, 25), F(328, 625)) and tie(A, B) == tie(A, C) == tie(B, C) == 0; has('328 of 625')
tot = lambda s: {k: [a + b for a, b in product(s, s)].count(k) for k in {a + b for a, b in product(s, s)}}
assert tot(B) == {8: 9, 5: 12, 2: 4} and tot(C) == {4: 9, 7: 12, 10: 4}

# Praxis
assert p(lambda x: x % 3 == 0, range(1, 9)) == F(1, 4)
assert [n for n in (12, 20, 30, 40) if n * 3 % 8 == 0] == [40] and F(3, 8) * 12 == F(9, 2) and F(3, 8) * 20 == F(15, 2) and F(3, 8) * 40 == 15
assert 100 * (1 - F(3, 20)) == 85; has('answer="85"')
print('fair-or-not: math ok')
