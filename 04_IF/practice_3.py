#1
score = 55
if score >= 60:
    print("pass")
elif score >= 40:
    print("unpassed, but not drop")
else:
    print("dropped")


#2
a, b, c = map(int, input().split(','))

if a > b and a > c:
    result = a
elif b > a and b > c:
    result = b
else:
    result = c

print(f'the largest one is {result}')


#3
a = int(input('choose which one: '))
if a == 1:
    result1 = 'rec'
elif a == 2:
    result1 = 'tri'
else:
    result1 = 'sir'


if a == 1:
    w = int(input('width: '))
    h = int(input('height: '))
    if w > 0 and h > 0:
        result = w * h
    else:
        result = 'error'
elif a == 2:
    w = int(input('width: '))
    h = int(input('height: '))
    if w > 0 and h > 0:
        result = w * h * 0.5
    else:
        result = 'error'
else:
    r = int(input('r: '))
    if r > 0:
        result = r ** 2 * 3.14
    else:
        result = 'error'
print(f'{result1} is {result}')

#4
hong, lee = str(input('hong: ')), str(input('lee: '))

if hong == lee:
    print('draw')
else:
    if hong in ('rock', 'paper') and lee in ('rock', 'paper'):
        print(f'the winner is {'hong' if hong == 'paper' else 'lee'}')
    elif hong in ('rock', 'scissor') and lee in ('rock', 'scissor'):
        print(f'the winner is {'hong' if hong == 'rock' else 'lee'}')
    elif hong in ('paper', 'scissor') and lee in ('paper', 'scissor'):
        print(f'the winner is {'hong' if hong == 'scissor' else 'lee'}')


#5
a = int(input('how to pay? '))
if a == 1:
    result = 'cash'
elif a == 2:
    result = 'card'
else:
    result = 'choose anohter one'
print()
amount = ''
discount_per = ''
if a == 1:
    amount = int(input('amount: '))
    discount_per = int(input('discount'))
    discount_amount = amount * discount_per
    print(discount_amount)
else:
    amount = int(input('amount: '))
    discount_per = int(input('discount'))
    discount_amount = amount * discount_per
    print(discount_amount)
print()

#6
hex_char = input("16진수 한 글자 입력: ")

if hex_char in '0123456789':
    print(hex_char)
elif hex_char == 'a':
    print(10)
elif hex_char == 'b':
    print(11)
elif hex_char == 'c':
    print(12)
elif hex_char == 'd':
    print(13)
elif hex_char == 'e':
    print(14)
elif hex_char == 'f':
    print(15)
else:
    print("16진수가 아닙니다")

num = input('')
if len(num) == 1: # 16bit should be one side letter!
    if '0' <= num <= '9' or 'a' <= num <= 'f' or 'A' <= num <= 'F':
        decimal = int(num,16)
        print(decimal)
    else:
        print('its not hex')

#ref1)
num = input('')
if len(num) == 1:
    if num.isalpha():
        num = num.lower()
    if num in '0123456789abcdef':
        decimal = int(num,16)
        print(decimal)
    else:
        print('its not hex')