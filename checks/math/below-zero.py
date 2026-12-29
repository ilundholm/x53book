"""Recomputes the numbers and claims in Section 2.4."""
import re
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = (ROOT / 'source' / 'ch02' / 'below-zero.ptx').read_text(encoding='utf-8')
T = re.sub(r'(<block[^>]*>\s*(?:<p>)?\s*<m>)\{([^<]+)\}(</m>)', r'\1\2\3', T)       # the braces only keep a block on one line
W = (ROOT / 'assets' / 'widgets' / 'below-zero.html').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


# puzzles, solved independently from the list in the widget
levels = re.findall(r"^  \[(\d), (\d), (-?\d+|null), '([a-z ]+)'", W, re.M)
assert [(int(a), int(b), g) for a, b, g, _ in levels] == [(0, 5, '3'), (3, 0, '-2'), (0, 6, '-2'), (3, 0, '7'), (0, 2, '-6'), (0, 0, '5'), (0, 0, 'null')]
STEP = {'ap': (1, 0), 'an': (0, 1), 'tp': (-1, 0), 'tn': (0, -1), 'pair': (1, 1), 'un': (-1, -1)}
for a, b, g, moves in levels[:6]:
    q, seen = deque([(int(a), int(b), ())]), set()
    while q:
        p, n, path = q.popleft()
        if p - n == int(g):
            break
        if (p, n) in seen:
            continue
        seen.add((p, n))
        q.extend((p + STEP[m][0], n + STEP[m][1], path + (m,)) for m in moves.split() if min(p + STEP[m][0], n + STEP[m][1]) >= 0)
    else:
        raise AssertionError('no solution')
    if (a, g) == ('3', '7'):
        assert path.count('pair') == 4 and path.count('tn') == 4 and len(path) == 8


def chips(p, n, tp=0, tn=0):                # take away chips after bringing in as few zero pairs as needed
    z = max(0, tp - p, tn - n)
    p, n = p + z - tp, n + z - tn
    assert min(p, n) >= 0
    return p - n


assert -12 + 20 == 8 and chips(3, 0, tn=4) == 7 and chips(0, 0, tn=5) == 5 and chips(0, 2, tp=4) == -6 and chips(0, 2, tn=6) == 4 == -2 - (-6)
assert all(chips(a, 0, tn=b) == a - -b == a + b for a in range(12) for b in range(12))
assert -5 > -12 and abs(-5) < abs(-12) and 9 + -14 == -5 and -9 + -14 == -23
assert 300 - 60 - 4 == 236 and 0 - 6 == -6 and 3 - 7 == -4
pairs = [(9, 4), (9, -4), (-9, 4), (-9, -4)]
walk = lambda a, b: len(range(min(a, b), max(a, b)))
assert [walk(a, b) for a, b in pairs] == [5, 13, 13, 5] == [abs(a - b) for a, b in pairs]; has('5, 13, 13 and 5')
assert 14505 + 282 == 14787; has('14{,}505-(-282)=14{,}787')

# lens
assert sorted([-2, -6, -9, 0, 4]) == [-9, -6, -2, 0, 4] and -6 + -2 == -8 and -6 - (-2) == -4

# check yourself
assert -15 + 9 == -6 and 6 - (-9) == 15; has('answer="-6"', 'answer="15"')
order = [eval(re.sub(r'\|\{(.*)\}\|', r'abs(\1)', x)) for x in re.findall(r'<block order="\d"><p><m>(.*?)</m>', T)]
assert order == sorted(order) == [-14, -9, 0, 5, 8]
assert len({-8 + 5, -8 - 5, -8 + -5 + -5}) == 3 and -8 - (-5) == -8 + 5

# practice
assert [-7 + 12, -7 + -12, 7 - 12, -7 - 12, -7 - -12, 7 - -12] == [5, -19, -5, -19, 5, 19]
assert 2 - 7 == -5 and 2 - 4 == -2 == -5 - (-3)
assert (5 - -7, -11 - 5, -11 - -7) == (12, -16, -4) and 12 + -16 == -4
assert 6 - 9 - 4 + 3 == -4 and 6 - 4 + 3 == 5 == -4 - (-9)
assert len(range(-2, 3 + 1)) == 6 and walk(-2, 3) == 5
assert [x for x in range(-50, 50) if abs(x - (-4)) == 9] == [-13, 5]
years = [y for y in range(-63, 15) if y != 0]                       # 63 BC, ..., 1 BC, AD 1, ..., AD 14
assert 14 - (-63) == 77 and len(years) - 1 == 76                    # birthdays in September, not counting the birth itself
assert len([y for y in years if y > -63 and y < 14]) == 75          # the last one he reached was in AD 13
assert len([y for y in (-2, -1, 1, 2)]) - 1 == 3

# praxis
assert -7 - (-12) == 5 and -7 - 12 == -19 and -3 + 5 == 2 and -3 - 5 == -8 and 5 - -3 == 8
assert 25 - (-18) == 43 and 25 + -18 == 7 == abs(25) - abs(-18) and -18 - 25 == -43
print('below-zero: math ok')
