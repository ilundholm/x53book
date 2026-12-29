"""Recomputes the numbers and claims in Section 2.2."""
from collections import deque
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = (ROOT / 'source' / 'ch02' / 'number-talk.ptx').read_text(encoding='utf-8')
W = (ROOT / 'assets' / 'widgets' / 'number-talk.html').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


# golf: breadth-first search for the fewest jumps, with room to stray
d, q = {0: 0}, deque([0])
while q:
    v = q.popleft()
    for j in (1, 10, 100):
        for w in (v + j, v - j):
            if abs(w) <= 1500 and w not in d:
                d[w] = d[v] + 1
                q.append(w)
assert "[['+', 47, 38], ['+', 36, 29], ['-', 63, 28], ['-', 402, 398], ['+', 85, 197], ['-', 500, 198, 1]]" in W
plain = lambda n: sum(map(int, str(n)))                   # never overshooting
assert d[38] == 6 and plain(38) == 11 and d[47] == 5 + 3 == 8; has('Par would be 8')
assert (d[28], d[63 - 28]) == (5, 8) and (d[398], d[4]) == (6, 4); has('5 jumps, against 8', '4 jumps, against 6')
assert all(d[n] < plain(n) for n in (38, 29, 28, 197, 198)) and d[4] == plain(4)
assert d[402 - 5] > d[5]                                  # the gap is slower for 402 - 5
big = max(d[n] for n in range(1, 100))
assert big == 10 and [n for n in range(1, 100) if d[n] == 10] == [55] and d[45] == d[65] == 9 and d[50] == d[60] == 5
assert all(min(n % 10, 10 - n % 10) <= 5 for n in range(100)) and all(d[10 * t] <= 5 for t in range(11))

# the four friends
assert 47 + 38 == 38 + 47 == 47 + 3 + 35 == 50 + 35 == 47 + 40 - 2 == 77 + 8 == 40 + 30 + 7 + 8 == 85
assert 8 + 5 == 10 + 3 == 13
R = range(-6, 7)
assert all((a + k) - (b + k) == a - b for a in R for b in R for k in R)
assert [56 + 27 == 60 + 23, 56 + 27 == 60 + 31, 83 - 47 == 86 - 50, 83 - 47 == 80 - 50, 83 - 47 == 80 - 44] == [True, False, True, False, True]; has('A, C and E')
assert 60 - 56 == 27 - 23 == 4 and 86 - 83 == 50 - 47 == 3
assert 63 - 28 == 65 - 30 == 35 and (12 - 5) - 3 == 4 and 12 - (5 - 3) == 10
assert F('3.98') + F('2.47') == F('4.00') + F('2.45') == F('6.45') and F('2.47') + 4 == F('6.47')
assert 20 - F('13.65') == F('6.35')

# lens
assert 52 - 29 == 23 == 52 - 30 + 1 == 1 + 20 + 2 and 51 - 30 == 21 == 23 - 2 and 52 + 29 == 51 + 30 and 7 - 4 != 6 - 5

# check yourself
assert 68 + 27 == 68 + 2 + 25 == 60 + 20 + 8 + 7 == 68 + 30 - 3 == 27 + 68
assert 91 - 57 == 94 - 60 == 34; has('answer="60"')
assert (74 - 38, 76 - 36) == (36, 40) and 76 - 40 == 36
assert 58 + 36 == 58 + 2 + 34 == 60 + 34 == 94
assert 10 - F('6.35') == F('3.65') and F('6.35') + F('4.35') == F('10.70'); has('answer="3.65"')

# practice
assert 76 + 19 == 76 + 20 - 1 == 75 + 20 == 95 and 84 - 37 == 87 - 40 == 3 + 40 + 4 == 47
assert 300 - 196 == 304 - 200 == 4 + 100 == 104 and F('5.99') + F('3.50') == 6 + F('3.49') == F('9.49')
assert 227 - 156 == 4 + 40 + 27 == 71 and 156 + 4 == 160 and 160 + 40 == 200
assert F('2.99') + F('4.49') + F('1.51') == F('8.99') and F('4.49') + F('1.51') == 6
assert [81 - 4, 81 - 77, 500 - 20, 500 - 488] == [77, 4, 480, 12]
assert 1000 - 647 == 999 - 646 == 353 == 3 + 50 + 300
assert 46 + 38 == 50 + 34 == 84
assert (20 - 8) - 3 == 9 and 20 - (8 - 3) == 15
assert all((a - (b - c)) - ((a - b) - c) == 2 * c for a in R for b in R for c in R)

# praxis
assert 83 - 29 == 54 and 52 + 29 == 81
assert 624 - 397 == 227 == 627 - 400 and 227 not in (621 - 400, 624 - 400 - 3, 600 - 373 + 24) and 621 - 400 == 227 - 6 and 600 - 373 == 227
assert F('6.02') - F('4.98') == F('1.04') and F('6.04') - 5 == F('1.04'); has('answer="1.04"')
print('number-talk: math ok')
