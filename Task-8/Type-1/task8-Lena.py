from itertools import product

ans = 0
for val in product('МОЛЬ', repeat=5):
    val = ''.join(val)
    if val[0] != 'Ь' and 'ОЬ' not in val and 'ЬЬ' not in val:
        ans += 1
print(ans)