from itertools import permutations

graph = 'FC CB BE EA AF DF DB DE'.split()
matrix = '256 13 245 356 134 14'.split()

print(*range(1, 7))
for line in permutations('FCBEAD'):
    if all(str(line.index(i)+ 1) in \
           matrix[line.index(j)] for i, j in graph):
        print(*line)
print(5 + 21)
