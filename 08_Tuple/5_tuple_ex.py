# 2D tuple

tt = ((1, 2), (3, 4), (5, 6))
print(tt)

# accessing elements in a 2D tuple
print(tt[0][0]) # 1
print(tt[1][1]) # 4
print(tt[2][0]) # 5

#P0.output: all of elements in a 2D tuple
'''
1 2 
3 4
5 6
'''
for i in range(len(tt)):
    for j in range(len(tt[i])):
        print(tt[i][j], end=' ')
    print()

# for t_r in tt:
#     for x in t_r:
#         print(x, end=' ')
#     print()


#p1: data 40 added in tuple
tt = (10,20,30)
tt = tt + (40,)
print(tt)

#another way to add data in tuple
tt = tt[:3] + (40,)
print(tt)

#another way to add data in tuple
tt = (10,20,30)
t2 = tuple([40])
tt = tt + t2
print(tt)

#another way to add data in tuple
tt = (10,20,30)
tt = list(tt)
tt.append(40)
tt = tuple(tt)
print(tt)

'''
'utilizing tuple in practiece environment'
1. storing immutable data: preserve security
    : GPS coordinates, passwords, RGB
2. multiple turn return values
    : functions can return multiple values as a tuple
3. using tuples as dictionary keys
    : tuples can be used as keys in dictionaries, while lists
    : ex) (120, 80) : 'tank', (100, 60) : 'car'
4. database search
    : tuples can be used to represent rows in a database table, allowing for efficient searching and filtering of data
5. multiple variable unpacking
    : tuples can be used to unpack multiple values into separate variables, making it easier to work with complex data structures
6. AI/data analysis
    : shape, size data
    : tuples can be used to represent data points in machine learning and data analysis, allowing for efficient processing and analysis of large datasets
'''

