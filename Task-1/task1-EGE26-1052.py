from itertools import permutations

graph = 'BH HD DA AC CB FH FE EG GC GA'.split()
matrix = '258 17 56 68 138 347 26 145'.split()

print(*range(1, 9))
for line in permutations('BHDACFEG'):
    if all(str(line.index(i)+ 1) in \
           matrix[line.index(j)] for i, j in graph):
        print(*line)
print(5 + 30)