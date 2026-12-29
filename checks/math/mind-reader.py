"""Recomputes the numbers and claims in the drafted sections, and checks each one still appears in the source."""
import re
from itertools import combinations, permutations
from pathlib import Path

SRC = Path(__file__).resolve().parents[2] / 'source'
T = (SRC / 'ch01' / 'mind-reader.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def ds(n):
    return sum(map(int, str(n)))


# the theorems, checked by brute force
for n in range(1000, 10000, 13):
    assert all((n - int(''.join(p))) % 9 == 0 for p in permutations(str(n)))
assert all((n % 9 == 0) == (ds(n) % 9 == 0) and (n - ds(n)) % 9 == 0 for n in range(100000))
assert {10**b - 10**a for a, b in combinations(range(4), 2)} == {9, 90, 99, 900, 990, 999}
assert sorted(4**b - 4**a for a, b in combinations(range(4), 2)) == [3, 12, 15, 48, 60, 63]; has('3, 12, 15, 48, 60 and 63')

# play and text
assert 18 - (3 + 5 + 4) == 6 and 2 + 3 + 4 == 9
assert 6000 == 100 * 60 and str(6262)[0] == str(6262)[2] == '6'
ch = [5000 - 5, 200 - 2000, 30 - 300, 8 - 80]
assert ch == [4995, -1800, -270, -72] and sum(ch) == 5238 - 2385 == 2853 and all(c % 9 == 0 for c in ch) and 5 * 999 == 4995
has('<cell>4995</cell>', '\u22121800', '\u2212270', '\u221272', '<cell>2853</cell>')
assert ds(243) == 9 and 243 % 9 == 0 and ds(245) == 11 and 245 % 9 == 2


def base(n, b):
    s = ''
    while n:
        s, n = str(n % b) + s, n // b
    return s or '0'


assert [base(n, 4) for n in (27, 28, 32, 64, 63)] == ['123', '130', '200', '1000', '333']
assert int('321', 4) == 57 and 57 - 27 == 30 and base(30, 4) == '132' and ds('132') == 6

# teacher's lens, check yourself, practice, Praxis
assert 2 < 52 / 25 < 2.1
assert 3 * 100 + 14 * 10 + 2 == 442; has('answer="442"')
assert str(58581)[0] == str(58581)[2] == '5' and 50000 == 100 * 500
assert 18 - (8 + 2 + 4) == 4; has('answer="4"')
assert [n % 9 == 0 for n in (1089, 2718, 3415, 4536)] == [True, True, False, True] and ds(3415) == 13
assert (4 * 1000 + 7 * 10, 4 * 1000 + 7 * 100, 4 * 1000 + 7, 4 * 10000 + 7 * 100) == (4070, 4700, 4007, 40700)
assert 5 * 10000 + 2 * 1000 + 8 * 100 + 6 == 52806 == 5280 * 10 + 6
assert 34500 // 100 == 345 and str(34500)[-3] == '5'
nums = sorted(int(''.join(p)) for p in permutations('0258') if p[0] != '0')
assert (nums[-1], nums[0]) == (8520, 2058) and 8520 - 2058 == 6462 and ds(6462) == 18
assert [d for d in range(1, 10) if d * (1000 - 10) == 5940] == [6]
assert 2 * 64 + 0 * 8 + 5 == 133 == int('205', 8)
for k in (2, 3, 4, 5, 6):
    assert all((n + int(str(n)[::-1])) % 11 == 0 for n in range(10**(k - 1), 10**k, 1 if k < 5 else 7)) == (k % 2 == 0)
assert 1001 == 11 * 91 and 110 == 11 * 10 and (100 + 1) % 11
assert 40000 + 300 + 7 == 40307
assert [200 + 30, 230, 100 + 130, 200 + 300] == [230, 230, 230, 500]

# every multiple-choice question has exactly one right answer, and every choice talks back
for ex in re.findall(r'<exercise .*?</exercise>', T, re.S):
    if '<choices' in ex:
        assert ex.count('correct="yes"') == 1, ex[:90]
        assert ex.count('<choice') - 1 == ex.count('<feedback>'), ex[:90]
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('mind-reader: math ok')
