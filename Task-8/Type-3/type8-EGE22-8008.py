from string import printable as alph
from itertools import product, repeat

ans = 0
for val in product(alph[:7], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val[0] in '246' and val[-1] not in '021' and val.count('4') <=1:
        ans+=1
print(ans)