# Dictionary method
'''
- get(key[, x]): if have selected key, then return key, if don't have key return x 
- setdefault(key[, x]): same as get()
- copy(): copy dict as dict
          -> new_dict = dict.copy()
- update(): every culums will be updated of dictionary B
            -> dictA.update(dictB)
- pop(key): poping out the key
- popitem(key, value): return tuple item.
- clear(): delete all.
'''

# get

d = {'one':1, 'three':3, 'two':2}

value = d['two']
print(value)

value = d.get('two')
print(value)

value = d.get('four') # if dont matched the key in dict, return "None"
print(value)

value = d.get('four', 4)
print(value)
print(d) # but, it didn't update for it

# setdefault
value = d.setdefault('four', 4)
print(value) #adding the new items in original one
print(d)

# copy
d2 = d.copy()
print(d)
print(d2)

d['six'] = 6
print(d, d2)

# update
d3 = {'nine':9, 'ten':10}
print(d3)

d.update(d3)  # d + d3
print(d)

d.update({'two':20, 'nine':None})
print(d)

d.update({'two':20, 'nine':9})
print(d)

# pop
print(d.pop('nine')) #del(d['nine'])
print(d)

#popitem
print(d.popitem()) # if you don't set the specific key, return last one.

key, value = d.popitem()
print(key, value)
print(d)

#clear
d.clear()
print(d) # == {}

#P0. using following dict, ouput the student grade
student = {'Lee':96, 'Choi':85, 'Bang':100}

#1. output all students
for name, score in student.items():
    print(name, score)

#2. avg 
print(f'{sum(student.values())/3:.1f}')

print(list(student.values()))
total = 0
for score in student.values():
    total += score
print(f'{total/len(student):.1f}')

#3. highest one
print(max(student.values()))
print(max(student, key=student.get))

student = {'Lee':96, 'Choi':85, 'Bang':100}

scores = list(student.values())
max_value = scores[0]
for i in range(1, len(scores)):
    if scores[i] > max_value:
        max_value = scores[i]
print(max_value)

max_name = []
for name in student.keys():
    if student[name] == max_value:
        print(name)
        max_name.append(name)
print(max_name)

#4. 'Bang' student's grade to 90
student.update({'Bang':90})
print(student)

#5. delete data of 'Lee'
student.pop('Lee')
print(student)

student = {'Lee':96, 'Choi':85, 'Bang':100}

for i in range(len(student)):  # clear
    name, score = student.popitem()
    print(i+1, name, score)
print(student)