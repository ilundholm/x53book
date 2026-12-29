"""Recomputes the numbers and claims in Goal Rush."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch11' / 'goal-rush.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def stories(a, b):
    return [''.join(s) for s in product('FH', repeat=a + b) if s.count('F') == a]


S = stories(3, 2)
assert len(S) == 10 and len(stories(4, 2)) == 15 and len(stories(4, 1)) == 5; has('HFFHF', 'answer="5"')
assert 'HFFHF' in S and len(stories(2, 3)) == 10 and 'FFHFH'.translate(str.maketrans('FH', 'HF')) == 'HHFHF'
by = [sum(s.index('H') == k for s in S) for k in range(4)]
assert by == [4, 3, 2, 1]
assert all(len(stories(a, b)) == len(stories(a - 1, b)) + len(stories(a, b - 1)) for a in range(1, 6) for b in range(1, 6))
assert (len(stories(2, 2)), len(stories(3, 1))) == (6, 4)
assert 2**5 == 32 and F(10, 32) == F(5, 16) and round(100 * 10 / 32) == 31 and len(stories(5, 0)) == 1
rows = [[len(stories(n - k, k)) for k in range(n + 1)] for n in range(7)]
assert rows[5] == [1, 5, 10, 10, 5, 1] and [sum(r) for r in rows[:6]] == [1, 2, 4, 8, 16, 32]
assert rows[6] == [1, 6, 15, 20, 15, 6, 1]; has('1, 6, 15, 20, 15, 6, 1')

D = [a + b for a, b in product(range(1, 7), repeat=2)]
pr = lambda f: F(sum(map(f, D)), 36)
assert max(set(D), key=D.count) == 7 and pr(lambda s: s == 7) == F(1, 6) and D.count(3) == 2 and D.count(2) == 1

# playlist
fav = {0, 1}
w, wo = list(product(range(5), repeat=2)), list(permutations(range(5), 2))
assert (len(w), sum(set(x) <= fav for x in w), len(wo), sum(set(x) <= fav for x in wo)) == (25, 4, 20, 2)

# lens
assert set(map(''.join, permutations('ABC'))) - {'ABC', 'BAC', 'CBA', 'ACB', 'BCA'} == {'CAB'} and 4 * 3 == 12

# check yourself
assert 3 * 5 * 2 == 30 and len(stories(4, 3)) == 35 == 15 + 20 and len(stories(3, 3)) == 20; has('answer="35"')
assert [pr(f) for f in (lambda s: s == 7, lambda s: s == 12, lambda s: s == 11, lambda s: s == 5, lambda s: s % 2 == 0)] == [F(1, 6), F(1, 36), F(1, 18), F(1, 9), F(1, 2)]
assert len(list(permutations('abcd', 2))) == 12 and len(list(combinations('abcd', 2))) == 6

# practice
assert sorted(stories(2, 2)) == ['FFHH', 'FHFH', 'FHHF', 'HFFH', 'HFHF', 'HHFF'] and F(6, 16) == F(3, 8)
assert F(sum(c == 'H' and n % 2 for c, n in product('HT', (1, 2, 3))), 6) == F(1, 3)
assert pr(lambda s: s >= 10) == F(1, 6) and sum(a == b for a, b in product(range(6), repeat=2)) == 6 and 1 - F(1, 6) == F(5, 6)
codes = sum(len(set(f'{n:04d}')) == 4 for n in range(10000))
assert codes == 5040 and 10000 - codes == 4960
assert [F(len(stories(k, k)), 4**k) for k in (1, 2, 3)] == [F(1, 2), F(3, 8), F(5, 16)] and round(100 * 5 / 16) == 31
tie = [F(len(stories(k, k)), 4**k) for k in range(1, 7)]
assert all(a > b for a, b in zip(tie, tie[1:])) and all(len(stories(k, k)) > len(stories(j, 2*k - j)) for k in range(1, 6) for j in range(2*k + 1) if j != k)
has('the less likely a tie', 'So Pat is right')
cards = list(permutations(range(1, 7), 2))
assert F(sum(a + b == 7 for a, b in cards), len(cards)) == F(1, 5) and len(cards) == 30
assert len(list(combinations(range(5), 2))) == 10
lead = lambda s: [s[:k].count('F') - s[:k].count('H') for k in range(1, 6)]
assert sum(min(lead(s)) >= 0 for s in S) == 5 and [s for s in S if min(lead(s)) >= 1] == ['FFFHH', 'FFHFH']

# Praxis
assert pr(lambda s: s == 4) == F(1, 12) and F(3, 9) == F(1, 3)
assert F(sum(s.count('H') == 2 for s in product('HT', repeat=3)), 8) == F(3, 8) and F(4, 8) == F(1, 2) and len(list(product('RBG', repeat=2))) == 9

# the tree, the hat and the tilted grid
assert [len(list(product('FH', repeat=k))) for k in (3, 4, 5)] == [8, 16, 32]; has('<m>2\\times2\\times2\\times2=16</m>', 'Exactly 10 of those 32')
assert len(list(product(range(5), repeat=2))) == 25 and len(list(permutations(range(5), 2))) == 20; has('<m>5\\times5=25</m> ways', '<m>5\\times4=20</m>')
assert F(4, 25) == F(16, 100) and F(2, 20) == F(10, 100); has('=16\\%', '=10\\%')
assert all(r == r[::-1] for r in rows) and len(set(D)) == 11 and len(D) == 36
print('goal-rush: math ok')
