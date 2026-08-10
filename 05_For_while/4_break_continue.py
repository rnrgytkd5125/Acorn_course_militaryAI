# break(stepping out the loop) / continue()
# control the looping flow

#p0. making looping till inputing 'x'
'''
result)
trap the looping
input x to end : a
trap the looping
input x to end : y
trap the looping
input x to end : z
trap the looping
input x to end : x
'''

while True:
    print('trap in the loop!')
    answer = input('input x to end:  ')
    if answer == 'x':
        break
print('out!!!!!')

#continue

#p0. output odd 1~10 

#for func
for i in range(1,11,2):
    print(i, end = ' ')
print()

#while func
i = 0
while i <= 10:
    if i % 2 == 1:
        print(i, end = ' ')
    i += 1
print()

i = 1
while i <= 10:
    print(i, end=' ')
    i += 2
print()

#p0. output 1~10, if end, break once and step to next loop
i = 0
while i < 10:
    i += 1
    if i % 2 == 1:
        continue
    print(i, end = ' ')
print()
