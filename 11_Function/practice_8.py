# 1-1 >> Before:10 inFunction: 20 After: 10

# 1-2 >> None

# 1-3 >> 

# 1-4 >> False

# 1-5 >> error: dont have three value

# 1-6 >> ['green', 'blue']

# 1-7 >> 8

# 1-8 >> ["appl", "e", "apple"]

# 1-9 >> I Love You543210

# 1-10 >> ["y", "x"]

# 1-11 Odd, Even

# 1-12 >> value: 20

# 1-13 >> "A", "B", "C", "A", "B"

# 1-14 >> "A", "A", "C", "B"

# 1-15 >> B, A

# 1-16 >> A, C, B, E, D

# 1-17 >> B, C, B, C, B, C, A

# 1-18 >> None

# 1-19 >> None

# 2 >> factorial_calculator(n-1)

def factorial_calculator(n):
    if n in (0, 1):
        return 1
    else:
        return n * factorial_calculator(n-1)
print(factorial_calculator(5))

# 3 >> UnboundLocalError - Variable not assigned
def hello():
    print("Hi")

hello()

# 4 >> 
'''
4. 다음 조건에 맞는 코드들을 작성하시오.
 1) "비트코인" 문자열을 화면에 출력하는 print_coin() 함수 정의
 2) 1)에서 정의한 함수 호출
 3) 1)에서 정의한 함수 100번 호출
 4) "비트코인" 문자열을 100번 화면에 출력하는 print_coins() 함수 정의
    (조건. 한 줄에 "비트코인" 문자열을 하나씩 출력)
 5) 두 수를 인자로 입력 받아 곱한 후 그 결과를 반환하는 mul() 함수 정의
 6) 소문자 문자열을 인자로 받아 대문자로 변환하여 반환하는 toUpper() 함수 정의
 7) 리스트를 인자로 받아 짝수만 모아 반환하는 pickup_even() 함수 정의
'''

def print_coin():
    print("bitcoin")

def print_coin_100():
    for _ in range(100):
        print_coin()

def mul():
    a = int(input('numA: '))
    b = int(input('numB: '))
    return print(a * b)

def toUpper():
    a = input('enter > ')
    print(a.upper())

def pickup_even(datas):
    even_list = []
    for even in datas:
        if even % 2 == 0:
            even_list.append(even)
    return print(even_list)

data = [2,3,4,5,6]
pickup_even(data)

        
        


