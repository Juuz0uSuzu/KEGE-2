from itertools import permutations

graph = 'АД ДЕ ЕВ ВБ БА ДВ ГБ'.split()
matrix = '245 136 25 15 134 2'.split()

print(*range(1, 7))
for line in permutations('ЕДАВБГ'):
    if all(str(line.index(i) + 1) in \
           matrix[line.index(j)] for i, j in graph):
        print(*line)
print(8 + 12)