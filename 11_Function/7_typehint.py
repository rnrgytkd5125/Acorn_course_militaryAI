#type hint
'''
- python is dynamic typing lang, so no need to set a type unlike static one
- type hint useful in
    ✓ Helps with auto-complete in IDE
    ✓ Catches errors early (IDE warns you)
    ✓ Makes code easier to understand
    ✓ Helps when working with others
    
_________________________________________________________________
bin()
def bin(number: SupportsIndex,) -> str

Return the binary representation of an integer.

>>> bin(2796202)
'0b1010101010101010101010'
_________________________________________________________________
input()
def input(prompt: object = "",) -> str(return)

Read a string from standard input. The trailing newline is stripped.

The prompt string, if given, is printed to standard output without a trailing newline before reading input.

If the user hits EOF (*nix: Ctrl-D, Windows: Ctrl-Z+Return), raise EOFError. On *nix systems, readline is used if available.

'''

# Basic types: literal 
def greet(name: str) -> str:           # str (text)
    return f"Hello {name}"

def add(a: int, b: int) -> int:        # int (number)
    return a + b

def is_active(flag: bool) -> bool:     # bool (True/False)
    return flag

def get_average(nums: list) -> float:  # float (decimal)
    return sum(nums) / len(nums)

def is_even(x: int) -> bool:
    r = f'{x} is even' if x % 2==0 else print(f'{x}is not even')
    return r
is_even(3)

def is_even(x: int) -> bool:
    return x%2==0
print(is_even(3))

def cal(price:int, count:int, discount:float) -> float: 
    return price * count *(1-discount)

def avg_list(a:list[int]) -> float:
    return sum(a)

print(avg_list([1,2,3]))

def name_list(a:list[str]) -> str:
    return ','.join(a)

print(name_list(['hong', 'kuk']))

def get_pos() -> tuple[int, int]:
    return 10, 20

def student() -> tuple[str, int]:
    return ('Lee', 20)

def get_score() -> dict[str, int]:
    return {'Lee': 100, 'choi': 90}

# def get_unique(x:str) -> set[str]:
#     {x}.update(x)
#     return set(x)

# print(get_unique(10))

# use typing module
# - Any: Any literal ok
# - Union:
# - Optional: 
# - Callable: 

from typing import Any, Union, Optional, Callable
def show(data:Any) -> None:
    print(data)

show((10, 20, 30))

# Union
def squaure(x: int | float):
    return x**2
def squaure(x: Union[int,float]):
    return x**2

# Optional
def print_name(name: str|None):
    print(name)
def print_name(name: Optional[str]):
    print(name)
def print_name(name: str = 'kang'):
    print(name)

print_name()
print_name('hong')

# Callable
# syntax: Callable[[input_types], return_type]

def cal(func:Callable[[int, int], int], # a function that takes 2 ints and returns 1 int
        a: int, b:int):
    return func(a,b)

print(cal(add, 3, 5))

#destoring:


#p0. input two int or float, output multiply them(set type hin and docstring)
def multiply(x:int, y:int) -> int:
    """
    Calculate multiply value of two integers
    Args:
        x, y
    Returns:
        multiply
    """
    return x * y
print(multiply(2,3))

#p1. input list of integers, output maximum one
def find_max(x:list[int])->int:
    return max(x)
print(find_max([1,2,3]))    

#p2. input dict of storing name and scores, output avg
def score_avg(data:dict[str:int]) -> int:
    avg = list(data.values())
    return sum(avg)/len(avg)

student_scores = {'kim': 96, 'Lee':100, 'choi':80}
print(score_avg(student_scores))

#p3. plus and mul of two num
def cal(func: Callable[[Union[int, float], Union[int, float]], int|float], 
        a: int, b: int):
    return func(a, b)  # ← Actually call the function

print(cal(lambda a, b: a + b, 2, 3)) 
print(cal(add, 2, 3))
print(cal(multiply, 2, 3))
