# set cal & method


print('-'*20)
print(f' add() / update() # plus X --> print(s1 + s2) X')
print('-'*20)
s1 = {1,2,3}
s1.add(13)
print(s1) 

s1 = {1,2,3}
s2 = {3,6,1}
s1.update(s2)
print(s1)


print('-'*20)
print(f'clear() / discard() / pop() / remove()')
print('-'*20)
s1.clear()
print(s1)

s1 = {1, 2, 3, 6, 13}
s1.discard(3)
s1.discard(30) # if dont have value, return whole
print(s1)
print(s1)

s1 = {1, 2, 3, 6, 13}
s1.remove(3)
# s1.remove(30) # if dont have value, keyerror oucurred
print(s1)

s1 = {1, 2, 3, 6, 13}
print(s1.pop())
print(s1)


print('-'*20)
print(f'union, intersection and difference set')
print('-'*20)
s1 = {1,2,3}
s2 = {3,6,1}
# union set: A|B, A.union(B)
print(s1.union(s2))
print(s2.union(s1))


# intersection set: A&B, A.intersection(B)
print(s1&s2)
print(s1.intersection(s2))

# differetial set: A-B, A.difference(B)
print(s1 - s2)
print(s1.difference(s2))