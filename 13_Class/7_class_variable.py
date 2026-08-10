'''
# class variable & instance variable
    - instance var: 
    - class var:


'''
class Car2:
    count = 0  # Class variable to track total instances

    def __init__(self, color, speed):
        self.color = color
        self.speed = speed
        Car2.count += 1
        print(f'색상:{self.color}\n속도:{self.speed}\n수량:{Car2.count}')
        print(f'{Car2.count}번째 자동차가 생성되었습니다.')


# Create car instances
car1 = Car2('white', 0)
car2 = Car2('red', 10)

# Display total count
print(car1.count)
print(car2.count)