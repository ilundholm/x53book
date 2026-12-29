"""Recomputes the numbers and claims in Proportional or Not?"""
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = (ROOT / 'source' / 'ch07' / 'proportional-or-not.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


D = F
prop = lambda ps: len({F(y) / F(x) for x, y in ps}) == 1
inv = lambda ps: len({F(x) * F(y) for x, y in ps}) == 1
linear = lambda ps: len({(F(b[1]) - F(a[1])) / (F(b[0]) - F(a[0])) for a, b in zip(ps, ps[1:])}) == 1
tab = lambda f, xs: [(x, f(F(x))) for x in xs]

# the level
assert (3 * 6, F(6, 3)) == (18, 2)

# clothes and the ride
cl, ride = (lambda x: 3 * x), (lambda x: 4 + 2 * x)
assert [cl(x) for x in (1, 2, 5)] == [3, 6, 15] and prop(tab(cl, (1, 2, 5)))
assert [ride(x) for x in (1, 2, 5)] == [6, 8, 14] and [F(ride(x), x) for x in (1, 2, 5)] == [6, 4, D('2.8')]
assert linear(tab(ride, (1, 2, 5))) and not prop(tab(ride, (1, 2, 5))) and ride(0) == 4
assert F(6, 150) == D('0.04') and D('0.04') * 400 == 16

# leaves
assert inv([(2, 6), (3, 4), (4, 3), (6, 2), (12, 1)]) and F(12, 60) * 60 == 12          # 60 people: a fifth of an hour, 12 minutes
# same numbers, different stories: 4 -> 10, 8 -> ?
assert prop([(4, 10), (8, 20)]) and inv([(4, 10), (8, 5)]) and 10 - 4 == 14 - 8

# lens
assert 14 == 2 * 7 and (7 + 1, 14 + 1) == (8, 15) and 20 + 7 == 27
assert F(30 * 6, 4) == 45 and 4 * 30 == 120 and 120 / 6 == 20
bean = lambda w: 3 + 2 * w
assert (bean(2), bean(4)) == (7, 11) and (2 * 2, 2 * 4) == (4, 8)

# check yourself
assert F(15, 6) == D('2.5') and F(6, 15) == D('0.4'); has('answer="2.5"')
sets = [[(1, 5), (2, 6), (3, 7)], [(1, 5), (2, 9), (3, 13)], [(2, 12), (3, 8), (4, 6)], [(2, 5), (4, 10), (10, 25)]]
assert [prop(s) for s in sets] == [False, False, False, True] and inv(sets[2]) and linear(sets[1]) and 5 - 4 == 1
assert 10 * 6 == 60 and 60 / 4 == 15 and F(6 * 4, 10) == D('2.4'); has('answer="15"')
assert (ride(2), ride(4)) == (8, 12)

# practice
k = F(14, 4)
assert k == D('3.5') and 10 * k == 35 and 42 / k == 12 and 4 * 14 == 56 and F(56, 10) == D('5.6')
A, B, C = (lambda x: F(3, 2) * x), (lambda x: 3 + F(3, 4) * x), (lambda x: 12 * F(x, 8) ** 2)
assert (A(8), B(0), B(4), B(8), C(4), C(8)) == (12, 3, 6, 9, 3, 12)
cand = lambda h: 12 - D('1.5') * h
assert (cand(2), cand(4)) == (9, 6)
assert 40 * F(45, 60) == 30 and F(30, 60) * 60 == 30 and F(30, 30) * 60 == 60
t = [(1, 7), (2, 10), (3, 13), (4, 16)]
assert linear(t) and not prop(t) and F(16, 4) == 4 and 7 - 3 == 4 and [y - 4 for x, y in t] == [3, 6, 9, 12]
assert 6 * 40 == 240 and F(240, 16) == 15 and F(240, 20) == 12
assert 1 / D('0.04') == 25
assert 10 - 4 + 8 == 14 and F(4 * 10, 8) == 5
lev = lambda n: 2 + F(4, n)
assert [lev(n) for n in (1, 2, 4, 8)] == [6, 4, 3, D('2.5')] and [n * lev(n) for n in (1, 2, 4, 8)] == [6, 8, 12, 20]

# praxis
p = [(6, 4), (9, 6), (15, 10)]
assert prop(p) and F(4, 6) == F(2, 3) and 6 - 2 == 4 and 9 - 2 != 6 and 6 * 4 == 24 and 9 * 6 == 54
assert F(18, 12) * 20 == 30 and 18 + 8 == 26 and F(18 * 12, 20) == D('10.8'); has('answer="30"')
assert F(150, 3) == 50
print('proportional-or-not: math ok')
