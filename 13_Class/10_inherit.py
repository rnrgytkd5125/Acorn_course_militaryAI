# class inherit
'''
상속은 이미 만들어 둔 클래스의 기능을 다시 쓰면서, 필요한 부분만 추가하거나 바꾸기 위해 배운다.

예를 들어 자동차를 여러 종류 만들고 싶다고 하자.

상속 없이 각각 만들면:

class GasCar:
    def __init__(self, model):
        self.model = model

    def drive(self):
        print(f'{self.model}이 달립니다.')

    def refuel(self):
        print('휘발유를 넣습니다.')


class ElectricCar:
    def __init__(self, model):
        self.model = model

    def drive(self):
        print(f'{self.model}이 달립니다.')

    def charge(self):
        print('배터리를 충전합니다.')

여기서는 다음 코드가 반복된다.

def __init__(self, model):
    self.model = model

def drive(self):
    print(f'{self.model}이 달립니다.')

자동차 종류가 20개가 되면 같은 코드를 계속 작성해야 한다.

상속을 사용하면 공통 기능을 부모 클래스에 한 번만 작성한다.

class Car:
    def __init__(self, model):
        self.model = model

    def drive(self):
        print(f'{self.model}이 달립니다.')

그리고 자식 클래스는 자기에게 필요한 기능만 추가한다.

class GasCar(Car):
    def refuel(self):
        print('휘발유를 넣습니다.')


class ElectricCar(Car):
    def charge(self):
        print('배터리를 충전합니다.')

사용하면:

gas_car = GasCar('아반떼')
electric_car = ElectricCar('아이오닉')

gas_car.drive()
gas_car.refuel()

electric_car.drive()
electric_car.charge()

출력:

아반떼이 달립니다.
휘발유를 넣습니다.
아이오닉이 달립니다.
배터리를 충전합니다.

GasCar와 ElectricCar에는 drive()를 직접 작성하지 않았지만, 부모인 Car로부터 물려받았기 때문에 사용할 수 있다.
'''
from car import Car

class Truck(Car):
    def __init__(self, modelNum, color='white',
                 model='Acorn', speed=0, load=1):

        super().__init__(modelNum, color, model, speed)
        #         self.modelNum = modelNum
        #         self.color = color
        #         self.model = model
        #         self.speed = speed
        self.load = load

    def load_cargo(self, amount):
        if amount <= 0:
            raise ValueError('싣는 양은 0보다 커야 합니다.')

        self.load += amount

    def unload_cargo(self, amount):
        if amount <= 0:
            raise ValueError('내리는 양은 0보다 커야 합니다.')

        if amount > self.load:
            raise ValueError('현재 적재량보다 많이 내릴 수 없습니다.')

        self.load -= amount

    def drive(self):
        print(
            f'{self.model_number} 트럭이 '
            f'{self.speed}km/h로 '
            f'{self.load}톤의 짐을 싣고 주행합니다.'
        )

truck = Truck('T211', load=0.5, speed=60)

truck.load_cargo(1.0)
truck.unload_cargo(0.3)
truck.drive()