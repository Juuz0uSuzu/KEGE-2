from itertools import permutations

graph = 'AE AF ED EH FD FC DB HB HG CG'.split()
matrix = '367 568 18 58 247 127 156 234'.split()

print(*range(1, 9))
for line in permutations('AEFDBHGC'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)]\
           for i, j in graph):
        print(*line)
print(19 + 27)