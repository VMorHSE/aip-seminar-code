# Сделать класс отрезка: задаётся парой чисел, методы: конструктор (пока без исключений) и получение длины.

import pytest
class SegInitErr(Exception):
    pass
class SegLtErr(Exception):
    pass
class SegMulErr(Exception):
    pass
class segment:
    def __init__(self, x, y):
        if x>y:
            raise SegInitErr("x should be lower than y")
        self.x = x
        self.y = y
        
    def length(self):
        return self.y-self.x

# Добавить операторы: сравнения (< - __lt__) и пересечения (* - __mul__). Сравнение проверяет, стоит ли первый отрезок полностью перед вторым, пересечение возвращает отрезок пересечения. Проверка на предусловия, выброс исключений.

    def __lt__(self, other):
        right1, left1 = self.x, self.y
        right2, left2 = other.x, other.y
        if self.y < other.x:
            return True
        if other.y < self.x:
            return False
        else:
            raise SegLtErr("отрзки пересекаются")
    
    
    def __mul__(self, other):
        if (self.y < other.x) or (other.y < self.x):
            raise SegMulErr("отрезки не перескаются")
        else:
            if self.x < other.x:
                return segment(other.x, self.y)
            else:
                return segment(self.x, other.y)


b = segment(2, 4)
c = segment(3, 5)
print((b * c).x)
print((b * c).y)

a = segment(1,2)
# b = segment(2,1)
print(a.length())