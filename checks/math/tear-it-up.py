"""Recomputes the numbers and claims in Section 6.2 and checks that key values still appear in the source."""
from fractions import Fraction as F
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch06' / 'tear-it-up.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def share(friends, tear, rounds):
    """tear every leftover piece, hand out equal numbers, and return what each friend took, the pile and the leftover"""
    pieces, size, took, log = 1, F(1), [], []
    for _ in range(rounds):
        pieces, size = pieces * tear, size / tear
        each = pieces // friends if tear < 2 * friends and friends + 1 == tear else pieces // tear
        took.append(each * size)
        pieces -= each * friends
        log.append(pieces * size)
        assert friends * sum(took) + pieces * size == 1                          # no paper goes missing
    return took, sum(took), log


def area(a, b, c, d):
    """count cells: c of d columns shaded, a of b rows of those (more than one whole is allowed)"""
    return F(sum(1 for r in range(a) for k in range(c)), b * d)


for b in range(1, 8):
    for d in range(1, 8):
        for a in range(1, 12):
            for c in range(1, 12):
                assert area(a, b, c, d) == F(a, b) * F(c, d)
                assert (F(a, b) * F(c, d) < F(c, d)) == (a < b) and (F(a, b) * F(c, d) == F(c, d)) == (a == b)

# play
took, pile, left = share(3, 4, 4)
assert took == [F(1, 4), F(1, 16), F(1, 64), F(1, 256)] and [sum(took[:k]) for k in (1, 2, 3, 4)] == [F(1, 4), F(5, 16), F(21, 64), F(85, 256)]
has(r'\frac14,\ \frac5{16},\ \frac{21}{64},\ \frac{85}{256}')
for friends in range(1, 12):
    took, pile, left = share(friends, friends + 1, 12)
    assert took == [F(1, (friends + 1) ** k) for k in range(1, 13)] and F(1, friends) - pile == left[-1] / friends and left[-1] <= F(1, 2 ** 12)

# text
assert F(2, 3) * F(4, 5) == F(8, 15) and F(3, 4) * F(2, 3) == F(6, 12) == F(1, 2) == F(3, 6)
h, w = F(4, 3), F(5, 2)
assert h * w == 2 + F(1, 2) + F(2, 3) + F(1, 6) == F(20, 6) == 3 + F(1, 3) and 2 + F(1, 6) < w
took, pile, left = share(9, 10, 8)
assert pile == F(11111111, 10 ** 8) and 1 - 9 * pile == F(1, 10 ** 8) and left[:3] == [F(1, 10), F(1, 100), F(1, 1000)]; has('0.00000001')

# lens
assert F(7, 2) * F(5, 2) == 8 + F(3, 4) == 6 + F(3, 2) + 1 + F(1, 4) and F(7, 2) * 2 == 7 > 6 + F(1, 4)
assert F(1, 2) * F(3, 4) == F(3, 8) and F(3, 4) - F(1, 2) == F(1, 4)

# check yourself
assert F(2, 3) * F(5, 7) == F(10, 21) and F(2, 3) == F(14, 21); has('answer="10"', 'answer="21"')
assert F(2, 5) * F(3, 4) == F(6, 20)
assert [x > F(7, 8) for x in (F(6, 5) * F(7, 8), F(99, 100) * F(7, 8), F(7, 8) ** 2, F(7, 8) * F(3, 2))] == [True, False, False, True]
assert F(7, 2) * F(7, 3) == F(49, 6) == 8 + F(1, 6) == 6 + 3 * F(1, 3) + F(1, 2) * 2 + F(1, 6)
assert F(4, 5) - F(1, 5) * F(4, 5) == F(4, 5) * F(4, 5) and len({F(1, 2) * F(4, 5), F(4, 5) - F(1, 2), F(16, 25)}) == 3

# practice
assert [F(3, 5) * F(2, 7), F(8, 9) * F(3, 4), 6 * F(5, 12), F(7, 4) * F(12, 5)] == [F(6, 35), F(2, 3), F(5, 2), 4 + F(1, 5)]
assert F(8, 9) * F(3, 4) < F(3, 4) and F(3, 4) * F(2, 5) == F(6, 20) == F(3, 10)
assert F(2, 5) * F(2, 3) == F(4, 15) and F(2, 3) - F(4, 15) == F(3, 5) * F(2, 3) == F(6, 15) == F(2, 5)
assert F(1, 2) ** 5 == F(1, 32) and sum(F(1, 2 ** k) for k in range(1, 6)) == F(31, 32)
assert F(1, 3) - F(85, 256) == F(1, 768) == F(1, 3) * F(1, 256) and F(256, 768) == F(1, 3) and F(255, 768) == F(85, 256)
assert F(1, 2) * F(1, 3) == F(1, 6)
pieces, taken, leftover = 1, [], []
for k in range(1, 40):                                                          # the star: tear every leftover piece in five
    pieces *= 5; each = pieces // 5; taken.append(F(each, 5 ** k)); pieces -= 3 * each; leftover.append(F(pieces, 5 ** k))
assert taken[:3] == [F(1, 5), F(2, 25), F(4, 125)] and leftover[:3] == [F(2, 5), F(4, 25), F(8, 125)] and 0 < F(1, 3) - sum(taken) < F(1, 10 ** 12)
assert all(F(n - 3, n) < 1 for n in range(4, 100))

# Praxis
assert F(2, 5) * F(5, 6) == F(1, 3) == F(10, 30) and F(5, 6) - F(2, 5) == F(13, 30) and (2 + 5, 5 + 6) == (7, 11)
assert all(n * F(8, 9) < n < n * F(9, 8) for n in (F(1, 2), F(3), F(100))) and F(1, 2) ** 2 < F(1, 2) and 9 > 3
assert F(9, 2) * F(4, 3) == 6 == 4 + F(4, 3) + F(1, 2) + F(1, 6) and F('4.1') < 4 + F(1, 6) < F('4.2')
print('tear-it-up: math ok')
