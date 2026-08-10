# list adding method

name = ['kim','lee','park','hong','kuk']
name2 = list(name)

# append
name.append(['kim', 'hyeon'])
# name.append('kim', 'hyeon') #list.append() takes exactly "one argument" (2 given)
name.append('kim')
print(name)

# insert(index, value): in specific index insert the value.
name2.insert(2, 'yoo')
name2.insert(-1, 'yoo')
name2.insert(len(name), 'yoo')

print(name2)

# list.extend(list1): the list extended into list1 by adding list1's value
name = ['kim','lee','park','hong','kuk']
name.extend(['yoo','hyeon'])
name.append(['yoo','hyeon'])
print(name)
