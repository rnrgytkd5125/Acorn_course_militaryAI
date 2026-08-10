'''
# change return value: self.__method = color
# get the value : return self.method
'''

class Car:
    def __init__(self, color='white', speed=0, model='Acorn'):
        self.color = color
        self.speed = speed
        self.model = model

    def getmodel(self):
        return self.model

    def getspeed(self):
        return self.speed

    def getcolor(self): # return
        return self.color

    def setcolor(self, color): # edit
        self.color = color

    def setspeed(self, speed): # edit
        self.speed = speed

    def setmodel(self, model): # edit
        self.model = model
    
    def drive(self):
        self.speed = 50
        print(self.speed)


car = Car()

print('the color of this car,', car.getcolor())
car.setcolor('blue')
print('the color of this car,', car.getcolor())

car.drive()
print(car.speed)