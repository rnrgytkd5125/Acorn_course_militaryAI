class Car:
    def __init__(self, color:str='white', model:str='Acorn', speed:int=0, modelNum:str=input('modelNum? > ')):
        self.color = color
        self.__model = model
        self.speed = speed
        self.__modelNum = modelNum

    def getcolor(self):
        return self.color
    def getmodel(self):
        return self.__model
    def getspeed(self):
        return self.speed
    def getmodelNum(self):
        return self.__modelNum      

    def setcolor(self, color):
        self.color = color
    def setmodel(self, model):
        self.__model = model
    def setspeed(self, speed):
        self.speed = speed
    def setmodelNum(self, modelNum):
        self.__modelNum = modelNum

    def upSpeed(self, a):
        self.speed += a
        if self.speed > 100:
            print('you r now overspeed!')
        
    def downSpeed(self, a):
        self.speed -= a

    def __repr__(self):
        return f'{self.color} {self.__model} {self.speed} {self.__modelNum}'

    def stop(self):
        self.speed = 0

