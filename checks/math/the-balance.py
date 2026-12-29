"""Recomputes the numbers and claims in Section 9.2."""
import re
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = (ROOT / 'source' / 'ch09' / 'the-balance.ptx').read_text(encoding='utf-8')
W = (ROOT / 'assets' / 'widgets' / 'the-balance.html').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def side(t, x):
    t = re.sub(r'\\d?frac\{(\w+)\}\{(\w+)\}', r'(\1/\2)', t)
    t = re.sub(r'(\d)([a-z(])', r'\1*\2', t.replace('\\cdot', '*'))
    return eval(re.sub(r'\b[a-z]\b', 'X', t), {'X': F(x)})


def solve(eq):
    """All solutions of a linear equation, found from its values at 0 and 1: a number, 'none' or 'all'."""
    a, b = eq.split('=')
    d0, d1 = (side(a, v) - side(b, v) for v in (0, 1))
    assert side(a, 7) - side(b, 7) == d0 + 7 * (d1 - d0)
    if d0 == d1:
        return 'all' if d0 == 0 else 'none'
    return -d0 / (d1 - d0)


def check(eq, want, shown=True):
    if shown:
        has(eq)
    assert solve(eq) == want, (eq, solve(eq))


assert 8 + 4 == 7 + 5 == 12 and 8 + 4 + 5 == 17
puz = re.search(r'PUZ = \[(.*?)\];', W).group(1)
got = [F(d - b, a - c) for a, b, c, d, _ in [[F(v) for v in p.split(',')] for p in re.findall(r'\[([^\]\[]+)\]', '[' + puz.strip('[]') + ']')]]
assert got == [4, 2, F(11, 2), 0, F(7, 2)]; has('Puzzle 2: 2 blocks', '5\\tfrac12', 'Puzzle 5: <m>3\\tfrac12')
assert 3 * 4 + 2 == 4 + 10 == 14
for eq in ('3b+2=b+10', '2b+2=10', '2b=8', 'b=4'):
    assert solve(eq) == 4
assert [7 + 5, 9, 6 + 3, 6 + 3] == [12, 9, 10 - 1, 9] and 6 + 3 != 9 + 1
check('5x-8=2x+7', 5, False); assert 5*5 - 8 == 2*5 + 7 == 17
strip = ''.join('<=>'[(3*b + 2 > b + 10) - (3*b + 2 < b + 10) + 1] for b in range(13))
assert strip == '<<<<=>>>>>>>>'
check('2b+5=2b+3', 'none'); check('2b+3=2b+3', 'all'); check('3b+2=b+9', F(7, 2))
assert 3*3 + 2 < 3 + 9 and 3*4 + 2 > 4 + 9

# lens
assert 5 + 3 != 8 + 2 and 5 + 3 + 2 == 10 and 9 == 4 + 5 and 6 + 2 == 2 + 6 and 4 + 3 != 7 + 1
assert solve('x+6=10') == 4 and solve('3x=12') == 4 != 12 - 3

# check yourself
assert 14 + 9 == 11 + 12 == 23 and 14 + 9 + 12 == 35; has('answer="11"')
check('x=3x-10', 5); assert 6 != 2 + 3
assert 6 + 7 == 5 + 9 - 1 == 13
check('6x+5=2x+33', 7); has('answer="7"')
assert solve('8x=28') == F(7, 2) and solve('4x=38') == F(19, 2) and solve('4x+5=33') == solve('4x=28') == 7 and 6*7 + 5 == 47
check('3b+4=3b+9', 'none'); check('2b+10=b+10+b', 'all'); check('4b+1=b+1', 0); check('5b=2b+6', 2)
for eq in ('7x-3=4x+18', '3x-3=18', '3x=21', 'x=7'):
    check(eq, 7)
assert 49 - 3 == 28 + 18 == 46

# practice
assert 37 + 46 == 43 + 40 and 5 * 18 == 10 * 9 and 93 - 28 == 95 - 30
check('4b+3=2b+9', 3); assert solve('2b+3=9') == solve('2b=6') == 3 and 4*3 + 3 == 2*3 + 9 == 15
check('7x+2=4x+23', 7); assert 7*7 + 2 == 51
check('10-2x=x+1', 3); assert 10 - 6 == 4
check('\\dfrac{x}{3}+2=9', 21, False); has('\\dfrac{x}{3}+2=9')
assert solve('x+2=5') == 3
check('4x+6=2x+10', 2); check('4x+6=4x+1', 'none'); check('4x+6=2x+6+2x', 'all')
assert all(solve(f'4x+6={k}x+1') not in ('none', 'all') for k in range(10) if k != 4)
check('4x+6=22', 4); assert 4*5 + 6 == 26 and 10*5 == 50
check('200+30m=500+15m', 20); assert 200 + 30*20 == 500 + 15*20 == 800
assert 200 + 30*19 < 500 + 15*19 and 200 + 30*21 > 500 + 15*21
assert [(w, p) for w in range(60) for p in range(60) if w + p == 26 and 16 + p == w] == [(21, 5)] and 21 // 3 == 7
assert all(((w + p) + (w - p)) / F(2) == w for w in range(9) for p in range(9))

# Praxis
check('7y-4=3y+12', 4); has('answer="4"'); assert 7*4 - 4 == 24 and solve('4y=8') == 2 and solve('10y=16') == F(8, 5)
assert 9 + 6 == 8 + 7 == 15 and 9 + 6 + 7 == 22
check('3x+8=x+5+2x', 'none')
check('6x+8=20', 2); check('3x+4=10', 2)
assert all(solve(e) != 2 for e in ('3x+8=10', '14x=20', '6x=28'))

labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('the-balance: math ok')
