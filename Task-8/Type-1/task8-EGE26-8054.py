from itertools import product

ans = 0
alph = sorted('ЦВЕТОК')
for num, val in enumerate(product(alph, repeat=6), start=1):
    val = ''.join(val)
    if num % 2 != 0:
        if 'В' not in val and 'Е' not in val and 'К' not in val:
            if val.count('Т') == 2 and val.count('Ц') == 1:
                ans += 1
print(ans)