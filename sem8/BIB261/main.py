def f(x, y, z=5):
    m = x + y 
    return m * z

a = 1
b = 6
c = 7

d = f(a, b, c) # x = a, y = b, z = c
print(d)

d = f(a, z=b, y=c) # x = a, z = b, y = c
print(d)

d = f(a, b) # x = a, y = b, z = 5 (по умолчанию)
print(d)

def plot(x, y, x_label='x', y_label='y', width=3, color='red', l_type='solid'):
    print(x, y, x_label, y_label, width, color, l_type, sep='\n')

# Без аргументов по умолчанию
plot([1,2,3], [3,4,5], 'x', 'y', 3, 'red', 'solid')
plot([1,2,3], [3,4,5])

# Сопоставление по позициям
plot([1,2,3], [3,4,5], 'x', 'y', 3, 'red', 'dashed')
plot([1,2,3], [3,4,5], l_type='dashed')


def f1(a, b):
    return a + b
# f1 = lambda a, b: a + b
    
def f2(x, y):
    return x * y
# f2 = lambda x, y: x * y
    
g = f1

print(g(2, 3))

l = [g, f1, f2]

for f in l:
    # 0: f = g
    # 1: f = f1
    # 2: f = f2
    print(f(3, 4))

# Функция, которая печатает таблицу значений любой другой функции с конкретными аргументами (от 0 до 5) 
def print_table(f):
    for x in range(5):
        for y in range(5):
            print(x, y, f(x, y), sep='\t')
            
print_table(g) # g - функция обратного вызова (callback)
print('\n\n')
print_table(f2) # f2 - функция обратного вызова (callback)

import random
l = [random.randint(1, 100) for i in range(10)]
print(l)


def same(x):
    return x
    
# same = lambda x: x


# возможная реализация метода sort
def sort(self, key=same):
    ...
    ...
    # Перед сравнением к каждому элементу применяется функция key
    if key(self[i]) < key(self[j]):
        ...
    

l.sort()
print(l)

def neg(x):
    return -x
    
# neg = lambda x: -x

# отсортировали по убыванию
l.sort(key=neg)
print(l)

# сделали из чисел строки
l2 = [str(el) for el in l]
print(l2)
# отсортировали так, будто это числа
l2.sort(key=int)
print(l2)

# Если функция: (1) однострочная, (2) используется ровно один раз и больше не нужна, следует создать безымянную функцию с помощью лямбда-выражения

# Плохо
f = lambda x: -int(x)
l2.sort(key=f)

# Хорошо
l2.sort(key=lambda x: -int(x))


x = 5
def f(x, y):
    return x + y
    
l = [x, x]
lf = [f, f]

x1 = x
f1 = f

l = [x, 5, x]
lf = [f, lambda x, y: x + y, f]




class vector:
    # Специальный метод 
    # Конструктор класса
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def get_len(self):
        return (self.x**2 + self.y**2)**0.5
        
    def __mul__(self, right):
        return self.x * right.x + self.y * right.y
    

# Если делать v.initialize(3, 4), как раньше, нарушается инвариант класса - набор утверждений, которые говорят, что считается корректным экземпляром класса

v = vector(3,4) # Вызываем __init__: self = v, x = 3, y = 4
print(v.get_len())


# Хотим:

def test_what_we_want():
    v1 = vector(3, 4)
    v2 = vector(5, 6)
    x = v1 * v2 # скалярное произведение, v1.__mul__(v2): self = v1, right = v2
    assert x == 39
    

    



