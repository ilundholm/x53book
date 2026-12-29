"""Recomputes the numbers and claims in Section 8.1 and checks that key values still appear in the source."""
import re
from itertools import permutations
from math import isqrt, prod
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch08' / 'number-necklaces.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


factors = lambda n: [d for d in range(1, n + 1) if n % d == 0]
isprime = lambda n: len(factors(n)) == 2


def pf(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p); n //= p
        p += 1
    return out


words = lambda xs: ', '.join(map(str, xs[:-1])) + f' and {xs[-1]}'

# play
has(words([p for p in range(5, 31) if isprime(p)])); assert prod((3, 2, 5)) == 30
assert len(set(permutations(pf(12)))) == 3 and pf(12) == [2, 2, 3] and len(set(permutations(pf(30)))) == 6
assert factors(12) == [1, 2, 3, 4, 6, 12]; has('1, 2, 3, 4, 6 and 12')
assert factors(17) == [1, 17] and factors(1) == [1]

# workshop: products of 2, 3, 5, 7 up to 30
made = {1}
for _ in range(6):
    made |= {m * p for m in made for p in (2, 3, 5, 7) if m * p <= 100}
missing = [n for n in range(1, 31) if n not in made]
assert missing == [11, 13, 17, 19, 22, 23, 26, 29]; has(words(missing))
sols = [(a, b, c, d) for a in range(7) for b in range(5) for c in range(3) for d in range(3) if 2**a * 3**b * 5**c * 7**d == 60]
assert sols == [(2, 1, 1, 0)] and pf(60) == [2, 2, 3, 5] and 6 * 10 == 2 * 30 == 60 and 3 * 10 == 30

# square-root theorem, example, sieve
for n in range(2, 3000):
    small = any(n % p == 0 for p in range(2, isqrt(n) + 1) if all(p % q for q in range(2, p)))
    assert small == (len(factors(n)) > 2)
assert [97 % p for p in (2, 3, 5, 7)] == [1, 1, 2, 6] and isprime(97) and 91 == 7 * 13 and all(91 % p for p in (2, 3, 5))
crossed, first = {1}, {}
for p in (2, 3, 5, 7):
    new = [m for m in range(2 * p, 61, p) if m not in crossed]
    first[p] = new[0]; crossed |= set(new)
assert first == {2: 4, 3: 9, 5: 25, 7: 49}
left = [n for n in range(1, 61) if n not in crossed]
assert left == [n for n in range(1, 61) if isprime(n)] and len(left) == 17; has('17 primes')
assert {(n - 1) % 6 + 1 for n in left if n > 3} == {1, 5} and 11 * 11 == 121 > 60 and not isprime(25)

# lens
odds = list(range(1, 16, 2)); has('<c>' + ', '.join(map(str, odds)) + '</c>')
assert sum(isprime(n) for n in odds) == 5 and [n for n in odds if not isprime(n)] == [1, 9, 15]
assert pf(36) == [2, 2, 3, 3] and 51 == 3 * 17 and all(m % 8 == 0 for m in (8, 16, 24, 32))
assert all((any(n % p == 0 for p in (2, 3, 5, 7) if p < n)) == (not isprime(n)) for n in range(2, 121))

# check yourself
assert 7 * 3 * 2 == 42 and 7 + 3 + 2 == 12 and 7 * 3 == 21 and 7 + 6 == 13; has('answer="42"')
assert [n for n in (1, 2, 39, 41, 57, 59) if isprime(n)] == [2, 41, 59]
assert all(n % 3 == 0 for n in range(6, 600, 6)) and 9 % 3 == 0 and 9 % 6
assert [2**2 * 3**2, 2**4 * 3, 2 * 3**3, 2**3 * 3**2] == [36, 48, 54, 72]
assert max(p for p in range(2, 211) if isprime(p) and p * p <= 211) == 13 and 17 * 17 == 289 and isprime(211); has('answer="13"')
assert max(p for p in range(2, 106) if isprime(p)) == 103 and 14 < 211**.5 < 15

# practice
has(', '.join(map(str, factors(40)))); has(', '.join(str(40 * k) for k in range(1, 6)))
assert set(factors(42)) >= {2, 6, 7, 21, 3, 14}
assert len(set(permutations(pf(18)))) == 3 and pf(84) == [2, 2, 3, 7] and 7 * 12 == 4 * 21 == 84
assert 143 == 11 * 13 and isprime(149) and [149 % p for p in (2, 3, 5, 7, 11)] == [1, 2, 4, 2, 6]
assert [d for d in (6, 8, 9, 14, 28) if 84 % d == 0] == [6, 14, 28]
rect = lambda n: [(a, n // a) for a in factors(n) if a * a <= n]
assert rect(24) == [(1, 24), (2, 12), (3, 8), (4, 6)] and rect(25) == [(1, 25), (5, 5)] and rect(23) == [(1, 23)]
assert 2 * 3 * 5 * 7 + 1 == 211 and all(211 % p == 1 for p in (2, 3, 5, 7))
assert 2 * 3 * 5 * 7 * 11 * 13 + 1 == 30031 == 59 * 509 and isprime(59) and isprime(509); has('30,031')

# Praxis
assert [(2 * 5 * 9), 30, 9 * 10, 2 * 9 * 5] == [90, 30, 90, 90] and pf(90) == [2, 3, 3, 5]
assert [n for n in (2, 21, 23, 24) if n % 2 and n > 1 and not isprime(n)] == [21]
assert [n for n in (3, 9, 18, 72) if n % 6 == 0 and 36 % n == 0] == [18]
between = [n for n in range(21, 40) if isprime(n)]
assert between == [23, 29, 31, 37] and len(range(21, 40, 2)) == 10; has('23, 29, 31 and 37')
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('number-necklaces: math ok')
