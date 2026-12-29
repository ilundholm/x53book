"""Recomputes the numbers and claims in Section 3.4 by trying every grouping, and checks that key values still appear in the source."""
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
import figs_ch03b as g

T = (ROOT / 'source' / 'ch03' / 'order-matters-sometimes.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


OP = {'+': lambda a, b: a + b, '-': lambda a, b: a - b, '*': lambda a, b: a * b, '/': lambda a, b: a / b if b else None, '^': lambda a, b: a ** int(b)}


def ways(t):
    """every value of a flat list like [1, '+', 2, '*', 3, '^', 2], over every grouping (with repeats)"""
    if len(t) == 1:
        return [F(t[0])]
    out = []
    for k in range(1, len(t), 2):
        for a, b in product(ways(t[:k]), ways(t[k + 1:])):
            out.append(None if a is None or b is None else OP[t[k]](a, b))
    return out


S = lambda *t: set(ways(list(t)))
# the interactive's expressions
assert F(8, 2) * 4 == 16 and F(8, 2 * 4) == 1
assert S(10, '-', 4, '+', 3) == {9, 3} and S(10, '-', 4, '+', 5) == {11, 1} and S(10, '+', 4, '-', 3) == {11} and S(12, '/', 2, '*', 3) == {18, 2} and S(2, '*', 3, '*', 4) == {24}
assert S(1, '+', 2, '*', 3, '^', 2) == {19, 27, 37, 49, 81} and len(ways([1, '+', 2, '*', 3, '^', 2])) == 5
assert S(9, '-', 4, '*', 2, '+', 1) == {2, 11, 15, 0, -3} and S(9, '+', 4, '+', 2, '-', 1) == {14}
has('Five: 19, 27, 37, 49 and 81.', 'gives 2, 11, 15, 0 and <m>-3</m>')
assert [((9 - 4) * 2) + 1, (9 - 8) + 1, 5 * 3, 9 - 9, 9 - 12] == [11, 2, 15, 0, -3]

# theorems
R = [F(n, d) for n in range(-6, 7) for d in (1, 2, 3)]
for a, b, c in product(R[::2], R[::3], R):
    assert ((a - b) + c) - (a - (b + c)) == 2 * c and (a + b) - c == a + (b - c)
    if b and c:
        assert (a / b) * c == (a / (b * c)) * c * c
for a, b in product(range(1, 10), repeat=2):          # one answer whenever the minus sign comes last, after plus signs
    assert len(S(a, '+', b, '+', 3, '-', 7)) == 1

# worked example and the rest of the text (Python's own order agrees with ours; ** for powers)
assert 30 - 12 / 2 * (1 + 2) + 2 ** 3 == 20 and 12 / 2 == 6 and 6 * 3 == 18 and 30 - 18 == 12
assert 3 * 100 + 5 * 10 + 2 == 352 and 4 * 37 * 25 == 3700 and 6 * 49 == 294 == 300 - 6 and 5 + 3 * 2 == 11 and (5 + 3) * 2 == 16 and 10 - (4 + 3) == 3
assert 12 / (2 * 3) == 12 / 6 == 2 and 12 / 2 * 3 == 18; has('Aunt Sally gets <m>12\\div 6=2</m>. The list says 18')      # PEMDAS letter by letter
assert S(4, '*', 25) == {100} and 3 * (5 + 2) * 4 != 3 * 5 + 2 * 4 == 23                             # adding first would change the receipt

# pictures
val = lambda t: F(t) if not isinstance(t, tuple) else OP[{'+': '+', '−': '-', '×': '*', '÷': '/'}[t[1]]](val(t[0]), val(t[2]))
assert val(g.POST_LEFT) == 16 and val(g.POST_RIGHT) == 1 and val(g.READ) == 19 == (12 - 4) / 2 + 3 * 5

# check yourself: answers and traps
assert 20 - 2 * 3 ** 2 == 2 and (20 - 2) * 9 == 162 and 20 - 6 ** 2 == -16 and 20 - 2 * 6 == 8 and ((20 - 2) * 3) ** 2 == 2916
has('answer="2"', 'value="162"', 'value="-16"', 'value="2916"')
assert S(15, '-', 6, '+', 4) == {13, 5} and S(3, '+', 5, '*', 2) == {13, 16} and S(15, '+', 6, '-', 4) == {17} and S(24, '/', 6, '*', 2) == {8, 2}
assert 18 / 3 * 2 == 12 and 18 / 6 == 3 and 24 / 6 == 4 == 24 / 2 / 3 and 24 / 2 * 3 == 36 and 24 / 3 * 2 == 16
assert len({2 * (3 + 4), 2 * 3 + 4, (3 + 4) ** 2, 3 + 4 ** 2}) == 4 and 50 - 3 * (2 + 2) ** 2 == 2

# practice
assert [7 + 3 * 8, 40 - 12 + 5, 36 / 4 * 3 - 2, 2 * 5 ** 2 - (6 + 4) / 2] == [31, 33, 25, 45]
has('(a) 31; (b) 33; (c) 25; (d) 45')
assert 3 + 5 * 4 - 2 == 21 and S(3, '+', 5, '*', 4, '-', 2) == {21, 30, 13, 16} and (3 + 5) * 4 - 2 == 30 and 3 + 5 * (4 - 2) == 13 and (3 + 5) * (4 - 2) == 16
assert 4 * (35 + 6) - 20 == 144 == 4 * 35 + 4 * 6 - 20 and 6 + 4 * 10 == 46 and (6 + 4) * 10 == 100
assert 2 * 5 ** 2 == 50 and (2 * 5) ** 2 == 100 and -3 ** 2 == -9 and (-3) ** 2 == 9
assert F(30, 2) * 5 == 75 and F(30, 10) == 3 and 1 + 4 == 5

# praxis
assert 4 + 3 * (8 - 6) ** 2 == 16 and (4 + 3) * 4 == 28 and 4 + 6 ** 2 == 40 and ((4 + 3) * 2) ** 2 == 196
assert 30 - 12 / (3 * 2) == 28 and 30 - 12 / 3 * 2 == 22 and (30 - 12) / 3 * 2 == 12 and 25 * 17 * 4 == 1700
assert 5 * 2 ** 3 - 6 / 2 == 37 and (40 - 6) / 2 == 17 and 5 * 6 - 3 == 27 and 10 ** 3 - 3 == 997
has('answer="37"', 'value="17"', 'value="27"', 'value="997"')
print('order-matters-sometimes: math ok')
