# list index: list.index(value)

name = ['kim','lee','park','kim','Kim','hong','kuk'] #ASCII code: capital before lower one
print(name.index('kim'))
# print(name.index('yoo')) ValueError: 'yoo' not in list.


# LIST COMPARISON: Compare two lists
a = [1, 2, 3]
b = [1, 2, 3]
print(a == b)   # True (same content)
print(a >= b)   # True (equal)
print(a > b)    # False (not greater)


# LIST built-in FUNCTIONS: min(), max(), sum()
print(min(a), max(a), sum(a))  # 1 3 6

a = ['c', 'a', 'A', 'z']
print(min(a), max(a))  # 'A' 'z' (ASCII order: capitals before lowercase)


# 2D LISTS (Nested Lists): List inside a list
b = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(b)           # Full nested list
print(b[1])        # [4, 5, 6] (second row)
print(b[1][2])     # 6 (second row, third element)
print(b[1][-1])    # 6 (second row, last element)


# MULTIPLE LISTS COMBINED
kor = [1, 2, 3]
eng = [4, 5, 6]
math = [7, 8, 9]
names = ['Hong', 'Lee', 'Choi']
scores = [names, kor, eng, math]  # List of lists
print(scores)
