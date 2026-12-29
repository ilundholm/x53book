"""Recomputes the numbers and claims in the Chapter 6 Boss Level and checks that key values still appear in the source."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path

R = Path(__file__).resolve().parents[2]
T = (R / 'source' / 'ch06' / 'boss-level.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def walk(r, n):
    """the first n moves and positions of a robot whose moves are multiplied by r"""
    r, m, p, moves, pos = F(r), F(1), F(0), [], []
    for _ in range(n):
        p += m
        moves.append(m); pos.append(p)
        m *= r
    return moves, pos


H = F(-1, 2)
mv, ps = walk(H, 7)
assert mv[:5] == [1, H, F(1, 4), F(-1, 8), F(1, 16)] and ps == [1, F(1, 2), F(3, 4), F(5, 8), F(11, 16), F(21, 32), F(43, 64)]
assert [float(p) for p in ps] == [1, .5, .75, .625, .6875, .65625, .671875]; has('0.65625', '0.671875')
assert all(min(a, b) < F(2, 3) < max(a, b) for a, b in zip([F(0)] + ps, ps))   # always between the last two positions


def dock(r):
    """where the trip ends, found by walking until the leftover is tiny"""
    return walk(r, 200)[1][-1]


for r, d in ((H, F(2, 3)), ('-0.2', F(5, 6)), ('-0.6', F(5, 8)), ('0.2', F(5, 4)), (F(1, 4), F(4, 3))):
    assert abs(dock(r) - d) < F(1, 10 ** 30) or abs(F(r)) ** 200 > F(1, 10 ** 44) and abs(dock(r) - d) < F(1, 10 ** 20)
    assert 1 / (1 - F(r)) == d and 1 / d == 1 - F(r)
assert 1 / F(3, 2) == F(2, 3)
left = [F(2, 3)] + [F(2, 3) - p for p in ps]
assert left[:5] == [F(2, 3), F(-1, 3), F(1, 6), F(-1, 12), F(1, 24)] and all(b == H * a for a, b in zip(left, left[1:]))
assert all(m == F(3, 2) * d for m, d in zip(mv, left))
assert left[6] == F(1, 96) > F(1, 100) > abs(left[7]) and abs(left[7]) == F(1, 192)
m2, p2 = walk('-0.2', 4)
assert m2 == [1, F('-0.2'), F('0.04'), F('-0.008')] and p2 == [1, F('0.8'), F('0.84'), F('0.832')]
assert F(10, 12) == F(5, 6) and F(10, 16) == F('0.625') and F(8, 5) == F('1.6') and F(4, 3) - 1 == F(1, 3)

# backward
m, p, back, where = F(1), F(0), [], []
for _ in range(3):
    m = m / H
    p -= m
    back.append(m); where.append(p)
assert back == [-2, 4, -8] and where == [2, -2, 6]

# the broken robot
m3, p3 = walk(-2, 5)
assert m3 == [1, -2, 4, -8, 16] and p3 == [1, -1, 3, -5, 11]
l3 = [F(1, 3) - q for q in [0] + p3]
assert l3[:5] == [F(1, 3), F(-2, 3), F(4, 3), F(-8, 3), F(16, 3)] and all(b == -2 * a for a, b in zip(l3, l3[1:]))

# teach it
assert F('3.9') * F('2.1') == F('8.19') and F('.3') * F('.2') == F('.06') and 2 / F(1, 4) == 8 and 2 / F(3, 4) == 2 + F(2, 3) and 2 - 2 * F(3, 4) == F(1, 2)

# mixed practice
assert 5 - F(7, 4) - F(7, 3) == F(11, 12) and F(7, 4) + F(7, 3) == 4 + F(1, 12)
assert F(2, 3) * F(3, 5) == F(2, 5) and F(3, 5) - F(2, 5) == F(1, 5)
assert F(9, 4) / F(3, 8) == 6 == F(2250, 375) and F('2.25') == F(9, 4) and F('0.375') == F(3, 8)
assert F('7.9') * F('.48') == F('3.792') and F('6.3') / F('.9') == 7 and F('.52') * F('.5') == F('.26') and 12 / F('.25') == 48
assert -5 * F('-0.3') == F('1.5') and F('2.4') / F('-0.3') == -8
assert [8 / H, 8 * H, -8 * H, -8 / H] == [-16, -4, 4, 16]
assert H / F(-1, 4) == 2 and F(1, 2) * F(1, 4) == F(1, 8)
N = [F(-3), H, F('0.4'), F(5)]
pr = [a * b for a, b in permutations(N, 2)]; qu = [a / b for a, b in permutations(N, 2)]
assert (max(pr), min(pr), max(qu), min(qu)) == (2, -15, F('12.5'), -10) and sorted({v for v in pr if v > 0}) == [F(3, 2), 2]
assert N[0] / N[1] == 6 and N[0] / N[2] == F('-7.5')

# Praxis
assert F(3, 4) / F(1, 8) == 6
assert F('.06') * F('.5') == F('.03') and F('.06') / F('.5') == F('.12'); has('answer="0.03"')
for a in [F(-k, 20) for k in range(1, 20)]:
    for b in [1 + F(k, 20) for k in range(1, 20)]:
        v = [a * b, b - a, a - b, a / b]
        assert max(v) == v[1] and sum(x > 0 for x in v) == 1
assert F('.3') * F('.6') == F('.18')
e = (4 + F(7, 8)) * F('2.1'); assert min((8, 7, 10, 100), key=lambda c: abs(c - e)) == 10
print('boss-06: math ok')
