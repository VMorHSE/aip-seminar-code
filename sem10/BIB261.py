# Отсортировать по возрастанию квадратов чисел
l = [1, 2, -2, 5, -9, 78, 11, 0] 
result = sorted(l, key=lambda x: x**2)
print(result)

# Каждый элемент - вектор в 3D пространстве
# Отсортировать векторы по возрастанию длины
lv = [[1, 2, 3], [3, 2, 1], [4, 1, 5], [0, 0, 0]]
res = sorted(lv, key=lambda v: v[0]**2 +v[1]**2 + v[2]**2)
ress = sorted(lv,key=lambda vv: (vv[0]**2 +vv[1]**2 + vv[2]**2)**0.5)
print(res)
print(ress)


# Найти матрицу с максимальным следом (сумма гл. диагональных элементов)
lm = [[[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]],
      [[3, 0, 5],
       [4, 8, 9],
       [6, 1, 2]],
      [[1, 0, 0],
       [0, 1, 0],
       [0, 0, 1]]
     ]
r = sorted(lm, key=lambda m: sum(m[i][i] for i in range(len(m))))
print(r)


def f(x, y, z):
    s = 0
    for i in range(z):
        s += x * y
        y /= 2
    return s
    
# Дать пользователю возможность запустить функцию f с любыми именованными  аргументами (в т.ч. теми, которых нет в объявлении) и посмотреть результат

print("введите названия аргументов и их значения:")
dicts = input()
dicts = [dicts.split()[n:n+2] for n in range(0, len(dicts.split()) - 1,2)] 
# a 5 b 4 -> [["a", "5"], ["b", "4"]]

print(f(**{dicts[i][0]: int(dicts[i][-1]) for i in range(len(dicts))}))


class vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    def len(self):
        # Делает так, чтобы работала функция len(v)
        return (self.x ** 2 + self.y ** 2 + self.z ** 2) ** 0.5
    def __str__(self):
        return f"x: {self.x}, y: {self.y}, z: {self.z}"

# Найти максимальный по длине вектор с помощью ф-ии max
lvec = [vector(1, 2, 3), vector(4, 5, 6), vector(7, 0, 1)]
print(max(lvec, key = lambda v: v.len()))

# Найти минимальный по сумме первой и второй координаты вектор с помощью функции min
print(min(lvec, key = lambda v: v.x + v.y))

# Сделать класс Filter с двумя методами:
# 1. add_filter - принимает функцию с одним аргументом и результатом bool
# 2. __call__ - принимает последовательность, возвращает те элементы последовательности, для которых все функции, добавленные через add_filter, вернули True

class Filter:
    def __init__(self, base_filter):
        self.filters = [base_filter]
    
    def add_filter(self, fil):
        self.filters.append(fil)
    
    def __call__(self, arr):
        ans = []
        for el in arr:
            arr2 = []
            for func in self.filters:
                arr2.append(func(el))
            if all(arr2):
                ans.append(el)
        return ans

F = Filter(lambda x: not x % 7)
F.add_filter(lambda x: x > 10)

print(F([1, 4, 7, 15, 21]))

# Сделать функцию mod, которая принимает другую функцию f и возвращет ещё одну функцию f_mod, которая работает так же, как f, но всегда даёт результат на 1 больше

def mod(f):
    return lambda x: f(x) + 1
    
len_err = mod(len)

l = [1, 2, 3]

print(len_err(l))

@mod # Декоратор
def square(x):
    return x*x
    
print(square(3))



