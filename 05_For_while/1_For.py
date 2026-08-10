# loop
#  : looping the conditions, only if there's matched the if function.

'''
for: statical loop.
while: loop in the matched conditions.
'''

# for
'''
for variable in list or range:
    looping sentences(including variables)

for name in list([])
    print(name)    

for i in range(0, 10):  # 0 ~ 9    
    print(i, end=' ' #/n X)

range(start, stop, step)
ex) range(0,10,2) - 0 ~ 9, per 2 steps
'''
'''
Q1, why do so, for loop function, after "in" what kind of element is able to come?

A: Great question! After in in a for loop, you need something iterable — something you can loop through.

Iterables (things you CAN loop through):

Strings: for char in "hello" → each character one by one
Lists: for item in [1, 2, 3]
Ranges: for i in range(5)
NOT iterable (things you CANNOT loop through):

Integers: for x in 5 ❌ (This is your error!)
Floats: for x in 3.14 ❌
For your code:

a is a string (from input()), so it's iterable ✓
When you do for digit in a:, each digit is one character from that string
Then you convert that character to int() inside the loop
Does this clarify it?


'''

for i in [1,2,3,4,5,6,7,8,9,10]:
    print(i, end = ' ')
print()

for i in range(1,10):
    print(i, end=' ')
    print() #above sentence break.

for i in range(10):
    print(i, end=' ')
print()

for i in range(1,10,2):
    print(i, end=' ')
print()

result = ''
for fruit in ['apple', 'banana', 'mango']:
    result += fruit + ' '
print(result)

for i in range(0,10,3):
    print('welcome', end = ' ')
print()

for _ in range(0,10,3): # when not using the variables for looping, u can use the '_' for replacing the variables
    print('welcome', end = ' ')
print()

# p1. sum of 1~100
total = 0
for i in range(1,101):
    total = total +i
print(total)


# p2. input two ints and sum values between two int
'''
ref.
num1: 3
num2: 30
3 ~ 30 sum value
'''

num1 = int(input('num1: '))
num2 = int(input('num2: '))
sum = 0
if num1 > num2:
    for i in range(num2, num1+1):
            sum = sum + i
else: 
    for i in range(num1, num2+1):
        sum = sum + i
print(f'the sum of {num1} to {num2} is {sum}')

#reference
num1 = int(input('num1: '))
num2 = int(input('num2: '))
sum = 0
if num1 < num2:
    minV, maxV = num1, num2
else:
    minV, maxV = num2, num1
for i in range(minV, maxV+1):
        sum += i
print(f'the sum of {minV} to {maxV} is {sum}')


# p3. sum of mutiples of 3 among  two ints
a, b = int(input('a: ')), int(input('b: '))
sum = 0
text = ''
for i in range(a, b+1):
    if i % 3 == 0:
        sum += i
        text += str(i) + ' '
print(sum)

# p4. count down
''' 
ref.
starting num: 7
7 6 5 4 3 2 1, start!
'''
a = int(input('enter num what you want: '))
for i in range(a, 0, -1):
    print(i, end=' ')
print('and start!')

#p5. break 74359 won into coin and dollars, what counts on it
money = 74359
for i in [50000, 10000, 5000, 1000, 500, 100, 10, 1]:
    count = money // i
    money = money % i
    print(f'{i}, {count}', end=' ')
