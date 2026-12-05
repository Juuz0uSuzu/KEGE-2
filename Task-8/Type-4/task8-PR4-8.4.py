from itertools import permutations

ans = 0
for val in set(permutations('ПРОБНИК')):
    val = ''.join(val)
    val = val.replace('О', '*').replace('И', '*')
    if val[0] != '*' and val[-1] != '*' and '**' not in val:
        ans += 1
print(ans)