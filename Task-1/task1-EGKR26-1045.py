from itertools import permutations

graph = 'BH BC HD HF DA FE EG GA GC AC'.split()
matrix = '368 34 126 27 67 135 458 17'.split()
print(*range(1, 9))
for line in permutations('BHCEFGDA'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)\
#15 + 13