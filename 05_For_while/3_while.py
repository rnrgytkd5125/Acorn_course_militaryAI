# while: looping till meet the conditions

'''
while(fuc):
    looping
    break(con: false) => amend/dec

# infinite loop
while(true):
    looping
    break(con: false) => amend/dec
'''

#1. sum of ints from 1 to 10
'''
total = 0
for i in range(1,11):
    total = total + i
'''
'''
total = 0
i = 1
while i <= 10: # < 11:
    total += i
    i += 1 # i = i + 1
print(f'i={i}, total={total}')


# for fuction
for var in range(start, end+1, step):

# while fuction
var = start
while var < e/v+1: or var =< e/v
    looping
    var += steps
'''

# p2. chose the int what you want, and sum of mutiple of that from 1~100

#for fuction
sum = 0
n = int(input('choose num: '))
for i in range(1,101):
    if i % n == 0:
        sum += i
print(f'{n}, {sum}')

#while fuction
sum = 0
i = 1
n = int(input('choose num: '))
while i <= 100:
    if i % n == 0:
        sum += i
    i += 1
print(f'the sum of multipile {n} is {sum}')

#p3. keeping input the one-sided ints, output that num, but enter the 7 then end.

i = 0
while i < 10:
    i = int(input('enter the num: '))
    print(i)
    if i == 7:
        break
    elif i >= 10:
        print('error')

# ref(p3)
'''
num = ''
while num != 7:
    print(num)
    num = int(input('enter the num: '))
'''
'''
status = true
while status:
    n = int(input('enter the num: '))
    if n == 7:
        print('end')
        status = false
    else:
        print(f'entering num: {n}')

num = int(input('enter the num: '))
while num != 7:
    num = int(input('enter the num again: '))
print(num, 'end')

'''

