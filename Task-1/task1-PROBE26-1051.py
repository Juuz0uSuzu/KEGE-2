from itertools import permutations

graph = 'AB AH AE BH HF FG FD DC GC GE EC'.split()
matrix = '567 348 278 27 168 15 134 235'.split()

print(*range(1, 9))
for line in permutations('ABHEGFCD'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)]
           for i, j in graph):
        print(*line)
#15+11