from itertools import product
from string import printable as alph

ans = 0
for val in product(alph[:2], repeat=16):
    val = ''.join(val)
    if val[0] != '0' and val.count('1') % 3 == 0:
        ans += 1

print(ans)
