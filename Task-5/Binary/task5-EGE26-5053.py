ans = []
for N in range(1, 10_000):
    R = f'{N:b}'
    if int(R) % 2 == 0:
        R = '10' + R
    else:
        R = '1' + R + '01'
    R = int(R, 2)
    if R >= 190:
        ans.append(N)
print(min(ans))
