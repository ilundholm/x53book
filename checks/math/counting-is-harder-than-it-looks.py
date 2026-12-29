"""Recomputes the numbers and claims in Counting Is Harder Than It Looks, and checks that key values still appear in the source."""
import re
from itertools import permutations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = (ROOT / 'source' / 'ch01' / 'counting-is-harder-than-it-looks.ptx').read_text(encoding='utf-8')
W = (ROOT / 'assets' / 'widgets' / 'counting-is-harder-than-it-looks.html').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


# the made-up words: same list in the interactive and the text, and every use of them
NEW = re.findall(r"'(\w+)'", re.search(r'var NEW = \[(.*?)\]', W).group(1))
assert len(NEW) == len(set(NEW)) == 10
assert T.count(', '.join(NEW)) == 2
n = lambda w: NEW.index(w) + 1
assert n('tov') == 6 and n('nusk') + n('plim') == n('jesh') == 7 and n('gar') == 5 and n('nusk') == 3
assert n('gar') + n('nusk') == 8 == n('dorp'); has('answer="8"')
assert NEW[n('gar'):n('gar') + 3] == ['tov', 'jesh', 'dorp']; has('<em>tov</em>, <em>jesh</em>, <em>dorp</em>')
assert n('gar') - n('nusk') == 2 and NEW[4] == 'gar' and len([5, 6, 7]) == 3 and n('gar') + 2 == 7      # the two trap answers
assert n('kal') == 10

# the Any Order Theorem, by brute force: the last tag never changes, and "fix tag 1, then tag 2, ..." reaches every order by trades
for k in range(1, 7):
    for p in permutations(range(1, k + 1)):
        tags, trades = list(range(1, k + 1)), 0
        for t in range(1, k + 1):
            i, j = tags.index(t), p.index(t)
            tags[i], tags[j] = tags[j], tags[i]
            assert max(tags) == k and sorted(tags) == list(range(1, k + 1))
        assert tuple(tags) == p

# the figure of three children, six stickers each
A, B, C = [[1], [2], [], [3], [4], [5]], [[1], [2], [3, 4], [5], [6], [7]], [[1], [2], [3], [4], [5], [6]]
assert (max(sum(A, [])), max(sum(B, [])), max(sum(C, []))) == (5, 7, 6)

# lens and exercises
assert [2 * k for k in range(1, 9)][-1] == 16; has('2, 4, 6, 8, 10, 12, 14, 16')
assert [23 + k for k in range(1, 5)] == [24, 25, 26, 27]; has('answer="27"')
assert 10 * 3 + 3 == 33 and 4 * 3 + 3 * 7 == 12 + 21 == 33 and [5 * k for k in range(1, 7)][-1] == 30; has('33 chairs')
assert len(range(23, 41 + 1)) == 19 == 41 - 22 and 41 - 23 == 18; has('19 pages')
left, matches = [37], []
while left[-1] > 1:
    matches.append(left[-1] // 2); left.append(left[-1] - left[-1] // 2)
assert matches == [18, 9, 5, 2, 1, 1] and left[1:] == [19, 10, 5, 3, 2, 1] and sum(matches) == 36; has('18+9+5+2+1+1=36', '19, 10, 5, 3, 2 and then 1')
for people in range(2, 300):
    p, m = people, 0
    while p > 1:
        m += p // 2; p -= p // 2
    assert m == people - 1

# Praxis
c = [5, 10, 15, 20, 21, 22, 23]
assert c[-1] == 4 * 5 + 3 and len(c) == 7; has(', '.join(map(str, c)))
assert (15 + 16 + 14) / 3 == 15
print('counting-is-harder-than-it-looks: math ok')
