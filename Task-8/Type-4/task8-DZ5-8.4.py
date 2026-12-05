from itertools import permutations

alph = 'СОРТИРОВКА'
ans = 0
for val in set(permutations(alph)):
    val = ''.join(val)
    val = val.replace('С', '*').replace('Р', '*').replace('Т', '*') \
        .replace('В', '*').replace('К', '*')
    val = val.replace('О', '!').replace('А', '!').replace('И', '!')
    if '!!!' not in val and '***' not in val:
        ans += 1
print(ans)
