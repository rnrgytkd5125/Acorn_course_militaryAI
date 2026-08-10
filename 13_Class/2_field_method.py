class Car:
    color = 'red'
    speed = 0

    #method
    def drive(self): #self: instance
        self.speed = 10
        print(f"자동차가 {self.speed}km로 달립니다.")

car1 = Car()
car2 = Car()
car3 = Car()

car1.speed = 11
car1.color = 'blue'

print(car1.color)

car1.drive()
print(car1.speed)


# add field
car1.model = 'E-class'

# constructor
'''
'''
#1 __init__ : 
class Car2:
    def __init__(self):
        self.color = 'red'
        self.speed = 0

mycar = Car2()
print(mycar.color)


class Car4:
    def __init__(self):  # initialize parameter
        print("자동차의 초기 설정을 합니다.")
car1 = Car4()

class Car3:
    def start(self):
        print("자동차의 초기 설정을 합니다.")
car1 = Car3() # -> None

#2
class Car:
    def __init__(self, *args):
        self.name = args[0]
        self.speed = args[1]

car1 = Car("아반떼", 100)

print(car1.name, car1.speed)

#3
class Car:
    def __init__(self, color='white', speed=0, model='Acorn'):
        self.color = color
        self.speed = speed
        self.model = model
car5 = Car()
print(car5.color, car5.speed, car5.model)

car5 = Car('red')
print(car5.color, car5.speed, car5.model)

car5 = Car('red', 10)
print(car5.color, car5.speed, car5.model)

car5 = Car('red', speed = 10)
print(car5.color, car5.speed, car5.model)
