"""Recomputes the numbers and claims in Section 8.6 and checks that key values still appear in the source."""
import re
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch08' / 'numbers-that-are-not-fractions.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def dec(q):
    """(digits before the block, block) of the part after the decimal point"""
    r, d, seen, out = q.numerator % q.denominator, q.denominator, {}, ''
    while r and r not in seen:
        seen[r] = len(out); r *= 10; out += str(r // d); r %= d
    return (out, '') if not r else (out[:seen[r]], out[seen[r]:])


def back(pre, block, whole=0):
    v = F(int(pre or 0), 10**len(pre))
    return whole + v + (F(int(block), (10**len(block) - 1) * 10**len(pre)) if block else 0)


def only25(n):
    for p in (2, 5):
        while n % p == 0:
            n //= p
    return n == 1


for d in range(2, 200):
    for a in range(1, min(d, 40)):
        q = F(a, d); pre, block = dec(q)
        assert back(pre, block) == q and (block == '') == only25(q.denominator) and len(block) < d
        if block:
            assert len(pre + block) <= d - 1

# the mystery numbers
A = dec(F(1, 17))[1]
assert A == '0588235294117647'; has(A, 'A \\amp = 0.' + A[:14], 'C \\amp = 0.41' + '6' * 12)
root = str(isqrt(2 * 10**26)); has('B \\amp = 1.' + root[1:14])
D = ''.join('1' * k + '0' for k in range(1, 9)); has('D \\amp = 0.' + D[:14])
assert dec(F(5, 12)) == ('41', '6') and back('41', '6') == F(5, 12) == F(375, 900) and dec(F(1, 7)) == ('', '142857')

# play
assert dec(F(3, 7))[1] == '428571' and dec(F(2, 7))[1] == '285714'
assert [n for n in range(2, 17) if not dec(F(1, n))[1]] == [2, 4, 5, 8, 10, 16]; has('2, 4, 5, 8, 10 and 16')
assert 10 // 7 == 1 and 10 % 7 == 3 and 30 // 7 == 4 and 30 % 7 == 2
path = [1]
for _ in range(6):
    path.append(path[-1] * 10 % 7)
assert path == [1, 3, 2, 6, 4, 5, 1]

# text
assert F(3, 40) == F(75, 1000) and dec(F(9, 12)) == ('75', '') and dec(F(7, 12)) == ('58', '3')
assert back('', '27') == F(3, 11) and back('', '4') == F(4, 9) and back('', '123') == F(123, 999)
assert 14**2 == 196 and 15**2 == 225 and 141**2 == 19881 and 142**2 == 20164
two = lambda n: 0 if n % 2 else 1 + two(n // 2)
assert all(two(a * a) % 2 == 0 and two(2 * a * a) % 2 == 1 for a in range(1, 3000))
assert dec(F(22, 7)) == ('', '142857')

# the page says that such numbers exist, and that root 2 is one, before the Extra part
assert T.index('is irrational, and so is the square root of any whole number') < T.index('<em>Extra.</em>') < T.index('thm-root-two"')
assert all((isqrt(n)**2 == n) == any(F(a, b)**2 == n for b in range(1, 13) for a in range(1, 12 * b)) for n in range(1, 60))

# lens
assert 3 * F(3, 10) == F(9, 10) and back('', '9') == 1
assert str(1414213562**2)[-1] == '4' and str(1414213562**2).startswith('199999999894')

# check yourself
assert [q for q in (F(5, 6), F(7, 8), F(6, 15), F(3, 14), F(11, 50)) if not dec(q)[1]] == [F(7, 8), F(6, 15), F(11, 50)]
assert ('142857' * 4)[19] == '4' and ('142857' * 4)[18] == '1' and 20 == 3 * 6 + 2
o = [F(35, 100), back('', '35'), back('3', '5'), F(36, 100)]
assert o == sorted(o) and len(set(o)) == 4
assert back('', '45') == F(5, 11) and F(9, 20) == F(45, 100) and F(45, 90) == F(1, 2)
assert dec(F(3, 8)) == ('375', '') and dec(F(2, 9)) == ('', '2') and dec(F(1, 6)) == ('1', '6')

# practice
assert [dec(q) for q in (F(7, 20), F(5, 8), F(4, 11), F(7, 15))] == [('35', ''), ('625', ''), ('', '36'), ('4', '6')]
t = [F(9, 25), F(4, 11), F(11, 30)]
assert t == [F(36, 100), back('', '36'), back('3', '6')] and max(t) == t[2]
assert [dec(q) for q in (F(9, 24), F(21, 75), F(13, 160))] == [('375', ''), ('28', ''), ('08125', '')] and dec(F(7, 30))[1]
assert [dec(F(a, 13))[1] for a in (1, 3, 10, 2)] == ['076923', '230769', '769230', '153846']; has('076923', '230769', '769230', '153846')
run = [F(6, 10), F(5, 8), F(66, 100), F(2, 3)]
assert run == sorted(run) and run[3] - run[2] == F(1, 150) and round(5280 / 150) == 35
three = lambda n: 0 if n % 3 else 1 + three(n // 3)
assert all(three(a * a) % 2 == 0 and three(3 * a * a) % 2 == 1 for a in range(1, 2000))
assert 54**2 == 2916 and 55**2 == 3025
assert 142 + 857 == 999 and int('076') + 923 == 999 and int(A[:8]) + int(A[8:]) == 99999999; has('05882352+94117647')
for d, h in ((7, 3), (13, 3), (17, 8)):
    assert 10**h % d == d - 1

# Praxis
assert isqrt(49)**2 == 49 and isqrt(50)**2 != 50 and F(1, 3) < F(3, 8) < F(4, 10) < F(42, 100)
assert F(9, 15) == F(3, 5) and dec(F(5, 12))[1] and not dec(F(3, 5))[1] and dec(F(2, 7))[1] and isqrt(70) == 8
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('numbers-that-are-not-fractions: math ok')
