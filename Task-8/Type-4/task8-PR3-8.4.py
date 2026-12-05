from itertools import permutations

ans = 0
for val in set(permutations('ЗАПИСЬ')):
    val = ''.join(val)
    val = val.replace('А', '*').replace('И', '*')
    if val[0] != 'Ь' and '*Ь' not in val:
        ans += 1
print(ans)