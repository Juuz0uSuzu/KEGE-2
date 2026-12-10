from itertools import product

alph = sorted('ПЛАНЕР')
ans = []

for pos, val in enumerate(product(alph, repeat=6), start=1):
    val = ''.join(val)
    if pos % 2 !=0:
        if val.count('П') == 0 and val.count('Р') == 0 and val.count('А') == 2 and val.count('Н') == 1:
            ans.append(pos)
print(max(ans))