# return

'''
- Use of return Statement
- When return is not used, the function returns None
- Multiple data types can follow return
  : numbers, booleans, strings, lists, tuples, dictionaries, etc.

'''

def add():
    num1 = int(input('num1: '))
    num2 = int(input('num2: '))
    return num1 + num2

result = add()
print(result)

# return statement only one!
def multi_return():
    return 1
    return 2
    return 3
print(multi_return())

# type of data: integer, float, str, bool, dict, tuple, list
def return_int():
    return 10 or 3.14
result = return_int()
print(result, type(result))

def return_str():
    return 'hello'
result = return_str()
print(result, type(result))

def return_bool():
    return True
result = return_bool()
print(result, type(result))

def return_tuple():
    return 1, 2, 3
result = return_tuple()
print(result, type(result))

def return_list():
    return [1, 2, 3]
result = return_list()
print(result, type(result))

def return_dict():
    d = {1:'one', 2:'two', 3:'three'}
    return d
result = return_dict()
print(result, type(result))

#p1. create def: input width and heigh, Returns the area and perimeter
'''
function_name: get_rectange()
return
    width: 10
    height: 20
    area: 200
    perimeter: 60
'''

# def get_rectange():
#     w, h = int(input('width: ')), int(input('height: '))
#     area = w * h
#     perimeter = 2 * (w+h)
#     return print(f'area is {area}, perimeter is {perimeter}')

# get_rectange()

def get_rectange():
    w, h = int(input('width: ')), int(input('height: '))
    return w, h

w, h = get_rectange()
print(f'area is {w * h}, perimeter is {2 * (w+h)}')


# p2. Define and call a function that:
# - Receives product price and order quantity as input
# - Calculates the order amount
# - Returns the order amount

'''
Function name: order()
Function call example:
  Enter product price: 1000
  Enter order quantity: 5
  ---------------------
  Product price: 1000 won
  Order quantity: 5 units
  Order amount: 5000 won
'''

# def order():
#     price = int(input('enter product price: '))
#     quantity = int(input('enter orde quantity: '))
#     amount = price * quantity
#     return print(f'product price: {price}won\norder quantity: {quantity}unit\norder amount: {amount}won')
# print('-'*20)
# order()

def order():
    price = int(input('enter product price: '))
    quantity = int(input('enter orde quantity: '))
    return price, quantity

p, q = order()
print("-"*20, f'product price: {p}won\norder quantity: {q}unit\norder amount: {p * q}won'"-"*20, f'product price: {p}won\norder quantity: {q}unit\norder amount: {p * q}won', sep='\n')