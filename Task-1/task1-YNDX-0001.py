from itertools import permutations

graph = 'QK QA QC CA CB AK AR AB KP KB RP RB PB'.split()
matrix = '2357 167 145 357 13467 257 12456'.split()

print(*range(1, 8))
for line in permutations('KPBRAQC'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)
