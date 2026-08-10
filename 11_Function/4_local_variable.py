# local variable / global variable
'''
# local variable
- Variable defined inside a function
- Can only be used inside the function
- Created when function is called, destroyed when function ends → Cannot be used afterward
'''

def show():
    a = 1   #a: local variable
    print(a)

a = 100      #a: global variable
print(a) 
show()

def show2(a):
    a = a + 1
    print(a)

show2(10)
print(a)

'''
# global variable
- Created outside any function
- When variables with the same name exist outside and inside a function,
  they are recognized as different variables (principle)
- To change a global variable's value inside a function: use global keyword
'''
a = 1
def show3():
    c = a + b  # a,b = gloabal ; c = local variable
    print(a,b,c)

b = 2
show3()
print(a, b)

def add2():
    a = a + 1  # a: global variable, unboundlocalError
    c = a + b
    print(a, b, c)

# add2()

# To change a global variable's value inside a function
# local var prior to global one

def add2():
    global a
    a = a + 1  # a: global variable, use global keyword
    c = a + b
    print(a, b, c)

add2()

def sub(x, y):
    global a  # for using a as global one
    a = 7     # but, according the rule(local > global inside), a transformed as local one
    x, y = y, x # Substitution
    b = 3   
    print('inside of function')
    print(a, b, x, y)

a, b, x, y = 1, 2, 3, 4  # global vars
sub(x, y) # x, y : local vars
print('outside of function')
print(a, b, x, y)

# list conferred into func
'''
Passing Lists to Functions:

• Lists are MUTABLE (changeable)
  - If you modify the list inside a function, the ORIGINAL is changed too

• Solution: Use copy() method
  - Create a copy before passing
  - Modifying the copy won't affect the original
'''
def show_list(my_list): #my_list: local --> shallow copy
    my_list = my_list.copy()   # --> deep copy
    my_list = list(my_list)    # --> deep copy
    print(f'inside of func: {my_list}, {id(my_list)}')
    my_list[-1]=1000000

my_list = [1,2,3,4] # global
show_list(my_list)

print('outside of func')
print(my_list, id(my_list))



#dict conferred into func
'''
Passing Dictionaries to Functions:

• Dictionaries are MUTABLE (changeable) - same as lists

• If you modify the dictionary inside a function,
  the ORIGINAL is also changed

• Solution: Use copy() method
  - Create a copy before using it
  - Modifications won't affect the original
'''

def show_dict(info):
    print('inside', info, id(info))
    info = info.copy()
    info['name'] = 'kuk'

info = {'name':'hong', 'age':30}
show_dict(info)
print('ouside', info, id(info))


#global vs nonlocal variables
'''
global:
  - Refers to variables in GLOBAL scope (outside all functions)
  - Used to modify global variables inside a function

nonlocal:
  - Refers to variables in ENCLOSING scope (outer function, not global)
  - Used in nested functions to access/modify outer function's variables
  - Cannot reach global scope directly
'''

x = 100  # Global

def outer():
    x = 10  # Outer function's local variable
    
    def inner():
        nonlocal x  # Refers to outer()'s x (not global x)
        x = x + 1   # Modifies outer()'s x
        print(x)    # Prints: 11
    
    inner()
    print(x)  # Prints: 11 (outer's x changed)

outer()
print(x)  # Prints: 100 (global x unchanged)


# def outer():
#     x = 10  # Outer function's variable
    
#     def inner():
#         x = x + 1  # ❌ UnboundLocalError!
#         print(x)
    
#     inner()

# outer()