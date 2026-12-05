from itertools import product
print(len(set(product('КОНЕЦ', repeat=5)).symmetric_difference(product('ДРАКОН', repeat=5))))