# 반복문(while) 연습문제
from random import randint #random: moudule, randint(function) = output random ints(range)
#1-1 >> 5

#1-2 >> 1000

#2 >> 6

#3
n = int(input('enter the num: '))
while n != 7:
    n = int(input('again!: '))
    if n == 7:
        print('7! end!')
        break

#4/////// again!
decimal = int(input('input decimal: '))
bin = '0b'
remainder = ''
while decimal > 0:
    r = decimal % 2
    decimal = decimal // 2
    remainder = str(r) + remainder
print('2bit is 0b'+remainder)

#5
num = randint(1,100)
a = int(input('guess num: '))
while num != a:
    if a > num:
        print('down')
    elif a < num:
        print('up')
    a = int(input('wrong, guess again!: '))
    continue
if num == a:
    print(num, 'you correct!')

#6
count = 0
while True:
    dice = {randint(1, 6) for _ in range(6)} # remove repitition
    count += 1
    if len(dice) == 1: # remove repitition
        break
print(count, dice)

#7
money = int(input('put the money: '))
cost = 2000
count = 0
while money >= cost:
    money -= cost # result = money - cost -> money keep the value input at first.
    count += 1
    print(f'you have {count} song, {money}left')
    if money < cost:
        print('not enough!')
        break