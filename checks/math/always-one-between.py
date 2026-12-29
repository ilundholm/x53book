"""Recomputes the numbers and claims in Always One Between."""
import re
from fractions import Fraction as F
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch05' / 'always-one-between.ptx').read_text(encoding='utf-8')
T = re.sub(r'(<block[^>]*>\s*(?:<p>)?\s*<m>)\{([^<]+)\}(</m>)', r'\1\2\3', T)       # the braces only keep a block on one line
one = lambda v: F(v).limit_denominator(10**9)


def cheapest(p, q):
    d = 1
    while True:
        for n in range(0, d * 3 + 1):
            if p < F(n, d) < q:
                return F(n, d)
        d += 1


assert F(3, 7) < F(7, 16) < F(4, 9) and cheapest(F(1, 3), F(1, 2)) == F(2, 5)
assert cheapest(F(2, 5), F(3, 7)) == F(5, 12)

# the four tools
assert F(5, 8) == F(15, 24) > F(7, 12) == F(14, 24) and F(3, 7) > F(3, 8) and F(4, 9) < F(1, 2) < F(11, 20) and F(8, 9) > F(7, 8)
L = [F(3, 8), F(3, 7), F(5, 9), F(7, 8), F(8, 9)]
assert L == sorted(L) and L[1] < F(1, 2) < L[2]
assert F(5, 8) == F(60, 96) and F(7, 12) == F(56, 96)
R = range(0, 10)
for a in R:
    for b in range(1, 10):
        for c in R:
            for d in range(1, 10):
                assert (F(a, b) < F(c, d)) == (a * d < c * b) and (F(a, b) == F(c, d)) == (a * d == c * b)
                if F(a, b) < F(c, d):
                    assert F(a, b) < F(a + c, b + d) < F(c, d)
                    assert F(a, b) < F(a * d + c * b, 2 * b * d) < F(c, d) and 2 * c * b - 2 * a * d >= 2
assert F(27, 63) == F(3, 7) == F(54, 126) and F(28, 63) == F(4, 9) == F(56, 126)
assert F(1 + 2, 3 + 4) == F(3, 7) and F(2, 5) != F(3, 7)

# the tree
rows = [[(0, 1), (1, 1)]]
for _ in range(9):
    r = rows[-1]
    rows.append([q for x, y in zip(r, r[1:]) for q in (x, (x[0] + y[0], x[1] + y[1]))] + [r[-1]])
new = lambda k: rows[k][1::2]
assert new(3) == [(1, 4), (2, 5), (3, 5), (3, 4)]
assert new(4) == [(1, 5), (2, 7), (3, 8), (3, 7), (4, 7), (5, 8), (5, 7), (4, 5)] and '\\frac15, \\frac27, \\frac38, \\frac37, \\frac47, \\frac58, \\frac57' in T
assert (5, 12) in new(5) and (5, 12) not in rows[4]                    # sixth row, counting 0/1, 1/1 as the first
for r in rows:
    v = [F(*q) for q in r]
    assert v == sorted(set(v)) and all((x.numerator, x.denominator) == q for x, q in zip(v, r)) and all(x + y == 1 for x, y in zip(v, v[::-1]))
assert all((n, d) in rows[-1] for d in range(1, 11) for n in range(1, d) if F(n, d).denominator == d)

# lens
assert F(7, 9) == F(56, 72) > F(5, 8) == F(45, 72) and F(7, 12) < F(5, 8) and F(2, 100) < F(1, 2)
assert F(99, 100) > F(98, 99) and 99 * 100 == 9900 and 1 - F(98, 99) == F(1, 99)
assert F(1, 2) < F(52, 102) < F(51, 100) and F(1, 2) < F(101, 200) < F(51, 100)

# check yourself
assert F(6, 13) < F(1, 2) < F(8, 15)
o = [F(*map(int, re.search(r'\\frac\{?(\d+?)\}?\{?(\d+)\}?<', m).groups())) if '{' in m else F(int(m[5]), int(m[6])) for m in re.findall(r'<block order="\d"><p><m>(\\frac[^<]*)', T) for m in [m + ('<' if '{' in m else '')]]
assert len(o) == 5 and o == sorted(o) == [F(2, 9), F(2, 7), F(7, 15), F(9, 16), F(10, 11)], o
assert [F(2, 5) < F(x) < F(1, 2) for x in ('3/8', '3/7', '9/20', '5/9', '5/12')] == [False, True, True, False, True] and F(5, 12) == F(25, 60) and F(2, 5) == F(24, 60)
assert F(5, 11) < F(11, 22) < F(6, 11)
assert sum(F(1, 3) < F(n, 24) < F(1, 2) for n in range(25)) == 3 and 'answer="3"' in T
assert F(7, 9) == F(91, 117) and F(10, 13) == F(90, 117)

# practice
assert F(4, 9) > F(4, 11) and F(5, 6) < F(6, 7) and F(5, 12) < F(1, 2) < F(7, 13) and F(7, 10) == F(21, 30) and F(11, 15) == F(22, 30)
o = [F(3, 10), F(6, 13), F(4, 7), F(2, 3), F(5, 6)]
assert o == sorted(o) and F(6, 20) == F(3, 10)
assert F(3, 5) < F(5, 8) < F(2, 3) and F(3, 5) < F(19, 30) < F(2, 3)
assert F(17, 20) == F(85, 100) and F(22, 25) == F(88, 100)
assert F(1, 2) < F(3, 4) and F(3, 8) < F(1, 2)
assert [sum(F(1, 4) < F(n, d) < F(1, 3) for n in range(d)) for d in (100, 1000, 10000)] == [8, 83, 833]
assert not [1 for d in range(1, 12) for n in range(d) if F(2, 5) < F(n, d) < F(3, 7)]

# praxis
o = [F(3, 8), F(1, 2), F(3, 5), F(9, 10)]
assert o == sorted(o)
assert min((F(3, 7), F(5, 9), F(6, 11), F(2, 5)), key=lambda x: abs(x - F(1, 2))) == F(6, 11)
assert [abs(x - F(1, 2)) for x in (F(3, 7), F(5, 9), F(2, 5))] == [F(1, 14), F(1, 18), F(1, 10)]
assert min(n for n in range(13) if F(n, 12) > F(3, 5)) == 8 and F(8, 12) == F(40, 60)
assert F(6, 7) > F(4, 5) and F(5, 100) < F(4, 5) and F(5, 3) < 3
print('always-one-between: math ok')
