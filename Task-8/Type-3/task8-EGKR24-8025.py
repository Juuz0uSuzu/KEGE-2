from string import printable as alph
from itertools import product

ans = 0
for val in product(alph[:7], repeat=7):
    val = ''.join(val)
    if val[0] != '0' and (val.count('0') + val.count('2') + val.count('4') + val.count('6')) == 2:
        ans += 1
print(ans)