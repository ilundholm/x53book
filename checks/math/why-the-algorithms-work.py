"""Recomputes the numbers and claims in Section 2.3."""
import random
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = (ROOT / 'source' / 'ch02' / 'why-the-algorithms-work.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


D = lambda n: [n // 100, n // 10 % 10, n % 10]
S = lambda n: sum(map(int, str(n)))
val = lambda c: 100 * c[0] + 10 * c[1] + c[2]


# children's procedures
def small_from_big(a, b):
    return val([abs(x - y) for x, y in zip(D(a), D(b))])


def double_deal(a, b):                      # one hundred pays for ten tens and ten ones
    x, y = D(a), D(b)
    return val([x[0] - 1 - y[0], x[1] + 10 - y[1], x[2] + 10 - y[2]])


def trades(a, b):                           # how many trades a subtraction needs, by doing it
    x, y, t = D(a), D(b), 0
    for i in (2, 1):
        if x[i] < y[i]:
            x[i] += 10; x[i - 1] -= 1; t += 1
    assert val([p - q for p, q in zip(x, y)]) == a - b
    return t


assert 403 - 167 == 236 == 3 + 30 + 200 + 3 and trades(403, 167) == 2
assert val([3, 9, 13]) == val([3, 10, 3]) == 403 and 13 - 7 == 6 and 90 - 60 == 30
assert 186 + 247 == 433 == 300 + 120 + 13
assert 495 + 308 == 803 and S(495) + S(308) == 29 and S(803) == 11 and (29 - 11) // 9 == 2; has('4+9+5+3+0+8=29')
for _ in range(4000):                        # pieces lost = 9 times the trades, both ways
    a, b = random.randint(100, 899), random.randint(100, 899)
    c = carry = n = 0
    for x, y in zip(D(a)[::-1], D(b)[::-1]):
        carry = (x + y + carry) // 10
        n += carry
    assert S(a) + S(b) - S(a + b) == 9 * n
    if a > b:
        assert S(a - b) + S(b) - S(a) == 9 * trades(a, b)
        assert sum(k * (x - y) for k, x, y in zip((100, 10, 1), D(a), D(b))) == a - b          # the stranger's method
assert 300 - 60 - 4 == 236 and 721 - 456 == 300 - 30 - 5 == 265
assert F('3.5') + F('1.25') == F('4.75')

# lens
assert small_from_big(403, 167) == 364 and double_deal(403, 167) == 246 and val([3, 10, 13]) == 413 and 246 - 236 == 10 and 400 - 170 == 230
assert 20 - 13 == 7

# check yourself
assert val([5, 10, 12]) == 612 and 612 - 278 == 334 == val([5 - 2, 10 - 7, 12 - 8])
assert 7 + 8 == 15 and 2 + 5 == 7
assert 502 - 236 == 266 and small_from_big(502, 236) == 334 and double_deal(502, 236) == 276 and val([5 - 2, 9 - 3, 12 - 6]) == 366 and 90 + 10 == 100
assert val([6 - 3, 9 - 5, 10 - 2]) == 700 - 352 == 348
assert F('7.2') + F('1.85') == F('9.05') and F('.72') + F('1.85') == F('2.57'); has('answer="9.05"')

# practice
assert 478 + 356 == 700 + 120 + 14 == 834 and 604 - 278 == 326 == val([5 - 2, 9 - 7, 14 - 8])
assert val([2, 13, 4]) == 334 and 334 - 182 == 152 and trades(334, 182) == 1
assert 638 + 285 == 923
assert 9 + 9 + 1 == 19 and 27 // 10 == 2 and 29 // 10 == 2
assert 58 + 67 == 125 == 110 + 15
assert 403 + 110 == 513 and 167 + 110 == 277 and 513 - 277 == 236
assert F('12.4') - F('3.75') == F('8.65') and 11 + F('1.3') + F('0.10') == F('12.4')
sols = [(a, b, c) for a in range(10) for b in range(10) for c in range(10) if (503 + 10 * a) - (100 * b + 80 + c) == 246]
assert sols == [(3, 2, 7)] and 533 - 287 == 246
assert S(478) == 19 and S(356) == 14 and S(824) == 14 and (33 - 14) % 9 and (33 - S(843)) % 9 == 0 and S(843) == S(834)

# praxis
assert small_from_big(523, 187) == 464 and small_from_big(641, 259) == 418 and 641 - 259 == 382 and double_deal(641, 259) == 392 and double_deal(523, 187) != 464
assert val([6 - 2, 13 - 5, 11 - 9]) == 482
assert val([6, 9, 16]) == 706 == val([6, 10, 6]) and val([6, 10, 16]) == 716 and val([7, 9, 16]) == 806
assert 276 + 158 == 434 == 300 + 120 + 14 == 280 + 154
assert 15 - F('8.46') == F('6.54'); has('answer="6.54"')
print('why-the-algorithms-work: math ok')
