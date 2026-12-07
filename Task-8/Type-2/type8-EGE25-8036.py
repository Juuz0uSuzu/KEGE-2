from itertools import product

ans = 0
alph = 'ДГИАШЭ'
for val in product(alph, repeat=5):
    val = ''.join(val)
    if val[0] not in 'ИАЭ' and val[-1] not in 'ДГШ':
        ans += 1
print(ans)