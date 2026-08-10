# if elif else context

'''
if condition1(true/false)
    command
elif:
    command
else:
    command

 '''

#if ~ if ~ else: 
'''

if condition1(true/false):
    if input:
        output
    
'''

# p1. set the int, figure our +,-,0.

num = int(input('put int: '))
if num > 0:
    print('+')
elif num<0:
    print('-')
else:
    print('0')

# p2. get three of a int, excel out the smallest one
# tip: better of making core var
# num_least = num1 



num1 = int(input('num1: '))
num2 = int(input('num2: '))
num3 = int(input('num3: '))
# num1, num2, num3 = int(input()), int(input()), int(input())

if num1 < num2 < num3:
    print(num1)
elif num3 < num2 < num1:
    print(num3)
else:
    print(num2)

#reference
num1, num2, num3 = int(input()), int(input()), int(input())

if num1 < num2 and num1 < num3:
    minNum = num1
elif num2 < num3:
    minNum = num2
else:
    minNum = num3

print(f'the least one is {minNum} among {num1}, {num2}, {num3}')

# p3, rock, scissor, paper: who's the winner between two persons(hong, lee)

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


# reference



#p4. enter the score(0~100), output the GPA
'''
over than 90: A
over than 80: B
over than 70: C
over than 60: D
less than 60: F
'''
#furthering up: trans from GPA to score
'''A: 5, B:4, C:3, D:2, F:1, otherelse in error'''

score = int(input('enter your score: '))

if score >= 60:
    if score >= 90:
        result = 'A'
    elif score >= 80:
        result = 'B'
    elif score >= 70:
        result = 'C'
    elif score >= 60:
        result = 'D'
else:
    result = 'F'

if 'A' <= result <= 'F':  #in string, be able to give some 'range'.
    if result == 'A':
        result1 = '5'
    elif result == 'B':
        result1 = '4'
    elif result == 'C':
        result1 = '3'
    elif result == 'D':
        result1 = '2'
    elif result == 'F':
        result1 = '1'
else:
    result1 = 'error'

print(f'your GPA is {result} and your score is {result1} ')




#p5. cal BMI index, and output result according ref.

'''
ref.
lower: less than 18.5
normal: 18.5~22.9
higher: 23~24.9
fat: 25~
higher fat: 30~
'''
w, h = float(input()), float(input())
BMI = w / h ** 2
