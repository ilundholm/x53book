"""Recomputes the numbers and claims in Section 6.1 and checks that key values still appear in the source."""
import re
from fractions import Fraction as F
from math import lcm
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch06' / 'the-rope-trick.ptx').read_text(encoding='utf-8')
INF = 'none'


def has(*xs):
    for x in xs:
        assert x in T, x


def twist(x):
    return x if x == INF else x + 1


def turn(x):
    return F(0) if x == INF else INF if x == 0 else -1 / x


def run(x, word):
    out = [F(x)]
    for m in word:
        out.append(twist(out[-1]) if m == 'T' else turn(out[-1]))
    return out


def robot(x):
    out, moves = [F(x)], ''
    while out[-1] != 0:
        moves += 'T' if out[-1] < 0 else 'R'
        out.append(twist(out[-1]) if out[-1] < 0 else turn(out[-1]))
    return out, moves


def tex(x):
    s = '-' if x < 0 else ''
    x = abs(x)
    if x.denominator == 1:
        return s + str(x.numerator)
    n, d = str(x.numerator), str(x.denominator)
    return s + '\\frac' + ('{' + n + '}' if len(n) > 1 else n) + ('{' + d + '}' if len(d) > 1 else ('' if len(n) > 1 else '') + d)


def flat(s):
    return re.sub(r'[\s{}]|<m>|</m>|\\ |\\,', '', s)


def listed(xs):
    assert flat(','.join(tex(x) for x in xs)) in flat(T), ','.join(tex(x) for x in xs)


# play: the first dance, the way out, and the robot
assert run(0, 'TTRTTRTT') == [0, 1, 2, F(-1, 2), F(1, 2), F(3, 2), F(-2, 3), F(1, 3), F(4, 3)]
listed(run(0, 'TTRTTRTT'))
r, m = robot(F(4, 3)); assert m == 'RTRTTTT' and len(r) == 8; listed(r)
for a in range(1, 40):
    for b in range(1, 40):
        for x in (F(a, b), F(-a, b)):
            assert turn(turn(x)) == x
            path, _ = robot(x)
            tops = [y.numerator for y in path if y >= 0]
            assert path[-1] == 0 and all(p > q for p, q in zip(tops, tops[1:]))
            assert run(x, 'TRTRTR')[-1] == x                                    # the undo button
            z = run(x, 'T'); assert run(z[1], 'RTRTR')[-1] == x
r, _ = robot(F(12, 5)); listed(r[1:]); assert [y.numerator for y in r if y > 0] == [12, 7, 2, 1]
r, _ = robot(F(7, 4)); listed(r[1:]); assert [y.numerator for y in r if y > 0] == [7, 3, 2, 1]
assert run(0, 'TTTRTTRTTT')[-1] == F(12, 5)                                      # Tangle 4 in the interactive
W = (Path(__file__).resolve().parents[2] / 'assets' / 'widgets' / 'the-rope-trick.html').read_text(encoding='utf-8')
assert "['Tangle 4', 'TTTRTTRTTT']" in W and "['Tangle 1', 'TTRTTRTT']" in W

# text
assert F(-3, 5) + 1 == F(2, 5) and F(2, 3) + F(1, 4) == F(8, 12) + F(3, 12) == F(11, 12) == F(55, 60)
assert F(2, 3) + 1 == F(5, 3); has(r'<m>\frac53</m>')
# call the number: Theo added a fifth, Milo added 1 to the top and the bottom, Rosa added 5 fifths
assert F(-3, 5) + F(1, 5) == F(-2, 5) and (-3 + 1, 5 + 1) == (-2, 6) and F(-3, 5) + F(5, 5) == F(2, 5)
assert all((F(a, b) + 1).denominator == F(a, b).denominator for a in range(-60, 61) for b in range(1, 61))   # a twist keeps the denominator
assert (F(1, 4) * 3).denominator != 1                              # a fourth isn't a whole number of thirds
climb = run(F(-12, 5), 'TTT'); assert climb[2] < 0 < climb[3] == F(3, 5) == 3 - (2 + F(2, 5)) and F(12, 5) == 2 + F(2, 5)
for b in range(1, 9):
    for d in range(1, 9):
        for a in range(9):
            for c in range(9):
                assert F(a, b) + F(c, d) == F(a * d + b * c, b * d) and F(a, b) - F(c, d) == F(a * d - b * c, b * d)
assert all(60 % n == 0 for n in (3, 4, 5, 6, 10))
assert F(13, 17) < F(9, 10) and abs(F(9, 10) + F(4, 7) - F(3, 2)) < F(1, 25)
left = 5 + F(1, 4) - 2 - F(2, 3)
assert left == 2 + F(7, 12) == F(1, 3) + 2 + F(1, 4) and left * 60 == 155 == 2 * 60 + 35 and 5 * 60 + 15 - 160 == 155

# lens
assert 4 + F(1, 3) - 1 - F(2, 3) == 2 + F(2, 3) and 3 + F(1, 3) + 1 + F(2, 3) == 5 and 43 - 18 != 35
assert 3 + F(1, 5) - 1 - F(3, 5) == 1 + F(3, 5) == 2 - F(2, 5)
assert F(1, 6) + F(3, 4) == F(22, 24) == F(11, 12) and F(4, 24) == F(1, 6) and F(18, 24) == F(3, 4) and 36 % 12 == 0 and 18 % 4
assert F(1, 3) + F(1, 2) == F(5, 6) and F(2, 5) < F(1, 2)

# check yourself
assert F(-5, 8) + 1 == F(3, 8) and turn(F(3, 7)) == F(-7, 3)
order = [F(1, 9) + F(1, 10), F(4, 9) + F(1, 12), F(8, 9) + F(1, 11), F(7, 8) + F(5, 9), F(8, 9) + F(9, 10)]
assert order == sorted(order) and [round(float(v), 1) for v in order] == [.2, .5, 1.0, 1.4, 1.8]
i = [T.index(s) for s in (r'\frac19+\frac1{10}', r'\frac49+\frac1{12}', r'\frac89+\frac1{11}', r'\frac78+\frac59', r'\frac89+\frac9{10}')]
assert i == sorted(i)
assert [n % 6 == 0 and n % 8 == 0 for n in (12, 14, 24, 48)] == [False, False, True, True] and F(5, 6) + F(3, 8) == F(20 + 9, 24)
assert 2 + F(3, 4) + 1 + F(5, 6) == 4 + F(7, 12)
assert [F(1, 2) + F(1, 3), F(1, 2) - F(1, 3), F(1, 2) + F(1, 6), F(1, 3) - F(1, 2)] == [F(5, 6), F(1, 6), F(2, 3), F(-1, 6)]

# practice
assert [F(3, 8) + F(5, 6), F(9, 10) - F(3, 4), 5 + F(1, 2) + F(4, 5), 6 - 2 - F(3, 7)] == [1 + F(5, 24), F(3, 20), 6 + F(3, 10), 3 + F(4, 7)]
has(r'\frac{29}{24}=1\frac5{24}', r'6\frac3{10}', r'3\frac47')
assert F(2, 5) + F(1, 2) == F(9, 10) and F(4, 10) == F(2, 5)
r, m = robot(F(8, 5)); assert m == 'RTRTTTRTTT' and [y.numerator for y in r if y >= 0] == [8, 3, 1, 0]
assert r[1:] == [F(-5, 8), F(3, 8), F(-8, 3), F(-5, 3), F(-2, 3), F(1, 3), -3, -2, -1, 0]; has('10 moves')
b = run(0, 'TTTRTTRT'); assert b[1:] == [1, 2, 3, F(-1, 3), F(2, 3), F(5, 3), F(-3, 5), F(2, 5)]
assert F(5, 9) + F(4, 7) == F(71, 63) and F(5, 9) > F(1, 2) < F(4, 7)
assert 4 + F(1, 2) - 1 - F(2, 3) - F(3, 4) == 2 + F(1, 12) and 270 - 100 - 45 == 125 and 1 + F(2, 3) + F(3, 4) == 2 + F(5, 12)
assert all(F(1, n) - F(1, n + 1) == F(1, n * (n + 1)) for n in range(1, 200)) and 99 * 100 == 9900
assert run(F(2, 3), 'TRTRTR')[1:] == [F(5, 3), F(-3, 5), F(2, 5), F(-5, 2), F(-3, 2), F(2, 3)]
listed(run(F(2, 3), 'TRTRTR')[1:])

# Praxis
assert 7 + F(1, 4) - 3 - F(5, 8) == 3 + F(5, 8) and 7 - 3 + F(5 - 1, 8 - 4) == 5
assert (2 + 1, 3 + 5) == (3, 8) and (1 + 3, 4 + 7) == (4, 11) and (5 + 1, 6 + 2) == (6, 8) and F(5, 6) + F(1, 2) == F(4, 3) and F(6, 8) < F(5, 6)
assert lcm(4, 6) == 12 and F(3, 4) + F(1, 6) == F(11, 12); has('answer="12"')
s = F(7, 15) + F(10, 21); assert F(9, 10) < s < 1 and (7 + 10, 15 + 21) == (17, 36) and F(17, 36) < F(1, 2)
print('the-rope-trick: math ok')
