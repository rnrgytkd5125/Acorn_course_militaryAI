# 삼항연산자를 사용한 조건문(한줄 조건문)
# 변수 = true/false if (~) else ~

# over than 60 then pass, esle drop

score = int(input('enter your score: '))

'''
if score >= 60:
    result = 'pass'
else:
    result = 'drop'

print(f'{score} was {result}')

was able to compress out like the underneth
'''

result = 'pass' if score >= 60 else 'drop'

print(f'{score} was {result}')


