#list_copy

name = ['kim','lee','park','hong','kuk']

#shallow copy(error)
new_names = name #shallow copy(error)
name[1] = 'hyo'
print(id(name), id(new_names)) #in list, when they are copied, then id also same!
print(name, new_names)

#correct one: deep copy
new_names2 = list(name) #correct one: deep copy
name[-1] = 'hyeon'
print(name, new_names2)
