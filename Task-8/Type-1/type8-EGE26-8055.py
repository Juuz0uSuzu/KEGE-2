from itertools import product

alph = sorted('СОЛНЦЕ')
ans = []

for pos, val in enumerate(product(alph, repeat=6), start=1):
    val = ''.join(val)
    if val[0] not in 'ЦН' and val.count('Ц') == val.count('Н') == 1:
        if pos % 2 !=0:
            ans.append(pos)
print(max(ans))