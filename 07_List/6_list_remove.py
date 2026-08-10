# list remove method -> list.remove(value)

name = ['kim','lee','park','kim','kim','hong','kuk']
name2 = list(name)
name3 = list(name)

# remove
name.remove('kim') #what's difference with del()
# if the value has more than 2, remove the first one
n = name.count('kim')
for i in range(n):
    name.remove('kim')
print(name)

#list.pop()
print(name2.pop()) # popping out the last one; popping out the value in the list!
print(name2.pop(3)) # popping out the value of index3
print(name2)

for i in range(7):
    name3.pop()
    print(name3)

country = ["Korea", "Japan", "China"]
country.append("Remove")
print(country.remove("Remove"))