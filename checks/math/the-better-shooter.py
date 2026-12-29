"""Recomputes the numbers and claims in The Better Shooter."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch05' / 'the-better-shooter.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


# the records
assert F(2, 8) > F(1, 5) and F(4, 5) > F(6, 8) and F(1 + 6, 5 + 8) == F(7, 13) > F(2 + 4, 8 + 5) == F(6, 13)
assert F(2, 8) == F(1, 4) and 1 - F(6, 8) == F(1, 4) and 5 + 8 + 8 + 5 == 26
has('7 of 13', '6 of 13', 'fewer than 26 shots')

# the fewest shots that flip, by trying everything (each player shoots at least once a week)
R = [(m, n) for n in range(1, 8) for m in range(n + 1)]
flips = [sum(x[1] for x in q) for q in product(R, repeat=4) if sum(x[1] for x in q) <= 10
         and F(*q[1]) > F(*q[0]) and F(*q[3]) > F(*q[2]) and F(q[0][0] + q[2][0], q[0][1] + q[2][1]) > F(q[1][0] + q[3][0], q[1][1] + q[3][1])]
assert min(flips) == 9
assert F(1, 3) > 0 and F(1, 1) > F(3, 4) and F(3, 5) > F(2, 4)
for n1, n2 in product(range(1, 8), repeat=2):                      # same number of shots each week: no flip
    for a, b, c, d in product(range(n1 + 1), range(n1 + 1), range(n2 + 1), range(n2 + 1)):
        if a > b and c > d:
            assert F(a + c, n1 + n2) > F(b + d, n1 + n2)

# wholes, lines and division
assert 6 * F(1, 4) == F(6, 4) > 1 and 6 * F(1, 12) == F(1, 2)
assert F(7, 4) == 1 + F(3, 4) and F(8, 4) == 2 and 7 * F(1, 4) == F(7, 4)
for a in range(0, 12):
    for b in range(1, 12):
        assert sum([F(1, b)] * a, F(0)) == F(a, b) and F(a, b) * b == a
assert F(7, 4) / 7 == F(1, 4)

# lens
assert F(1, 5) + F(6, 8) > F(6, 8) > F(7, 13) > F(1, 2)

# check yourself
assert (1 + F(5, 6)) / F(1, 6) == 11; has('answer="11"')
assert F(5, 3) == 1 + F(2, 3)
assert F(5, 8) == 5 * F(1, 8) and 5 * 8 == 40
assert [F(4, 6), F(4, 6) / 4, F(1, 4), F(6, 4)] == [F(4, 6), F(1, 6), F(1, 4), F(3, 2)]

# practice
assert F(7, 6) - F(5, 6) == 2 * F(1, 6)
assert F(1, 2) + F(1, 4) + 2 * F(1, 8) == 1
assert F(5, 3) == 1 + F(2, 3) and F(5, 3) / 5 == F(1, 3)
assert F(3, 4) * 16 == 12 and F(3, 4) * 12 == 9
assert F(6) / F(2, 3) == 9 and 9 * F(5, 3) == 15
assert F(1, 9) < F(1, 7)
assert F(1, 2) * 20 + F(4, 5) * 10 == 18 and F(1, 2) * 10 + F(4, 5) * 20 == 21
kr, kd, lr, ld = F(12, 30), F(9, 10), F(3, 10), F(24, 30)
assert (kr, lr, kd, ld) == (F(4, 10), F(3, 10), F(9, 10), F(8, 10)) and F(21, 40) < F(27, 40) and 12 + 9 == 21 and 3 + 24 == 27
r3 = lambda a, b: f'{float(F(a, b)):.3f}'
assert [r3(104, 411), r3(12, 48), r3(45, 140), r3(183, 582), r3(149, 551), r3(195, 630)] == ['0.253', '0.250', '0.321', '0.314', '0.270', '0.310']
assert (104 + 45, 411 + 140, 12 + 183, 48 + 582) == (149, 551, 195, 630)

# praxis
assert F(18) / F(3, 5) == 30; has('answer="30"')
assert F(8, 5) == 1 + F(3, 5)
print('the-better-shooter: math ok')
