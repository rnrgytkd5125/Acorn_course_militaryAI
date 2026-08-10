'''
class method

    - immediately call from calss, not through instance
    - above one line of method, put @classmethod
    
# type
    @classmethod
    def class_method_name(cls, *parameter) # cls: class ->  it refers to the class itself, not an instance.
    codes
    ....

# Regular method - uses 'self' (the instance)
def __init__(self, color, speed):
    self.color = color  # 'self' = this specific car object
    Car.count += 1

# Class method - uses 'cls' (the class)
@classmethod
def create(cls):
    return cls()  # 'cls' = the Car class itself

# call

    class_name.class_method_name()

'''

class Car:
    count = 0  # Class variable to track total instances

    def __init__(self, color, speed):
        self.color = color
        self.speed = speed
        Car.count += 1

    def __str__(self):
        return f'{self.color} {self.speed}'


    @classmethod
    def print_count(cls):
        print(f'{cls.count}대 자동차가 생성되었습니다.')

    
    @classmethod #factory method
    def create(cls, color, speed):
        return cls(color, speed) # automatically create instance

# Create car instances
print(Car.create('white', 10)) # 1
Car.create('red', 20) # 2
Car.print_count()