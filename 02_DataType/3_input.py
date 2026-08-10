# input() 함수
#  : 표준입력 장치(키보드)로부터 입력을 받는 함수 (내장함수)
#  변수 = input("프롬프트문자열")
#  입력값은 문자열로 저장

name = input('이름은 ')
age = input('나이는 ')
print(name, age)
print(type(name), type(age))

# 연습문제1. 두 정수를 입력받고 합계 출력하기

num1 = int(input('정수1: '))
num2 = int(input('정수2: '))
print(f'{num1}+{num2}={num1 + num2}')

# 연습문제2. 3과목의 점수를 입력받아 총점과 평균계산하여 출력하기
# 실행 결과.
'''
국어 점수 : 90
영어 점수 : 80
수학 점수 : 80
총점 : 250
평균 : 83.33
'''

kor = int(input('국어 점수 : '))
eng = int(input('영어 점수 : '))
math = int(input('수학 점수 : '))
total = kor + eng + math
avg = total/3
print(f'총점 : {total}\n평균 : {avg:.2f}')

# 연습문제3. 몸무게와 키를 입력 받아서 BMI 지수 계산하여 출력하기
# BMI 지수 계산식: 몸무게 / 키**2  (키는 m단위)
# 실행 결과.
'''
몸무게(kg) : 73.5
키(cm) : 170.0
당신의 BMI는 : 25.43
'''
weight = float(input('몸무게(kg) : '))
height = float(input('키(cm) : '))
height = height / 100
result = f'당신의 BMI는 {weight / height**2 :.2f}'
print(result)

# 참고. 대한비만학회 기준 BMI 분류
'''
 저체중 : 18.5미만
 정상 : 18.5 ~ 22.9
 과체중 : 23 ~ 24.9
 비만 : 25.0 이상
 고도비만 : 30.0 이상
'''