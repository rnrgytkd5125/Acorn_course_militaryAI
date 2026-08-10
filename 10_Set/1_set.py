# set
'''
- not allowed of repition (unique)
- no sequency
- creation: set() or {}
    empty {} basically indentified as dict
    {}(set) should be, select one value more
- repeated value(key) automatically return just one value
- index X --> immutable of element(value)
- add/del O
- set cannot contain mutable data structure(list)
    possible one: tuple, float, integer, string, logic
'''

s1 = {1}
print(s1, type(s1))

s1 = {1,2,3,4,5,2,1,5}
print(s1)

s2 = {3,1,2,3,4,5,10}
print(s2)

s3 = {'apple','banana','kiwi','apple'}
print(s3)

# s4 = {1,2,s2} #unhashiable type: cannot use 'set' as a set element (unhashable type: 'set')
    # : all elements in set store and manges datas by using hashing 
    # hashing? create the address for data by hash function
        # give all datas identifier code
        # hashcode not changed

#indexing X
# s2[0]

# set cannot contain List as element
# s4 = {1,2,[1,2]}

# tuple O
s4 = {1,2,(1,2)}
print(s4)

