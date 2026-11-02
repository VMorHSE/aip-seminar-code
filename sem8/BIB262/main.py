# Объявление функции
def f(x, y, z=5): # z задано значение по умолчанию
    x1 = x + y
    return x1 ** (z - y)
    

a = 1
b = 2 
c = 3

# Позиционные аргументы
d = f(a, b, c) # x = a, y = b, z = c

# Именованные аргументы
d = f(a, z=b, y=c) # x = a, z = b, y = c

# z задаётся по умолчанию
d = f(a, c) # x = a, y = c, z = 5



# Гипотетическая функция, которая строит график по координатам (как plt.plot)
def plot(x, y, xlabel='', ylabel='', line_width=1, line_color='black', line_type='plain'):
    print(x)
    print(y)
    print(xlabel)
    print(ylabel)
    print(line_width)
    print(line_color)
    print(line_type)
    
plot([1, 2, 3], [1, 4, 9], 'x', 'y', 1, 'black', 'plain')

plot([1, 2, 3], [1, 4, 9])

# Задать по позициям
plot([1, 2, 3], [1, 4, 9], '', '', 1, 'black', 'dashed')

plot([1, 2, 3], [1, 4, 9], line_type='dashed')


# В Python функции являются объектами наравне с переменными

def f1(x, y):
    return x + y / (x * y)
    
def f2(x, y):
    return x - y / (x + y)

g = f1

print(g(4, 5))

lf = [g, f1, f2]

for f in lf:
    # 0: f = g
    # 1: f = f1
    # 2: f = f2
    print(f(10, 5))
    
# Функции обратного вызова - когда мы передаём одни функции в качестве аргументов другим функциям

# Печатает значение заданной функции на определённых аргументах
def print_table(f):
    for x in range(1, 5):
        for y in range(1, 5):
            print(x, y, f(x, y), sep='\t')

print("Table:")

print_table(g) # g - функция обратно вызова (callback)

print_table(f2) # f2 - функция обратно вызова (callback)



# Функция обратного вызова - фрагмент работы другой функции, который мы можем задать извне

def same(x):
    return x


def sort(self, key=same):
    ...
    ...
    if key(self[i]) < key(self[j]):
        ...
    


l = [5, 4, 9, 3, 1, 4, 7, 8, 9, 2, 3] 

l.sort()

print(l)

def neg(x):
    return -x

l.sort(key=neg)

print(l)

l = ['5', '-94', '99', '3', '111', '4', '77', '8', '9', '2', '83'] 

l.sort(key=int)

print(l)
    
# Если: (1) функция однострочная, т.е. есть только return, (2) функция используется только один раз и больше не нужна, следует использовать вместо неё lambda-выражение

# lambda-выражение - запись непосредственного значения функции

l.sort(key=lambda x: -int(x))

print(l)

f = lambda x, y: x * x + y * y

print(f(3, 4))



class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        
    def get_len(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5
        
    def __add__(self, right): # self - левое слагаемое
        v_sum = Vector(self.x + right.x, self.y + right.y)
        return v_sum



v = Vector(3, 4) # вызывается метод __init__: self = v, x = 3, y = 4

# Вектор не инициализирован (в нашем случае)
# В общем случае - не выполнен инвариант класса - утверждение или набор утверждений, которые должны выполняться, чтобы экземпляр класса был корректным
# Наша задача - минимизировать количество таких случаев, когда инвариант класса может быть нарушен

print(v.get_len())

# Специальные методы классов: имеют особые зарезервированные названия __что-то__, вызываются не через ., а в опред ситуациях

# Что мы хотим:
v1 = Vector(1, 2)
v2 = Vector(3, 4)

v3 = v1 + v2 # вызывается v = v1.__add__(v2)

print(v3.x, v3.y)



