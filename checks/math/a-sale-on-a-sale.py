"""Recomputes the numbers and claims in A Sale on a Sale."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch07' / 'a-sale-on-a-sale.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


D = F
up = lambda v, p: F(v) + F(v) * F(p) / 100
off = lambda v, p: F(v) - F(v) * F(p) / 100

# play
assert off(off(80, 30), 20) == off(off(80, 20), 30) == D('44.8') == F(56, 100) * 80 and off(80, 30) == 56 and F(20, 100) * 56 == D('11.2')
assert off(80, 25) - 10 == 50 and off(80 - 10, 25) == D('52.5') and F(25, 100) * 10 == D('2.5')
assert off(up(80, 25), 25) == up(off(80, 25), 25) == 75 and up(80, 25) == 100 and F(25, 100) * 80 == 20
assert off(80, 20) == 64 and up(64, 25) == 80 and F(16, 64) == F(1, 4)
C = {'10': lambda v: off(v, 10), '20': lambda v: off(v, 20), '30': lambda v: off(v, 30), '+25': lambda v: up(v, 25), '$10': lambda v: v - 10}
ends = []
for k in range(1, 5):
    for o in permutations(C, k):
        v = F(100)
        for c in o:
            v = C[c](v)
        ends.append((abs(v - 50), v, o))
best = min(ends)[0]
assert best == D('0.4') and {v for d, v, o in ends if d == best} == {D('50.4')} and {('10', '20', '30'), ('30', '10', '20')} <= {o for d, v, o in ends if d == best}

# text
assert D('3.8') * 2 == D('7.6') and D('3.8') + D('1.9') == D('5.7') == F(15, 100) * 38
assert D('0.8') * D('0.7') == D('0.56')
assert up(50, 20) == 60 and off(60, 20) == 48 == up(off(50, 20), 20) and off(50, 20) == 40 and D('1.2') * D('0.8') == D('0.96')
back = lambda p: F(p, 100 - p) * 100
assert abs(back(10) - D('11.1')) < D('0.05') and [back(p) for p in (20, 50, 75)] == [25, 100, 300]
for p in range(1, 100):
    assert up(off(100, p), back(p)) == 100 and off(up(100, p), p) < 100
assert (1 - F(1, 7)) * (1 + F(1, 6)) == 1
assert 42 / D('0.7') == 60 and off(60, 30) == 42 and F(42, 7) == 6
assert F(20, 80) == F(1, 4) and (F(40, 100) * 200, F(50, 100) * 200) == (80, 100) and D('0.2') / D('0.1') == 2

# lens
assert F(20, 100) * 36 == D('7.2') and off(D('43.2'), 20) == D('34.56') and off(45, 20) == 36 and F(36, 4) == 9
assert up(off(8000, 50), 50) == 6000 and up(4000, 100) == 8000 and F(2000, 8000) == F(1, 4)
assert F(16 * 25, 100) == 4 and F(44 * 50, 100) == 22 and F(12 * 75, 100) == 9

# check yourself
assert off(65, 40) == 39 and F(40, 100) * 65 == 26 and 65 - 40 == 25 and up(65, 40) == 91; has('answer="39"')
assert off(off(100, 40), 10) == 54
assert (up(1, 15), off(1, 15), off(1, 85), up(1, 150)) == (D('1.15'), D('0.85'), D('0.15'), D('2.5'))
assert 24 / D('0.3') == 80 and D('0.3') * 24 == D('7.2') and up(24, 30) == D('31.2'); has('answer="80"')
assert up(up(100, 10), 10) == 121
assert F(30 - 20, 20) == F(1, 2)

# practice
assert D('0.09') * 80 == D('7.2') and 80 + D('7.2') + 16 == D('103.2') == D('1.29') * 80 and D('103.2') / 4 == D('25.8')
assert 45 / D('0.6') == 75 and F(45, 3) == 15
assert F(60, 240) == F(1, 4) and F(60, 300) == F(1, 5)
assert up(16, 15) == D('18.4') and D('0.15') * D('18.4') == D('2.76') > D('2.4')
assert D('0.75') * D('1.08') == D('0.81')
assert F(5, 20) == F(1, 4) and F(5, 100) * 20 == 1
assert F(10, 40) == F(1, 4)
assert (F(1, 500), F(1, 250)) == (F(2, 1000), F(4, 1000))
fake = lambda p: 60 / (1 - F(p, 100))
assert fake(40) == 100 and [fake(p) / 60 - 1 for p in (40, 50, 25)] == [F(2, 3), 1, F(1, 3)]

# praxis
assert F(15, 50) == F(3, 10) and round(15 / 65 * 100) == 23
assert off(72, 25) == 54 and up(54, 25) == D('67.5') and off(54, 25) == D('40.5') and 54 * 4 == 216 and 54 + 25 == 79; has('answer="72"')
assert F(60, 100) * F(25, 100) == F(15, 100)
assert F(35, 100) * 80 == 28 == 24 + 4 == 20 + 8 == F(80, 100) * 35 != 40 - 15 and F(15, 100) * 80 == 12
print('a-sale-on-a-sale: math ok')
