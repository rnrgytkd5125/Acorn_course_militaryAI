# parameter
'''
- parameter: input value
- argument: actual value when calling the function

- Parameter Data Type: All Python data types can be used
- Number of Parameters: Can use 0 or more
- Setting Default Values: parameter=value => default value becomes the parameter
- Order of Parameters: Input order must follow the order of required definition
  => Positional Arguments (position arguments)
        : Method of distinguishing by position when calling a function
  => Keyword Argument (keyword argument): parameter_name = value
        : When defining a function, use keyword (parameter) to distinguish arguments
        : The position of arguments has no relation to parameter order

- Can set default values for parameters => Next is parameter

'''
def add(a, b): # a, b: parameter
    result = a+b
    return print(result)
add(1,3) # 1, 3: argument

#p1. return the avg of three arguments.
def get_avg(x, y, z):
    return print(f'{(x + y + z)/3:.0f}')

kor = 100
eng = 80
math = 85
get_avg(kor, eng, math)

#p2. sum of two value
def add1(a, b): 
    return a+b
#p3. sum of three value
def add2(a, b, c): 
    return a+b+c
#p4. sum of four value
def add3(a, b, c, d): 
    return a+b+c+d

# iterable parameter:
#   - type: *args(tuple), **args(dict)
print('-'*20)
print('iterable parameter: *args')
def add4(*a): # the unpacking operator for variable-length arguments!
    if len(a)>0:
        total = 0
        for i in a:
            total += i
        return total
    else:
        return 'pls input value: '
print(add4(1, 2, 3, 4))
print('-'*20)

print('iterable parameter: **args')
def info(**args):
    print(args, type(args))
    for k, v in args.items():
        print(k, v)

info(id='123', name='Hong')
info(id='456', name='Kuk', age=30)
print('-'*20)
print()


# default parameter
'''
- set default value of parameter
'''
def greeting(name, msg):
    print(f'{name}, {msg}!')
greeting('hong', 'hello')

# defalut parameter couldn't be positioned first one
def greeting(name, age=4, msg='Hello'): # -> def greeting(msg='Hello', name):
    print(f'{name}, {age}, {msg}!')
greeting('hong')
greeting('hong', 'bye')

#keyword argument: function(parameter name = value)
# Positional Arguments)
def sub(a, b, c):
    return a-b + c
print(sub(10, 5, 2)) # 10 -> a, 5 -> b
#keyword argument)
print(sub(b=10, a=5, c=1)) # 10 -> b, 5 -> a

# compounding of positonal and keyword argument
#       -> but! postional is behind keyword argument
print(sub(10, c=10, b=5)) # print(sub(10, c=10, 5)) X
