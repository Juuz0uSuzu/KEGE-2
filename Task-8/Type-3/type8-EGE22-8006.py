from string import printable as alph
from itertools import product, repeat

ans = 0
for val in product(alph[:8], repeat=5):
    val = ''.join(val)
    if val[0] != '0' and val.count('6') == 1:
        for c in '357':
            val = val.replace(c, '1')
        if '16' not in val and '61' not in val:
                ans+=1
print(ans)