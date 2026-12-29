"""Recomputes the numbers and claims in the Chapter 5 Boss Level."""
from datetime import date
from fractions import Fraction as F
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch05' / 'boss-level.ptx').read_text(encoding='utf-8')
Y = F('0.2422')

assert 1000 * Y == F('242.2') and 745 < 182 / Y < 755
assert Y == F(2422, 10000) == F(1211, 5000)
assert F(1, 4) - Y == F('0.0078') and 1000 * F('0.0078') == F('7.8')
assert 1582 - 325 == 1257 and round(float(1257 * F('0.0078')), 1) == 9.8
assert date(1582, 10, 15).strftime('%A') == 'Friday'                 # and the day before it was Thursday, October 4 (old style)

# the climb
lo, hi, path = (1, 5), (1, 4), []
while len(path) < 10:
    m = (lo[0] + hi[0], lo[1] + hi[1])
    path.append((m, 'low' if F(*m) < Y else 'high'))
    lo, hi = (m, hi) if F(*m) < Y else (lo, m)
assert path[:7] == [((2, 9), 'low'), ((3, 13), 'low'), ((4, 17), 'low'), ((5, 21), 'low'), ((6, 25), 'low'), ((7, 29), 'low'), ((8, 33), 'high')]
assert [p for p, _ in path[7:]] == [(15, 62), (23, 95), (31, 128)] and all(s == 'low' for _, s in path[7:])
assert [f'{float(F(*p)):.4f}' for p, _ in path[:7]] == ['0.2222', '0.2308', '0.2353', '0.2381', '0.2400', '0.2414', '0.2424']
assert all(abs(F(*p) - Y) > F('0.0003') for p, _ in path[:6]) and F(8, 33) - Y < F('0.0003')
assert 2 < 10000 * (F(8, 33) - Y) < 2.5 and 10000 * (F(1, 4) - Y) == 78
assert [f'{F(n, d) * 1.0:.5f}' for n, d in ((15, 62), (23, 95))] == ['0.24194', '0.24211'] and F(31, 128) == F('0.2421875')
assert Y - F(31, 128) == F('0.0000125') and 1 / F('0.0000125') == 80000

leap = lambda y: y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
assert [leap(y) for y in (1900, 2000, 2100, 2035)] == [False, True, False, False]
assert sum(map(leap, range(1, 401))) == 97 and F(97, 400) == F('0.2425') and 10000 * (F(97, 400) - Y) == 3
assert sum(y % 4 == 0 and y % 128 != 0 for y in range(1, 129)) == 31 and F(1, 4) == F(32, 128)
assert (F(97, 400) - Y) / (Y - F(31, 128)) == 24 and 2176 % 128 == 0
assert [y for y in range(1, 9) if y % 2 == 0 and y % 8] == [2, 4, 6] and 1 / (F(3, 8) - F('0.3748')) == 5000

# mixed practice
assert F(3, 4) * 40 == 30 and F(1, 2) * 90 == 45
assert 6 / F(3, 4) == 8 and 8 * F(5, 4) == 10
o = [F(1, 15), F('0.07'), F('0.072'), F(3, 40)]
assert o == sorted(o) and F(3, 40) == F('0.075') and round(100 / 15, 1) == 6.7
assert F(14, 21) == F(10, 15) and F(9, 15) == F(60, 100)
assert F(5, 7) < F(8, 11) < F(3, 4) and F(5, 7) < F(41, 56) < F(3, 4)
assert [f'{float(x):.3f}' for x in (F(5, 7), F(8, 11), F(41, 56))] == ['0.714', '0.727', '0.732']
assert F(3, 7) - F(5, 12) == F(1, 84) and F(1, 3) < F(5, 8) and (3 - 1, 8 - 5) == (2, 3) and (7 - 3, 12 - 5) == (4, 7)
assert F(5, 8) == F('0.625') and F(1, 8) == F('0.125') and F(60, 8) == F('7.5')
cr = sorted({F(i, 8) for i in range(1, 8)} | {F(1, 3), F(2, 3)})
gap = [b - a for a, b in zip(cr, cr[1:])]
assert len(cr) == 9 and min(gap) == F(1, 24) and [(a, b) for a, b in zip(cr, cr[1:]) if b - a == F(1, 24)] == [(F(1, 3), F(3, 8)), (F(5, 8), F(2, 3))]
assert min(n for n in range(1, 99) if all((c * n).denominator == 1 for c in cr)) == 24

# praxis
assert max(F('0.54'), F('0.55'), F(5, 9), F(11, 21)) == F(5, 9) and round(11 / 21, 2) == .52
assert F(16, 40) == F(40, 100) and F(16, 100) * 40 == F('6.4') and F(40, 16) == F(250, 100)
assert F(9, 12) == F(3, 4) == F(18, 24) and F(5, 6) == F(10, 12) == F(20, 24) and (3 + 8, 4 + 8) == (5 + 6, 6 + 6) == (11, 12)
assert F(125, 100) * 24 == 30
assert F(5, 11) < F(1, 2) < F(4, 7) < F(10, 11) and F(1, 7) < F(10, 11)
print('boss-05: math ok')
