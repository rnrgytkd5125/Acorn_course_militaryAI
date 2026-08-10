#delete -> del() function

name = ['kim','lee','park','hong','kuk']

del(name[1]) #indexing
del(name[3:]) #slicing
name[1:4] = [] #delete by slicing

print(name)

# method deleting

# 1) del(name)
# print(name) #NameError: name 'name' is not defined

#2) None
name = None
print(name)

#3) []
name = []
print(name)
