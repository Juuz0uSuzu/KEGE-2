from itertools import permutations

ans = 0
for val in set(permutations('ХОЧУ СОТКУ')):
    val = ''.join(val)
    if val[0] !='У' and ' У' not in val and val[0] != ' ' and val[-1] != ' ':
        ans += 1
print(ans-1)