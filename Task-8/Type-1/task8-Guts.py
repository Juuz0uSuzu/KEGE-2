from itertools import product

alph = sorted('БЕРСК')
ans = []

for pos, val in enumerate(product(alph, repeat=7), start=1):
    val = ''.join(val)
    ans.append(pos)
print(max(ans))
a=3125
b=15625
c=78125
print(a+b+c)