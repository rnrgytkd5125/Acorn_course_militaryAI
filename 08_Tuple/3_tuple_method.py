#tuple method

t = 'a','a','a', 'b', 'c','d','c'
print(t)


# index()
print(t.index('a'))
print(t.index('b'))
print(t.index('a',1,3))  #sequence(1~3) search 'a' in index 1~3
print(t.index('a', 3, ))  #if it don't have value in setting index, it will return error

# count()
print(t.count('a'))
print(t.count('e')) #if it don't have value in setting index, it will return 0
