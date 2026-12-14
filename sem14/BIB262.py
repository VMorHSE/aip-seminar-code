# Сделать аналог reversed для списка с помощью генератора

def simple_reversed(l):
    i = len(l) - 1
    while i >= 0:
        yield l[i]
        i -= 1
l = [1, 2, 3, 4]

for x in simple_reversed(l):
    print(x, end=' ')
    
    
# Сделать аналог zip для двух итерируемых объектов с помощью генератора


def zip(a, b):
    a = iter(a)
    b = iter(b)
    while True:
        try:
            x = next(a)
            y = next(b)
        except StopIteration:
            return 
        yield x, y 

for z in zip([1,2,3],'ab'):
    print(z) 


# Implement filter - generator that takes any iterable object ang yields only elements which satisfy special condidion passed as a bool funciton

def filter(f,a ):
    for x in a:
        if f(x):
            yield x


for x in filter(lambda x: x % 2 == 0,[1, 2, 3, 4, 5, 6,]):
    print(x)
  
    

