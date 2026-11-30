from string import printable as alph
from itertools import product

ans = 0
for val in product(alph[:7], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('0') == 1 and val.count('1') <= 2:
        ans += 1
print(ans)