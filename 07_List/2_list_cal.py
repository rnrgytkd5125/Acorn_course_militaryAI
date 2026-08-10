#list indexing: starting from [0], last one is [-1]

#indexing: 
scores = [90, 80, 70, 100]
for i in range(len(scores)):
    print(i, scores[i])
print()

scores = [90, 80, [70, 100]]
print(scores[2], type(scores[2]))
print(scores[2][0]) # list of list indexing
print(scores[-1][-1])

#replacing
scores[-1] = 1000
print(scores)

scores[-1] = [100,300,500]
print(scores)

scores[-1][-1] = 50
print(scores)

#slicing: set the range -> [start:stop+1:step]
scores = [10,20,30,40]
print(scores[:-1])
print(scores[1:3])
print(scores[::-1])

#slicing & replacing
scores[1:2] = 2000,300 # == [2000,300]
print(scores)

scores[1] = [2000,300] #indexing replace: put index
print(scores)

scores[1:2] = [[2000,300]] # slicing replace: cut part of slicing and put in
print(scores)

#cal
a = [1,2,3]
b = [3,4,5]

print(a*10) #impossible list * or / list

print(len(a))

print(10 in a)
print(2 not in a)

