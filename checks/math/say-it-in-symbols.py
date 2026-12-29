"""Recomputes the numbers and claims in Section 9.4."""
import re
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = (ROOT / 'source' / 'ch09' / 'say-it-in-symbols.ptx').read_text(encoding='utf-8')
W = (ROOT / 'assets' / 'widgets' / 'say-it-in-symbols.html').read_text(encoding='utf-8')


def has(*xs, t=T):
    for x in xs:
        assert x in t, x


N = range(0, 400)

# the four stories: search every pair of whole numbers for the ones that fit the words
assert [(p, m) for p in N for m in N if p + m == 84 and m == 2*p + 12] == [(24, 60)]
assert [(t, a) for t in N for a in N if t + a == 56 and a == 3*t - 8] == [(16, 40)]
assert [n for n in N if 4*n + 9 == 7*n] == [3]
assert [(k, c) for k in N for c in N if k + c == 63 and c == 8*k] == [(7, 56)]
has('Priya sold 24 and Marcus sold 60', 'Theo read for 16 minutes and Ada for 40', 'a song lasts 3 minutes', '7 counselors and 56 campers')
has('sold 84 tickets', '12 more than twice', t=W); has('sold 84 tickets', '12 more than twice')
assert 84 - 12 == 72 and F(72, 3) == 24 and 2*24 + 12 == 60

# phrases, tested at 20 and 10
assert 20 - 5 == 15 and 3*(10 + 4) != 3*10 + 4
assert 6*10 == 60 and 6*60 == 360
assert F(50 - 2*16, 2) == 9 and 2*16 + 2*9 == 50; has('(50-32)\\div 2=9')

# lens
assert 10 - 7 == 3 and 14 - 6 == 8 and 14 + 6 == 20 and 5 + 9 == 14 and F(24, 6) == 4
assert [m for m in N if m + F(m - 12, 2) == 84] == [60] and F(60 - 12, 2) == 24

# check yourself
assert [x for x in N if 15*x + 20 == 95] == [5]
assert 5*2 == 10 and 5*10 == 50 and 2 + 5 == 7
assert [(b, a) for b in N for a in N if a + b == 47 and a == 2*b + 5] == [(14, 33)]; has('answer="14"')
assert F(47 - 5, 2) == 21 and 3*10 == 30
assert F(64 - 40, 2) == 12 and 64 - 20 == 44 and F(64 - 20, 2) == 22; has('answer="12"')

# practice
n = 10
assert [2*n - 9, 2*(n - 9), n + F(n, 2), 40 - 3*n] == [11, 2, 15, 10]
assert [k for k in N if 3*k + 10 == 52] == [14] == [k for k in N if 3*(k + 10) == 72]
assert [(a, b) for a in N for b in N if a + b == 50 and b == 3*a - 6] == [(14, 36)] and 4*14 - 6 == 50
assert [w for w in N if 180 + 25*w == 300 - 15*w] == [3] and 180 + 75 == 300 - 45 == 255 and 300 - 180 == 120 and 25 + 15 == 40
assert 12*2 == 24 and 12*24 != 2
assert F(125 - 27, 14) == 7 and 14*7 + 27 == 125
assert 60 / 4 == 15 and 60 - 15 == 45 and 45 != 4*15 and [(a, b) for a in N for b in N if a + b == 60 and b == 4*a] == [(12, 48)]
assert 3*10 - 8 == 22 and 8 - 3*10 == -22
assert 2*3 == 3*2 and 3*3 != 2*2 and [(b, s) for b in N for s in N if b + s == 45 and 2*b == 3*s] == [(27, 18)] and F(27, 18) == F(3, 2)
for a in range(1, 9):
    for b in range(1, 9):
        assert all(b*(a*k) == a*(b*k) for k in range(9))

# Praxis
x = F(30 + 6, 4)
assert 4*x - 6 == 30 and 6 - 4*x != 30 and 4*(x - 6) != 30 and 4*x != 30 - 6
assert 7*14 == 98 and F(14, 7) == 2
assert [p for p in N if 3*p + 8 == 95] == [29] and 29 - 8 == 21; has('answer="29"', 'value="87"')
r = F(9, 5)
right = [lambda f: f/r - 32, lambda f: r*(f - 32), lambda f: (f + 32)/r, lambda f: (f - 32)/r]
assert [all(g(r*c + 32) == c for c in range(-40, 120)) for g in right] == [False, False, False, True] and right[3](F(212)) == 100

labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('say-it-in-symbols: math ok')
