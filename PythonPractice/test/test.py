# data = [100, 50, 250, 500, 30, 70]
# print([i / 2 for i in data if i > 100])

# Игрок прошёл первые n(5) уровней.
# За каждый уровень он получил столько очков, сколько получится, если умножить номер уровня на самого себя.
# За первый уровень дают 1 очко, за второй — 4, за третий — 9.
#
# Выведите общее количество очков, которые набрал игрок.

# n = 5
# result = [i * i for i in range(1, n + 1)]
# print(sum(result))

# ans=[]
# user_data=['иВаНоВ', 'ИваН', 'ИВаНоВИч']
# for i in range(len(user_data)):
#     a = user_data[i].capitalize()
#     ans.append(a)
# print(ans)

# user_data = ['иВаНоВ', 'ИваН', 'ИВаНоВИч']
# print([i.capitalize() for i in user_data])

# data = ['3', '8', '9']
# print(sum([int(i) for i in data]))

data = [109, 17, 1682, 121, 66]
print([x ** 2 for x in data if x % 11 == 0])

