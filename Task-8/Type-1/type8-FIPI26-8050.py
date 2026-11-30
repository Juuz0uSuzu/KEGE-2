from itertools import product

alph = sorted('АПРЕЛЬ')
ans = []

for pos, val in enumerate(product(alph, repeat=6), start=1):
    val = ''.join(val)
    if val[0] not in 'АЛ' and val.count('П') >= 2 :
        if pos % 2 !=0:
            ans.append(pos)
print(min(ans))