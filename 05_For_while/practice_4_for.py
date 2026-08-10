# 반복문(for) 연습문제
#1 >> 적당한 수입니다.

#2 >> ['12', '34', '56']

#3 >> 24

#4 >> '986531'

#5 >> -5
for i in range(5, -5, 2):
    print(i)
print()

#6 >> apple

#7 >> 0

#8
sales = [1200000, 1350000, 980000, 1520000, 1680000, 1430000]
i = 0
sum = 0
avg = 0
for y in sales:
    sum += y
    if y > 1500000:
        i += 1
print(f'sum of avenue is {sum:,}\naverage is {'{0:.0f}'.format(sum/len(sales))}\nmore than 150m is {i:,} of month')
    
#9
for i in range(5,0,-1):
    print('*'*i, end='\n')

for i in range(1,10,2):
    print('{0:^10}'.format('*'*i),end='\n')

#10
# p = int(input('how many numbers: '))
# x = 0
# y = 1
# for i in range(p+2):
#     print(x, end=' ')
#     x, y = y, x + y
# print()
p = int(input('how many numbers: '))
n = [0, 1]
n = [n[i] + n[i+1] for i in range(p+3)]
print(n)

p = int(input('how many numbers: '))
n = [0, 1]
n = n + [n.append(n[-1] + n[-2]) or n[-1] for _ in range(p)]
print(n)


#11
num = ''
plus = []
sub = []
zero = []
for i in range(0,10):
    num = str(input(f'input number{i}: '))
    if int(num) > 0:
        plus += [num]
    elif int(num) < 0:
        sub += [num]
    else:
        zero += [num]
print(f'plus: {len(plus)}\nminus: {len(sub)}\n0: {len(zero)}')