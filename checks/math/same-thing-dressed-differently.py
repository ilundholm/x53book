"""Recomputes the numbers and claims in Section 9.3."""
import re
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch09' / 'same-thing-dressed-differently.ptx').read_text(encoding='utf-8')
XS = [F(k, 3) for k in range(-30, 40)]


def has(*xs):
    for x in xs:
        assert x in T, x


def f(t):
    """An expression, written the way the book writes it, as a function of its variables."""
    t = re.sub(r'\\d?frac\{([^{}]+)\}\{([^{}]+)\}', r'((\1)/(\2))', t).replace('\\cdot', '*').replace('^', '**')
    t = re.sub(r'(\d)(?=[a-z(])', r'\1*', t)
    t = re.sub(r'\b([a-z])\(', r'\1*(', t).replace(')(', ')*(')
    return lambda x, y=F(0): eval(re.sub(r'\b[xn]\b', 'X', t).replace('y', 'Y'), {'X': F(x), 'Y': F(y)})


def same(*es):
    return all(f(e)(x) == f(es[0])(x) for e in es for x in XS)


def differ(a, b):
    return not same(a, b)


# the three tricks
for n in [F(k, 4) for k in range(1, 300)]:
    assert (2*n + 10)/2 - n == 5 and (n + (n-1) + (n+1))/n == 3 and n*(n+2) + 1 == (n+1)**2
for n in range(1, 500):
    assert isqrt(n*(n+2) + 1)**2 == n*(n+2) + 1 and isqrt(n*(n+2) + 1) - n == 1
assert (0 + 10)/2 - 0 == 5 and isqrt(0*2 + 1) - 0 == 1

assert same('n+n-1+n+1', '3n') and same('n+(n-1)+(n+1)', '3n') and -1 + 1 == 0; has('<m>n+n-1+n+1</m>')

# rectangles, expanding, factoring
assert same('2x+6', '2(x+3)') and same('4x+8', '4(x+2)', '2(2x+4)') and same('x^2+4x+3', '(x+1)(x+3)') and gcd(3, 5) == 1
assert same('3(x+4)', '3x+12') and same('5x+2x', '7x') and same('20-3(x-4)', '20-(3x-12)', '20-3x+12', '32-3x')
assert f('3x^2')(4) == 48 and f('(3x)^2')(4) == 144
rows = re.findall(r'<row.*?</row>', T[T.index('table-theo'):], re.S)[:3]
cells = [re.findall(r'<cell>(\d+)</cell>', r) for r in rows]
assert [int(c) for c in cells[1]] == [f('2x+3')(int(x)) for x in cells[0]] and [int(c) for c in cells[2]] == [f('5x')(int(x)) for x in cells[0]] and len(cells[0]) == 5
assert [x for x in XS if f('2x+3')(x) == f('5x')(x)] == [1]
assert [x for x in XS if f('x^2')(x) == f('2x')(x)] == [0, 2]

# lens
assert differ('4(x+5)', '4x+5') and f('4(x+5)')(10) == 60 and f('4x+5')(10) == 45
assert 7*98 == 700 - 14 == 686 and 6*37 + 6*63 == 600 and all((4*x + 8) % 4 == 0 for x in range(50)) and f('2x+6')(-3) == 0

# check yourself
assert f('2x^2+3')(5) == 53 and (2*5)**2 + 3 == 103 and 2*5*2 + 3 == 23 and 2*(25 + 3) == 56; has('answer="53"')
twins = ['5x+4', '5x+12', '17x', '6x^2+12']
assert [same('3(x+4)+2x', e) for e in twins] == [False, True, False, False]
pairs = [('6x+12', '6(x+2)'), ('6x+2', '2(3x+1)'), ('2x+12', '2(x+6)'), ('6x', 'x+5x')]
for a, _ in pairs:
    for c, b in pairs:
        assert same(a, b) == (a == c)
    has(f'<m>{a}</m>')
assert f('4x+2')(8) == f('3x+10')(8) == 34 and f('4x+2')(0) != f('3x+10')(0)
assert same('5x+35', '5(x+7)') and 5*35 == 175; has('answer="7"')

# practice
for x in XS[:20]:
    for y in XS[:20]:
        assert f('7x+4-x+2y')(x, y) == f('6x+2y+4')(x, y)
for a, b, v in (('5x+3+2x-1', '7x+2', 72), ('4(x+3)+2x', '6x+12', 72), ('10-3(x-2)', '16-3x', -14)):
    has(a, b); assert same(a, b) and f(a)(10) == v
assert f('4-3x')(10) == -26
assert [f(e)(6) for e in ('x^2-2x', '(2x)^2', '30-2(x+5)', '\\dfrac{x+12}{3}')] == [24, 144, 8, 6]; has('(a) 24 (b) 144 (c) 8 (d) 6')
assert same('3(2x+1)', '6x+3') and f('6x+3')(4) == 27
assert [k for k in range(1, 21) if 8 % k == 0 and 20 % k == 0] == [1, 2, 4] and same('8x+20', '2(4x+10)', '4(2x+5)')
assert all((3*n + 21)/3 - n == 7 for n in XS)
assert same('2(n+5)', '2n+10', 'n+5+n+5') and differ('2n+5', '2n+10') and [f(e)(10) for e in ('2(n+5)', '2n+10', '2n+5', 'n+5+n+5')] == [30, 30, 25, 30]
assert all(f('3(x+2)')(x) - f('3x+2')(x) == 4 for x in XS) and [x for x in XS if f('3x+2')(x) == f('x+10')(x)] == [4]
assert 10*16 == 160 and 9*17 == 153
for w in range(2, 15):
    assert all((n+1)*(n+w) - n*(n+w+1) == w for n in range(1, 40))
assert same('(x+1)(x+7)', 'x^2+8x+7') and same('x(x+8)', 'x^2+8x')

# Praxis
opts = ['10x-50', '2-2x', '7-2x', '22-2x']
assert [same('12-2(x-5)', e) for e in opts] == [False, False, False, True] and same('(12-2)*(x-5)', '10x-50')
assert f('4(n-3)+n^2')(6) == 48 and 4*6 - 3 + 36 == 57 and 4*3 + 12 == 24; has('answer="48"')
assert f('2(x+7)')(3) == 20 and f('2x+7')(3) == 13

labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('same-thing-dressed-differently: math ok')
