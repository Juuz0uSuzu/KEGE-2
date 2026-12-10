from itertools import *

def F(x, y, z, w):
    return (x <= y) or (not (w <= z))

table = [(1, 0, 0, 1), (0, 0, 0, 1), (1, 0, 1, 1)]
for i in permutations('xyzw'):
    if [F(**dict(zip(i, r))) for r in table] == [0, 0, 0]:
        print(*i, sep='')