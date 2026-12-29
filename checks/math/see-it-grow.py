"""Recomputes the numbers and claims in Section 9.1."""
import re
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch09' / 'see-it-grow.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def arch(n):                    # count cells of the picture itself
    return sum(r == 0 or c in (0, n + 1) for r in range(n + 1) for c in range(n + 2))


def comb(n):
    return sum(r == 2 or c % 2 == 0 for r in range(3) for c in range(2 * n + 1))


def bite(n):
    return sum(not (r == 0 and c == n) for r in range(n + 1) for c in range(n + 1))


N = range(1, 60)
assert [arch(n) for n in (1, 2, 3, 4, 10, 25, 100)] == [5, 8, 11, 14, 32, 77, 302]
has('5, 8 and 11 blocks', '32 blocks at size 10 and 302 at size 100', 'answer="77"')
for n in N:
    assert arch(n) == 3*n + 2 == 2*(n+1) + n == 2*n + (n+2) == (n+1)*(n+2) - n*n == 5 + 3*(n-1)
    assert comb(n) == 4*n + 3 == 3*(n+1) + n == 2*(n+1) + (2*n+1) == 4*(n+1) - 1
    assert bite(n) == (n+1)**2 - 1 == n*n + 2*n == n*(n+1) + n == n*(n+2)
assert [n for n in N if arch(n) <= 125][-1] == 41 and arch(41) == 125
assert [bite(n) for n in range(1, 6)] == [3, 8, 15, 24, 35] and 30*30 - 1 == 29*31 == 899; has('3, 8, 15 and 24', '35 blocks', '899')
core = 'TTCS'
assert (core * 20)[49] == 'T' and 50 % 4 == 2 and 50 // 4 == 12 and (core * 20)[47] == 'S'
assert [2*n + (n-1)*(n-2)*(n-3) for n in range(1, 5)] == [2, 4, 6, 14]

# lens and check yourself
assert arch(20) == 62
assert 3*25 == 75 and arch(26) == 80 == 5 + 3*25 and 25 + 3 == 28 and 27 + 25 + 25 + 2 == 79
assert [4*n + 1 for n in range(1, 5)] == [5, 9, 13, 17]
beats = ['boom', 'boom', 'tap', 'clap', 'rest'] * 20
assert beats[:43].count('tap') == 9 and beats[:40].count('tap') == 8 and 43 % 5 == 3; has('answer="9"')
assert [comb(n) for n in (1, 2, 3, 4)] == [7, 11, 15, 19] and 7*2 == 14 != comb(2) and 4*(1+3) == 16

# practice
s = [11 + 7*i for i in range(60)]
assert s[:4] == [11, 18, 25, 32] and s[49] == 354 and all(s[n-1] == 7*n + 4 for n in N)
assert 40 + 6*15 == 130 == 40 + 6*(16-1)
assert 100 not in map(arch, range(1, 200)) and arch(66) == 200
song = ['clap', 'clap', 'snap', 'stomp'] * 30
assert song[74] == 'snap' and [i + 1 for i, b in enumerate(song) if b == 'stomp'][9] == 40 and 75 // 4 == 18
assert [arch(n) for n in (6, 7, 8, 9)] == [20, 23, 26, 29] and arch(250) == 752
assert all(n*n + 4*n == (n+2)**2 - 4 and n*n + 12*n == (n+6)**2 - 36 and 4*3*n == 12*n for n in N) and [n for n in N if n*n + 4*n == 140] == [10]

# Praxis
assert [4*n + 2 for n in range(1, 5)] == [6, 10, 14, 18] and [5*n - 1 for n in range(1, 5)] == [4, 9, 14, 19]
assert (['star', 'moon', 'moon', 'sun', 'cloud', 'cloud'] * 20)[87] == 'sun' and 88 // 6 == 14 and 88 % 6 == 4 and 85 % 6 == 1
assert [n for n in N if 5*n + 2 == 102] == [20] and 5*102 + 2 == 512; has('answer="20"')

labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('see-it-grow: math ok')
