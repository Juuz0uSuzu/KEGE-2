from string import printable as alph
from itertools import product, repeat

ans = 0
for val in product(alph[:9], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('5') == 1 and val[0] != val[1] != val[2] != val[3] != val[4]:
        ans+=1
print(ans)