from string import printable as alph
from itertools import product, repeat

ans = 0
for val in product(alph[:15], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('8') == 1 and \
            sum(val.count(i) for i in alph[10:15]) >=2:
        ans+=1
print(ans)