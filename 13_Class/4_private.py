'''
private field: __field name

private method: __method name
'''


class Car:
    def __init__(self, modelN, color='white', speed=0, model='Acorn'):
        self.modelN = modelN
        self.__color = color
        self.speed = speed
        self.__model = model #private field

    def __modelN(self):
        return self.modelN

    def getmodel(self):
        return self.__model

    def getspeed(self):
        return self.speed

    def getcolor(self): # return
        return self.__color

    def setcolor(self, color): # edit
        self.__color = color

    def setspeed(self, speed): # edit
        self.speed = speed

    def setmodel(self, model): # edit
        self.__model = model
    
    def drive(self):
        self.speed = 50
        print(self.speed)

    def printInfo(self):
        print('color', self.getcolor())
        print('model', self.getmodel())
        print('modeN', self.__modelN())



car = Car('111')
print(car.getmodel())
# print(car.__color)
print(car.getcolor())

car2 = Car('123')
print(car2._Car__color)


# 변수·속성은 () 없이 사용
# 함수·메서드는 ()를 붙여 실행
print('-'*20)
class Car:
    def __init__(self, color='white'):
        self.color = color

    def setcolor(self, color):
        allowed_colors = ['white', 'black', 'blue', 'green']

        if color in allowed_colors:
            self.color = color

        else:
            print('허용되지 않은 색상입니다.')

    def getcolor(self):
        return self.color

car = Car()

car.color = 'strange color'

print(car.color)
#_____________________________________________________________
class Car:
    def __init__(self, color='white'):
        self.__color = color

    def setcolor(self, color):
        allowed_colors = ['white', 'black', 'blue', 'green']

        if color in allowed_colors:
            self.__color = color

        else:
            print('허용되지 않은 색상입니다.')

    def getcolor(self):
        return self.__color

car = Car() # self -> instance를

car.setcolor('black')
print(car.getcolor())




    