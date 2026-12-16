from itertools import permutations

graph = 'AE EH HG GC CF FA DE DB BH BG'.split()
matrix = '367 568 18 58 247 127 156 234'.split()

print(*range(1, 9))
for line in permutations('AEHGCFDB'):
    if all(str(line.index(i) + 1) in\
           matrix[line.index(j)] for i, j in graph):
        print(*line)
print(19 + 27)