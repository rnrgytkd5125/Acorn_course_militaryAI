#tuple packing and unpacking
'''
packing: putting multiple values into a single variable
unpacking: extracting values from a single variable into multiple variables
'''
t = 1, 3.14, 'hello'
print(t)

x, y, z = t
print(x, y, z)
# x, y, z = 1, 2, 3 -> 



#extended unpacking
t = (1, 2, 3, 4, 5)
#a, b = t #error: too many values to unpack (expected 2)

a, *b = t #unpack the first value into 'a' and the rest into 'b' 
          # and "list 'b'" will be created
print(a)
print(b)

*a, b = t
print(a) # == [1, 2, 3, 4]
print(b) # == 5

a, *b, c = t
print(a, b, c) # == 1 [2, 3, 4] 5

# *a, *b, c = t  # error: two starred expressions in assignment
# print(a, b, c) 

# *a = t # starred assignment target must be in a list or tuple
