#creation module

def add(a:int|float, b:int|float) -> int|float:
    return a + b

def sub(a:int|float, b:int|float) -> int|float:
    return a - b
def mul(a:int|float, b:int|float) -> int|float:
    return a * b
def div(a:int|float, b:int|float) -> int|float:
    if b != 0:
        return a / b
    else:
        return 'X'

if __name__ =='__main__': # __name__ variable is sys vars, storing current module name or __main__ value
    a, b = 10, 3
    print(add(a, b))
    print(sub(a, b))
    print(mul(a, b))
    print(f'{div(a, b):.1f}')

print(__name__) # -> __name__/ to separate with others