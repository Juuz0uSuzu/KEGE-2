with open(r'..\files\24-391.txt') as file:
    data = file.readline().strip().split('ABC')

ans = 10**10
for i in range(1, len(data) - 108 - 1):
    line = 'ABC' + 'ABC'.join(data[i:i + 109]) + 'ABC'
    ans = min(ans, len(line))
print(ans)