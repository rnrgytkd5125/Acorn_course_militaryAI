'''
class Car:
    count = 0
    
    # 1. REGULAR METHOD - uses 'self' (instance)
    def __init__(self, color, speed):
        self.color = color
        self.speed = speed
        Car.count += 1
    
    # 2. CLASS METHOD - uses 'cls' (class)
    @classmethod
    def create(cls):
        return cls()
    
    # 3. STATIC METHOD - uses neither! (independent)
    @staticmethod
    def is_valid_speed(speed):
        return 0 <= speed <= 300

        
How to call each:
# Regular method - call on instance
car1 = Car('red', 150)
print(car1.color)  # ✅ Access instance data

# Class method - call on class
Car.create()  # ✅ Access class data (count)

# Static method - call on class (no instance needed!)
is_ok = Car.is_valid_speed(200)  # ✅ Pure utility function
print(is_ok)  # True



'''
class Car:
    count = 0  # 클래스 변수

    def __init__(self, color='white', speed=0):
        # 정직 메서드로 속도 검증
        if not Car.is_valid_speed(speed):
            raise ValueError("속도는 0 ~ 300 범위에 있어야 합니다.")

        self.color = color
        self.speed = speed
        Car.count += 1

    def __str__(self):
        return f'색상:{self.color}, 속도:{self.speed}'

    # 정적 메서드
    # 속도가 유효 범위에 있는지 검사하는 기능
    # 목적: 잘못된 속도를 입력한 인스턴스 생성시 오류 발생하기 위한 목적
    @staticmethod
    def is_valid_speed(speed: int) -> bool:
        return 0 <= speed <= 300


# 테스트
car1 = Car('white', 100)
print(car1)

car2 = Car('red', 200)
print(car2)

# 정적 메서드 직접 호출
print(f"속도 150 유효? {Car.is_valid_speed(150)}")
print(f"속도 350 유효? {Car.is_valid_speed(350)}")

