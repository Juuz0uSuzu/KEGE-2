from itertools import permutations

graph = 'HF FE ED DG GA AH BF BH BC CG'.split()
matix = '478 38 256 15 34 37 168 127'.split()

print(*range(1, 9))
for line in permutations('HFEDGABC'):
    if all(str(line.index(i)+ 1) in\
                   matix[line.index(j)] for i, j in graph):
        print(*line)
print(39 + 71)