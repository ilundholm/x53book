"""Recomputes the numbers and claims in Three Names, One Number."""
from fractions import Fraction as F
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch05' / 'three-names-one-number.ptx').read_text(encoding='utf-8')
pc = lambda x: F(str(x)) / 100
inc = lambda *v: list(v) == sorted(set(v))

assert F(3, 8) == F('0.375') == pc(37.5)
assert inc(F('0.09') * 0, F(1, 20), F('0.09'), pc(35), F(3, 8), F('0.4'), pc(105))
assert F(60, 40) == pc(150) == F(3, 2) and pc('0.5') == F(5, 1000) == F('0.005') == F(1, 200)
assert F(13, 20) == F('0.65')
assert 10 == 8 * 1 + 2 and 20 == 8 * 2 + 4 and 40 == 8 * 5 and F(1, 8) == F('0.125') and 3 * F(1, 8) == F('0.375')
assert F(375, 1000) == F(3, 8) and 375 / 125 == 3 and 1000 / 125 == 8
assert pc(33) + pc(F(1, 3)) == F(1, 3) and 1 - 3 * pc(33) == pc(1)
assert 100 % 3 and 1000 % 3
dig = lambda n, d, k: ''.join(str(n * 10**i // d % 10) for i in range(1, k))
assert (dig(1, 3, 9), dig(2, 3, 9), dig(1, 6, 9)) == ('33333333', '66666666', '16666666')
assert pc(35) * 60 == 21 and pc(30) * 60 == 18 and pc(5) * 60 == 3
assert [F(1, d) for d in (2, 4, 10, 5, 8)] == [pc(x) for x in (50, 25, 10, 20, '12.5')] and F(3, 5) == pc(60)

# one of these is impossible: exactly one posted percent can't happen
clubs = {'Chess': (20, 35, 5, 7), 'Choir': (25, 44, 4, 11), 'Film': (40, '37.5', '2.5', 15), 'Hiking': (30, 45, F(10, 3), F(27, 2))}
for c, (size_, p, one, who) in clubs.items():
    assert f'<cell>{c}</cell><cell>{size_}</cell><cell>{p}%</cell>' in T, c
    assert F(100, size_) == F(one) and pc(p) * size_ == who
    assert ([k for k in range(size_ + 1) if F(k, size_) == pc(p)] == []) == (c == 'Hiking')
assert F(100, 8) == F('12.5') and pc('37.5') * 8 == 3 and F(100, 20) == 5 and 13 * 5 == 65
near = lambda f: int(100 * f + F(1, 2))                          # to the nearest whole percent
assert min(n for n in range(1, 101) if 17 in [near(F(k, n)) for k in range(n + 1)]) == 6 and F(1, 6) == pc(16 + F(2, 3))
assert [near(F(k, 5)) for k in range(6)] == [0, 20, 40, 60, 80, 100]
assert 100 == 3 * 33 + 1

# lens
assert F('0.7') == pc(70) and F('0.12') != F(1, 2)

# check yourself
assert F(7, 20) == pc(35)
assert [pc(400), pc(40), pc(4), pc('0.4')] == [4, F(2, 5), F(1, 25), F('0.004')]
assert inc(pc('0.5'), F(1, 20), F('0.09'), pc(35), F(3, 8), F('0.4'))
i = [T.index(s, T.index('Everybody in line')) for s in ('<p>0.5%', '\\frac1{20}', '<p>0.09', '<p>35%', '\\frac38', '<p>0.4<')]
assert i == sorted(i)
assert F(2, 3) < F('0.67')
assert F(309, 412) == pc(75) and F(76, 95) == pc(80) and 309 - 76 == 233
assert pc('0.5') * 200 == 1

# practice
for f, d, p in ((F(17, 25), '0.68', 68), (F(1, 25), '0.04', 4), (F(6, 5), '1.2', 120), (F(7, 8), '0.875', '87.5'), (F(1, 500), '0.002', '0.2')):
    assert f == F(d) == pc(p) and d in T
assert F(23, 50) == F('0.46') and F(1, 2) - F('0.46') == pc(4)
assert pc('37.5') * 16 == 6
assert [F(17, 20), F(21, 25), F(43, 50)] == [pc(85), pc(84), pc(86)]
assert 3 * F('0.125') == F('0.375') and F('0.625') == F(5, 8) and 1 - F('0.125') == F(7, 8)
assert [n for n in range(1, 40) if (pc('37.5') * n).denominator == 1] == [8, 16, 24, 32]
assert [n for n in range(1, 61) if (pc(35) * n).denominator == 1] == [20, 40, 60]
size = lambda p: min(d for d in range(1, 200) for n in range(d + 1) if F(2 * p - 1, 200) <= F(n, d) < F(2 * p + 1, 200))
assert (size(34), size(33)) == (29, 3) and F(2 * 34 - 1, 200) <= F(10, 29) < F(2 * 34 + 1, 200)
assert [round(100 * n / (3 * n - 1), 1) for n in range(2, 10)] == [40, 37.5, 36.4, 35.7, 35.3, 35, 34.8, 34.6] and round(1000 / 29, 2) == 34.48

# praxis
assert inc(pc('6.5'), F('0.6'), F(5, 8)) and F(5, 8) == F('0.625')
assert F('0.045') == pc('4.5') and pc(15) * 240 == 36 and 240 - 36 == 204 and 240 // 15 == 16
print('three-names-one-number: math ok')
