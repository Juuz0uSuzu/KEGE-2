from itertools import permutations

graph = 'EA AH HB BF FG GE DG DE CA CH CF'.split()
matrix = '247 148 467 123 68 358 13 256'.split()
print(*range(1, 9))
for line in permutations('EDCAGFHB'):
    if all(str(line.index(i) + 1) in \
           matrix[line.index(j)] for i, j in graph):
        print(*line)
print(37 + 28)
