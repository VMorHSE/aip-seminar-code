import copy 

def change(a):
    b = copy.deepcopy(a)
    # b = a.copy() 
    # b = a[:] 
    x = b[0]
    b[0] = b[-1]
    b[-1] = x
    
    
s = [1,2,3]
change(s)
print(s)

# варианты присваивания

a = b = c = 5 # a = 5, b = 5, c = 5

li1 = li2 = li3 = [1, 2, 3] # Все три имени ссылаются на один и тот же список!!!
li1[0] = 99
print(li3)

x, y, z = li1 # Распаковка последовательности
print(x)
print(y)
print(z)

x, y, z = range(3)
print(x, y, z)

t = x, y, z # тип переменной t: tuple - кортеж - последовательность

a, b, c = x, y, z # a = x, b = y, c = z

x, y, *z = range(10) # z - собирающая переменная
print(x, y, z)

x, *y, z = range(10) # y - собирающая переменная
print(x, y, z)

# Собирающие аргументы
# Мы можем сделать функцию с переменным количеством аргументов

def f(x, y, *args): # args - собирающий аргумент
    print(x)
    print(y)
    print(args)
    
f(1, 2, 3, 4, 5, 6, 7, 8)

def f1(x, y, **kwargs):  # kwargs - собирающий аргумент (для именованных)
    print(x)
    print(y)
    print(kwargs)
    
f1(1, 2, a=3, b=4, c=99)


l = [4, 5, 6]
d = {'x': 3, 'y': 4, 'z': 99}

def f2(x, y, z):
    print(x)
    print(y)
    print(z)

f2(*l) # 4, 5, 6
f2(**d) # x=3, y=4, z=99
