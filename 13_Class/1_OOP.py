'''
object = field(attribute) + method(How it works)
        ex) obj of Car
                - field(production year, model name, color)
                - method(drive, park, stop, speed up/down)

class: designation of making obj
instance: obj made by class

construction
1) class name(parent class)
    field
    method

2) instance creation & call
    var = class name()

3) field or method
    - instance.field
    - instance.field = value
    - instance.method()
'''
# basically, class file make separate with others

class Car:
    pass

car1 = Car()
car2 = Car()

print(car1, type(car1))
print(car2, type(car2))

print(isinstance(car1, Car)) # -> True

# python class: int, float, bool, list, tuple, dict, list...
a = 10
b = list(range(1,11,2))
c = dict(x=10, y=20)
print(a, b, c)
print(isinstance(a, int)) #integer: built in class
print(isinstance(b, list)) #integer: built in class
print(isinstance(c, dict)) #integer: built in class

help(dict)