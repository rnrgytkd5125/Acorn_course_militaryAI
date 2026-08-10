# list comprehension

num_list = [n for n in range(10)] # list comprehension!

# p0. two integers in range of 1~10, output sum of a pair of them as list

sum = []
for x in range(1,11):
    for y in range(1,11):
        sum.append(x+y)
print(f'{sum})')
print(f'{set(sum)})')

#ref.
sum = [x + y for x in range(1,11) for y in range(1,11)]
print(sum)

# p1. a set of one main menu and one side dishes
'''
[result]
main = ['fried chicken', 'pizza', 'fried rice']
side = ['pickle', 'kimchi', 'danmuji']

'''
main = ['fried chicken', 'pizza', 'fried rice']
side = ['pickle', 'kimchi', 'danmuji']
set = {' '}
for m in main:
    for s in side:
        t = m, s
        set.add(tuple(t))
print(set)

set = [(m, s) for m in main for s in side] #list comprehension Beautiful!!!!
print(set)

set = {(m, s) for m in main for s in side} #set comprehension!!!!
print(set)

set = {m:s for m in main for s in side} #dict comprehension!!!!
print(set)

