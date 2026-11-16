l = [[1, 2, 3], [3, 2, 1], [7, 1, 4], [0, -9, 5]]

# Отсортировать по:
# 1. Убывание среднего элементов
# 2. Возрастанию количества элементов меньших 3
# 3. Возрастанию суммы квадратов элементов

res1 = sorted(l, key=lambda x: -sum(x) / len(x))
res2 = sorted(l, key=lambda x: sum([num<3 for num in x]))
res3 = sorted(l, key=lambda x: sum([num**2 for num in x]))
print(res1,'\n', res2, '\n', res3)

class Matrix3x3:
    
    def __init__(self, data):
        self.data = data
    
    def trace(self):
        # Получает след матрицы - сумму элементов главной диагонали
        tr = 0
        for i in range(3):
            tr += self.data[i][i]
        return tr
    def __str__(self):
        return str(self.data)
    
m1 = [[1, 2, 3],
      [4, 5, 6],
      [7, 8, 9]]
      
m2 = [[1, 2, 3],
      [4, 0, 6],
      [7, 8, 9]]
      
m3 = [[10, 2, 3],
      [4, 5, 6],
      [7, 8, 9]]
      
      
lm = [Matrix3x3(m1), Matrix3x3(m2), Matrix3x3(m3)]

# найти матрицу с макс следом с помощью функции max
# найти матрицу с мин значением определителя
l = max(lm, key=lambda m: m.trace())
print(l)
l1 = min(lm, key = lambda m: m.data[0][0] * m.data[1][1] * m.data[2][2] - m.data[1][2] * m.data[2][1] - m.data[0][1] * (m.data[1][0] * m.data[2][2] - m.data[1][2] *m.data[2][0]) + m.data[0][2] * (m.data[1][0] *m.data[2][1] - m.data[1][1] * m.data[2][0]))
print(l1)

# Сделать класс Transformer со следующими методами:
# 1. Конструктор класса
# 2. add_transformation - принимает функцию одного аргумента, возвращающую одно значение
# 3. __call__ - принимает последовательность и к каждому её элементу применяет все трансформации, добавленные методом add_transformation, возвращает трансформированный результат
    
class Transformer:

    def __init__(self):
        self.functions = []
    
    def add_transformation(self, func):
        self.functions.append(func)
        
    def __call__(self, data):
        result_data = []
        for element in data:
            for func in self.functions:
                element = func(element)
            result_data.append(element)
        return result_data
        
def test_transformer():
    t = Transformer()
    t.add_transformation(lambda x: x * x)
    t.add_transformation(lambda x: x * x)
    assert t([1, 2, 3]) == [1, 16, 81]
    
    

# Сделать функцию modify, которая:
# 1. Принимает на вход другую функцию одного аргумента f
# 2. Возвращает ФУНКЦИЮ, которая работает так же, как f, но в результате всегда даёт значение в 2 раза большие, чем f
# Продемонстрировать работу

def modify(f):
    return lambda x: 2 * f(x)
    
def test_modify():
    def f(x):
        return x*x
    g = modify(f)
    assert g(3) == 18
    assert g(0) == 0
    
    
broken_sum = modify(sum)

print(broken_sum([1, 2, 3, 4, 5]))

@modify # func = modify(func), декоратор
def func(x):
    return [1] * x

print(func(3))


def f(*args, **kwargs):
    ...

f(1, 2, 3, 4, 5, x=6, y=7, z=10) # args = (1, 2, 3, 4, 5), kwargs = {'x': 6, 'y': 7, 'z': 10}

l = [1, 2, 3, 4, 5]
d = {'x': 6, 'y': 7, 'z': 10}

f(*l, **d) # f(1, 2, 3, 4, 5, x=6, y=7, z=10)
