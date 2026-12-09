from itertools import permutations

graph = 'АБ АВ БА БГ БВ ВБ ВА ВД ДВ ДГ ДЗ ГД ГБ ГЕ ЕГ ЕЗ ЗД ЗЕ'.split()
matrix = '67 567 456 35 234 123 12'.split()

print(*range(1, 8))
for line in permutations('АБВГДЕЗ'):
        if all(str(line.index(i) + 1) in matrix[line.index(j)]\
               for i, j in graph):
            print(*line)
