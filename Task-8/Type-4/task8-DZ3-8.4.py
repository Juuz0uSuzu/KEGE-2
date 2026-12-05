from itertools import permutations

ans = 0
alph = 'ПАРИЖАНКА'
for val in set(permutations(alph)):
    val = ''.join(val)
    val = val.replace('А', '*').replace('И', '*')
    if val.count('**') == 1 and '***' not in val:
        ans += 1
print(ans)