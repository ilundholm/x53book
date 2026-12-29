"""Recomputes the numbers and claims in Section 6.4 and checks that key values still appear in the source."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path

R = Path(__file__).resolve().parents[2]
T = (R / 'source' / 'ch06' / 'where-does-the-point-go.ptx').read_text(encoding='utf-8')
W = (R / 'assets' / 'widgets' / 'where-does-the-point-go.html').read_text(encoding='utf-8')
D = F                                                                        # Fraction('2.4') is exact


def has(*xs):
    for x in xs:
        assert x in T, x


# the receipt
lines = [('3.2', '2.4', '7.68'), ('4.5', '1.8', '8.1'), ('0.6', '0.7', '0.42'), ('2.5', '6.4', '16'), ('0.4', '0.2', '0.08'), ('12.5', '3.2', '40')]
assert "['ribbon', 'yd', 32, 24], ['felt', 'yd', 45, 18], ['foam', 'lb', 6, 7], ['lace', 'yd', 25, 64], ['paper', 'lb', 4, 2], ['canvas', 'yd', 125, 32]" in W
for a, b, c in lines:
    assert D(a) * D(b) == D(c)
printed = [str(int(D(c) * 100)).rstrip('0') for _, _, c in lines]
assert printed == ['768', '81', '42', '16', '8', '4'] and sum(map(int, printed)) == 919
assert sum(D(c) for *_, c in lines) == D('72.28'); has('$72.28', '$919')
assert [F(int(p), 100) == D(c) for p, (_, _, c) in zip(printed, lines)] == [True, False, True, False, True, False]
assert [F(int(printed[i]), 100) for i in (1, 3, 5)] == [D('.81'), D('.16'), D('.04')]
opts = [[F(int(p)) * F(10) ** -k for k in range(-2, len(p) + 2)] for p in printed]
assert sum(sum(c) == D('72.28') for c in product(*opts)) == 1                 # only one way to match the bank

# the rule, by brute force
for m in range(0, 4):
    for n in range(0, 4):
        for a in range(1, 40):
            for b in range(1, 40):
                assert F(a, 10 ** m) * F(b, 10 ** n) == F(a * b, 10 ** (m + n))
assert 13 * 21 == 273 and 24 * 32 == 768 and 45 * 18 == 810

# sloppy estimates: within 3 times of the truth, exactly one candidate is within 3 times of the estimate
for e in [F(k, 60) for k in range(20, 181)]:                                   # truth is 1
    assert [k for k in range(-4, 5) if F(1, 3) <= F(10) ** k / e <= 3] == [0]
assert F(1, 3) <= 5 / D('8.1') <= 3
assert D('9.5') * D('.62') == D('5.89') and 95 * 62 == 5890

# division
assert D('4.8') / D('.6') == F(48, 6) == F(4800, 600) == 8 and D('4.8') / 6 == D('.8')
assert D('.36') / D('1.5') == D('3.6') / 15 == D('.24') and 36 == 15 * 2 + 6 and 60 == 15 * 4

# lens
assert D('2.5') * D('1.6') == 4 and 25 * 16 == 400
assert D('1.5') / 25 == D('.06') and D('1.5') / D('.25') == 6 == 150 / 25
assert D('.3') * D('.7') == D('.21') and D('2.5') * D('.4') == 1 and 132 * 275 == 36300 and 3 < D('1.32') * D('2.75') < 4

# check yourself
assert D('6.8') * D('5.2') == D('35.36') and 68 * 52 == 3536 and D('353.6') / D('5.2') == 68; has('answer="35.36"')
assert D('.3') * D('.2') == D('.06')
prem = [D('5.4') / D('.9'), D('5.4') / D('.09'), 54 / D('.09'), D('.54') / D('.9')]
assert prem == [F(54, 9), F(540, 9), F(5400, 9), D('5.4') / 9] and len(set(prem)) == 4
assert 3 / D('.04') == 75 and 3 / D('.4') == D('7.5') and 3 * D('.04') == D('.12') and D('1.3') * D('.7') == D('.91')

# practice
assert 47 * 36 == 1692
assert [D('4.7') * D('3.6'), D('.47') * D('3.6'), 47 * D('.036'), D('.47') * D('.36'), D('16.92') / D('3.6'), D('169.2') / D('.47')] == [D(x) for x in ('16.92', '1.692', '1.692', '.1692', '4.7', '360')]
assert D('1.4') * D('.6') == D('.84')
assert D('3.2') + D('.45') == D('3.65') and D('3.2') * D('.45') == D('1.44') and 32 * 45 == 1440
assert D('11.6') * D('3.25') == D('37.7') and 116 * 325 == 37700
assert D('3.6') / D('.24') == 15
assert D('12.5') * D('.8') == 10 == D('1.25') * 8
assert D('3.6') * D('1.5') == D('.36') * 15 == 36 * D('.15') == D('.036') * 150 == D('5.4')
assert D('.75') / D('.5') == D('1.5') == F(75, 50)
assert D('.25') * D('.16') == D('.04') and D('.05') / D('.0004') == 125
A = {a for a in range(1, 400) if a % 10 for b in range(1, 400) if b % 10 and a * b % 100 == 0}
assert A == {a for a in range(1, 400) if a % 50 == 25 or (a % 4 == 0 and a % 10)} and 15 not in A and 75 in A and 6 not in A
assert all(a * b % 100 == 0 for a in range(25, 400, 50) for b in range(4, 400, 4))

# Praxis
assert D('19.6') * D('.52') == D('10.192')
v = D('8.4') / D('.07'); assert [x == v for x in (F(840, 7), F(84, 7), 84 / D('.7'), D('.084') / 7)] == [True, False, True, False]
assert D('.6') * D('.3') == D('.18') and D('.7') * D('.5') == D('.35') and D('.4') * D('.8') == D('.32')
assert D('4.5') / D('.75') == 6 and F(45, 75) == D('.6') and D('4.5') / 75 == D('.06') and D('4.5') * D('.75') == D('3.375'); has('answer="6"')
print('where-does-the-point-go: math ok')
