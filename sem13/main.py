# Отложенные (ленивые) вычисления

import time

l = [1, 2, 3, 4, 5, 6, 7]
l_sq = [x*x for x in l]

print(l_sq) # [1, 4, 9, 16, 25, 36, 49]

for x in l_sq:
    print(x, end=' ')

print('')

for x in l:
    print(x*x, end=' ')
print('')

def sqr_and_print(x):
    print(f'Вычисляю квадрат числа {x}')
    return x*x

# Вычисление квадратов чисел не происходит в следующей строке
l_sq_m = map(sqr_and_print, l)
print(l_sq_m) # <map object at 0x0000026F619DB6D0>
# Вычисление квадратов чисел происходит здесь по одному на каждой итерации
for x in l_sq_m:
    time.sleep(0.1)
    print(x, end=' ')
print('')
  
# То, что можно обойти с помощью цикла for - итерируемые объекты

# Протокол итерации (как работает цикл for)

for x in l:
    x = x*x
    print(x, end=' ')

print('')

it = iter(l) # Та переменная, которая стоит после in
while True:
    try:
        x = next(it) # Та переменная, которая стоит перед in
    except StopIteration:
        break
    # Тело цикла
    x = x*x
    print(x, end=' ')
print('')

# Генераторы

def simple_range(n):
    x = 0
    while x < n:
        yield x # Вернуть значение в next и стать на паузу
        x += 1

def simple_map(f, iterable):
    for x in iterable:
        yield f(x)
        
r = simple_range(3) # Вычисления не производятся, r — итерируемый объект — генератор
print(next(r)) # Вычисления начинаются здесь
print(next(r))
print(next(r))
# print(next(r)) # StopIteration

for i in simple_range(10):
    print(i)

l_sq_m = simple_map(sqr_and_print, l)
print(l_sq_m)
for x in l_sq_m:
    time.sleep(0.1)
    print(x, end=' ')
print('')

l = [1, 2, 3, 4, 5, 6, 7]
l_sq = [x*x for x in l] # Список, лежит в памяти целиком
l_sq_g = (x*x for x in l) # Генераторное выражение, вычисляет свои элементы только когда по нему итерируются
for x in l_sq:
    print(x, end=' ')
print('')



r = range(1_000_000_000_000) # Хранит в памяти всего три переменных

l_rev = reversed(l)
for x in l_rev:
    print(x, end=' ')
print('')

for x in l_rev:
    print(x, end=' ')
print('')

en = enumerate(l)
print(en)
for i, x in en:
    print(i, x)

l_sq = [x*x for x in l]

for x, y in zip(l, l_sq):
    print(x, y)
    