# Dictionary
'''
 Dictionary is a collection of key-value pairs.
 - collective string
 - non-ordered, and indexed not by position, but by key!!!
 - item should be separated by comma.
 - Dict is constituted by key-value pairs
    1. example: {key1:value1, key2:value2, ...}
    2. constructed by {} or dict()
    3. key: unique identifier for a value, must be immutable 
        (e.g., float, integer, string, tuple, etc.)
    4. value: data associated with a key, can be of any data type

 - using in data analysis, web development, and API development
 - they are called of "hash or associative array" in the another programming Language
'''

# create dict
std = {'name':'John', 'age':25, 'major':'Computer Science', 'addr': 'seoul'}
print(std,type(std))

d = dict()
print(d,type(d))

# access dict
'''
- access value by key, if key is not exist, it will raise key error
- key:value : an item(an pair), key is unique, value can be duplicated
'''
print(std['addr'])

# add item in dict
std['tel'] = '010-1234-5678'
print(std)

std['tel'] = '010-0000-1111'
print(std)

d[1] = 'a'
d[3] = 'b'
print(d)

d[1] = '100'
d[4] = '10'
print(d)

# key is unique,
# putting the last value in the same key will overwrite the previous value

# delete item in dict
# : del d[key1, key2, ...] or pop[key]

d = {'one': 1, 'two': 2, 'three': 3}
del d['one']
print(d)

# del[d] # error!
# print(d)

# dictionary views
'''
 - actively view the dictionary's keys, values, and items
 - keys(): returns a view object that displays a list of all the keys in the dictionary
 - values(): returns a view object that displays a list of all the values in the dictionary
 - items(): returns a view object that displays a list of all the key-value pairs in the dictionary
'''

d = {'one': 1, 'two': 2, 'three': 3}
print(d)

#keys()
keys = d.keys()
print(keys, type(keys))

d['four'] = 4
print(keys, type(keys))

for key in keys:
    print(key, end=' ')
print()

# value()
values = d.values()
print(values, type(values))

for value in values:
    print(value, end=' ')
print()

#items()
items = d.items()
print(items, type(items))

for item in items:
    print(item, end=' ')
print()

#P0. create a dict having following datas.
'''
key      value
-------------------------
id      1000
name    Hong
major   Computer Science
sex     Male
# adding contact info(010-1111-1111) in the dict
# changing major to 'AI Engineering'
# deleting major in the dict
'''

std = {'id': 1000, 'name': 'hong', 'major': 'Computer Science', 'sex': 'Male'}
std['contact'] = '010-1111-1111'
std['major'] = 'AI Engineering'
print(std)
del std['major']

print(std)

# ref.
std = {}
std = dict()
std['id'] = 1000
std['name'] = 'hong'
std['major'] = 'Computer Science'
std['sex'] = 'Male'

print(std)

#p2. enter the data of a students, create dict for him.
'''
[result]
name: bangza
age: 20
major: 'AI Engineering'
'''

std = {}
for i in range(3):
    key, value = input('key: '), input('value: ')
    std[key] = value
print(std)

#ref.
student = dict()
keys = ('name', 'age', 'major')
for key in keys:
    student[key] = input(f'{key}: ')
print(student)

#p3. enter the data of 5 students, create dict for them.

#1)
keys = ('name', 'age', 'major')
students = []
for i in range(5):
    std = {} # position must be setted in for function!
    print(f"\n--- Student {i+1} ---")
    for key in keys: 
        std[key] = input(f'{key}: ')
    students.append(std)
print(students)

#2)
students = dict()
keys = ('name', 'age', 'major')
for key in keys:
    students[key] = []
print(students)

for i in range(5):
    for key in keys:
        value = [input(f'{key}: ')]
        students[key].append(value)
print(students)