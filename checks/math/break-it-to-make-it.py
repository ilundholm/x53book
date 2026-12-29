"""Recomputes the numbers and claims in Section 3.2 and checks that key values still appear in the source."""
from fractions import Fraction as Fr
from itertools import product
from math import prod
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch03' / 'break-it-to-make-it.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def breaks(n, top=None):
    """every way to write n as a sum of whole numbers, largest first"""
    top = top or n
    if n == 0:
        yield ()
    for k in range(min(n, top), 0, -1):
        for r in breaks(n - k, k):
            yield (k,) + r


def rule(n):
    q, r = divmod(n, 3)
    return 3 ** q if r == 0 else 3 ** q * 2 if r == 2 else 3 ** (q - 1) * 4 if n > 1 else 1


best = {n: max(map(prod, breaks(n))) for n in range(2, 31)}
winners = {n: {b for b in breaks(n) if prod(b) == best[n]} for n in best}
assert all(best[n] == rule(n) for n in best)
assert all(set(b) <= {2, 3, 4} for n in best for b in winners[n])               # never a 1, never over 4 (n = 2, 3, 4 stay whole)
assert best[10] == 36 and winners[10] == {(4, 3, 3), (3, 3, 2, 2)}; has('3, 3 and 4, or with 3, 3, 2 and 2')
pat = {n: (n // 2) * (n - n // 2) for n in best}
assert [n for n in range(2, 14) if best[n] > pat[n]] == [2, 3, 8, 9, 10, 11, 12, 13] and all(best[n] == pat[n] for n in (4, 5, 6, 7)); has('2 or 3 blocks', '4, 5, 6 or 7')
assert pat[10] == 25 and 50 * 50 == 2500 and 5 * 4 * 1 == 20
for n in range(2, 40):
    d = 2 * (n - 2) - n
    assert (d > 0) == (n >= 5) and (d == 0) == (n == 4)
    assert all(m + 1 > m * 1 for m in range(1, 40))
s = 3 ** 32 * 4
assert 32 * 3 + 4 == 100 and f'{s:,}'.replace(',', '{,}') in T and len(str(s)) == 16 and s / (365.25 * 86400) > 200e6; has('16 digits', '3^{32}\\times 4', '200 million years')
t = [0, 1] + [0] * 99                                                            # the best for 100 by brute force (dynamic programming)
for n in range(2, 101):
    t[n] = max([n] + [k * t[n - k] for k in range(1, n)])
assert t[100] == s
assert (3 * 3) * 4 == 3 * (3 * 4) == 36 and 4 * 17 * 25 == 1700 and 4 * 17 == 68; has('1700')
assert 3 ** 4 == 81 and 2 ** 5 == 32 and 5 ** 2 == 25

# lens
W = range(0, 30)
assert all((a * b < a + b) == (min(a, b) == 1 or (min(a, b) == 0 and max(a, b) > 0)) for a in W for b in W)
assert [(a, b) for a in W for b in W if a * b == a + b] == [(0, 0), (2, 2)]
assert 2 * 9 * 5 == 90 and 20 - 8 - 2 == 10 and 20 - (8 - 2) == 14

# check yourself
assert [7 * 4, 6 * 2 * 2, 3 * 3 * 4, 6 * 5] == [28, 24, 36, 30] and 6 * 4 == 24
assert best[11] == 54 and pat[11] == 30 and 4 * 4 * 3 == 48; has('answer="54"', 'answer="64"')
assert 2 ** 6 == 64 and 6 ** 2 == 36 and 2 ** 7 == 128
v = 5 * 14 * 20
assert [x == v for x in (14 * 100, 70 * 100, 5 * 280, 19 * 20, 70 * 20)] == [True, False, True, False, True]

# practice
assert (best[14], best[15], best[16]) == (162, 243, 324) == (3 ** 4 * 2, 3 ** 5, 3 ** 4 * 4); has('=162', '=243', '=324')
assert [5 * 37 * 2, 25 * 9 * 4, 2 * 7 * 3 * 5 * 10, 8 * 0 * 639 * 12] == [370, 900, 2100, 0]; has('(a) 370; (b) 900; (c) 2100; (d) 0')
assert 5 * 2 * 3 == 30 and 4 ** 3 == 64 and 2 ** 4 == 4 ** 2 == 16
assert 16 * 35 == 8 * 70 == 560 and 14 * 45 == 7 * 90 == 630
assert (5 * 5, 4 * 6, 3 * 7) == (25, 24, 21)
assert len(list(product((0, 1), repeat=6))) == 64 and len(list(product((0, 1), repeat=7))) == 128
saw = {k: Fr(10, k) ** k for k in range(1, 11)}
assert max(saw, key=saw.get) == 4 and saw[4] == Fr('39.0625') and saw[5] == 32 and round(float(saw[3]), 2) == 37.04; has('39.0625', '37.04')

# Praxis
assert max((8 ** 2, 70, 3 ** 4, 2 ** 5)) == 81 and 25 * 36 == 100 * 9 == 900 and 36 * 4 == 144; has('answer="9"')
print('break-it-to-make-it: math ok')
