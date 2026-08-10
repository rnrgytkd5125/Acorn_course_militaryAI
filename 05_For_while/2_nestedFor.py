#nested loop
# for in for

for i in range(1, 6):
    for n in range(10, 16, 5):
        print(f'({i}, {n})', end=' ')
    print()

#p1.mutiple game: input specific layer, output result
'''
ref.
input: 2
2 * 1 = 2
...
2 * 9 = 18
'''

a = int(input('pls input: '))
for i in range(1,10):
    # result = a * i no need
    print(f'{a}*{i}={a * i}', end= ' ')
print()

#reference
dan = int(input('pls input: '))
for n in range(1,10):
    print(f'{dan} * {n} = {dan*n}')
print()

#p2.mutiple game: input specific layer, output: whole layer' result
'''
ref.
input: 2
2 * 1 = 2
...
2 * 9 = 18
...
9 * 9 = 81
'''

for i in range(2, 10):
    for n in range(1, 10):
        # result = i * n
        print(f'{i} * {n}={i * n}', end=' ')
    print()

#ref.
for n in range(1,10):
    for dan in range(2,10):
        print(f'{dan} * {n} = {dan*n}', end = '\t') #\t = tap