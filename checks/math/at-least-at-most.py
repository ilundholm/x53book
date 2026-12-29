"""Recomputes the numbers and claims in Section 9.5."""
import math, re
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = (ROOT / 'source' / 'ch09' / 'at-least-at-most.ptx').read_text(encoding='utf-8')
W = (ROOT / 'assets' / 'widgets' / 'at-least-at-most.html').read_text(encoding='utf-8')
REL = {'\\lt': lambda a, b: a < b, '\\gt': lambda a, b: a > b, '\\le': lambda a, b: a <= b, '\\ge': lambda a, b: a >= b}
GRID = [F(k, 6) for k in range(-600, 601)]


def has(*xs):
    for x in xs:
        assert x in T, x


def side(t, x):
    t = re.sub(r'\\d?frac\{([^{}]+)\}\{([^{}]+)\}', r'((\1)/(\2))', t).replace('\\cdot', '*')
    t = re.sub(r'(\d|\))\s*([a-z(])', r'\1*\2', t)
    return eval(re.sub(r'\b[a-z]\b', 'X', re.sub(r'(\d+)', r'F(\1)', t)), {'X': F(x), 'F': F})


def true(ineq, x):
    a, r, b = re.match(r'(.*?)(\\(?:lt|gt|le|ge))\s*(.*)', ineq).groups()
    return REL[r](side(a, x), side(b, x))


def same(*ineqs, shown=0):
    """All of these have the same solutions, on a fine grid of numbers from -100 to 100. The first `shown` must appear in the text."""
    for q in ineqs[:shown]:
        has(q)
    for x in GRID:
        assert len({true(q, x) for q in ineqs}) == 1, (ineqs, x)


# the cart
assert [n for n in range(50) if 14 + 3 * n >= 35 and 14 + 3 * n <= 41] == [7, 8, 9]
same('3x+14\\ge 35', 'x\\ge 7'); same('3x+14\\le 41', 'x\\le 9')
assert true('3x+14\\le 41', F(17, 2)) and true('3x+14\\le 41', -4)
same('4x-3\\gt 5', 'x\\gt 2'); assert all(true('4x-3\\gt 5', 2 + F(1, 10**k)) for k in range(1, 30))
same('2x+1\\lt -4', 'x\\lt -5/2'); has('less than <m>-2.5</m>')
for r in ("[3, 14, '\\u2265', 35", "[3, 14, '\\u2264', 41", "[4, -3, '>', 5", "[2, 1, '<', -4", "[-2, 10, '\\u2264', 4", "[-1, 5, '>', 7", "[-4, 1, '<', 3"):
    assert r in W, r
# the comic
same('5c-(2c+45) \\ge 100', '3c-45 \\ge 100', '3c \\ge 145', 'c\\ge 145/3')
assert F(145, 3) == 48 + F(1, 3) and 3*48 - 45 == 99 and 3*49 - 45 == 102 and min(c for c in range(200) if 5*c - 2*c - 45 >= 100) == 49
# flips
same('10-2x\\le 4', 'x\\ge 3', '-2x \\le -6', '10 \\le 4+2x', '6 \\le 2x', shown=2); same('5-x\\gt 7', 'x\\lt -2', shown=2); same('1-4x\\lt 3', 'x\\gt -1/2')
assert [10 - 2*g for g in (3, 5)] == [4, 0]
assert all((-k*a > -k*b) and (k*a < k*b) and a + k < b + k for a in range(-9, 9) for b in range(a + 1, 9) for k in (F(1, 2), 1, 3))
# lens
same('3x\\lt -12', 'x\\lt -4', shown=1); assert not true('3x\\lt -12', 0)
# check yourself
assert [n for n in range(40) if 35*n + 60 <= 500][-1] == 12 and 500 - 35*12 == 80 and 500 - 35*13 == 45 and 35*13 == 455 and 35*12 == 420
assert 500 // 35 == 14 and 560 // 35 == 16 and 12.57 < 440/35 < 12.58; has('answer="12"')
same('-3x\\gt 12', 'x\\lt -4', shown=1)
assert [true('7-2x\\le 1', v) for v in (-4, 0, 3, 10)] == [False, False, True, True] and 7 - 2*-4 == 15 and 7 - 20 == -13
same('4(x-2)\\lt 6x+2', '4x-8\\lt 6x+2', '-8\\lt 2x+2', '-10\\lt 2x', '-5\\lt x', shown=5)
# practice
same('5x-4\\le 21', 'x\\le 5', '5x\\le 25', shown=3); same('8-x\\lt 3', 'x\\gt 5', shown=2); same('-x/3\\ge 2', 'x\\le -6'); assert -F(-9, 3) == 3
assert math.ceil(F(58, 3)) == 20 and 50 // 6 == 8 and 3*19 < 58 <= 60 and round(58/3, 2) == 19.33 and round(50/6, 2) == 8.33
same('40+5p\\lt 9p', 'p\\gt 10', shown=2); assert 40 + 50 == 90 == 9*10
assert all(true('2x+1\\lt 2x+4', x) and not true('2(x+3)\\gt 2x+10', x) for x in GRID)
assert 88 + 107 == 195 and F(88 + 107 + 105, 3) == 100 and 100 - 88 == 12 and 107 - 100 == 7
assert all((6 / x > 2) == (0 < x < 3) for x in GRID if x != 0)
# Praxis
assert max(b for b in range(100) if 40*b + 260 <= 1500) == 31; has('40b+260\\le 1500')
same('5x-7\\gt 2x+11', 'x\\gt 6', shown=2); assert 5*6 - 7 == 2*6 + 11 == 23
assert min(x for x in range(-9, 99) if 3*x > 4) == 2 and min(x for x in range(-9, 99) if 7*x > 18) == 3; has('answer="7"')
same('-2x+3\\gt 11', '-2x\\gt 8', 'x\\lt -4')
same('6-3x\\ge 12', 'x\\le -2', shown=2); assert 6 + 9 == 15 and 6 - 6 == 0

labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('at-least-at-most: math ok')
