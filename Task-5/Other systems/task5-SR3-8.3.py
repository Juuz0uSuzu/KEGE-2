from string import printable

def convert(num, sys):
    res = ''
    while num:
        res += printable[num % sys]
        num //= sys
    return res[::-1] if res else '0'

ans = []
for N in range(1, 10_000):
    R = convert(N, 9)
    if R[0] == '7':
        R = '34' + R.replace('6', '*').replace('3', '6').replace('*', '3')
    else:
        R = '3' + R[1:] + '45'
    R = int(R, 9)
    if R < 2876:
        ans.append((R, N))
print(max(ans))
