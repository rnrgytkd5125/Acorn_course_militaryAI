# built-in function
'''
abs(), pow(), divmod(), min(), max(), sum(), round()
all(), any()
chr(), ord(), ascii()
bin(), oct(), hex()
int(), float(), str(), complex()
bytes(), bytearray()
list(), tuple(), dict(), set(), frozenset()
print(), input(), format()
type(), id()
range(), len(), sorted(), reversed()
zip(), filter(), map(), enumerate()
help()
isinstance()
open()
iter(), next()
repr()

추가. yield와 반복문
def even_gen(n):
    for i in range(2, n+1, 2):
        yield i

'''


# abs() - absolute value
print(abs(-10))                    # Output: 10

# min(), max(), sum() - find minimum, maximum, sum
print(min([1, 5, -10]))           # Output: -10
print(max([1, 5, -10]))           # Output: 5
print(sum([1, 5, -10]))           # Output: -4

# pow(x, y) - power (x to the power of y)
print(pow(10, 3))                 # Output: 1000

# divmod(a, b) - division with remainder
print(divmod(10, 3))              # Output: (3, 1)  → 10÷3 = 3 remainder 1


# Rounding & Type Conversion:
print(round(3.1415, 3))    # Output: 3.142 (round to 3 decimals)
print(int(3.1415))         # Output: 3 (convert to integer)


# Math Module (ceil & floor):
import math
print(math.ceil(3.14159))   # Output: 4 (round UP)
print(math.floor(3.14159))  # Output: 3 (round DOWN)


# chr() & ord() - Character/ASCII conversion:
    # chr() - 유니코드 값을 문자로 변환 (convert number to character)
print(chr(48))    # Output: '0'
print(chr(97))    # Output: 'a'
print(chr(8361))  # Output: '₩' (Korean Won)

    # ord() - 문자를 유니코드 값으로 변환 (convert character to number)
print(ord('A'))   # Output: 65
print(ord('가'))  # Output: 44032


# ascii() - ASCII representation:
print(ascii('python'))         # Output: 'python'
print(ascii('자바나'))         # Output: '\uc790\ubc14\ub098'
print(ascii(['가', 'unicode']))# Output: ['\uac00', 'unicode']


# any() & all() - Boolean checks:
    # any() - 하나라도 True이면 True (return True if ANY element is True)
print(any([True, False, False]))   # Output: True
print(any([False, False, False]))  # Output: False
print(any([0, 0, 5]))              # Output: True (5 is truthy)

    # all() - 모두 True이면 True (return True if ALL elements are True)
print(all([True, True, True]))     # Output: True
print(all([True, False, True]))    # Output: False
print(all([1, 2, 5]))              # Output: True (all truthy)


# map(function, iterable) - Apply function to each element
    # What it does: Takes a function and applies it to each element
def plus10(x):
    return x + 10

print(list(map(plus10, [1, 2, 3, 4])))
# Output: [11, 12, 13, 14]

print(tuple(map(plus10, (1, 2, 3, 4))))
# Output: (11, 12, 13, 14)

print(tuple(map(lambda x: x+10, (1, 2, 3, 4))))
# Output: (11, 12, 13, 14)


# filter(function, iterable) - Keep elements where function returns True
#    What it does: Filters elements where the function returns True
def positive(x):
    return x > 0

print(list(filter(positive, [-10, 3, 4, 0, -7, 5])))
# Output: [3, 4, 5]

print(list(filter(lambda x: x>=2, [-10, 3, 4, 0, -7, 5])))
# Output: [3, 4, 5]


# zip(iterables) - Combine multiple iterables by pairing elements
    # What it does: Pairs elements from multiple lists/tuples

print(list(zip([1, 2, 3], ['one', 'two', 'three'])))
# Output: [(1, 'one'), (2, 'two'), (3, 'three')]

print(list(zip([1, 2, 3, 10], ['one', 'two', 'three'])))
# Output: [(1, 'one'), (2, 'two'), (3, 'three')]  ← stops at shortest

print(list(zip([1, 2, 3, 10], ['one', 'two', 'three'], strict=True)))
# Output: ValueError (different lengths with strict=True)

print(list(zip(['씨장', '지킬', '먹봉이'], ['간장', '피울', '단무지'])))
# Output: [('씨장', '간장'), ('지킬', '피울'), ('먹봉이', '단무지')]


# enumerate(sequence) - Get index and element pairs -> list
print(list(enumerate(['씨장', '지킬', '먹봉이'])))
# Output: [(0, '씨장'), (1, '지킬'), (2, '먹봉이')]

help(enumerate)  # Show documentation