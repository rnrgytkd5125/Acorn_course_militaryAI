# print() :  출력함수 (내장(built-in)함수)

print('Welcome')
print('H1', 'python')
print('apple', 'banana', 'carrot', sep='+')

addr = '서울시'
text = addr + '서교동' + '에이콘'   
# 변수 + 값, 변수 + 변수 : 변수가 문자열형인 경우 하나의 문자열로 결합
print(text)

# 문제 : 자신의 이름과 나이 출력하기
# 이름과 나이는 변수로 저장
name = '이호석'
age = 26
text = '이름:' + name + '나이:' + str(age)
print(text)

#포맷(format) 코드 사용 : 
# %s (문자열), %f(실수형), %c(문자), %d(정수형), %o(8진수), %x(16진수)

print('이름:%s 나이:%d' % (name, age))

num1 = 10
num2 = 3.141592

# format() 함수

print(format(num1, '10d'))
print('%10d' % num1)

print(format(num2, 'f'))
print(format('%f' % num2))
print(format(num2, '15.2f'))
print('%6.2f' % num2)

# 문자열.format()
print('num1={0}, num2={1}'.format(num1, num2))
print('num2={1:5.2f}, num1={0:3d}'.format(num1, num2))


# fstring을 이용한 포맷 : f' {변수:포맷서식} {}'
print(f'num2={num2:5.2f}, num1={num1:3d}')

print("%05d" % 543)