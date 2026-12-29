"""Recomputes the numbers and claims in Section 8.2 and checks that key values still appear in the source."""
import re
from itertools import combinations, product
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch08' / 'odd-friends.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


isprime = lambda n: n > 1 and all(n % d for d in range(2, n))


def odd_people(n, edges):
    d = [0] * n
    for a, b in edges:
        d[a] += 1; d[b] += 1
    return sum(x % 2 for x in d), d


# every chat of up to 6 people: which totals happen?
for n in range(2, 7):
    E = list(combinations(range(n), 2))
    got = {odd_people(n, [e for i, e in enumerate(E) if m >> i & 1])[0] for m in range(2 ** len(E))}
    assert got == set(range(0, n + 1, 2)), (n, got)
assert odd_people(6, [(0, 1), (2, 3), (4, 5)])[0] == 6 and odd_people(6, combinations(range(6), 2)) == (6, [5] * 6)
assert 2 ** (9 * 8 // 2) == 68719476736; has('68{,}719{,}476{,}736')

# sums and products of evens and odds
R = range(0, 40)
for a, b in product(R, R):
    assert ((a + b) % 2 == 0) == (a % 2 == b % 2) and ((a * b) % 2 == 1) == (a % 2 == b % 2 == 1)
    assert (2 * a + 1) + (2 * b + 1) == 2 * (a + b + 1) and 2 * a + 2 * b + 1 == 2 * (a + b) + 1
s = [31, 48, 75, 12, 97]
assert sum(s) == 263 and sum(x % 2 for x in s) == 3; has('263')
f = lambda n: n * n + n + 11
vals = [f(n) for n in range(1, 10)]
assert vals == [13, 17, 23, 31, 41, 53, 67, 83, 101] and all(map(isprime, vals)); has('13, 17, 23, 31, 41, 53, 67, 83 and 101')
assert f(10) == 121 == 11 * 11 and f(11) == 143 == 11 * 13

# check yourself
assert 7 % 2 == 1 and 26 // 2 == 13; has('answer="13"')
assert all(n * (n + 1) % 2 == 0 for n in R) and {(3 * n + 3) % 2 for n in R} == {0, 1} and 2 + 3 + 4 == 9
claims = {2: lambda n: isprime(n) and n % 2 == 0, 6: lambda n: n % 3 == 0 and n % 2 == 0, 7: lambda n: n % 2 == 1 and n % 3, 33: lambda n: n % 10 == 3 and not isprime(n)}
for k, breaks in claims.items():
    assert [n for n in claims if breaks(n)] == [k]       # each number breaks exactly its own claim

# practice
assert [(347 + 589) % 2, 64 * 77 % 2, (35 * 91 + 2) % 2, sum(range(1, 14, 2)) % 2] == [0, 0, 1, 1] and len(range(1, 14, 2)) == 7
N = ['Jo', 'Kai', 'Lena', 'Mo', 'Nia', 'Omar']
E = [e.split() for e in ('Jo Kai', 'Jo Lena', 'Jo Mo', 'Kai Lena', 'Lena Nia', 'Lena Omar', 'Mo Nia')]
figs = (Path(__file__).resolve().parents[2] / 'assets' / 'img' / 'figs_ch08a.py').read_text(encoding='utf-8')
assert all(f"'{' '.join(e)}'" in figs for e in E)
k, d = odd_people(6, [(N.index(a), N.index(b)) for a, b in E])
assert k == 2 and sum(d) == 14 == 2 * len(E); has(', '.join(f'{a} {b}' for a, b in zip(N, d)))
assert odd_people(6, [(0, 1), (2, 3)])[0] == 4
assert 9 * 5 == 45 and 9 * 4 // 2 == 18 and 10 * 5 // 2 == 25
assert all(2 * (2 * k + 1) % 4 == 2 for k in R) and 73586 % 2 == 0
reach = {0}
for _ in range(5):                                      # stage lights: numbers of lights on that can be reached from 0 with 12 lights
    reach |= {x + c for x in reach for c in (-2, 0, 2) if 0 <= x + c <= 12}
assert 5 not in reach
ties = lambda w: any(sum(s * k for s, k in zip(sg, w)) == 0 for sg in product((1, -1), repeat=len(w)))
assert [n for n in range(1, 17) if ties(range(1, n + 1))] == [3, 4, 7, 8, 11, 12, 15, 16]      # Tie Game, Chapter 2
assert sum(k % 2 for k in range(1, 102)) == 51 and sum(range(1, 102)) % 2 == 1; has('51 of the numbers from 1 to 101 are odd')
assert [n for n in range(1, 17) if ties(range(1, 2 * n, 2))] == [4, 6, 8, 10, 12, 14, 16]      # rounds worth 1, 3, 5, ...
assert 1 + 7 == 3 + 5 and 7 + 11 == 1 + 3 + 5 + 9 == 18; has('<m>1+7=3+5</m>', '<m>7+11=1+3+5+9</m>')
assert all(a - (a + 2) - (a + 4) + (a + 6) == 0 for a in range(1, 99, 2))

# Praxis
opts = [lambda n: n + 2, lambda n: 2 * n + 1, lambda n: 3 * n + 1, lambda n: n * n]
assert [all(g(n) % 2 == 0 for n in range(1, 99, 2)) for g in opts] == [False, False, True, False]
assert [isprime(a) and isprime(b) and (a + b) % 2 == 1 for a, b in ((2, 7), (2, 9), (3, 5), (2, 2))] == [True, False, False, False]
assert {sum(x % 2 for x in t) for t in product(range(1, 7), repeat=3) if t[0] * t[1] * t[2] % 2} == {3}
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('odd-friends: math ok')
