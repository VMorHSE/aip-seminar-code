from segment import segment
import pytest
from segment import SegInitErr, SegLtErr, SegMulErr
# Отрицательный тест

def test_init():
    with pytest.raises(SegInitErr):
        a = segment(2,1)
        
# Написать 4 теста: 2 на правильную работу пересечения и сравнения и два на исключения (отрицательные тесты)

def test_lt():
    a=segment(1, 2)
    b=segment(3, 4)
    assert a < b 

def test_mul():
    a=segment(1, 3)
    b=segment(2, 4)
    assert (a * b).x == 2
    assert (a * b).y == 3
    
def test_lt_raisers():
    a=segment(1, 3)
    b=segment(2, 4)
    with pytest.raises(SegLtErr):
        a < b 
        
def test_mul_raisers():
    a=segment(1, 2)
    b=segment(3, 4)
    with pytest.raises(SegMulErr):
        a * b

# Сделать свои классы исключения

