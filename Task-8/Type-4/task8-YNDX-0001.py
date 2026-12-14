from itertools import permutations
ans = 0
for val in set(permutations('АРТЕМ')):
    val = ''.join(val)
    val = val.replace('А', '!').replace('Е', '!').replace('Р', '*') \
        .replace('Т', '*').replace('М', '*')
    if '!***!' not in val:
        ans += 1
print(ans)