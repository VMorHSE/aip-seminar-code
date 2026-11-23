# 2026-11-23 seminar

class IncompatibleLengthsError(Exception):
    pass

def vector_multiplier(vec1: list, vec2: list) -> list:
    if len(vec1) != len(vec2): 
        raise IncompatibleLengthsError() # fail because we must have the same amount of dimensionsRu
    return sum([vec1[dim]*vec2[dim] for dim in range(len(vec1))])
    
if __name__ == '__main__':
    # Tons of tests must take place before you can get to the code
    # You must checj
    while True:
        try:
            # May fail if we give it letters
            vectorA1 = [int(x) for x in input("Enter vector 1: ").split()]
            vectorA2 = [int(x) for x in input("Enter vector 2: ").split()]            
            # May fail if we give this bad vectors
            print(vector_multiplier(vectorA1,vectorA2))
            break
        except IncompatibleLengthsError:
            print("The vectors you have entered must have the same amt of dimensions")
        except Exception: # Catch-All
            print("FATAL: Something went overly wrong")
         

# Наследование

class Transport: # Родительский класс / базовый класс / суперкласс
    def __init__(self, year: int, color: str, model: str, 
                 volume: int, places: int, velocity: int):
        if year > 2026 or year < 0:
            raise RuntimeError('Некорректный год выпуска')
        self.year = year
        if color not in ['red', 'black', 'white']:
            raise RuntimeError('Некорректный цвет')
        self.color = color
        if model not in ['Changan', 'Lada']:
            raise RuntimeError('Вы не в России')
        self.model = model
        if volume < 0:
            raise RuntimeError('Некорректный объём двигателя')
        self.volume = volume
        if places < 0:
            raise RuntimeError('Некорректное количество мест')
        self.places = places
        if velocity < 0:
            raise RuntimeError('Некорректная скорость')
        self.velocity = velocity
        
    def go(self, time):
        return self.velocity * time

class Car(Transport): # Унаследовали класс Car от класса Transport 
    pass


class Plane(Transport):
    def __init__(self, year: int, color: str, model: str, 
                 volume: int, places: int, velocity: int, wings_wide: int):
        if wings_wide < 0:
            raise RuntimeError('Неверный размах крыльев')
        self.wings_wide = wings_wide
        super().__init__(year, color, model, volume, places, velocity)


tl = [Car(2026, 'red', 'Lada', 2, 4, 150), Plane(2024, 'black', 'Changan', 50, 152, 800, 30)]
for t in tl:
    print(t.go(2)) # Полиморфизм


