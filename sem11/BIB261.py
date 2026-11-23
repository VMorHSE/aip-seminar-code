def vector_sum(v1, v2):
    if len(v1)!=len(v2):
        raise RuntimeError()
    l = [v1[i]+v2[i] for i in range(len(v1))]
    return l
    
if __name__ == "__main__":
    while True:
        try:
            v1 = [int(x) for x in input().split()]
            v2 = [int(x) for x in input().split()]
            v3 = vector_sum(v1, v2)
            print(v3)
            break
        except RuntimeError:
            print("Введите векторы одинаковой длины")
        except Exception:
            print("Непредвиденная ошибка")
   

# Наследование
# Сделаем классы для различных виодв транспорта

class Transport:
    def __init__(self, color: str, model: str, speed: int,
                fuel: str, cost: int):
        if color not in ['red', 'green', 'blue', 'black', 'white']:
            raise RuntimeError('Неверный цвет')
        self.color = color
        if model not in ['Chery', 'Lada', 'Geely']:
            raise RuntimeError('Неверная модель')
        self.model = model
        if speed < 0:
            raise RuntimeError('Отрицательная скорость')
        self.speed = speed
        if fuel not in ['petrol92', 'petrol96', 'gas', 'electro']:
            raise RuntimeError('Неверный тип топлива')
        self.fuel = fuel
        if cost < 0:
            raise RuntimeError('Отрицательная цена')
        self.cost = cost
        
    def go(self, time):
        return time * self.speed


class Car(Transport):
    def __init__(self, color: str, model: str, speed: int,
                fuel: str, cost: int, drive: str):
        if drive not in ['full', 'forward', 'backward']:
            raise RuntimeError('Неверный тип привода')
        self.drive = drive
        
        super().__init__(color, model, speed, fuel, cost)
 



class Plane(Transport):
    def __init__(self, color: str, model: str, speed: int,
                fuel: str, cost: int):
        super().__init__(color, model, speed, fuel, cost)
       



tl = [Car('red', 'Lada', 200, 'petrol92', 10 ** 6, 'forward'), Plane('red', 'Lada', 800, 'petrol92', 10 ** 8)]

for t in tl: 
    print(t.go(4)) # Полиморфизм
    