from itertools import permutations

ans = 0
for val in set(permutations('ЛЕВИОСА')):
    val = ''.join(val)
    if val[0] not in 'ЕИОА' and val[3] not in 'ЛВС':
        ans += 1
print(ans)