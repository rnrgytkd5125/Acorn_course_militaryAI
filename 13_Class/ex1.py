#1. define class and use it under following conditons

'''
class: Car
field: 
    color: str
    model: str  -> private
    speed: int
    modelNum: str  -> private

    create instance set default
    color -> 'white'
    model -> 'Acorn'
    speed -> 0
    modelNum -> input()

method:
    - return / change method
    - upSpeed(delta + )
        if speed over than 100, output msg(overspeed)
    - downSpeed(delta - )
    - __repr__(): output instance data as str
    - stop(): change the speed 0

'''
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

car = Car()

car.upSpeed(20)
car.upSpeed(20)

car.stop()

print(car.getspeed())



print('='*20)
#2. Dog class

class Dog:
    def __init__(self, breed=input('breed > '), age=0, color='', size='', name=input('name: ')):
        self.__breed = breed
        self.age = age
        self.color = color
        self.size = size
        self.name = name
        print(f'you adopt {breed} of dog, he is called of {name}!\nhello to him!')

    def __del__(self):
        print(f'{self.__breed} of {self.name} is dead...')

    def sit(self):
        print('he is sit!') 
    def stand(self):
        print('bark! he is standing!') 
    def sleep(self):
        pass
    def eat(self):
        pass
    def play(self):
        pass
    def run(self):
        print('he is running!')  # return(exit; break) / print(output, but not exit!)

    def command(self): # -> self.command()
        while True:
            c = input('command(quit: to stop) > ')
            if c == 'sit':
                self.sit()
            elif c == 'stand':
                self.stand()
            elif c == 'run':
                self.run()  #Remove the print() wrapper since the methods already print their own output:
            elif c == 'quit':
                break
            else:
                print('Unknown command')


dog = Dog() #create instance -> self: instance, so dog.method()
dog.command() # create instance -> self: instance, so dog.method()
