# 상속관계에 의한 다형성

from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, name):
        self.name = name
    
    @abstractmethod
    def talk(self):
        raise NotImplementedError(
            '자식 클래스에서 talk()을 구현해야 합니다.'
        )

class Dog(Animal):
    def talk(self):
        return '멍멍'

class Cat(Animal):
    def talk(self):
        return 'miu'

class Duck(Animal):
    def talk(self):
        return 'gguak'


# dog1 = Animal('dark')
dog2 = Dog('초코')

# print(dog1.name)
# print(dog1.talk())

print(dog2.name)
print(dog2.talk())
print('-'*20)


dog, cat1, cat2, duck = Dog('k'), Cat('y'), Cat('s'), Duck('f')

for animal in [dog, cat1, cat2, duck]:
    if isinstance(animal, Animal): # isinstance(검사할_객체, 클래스) -> bool
        print(f'{animal.name}, {animal.talk()}')



# 인터페이스 방식의 다형성_________________________________________________________

class Dog:
    def talk(self):
        return '멍멍'


class Robot:
    def talk(self):
        return '안녕하세요'

for obj in [Dog(), Robot()]:
    print(obj.talk())

# ________________________________________________

class CardPayment:
    def pay(self, amount):
        print(f'카드로 {amount}원 결제')


class CashPayment:
    def pay(self, amount):
        print(f'현금으로 {amount}원 결제')


class PointPayment:
    def pay(self, amount):
        print(f'포인트로 {amount}원 결제')

payments = [
    CardPayment(),
    CashPayment(),
    PointPayment()
]

for payment in payments:
    payment.pay(10000)


# ________________________________________________

class add:
    def cal(self, value:int, other:int):
        return value + other

class add:
    def cal(self, value:str, other):
        return value + other

class add:
    def cal(self, value:list, other):
        return value + other

a = add()

print(a.cal(10, 10))
print(a.cal('hello ', 'python'))
print(a.cal([1, 2], [3, 4]))