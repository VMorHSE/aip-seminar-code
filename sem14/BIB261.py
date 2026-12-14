# Сделать аналог range от 0 до N в виде генератора

def simple_range(n):
    x = 0
    while x < n:
        yield x
        x += 1
for n in simple_range(5):
    print(n)
    
# Сделать генератор step, который выдаёт каждый n-ный элемент любого другого итерируемого объекта

def step(sp1, n):
    for i, x in enumerate(sp1):
        if i % n == 0:
            yield x

for i in step(range(10), 2):
    print(i)
   

def new_step(lst, n):
    cnt = 0
    for i in lst:
        if cnt == 0:
           yield i
        cnt += 1
        if cnt == n:
            cnt = 0
for i in new_step(range(10), 2):
    print(i)
   

# Сделать аналог enumerate в виде генератора 

def new_enumerate(iterable):
    key = 0
    for p in iterable:
        yield p, key
        key += 1

for i in new_enumerate(range(5, 15, 2)):
    print(i)
    
    
# Сделать класс Reversed, который хранит список и имеет четыре метода: конструктор, метод __iter__, который возвращает self, метод __next__, который при каждом вызове возвращает следующий элемент с конца,  списка, метод clear, который делает так, чтобы __next__ начал снова возвращать элементы с конца.

class Reversed:
    def __init__(self, iterable):
        self.l = iterable
        self.i = len(iterable) - 1
        
    def __next__(self):
        if self.i < 0:
            raise StopIteration
        self.i -= 1
        return self.l[self.i + 1]
        
    def __iter__(self):
        return self
        
    def clear(self):
        self.i = len(self.l) - 1
        

for x in Reversed([1, 2, 3, 4, 5]):
    print(x)
    
print('Reversed')
rev = Reversed([1, 2, 3, 4, 5])
it = iter(rev)
print(next(it))
print(next(it))
print(next(it))
print(next(it))
it.clear()
print(next(it))
print(next(it))
print(next(it))


# Сделать собственную реализацию map+filter: вычисляет значение некоторой функции на всех элементах итерируемого объекта и выдаёт результат, только если он соответствует условию, заданному булевой функцией

def filter_map(func, cond, iterable):
    for elem in iterable:
        if cond(func(elem)):
            yield func(elem)
            
for i in filter_map(lambda x: x**2, lambda x: x % 2 == 0, range(10)):
    print(i)
    
    
# Сделать генератор skip_first_last, который проходит все элементы итерируемого объекта, не включая a первых и b последних, если диапазоны исключения пересекаются, не выдаётся ничего.

def skip_first_last(lst, a, b):
    if a + b > len(lst):
        return
    
    while a<len(lst)-b:
        yield lst[a]
        a+=1
        
        
z = [1,2,3,4,5,6,7]
x = 1
y = 2

for i in skip_first_last(z,x,y):
    print(i)