# function / method
'''
- function: set of code to do specific works
    ex) print(), int(), bin(), oct(), hex()

    ex) def print(
            *values: object,
            sep: str |(or) None = " ",
            end: str |(or) None = "\n",
            file: SupportsWrite[str] |(or) None = None,
            flush: Literal[False] = False
        ) -> None: ...

- types
    1) built in function
    2) user defined function

- structure
    : function(input value, parameter) => return(output)

def function(parameter1, 2, 3, ....)
    command1
    command2
    ....
    return output_value

    ** rule: following rule of identification
    - only use eng, num, '_'(underbar)
    - number couldnt come first
    - sep upper/lower
    - space X -> draw line(X); draw_line(O)
    - cannot use keyword
    - function name is better of describing what function will do 
    - camel case / snake case

- Function Definition and Function Call
  - Function Definition: Write necessary structure according to the function
  - Function Call: Use by writing the defined function name

____________________________________________________________
- method: object.method() -> specific object have function.
    ex) 'hello'.upper(): capitalize whole hello word
____________________________________________________________
difference? 
    - function exsist in alone, but method is defined in class
____________________________________________________________
what's good for?
- economically
- programming readible and seperate workloards
- useful to maintain programm
____________________________________________________________

'''

# definition function
def add(a, b):
    result = a+b
    return print(result)
add(1,3)

def show_hello():
    print('hello!')
result1 = show_hello()
print(result1) # None: cuz show_hello function doesnt return any value so can not put the value into variables

# Use the pass keyword when defining a function but not yet filling in its body
# for cases where you want to write the actual code later

def show_info():
    pass