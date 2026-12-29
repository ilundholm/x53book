"""Recomputes the numbers and claims in Section 2.1."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = (ROOT / 'source' / 'ch02' / 'what-is-the-story.ptx').read_text(encoding='utf-8')
W = (ROOT / 'assets' / 'widgets' / 'what-is-the-story.html').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


# the game: an independent bot, run on the texts in the widget
texts = re.findall(r"\[(\d), (\d), '([^']*)', (\d+), '", W)
assert len(texts) == 12 and len({(a, b) for a, b, _, _ in texts}) == 12
ADD, SUB = ['more', 'altogether', 'in all', 'total'], ['left', 'gave away', 'ate', 'lose', 'fewer', 'less']
score, last = 0, []
for row, col, s, ans in texts:
    s = re.sub(r'.u2019', '’', s)
    a, b = map(int, re.findall(r'\d+', s))
    assert sorted([a, b, int(ans)]) == [5, 8, 13], s
    hits = sorted((m.start(), w) for w in ADD + SUB for m in re.finditer(r'\b' + w + r'\b', s.lower()))
    word = hits[0][1] if hits else 'more'
    guess = a + b if word in ADD else abs(a - b)
    score += guess == int(ans)
    if col == '2':
        last.append(guess == int(ans))
    elif guess == int(ans):
        assert 'hair ties' in s and word == 'left'
assert score == 5 and last == [True] * 4
has('5 out of 12', 'last column', 'left home')

# twin texts: same words
one, two = 'Ben has 5 more than Ana.', 'Ana has 5 more than Ben.'
has(one, two)
assert sorted(re.findall(r'\w+', one)) == sorted(re.findall(r'\w+', two))
assert [b for b in range(50) if b == 8 + 5] == [13] and [b for b in range(50) if 8 == b + 5] == [3]; has('13 in the first and 3 in the second')
assert 4 * 3 == 12

# undoing
assert all((c - b == a) and (c - a == b) for a in range(20) for b in range(20) for c in [a + b])
assert 48200 + 13750 == 61950 and 48200 - 13750 == 34450; has('61{,}950', '34,450')
assert 15 - 6 == 9 and 15 + 6 == 21 and 7 + 4 == 11 and 14 - 6 == 8 and 8 - 6 == 2 and 14 + 6 == 20

# check yourself
assert 17 + 6 == 23
assert 36 + 17 == 53 and 36 - 17 == 19; has('answer="53"')
assert 20 - 12 == 8

# practice
assert 41 - 24 == 17 and 41 - 17 == 24 and 24 + 17 == 41
assert 6 + 9 == 15 and 75 - 29 == 46; has('75-29=46')
assert 1240 + 385 == 1625 and 1240 + 1625 == 2865
assert 45 + 28 == 73 and 9 + 14 == 23
assert 31 - 12 == 19 and 27 - 19 == 8 and 31 - 12 + 8 == 27 and 31 - 27 == 4 == 12 - 8
for n in range(1, 40):
    ordered = [(a, n - a) for a in range(n + 1)]
    same = {tuple(sorted(p)) for p in ordered}
    assert len(ordered) == n + 1 and len(same) == ((n + 1) // 2 if n % 2 else n // 2 + 1)
    if n in (13, 14):
        assert (len(ordered), len(same)) == {13: (14, 7), 14: (15, 8)}[n]

# praxis
assert 24 - 9 == 15 and 24 + 9 == 33
assert 118 + 64 == 182 and 118 - 64 == 54; has('answer="182"')
assert 45 - 18 == 27
print('what-is-the-story: math ok')
