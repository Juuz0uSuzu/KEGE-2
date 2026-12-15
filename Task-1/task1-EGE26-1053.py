from itertools import permutations

graph = 'GD DF FA AE EB BG CG CF CA'.split()
matrix = '47 35 246 136 267 345 15'.split()

print(*range(1, 8))
for line in permutations('GDFAEBC'):
    if all(str(line.index(i) + 1) in \
           matrix[line.index(j)] for i, j in graph):
        print(*line)
print(39 + 13)
