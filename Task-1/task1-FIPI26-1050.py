from itertools import permutations

graph = 'ГВ ВБ БД ДК КЕ ЕГ АБ ВД ВЕ ДЕ'.split()
matrix = '27 1567 67 5 246 2357 1236'.split()

print(*range(1, 8))

for line in permutations('ГВБДКЕА'):
    if all(str(line.index(i) +1)in \
           matrix[line.index(j)] for i, j in graph):
        print(*line)
print(9)