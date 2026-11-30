from string import printable as alph
from itertools import product

ans = 0
for val in product(alph[:8], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val[0] not in alph[1:8:2] and val[-1] not in '26' and val.count('7') <= 2:
        ans+=1
print(ans)