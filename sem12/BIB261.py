# Сделать класс вектора в N-мерном пространстве, конструктор, принимающий список чисел и метод получения длины
import pytest


class ZeroDimetionVector(Exception):
    pass
   

class SumIncorrectLength(Exception):
    pass
    
    
class MultipleIncorrectLength(Exception):
    pass
    
    
    
class Vector:
    def __init__(self, x: list):
        if len(x) == 0:
            raise ZeroDimetionVector("Вектор не должен иметь размерность 0")
        self.v = x
    
    def length(self):
        return sum([x**2 for x in self.v])**0.5
    
    def __add__(self, v2): 
        if len(self.v) != len(v2.v):
            raise SumIncorrectLength("Длины должны быть равны")
        v3 = [self.v[i] + v2.v[i] for i in range(len(self.v))]
        return Vector(v3)
    
    def __mul__(self, v2):
        if len(self.v) != len(v2.v):
            raise MultipleIncorrectLength("Длины должны быть равны")
        v3 = [self.v[i] * v2.v[i] for i in range(len(self.v))]
        return sum(v3)
        



v = Vector([1, 2, 3])
print(v.length())


# Отрицательный тест
def test_zero_length():
    with pytest.raises(ZeroDimetionVector):
        v = Vector([])

def test_add():
    v1 = Vector([1, 2, 3])
    v2 = Vector([7, 8, 9])
    assert((v1+v2).v == [8, 10, 12])
    
def test_mul():
    v1 = Vector([1, 2, 3])
    v2 = Vector([7, 8, 9])
    assert(v1*v2==50)

def test_add_error():
    v1 = Vector([1, 2])
    v2 = Vector([1, 2, 3])
    with pytest.raises(SumIncorrectLength):
        v1+v2
        
def test_mul_error():
    v1 = Vector([1, 2])
    v2 = Vector([1, 2, 3])
    with pytest.raises(MultipleIncorrectLength):
        v1*v2
        
if __name__ == "__main__":
    while True:
        try:
            v1 = Vector([int(x) for x in input().split()])
            s = input()
            v2 = Vector([int(x) for x in input().split()])
            if s == '+':
                print((v1 + v2).v)
            elif s == '*':
                print((v1 * v2).v)
            else:
                print('Некорретное значение')
                continue
            break
        except ZeroDimetionVector:
            print("Нельзя вводить нулевой вектор. Повторите ввод.")
        except SumIncorrectLength:
            print("Векторы должны быть одной длины. Повторите ввод.")
        except MultipleIncorrectLength:
            print("Векторы должны быть одной длины. Повторите ввод.")
  #      except Exception:
   #         print('Непредвиденная ошибка. Повторите ввод')
            
             

       
    
# Добавить операторы сложения и умножения векторов с обработкой исключений несовпадения размерностей

# Написать собственные исключения для умножения, сложения и инициализации, переписать тесты и класс в соответствии с этим

# Код, в котором у пользователя запрашиваются два вектора и действие с ними: сложение или умножение. Если векторы введены неверно (разная длина, нуевая длина), выводится понятное сообщение об ошибке и запрос повторяется без перезапуска программы.



