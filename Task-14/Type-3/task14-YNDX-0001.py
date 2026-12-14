ans = []
for x in range(1, 1951):
    num = 72070 + 7400 - x
    cnt = 0
    while num:
        if num % 9 == 0:
            cnt +=1
        num //= 9
    ans.append([cnt, x])
print(max(ans))