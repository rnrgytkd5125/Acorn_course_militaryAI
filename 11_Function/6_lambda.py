'''
What is Lambda?

Lambda is a small anonymous function (no name).
- Small = simple, one-line functions only
- Used for simple operations without defining a full function

Syntax:  lambda <parameter>: expression(body)

Examples:
  lambda x: x + 1           # Add 1 to x
  lambda a, b: a + b        # Add a and b
  lambda x: x * x           # Square of x
'''

# Compare: Regular function vs Lambda
print("=== Regular Function ===")
def add(a, b):
    return a + b

print(add(3, 5))  # Output: 8

print("\n=== Lambda Function ===")
add_lambda = lambda a, b: a + b
print(add_lambda(3, 5))  # Output: 8

# Same result, but lambda is shorter!

print("\n=== More Examples ===")

square_lambda = lambda x: x * x
print(square_lambda(10))  # Output: 100

# Lambda without storing in variable (use directly)
result = (lambda x: x * x)(5)
print(result)  # Output: 25

result = (lambda x, y: x * y)(5, 10)
print(result)  

result = (lambda x, y=29: x * y)(5)
print(result)  

result = lambda x=10, y=20: x + y
print(result()) # result() != result

'''
# WITHOUT "()" -> stores the function
result = lambda x=10, y=20: x + y
print(result)  # <function <lambda> at 0x...>  ❌

# WITH "()" - calls the function
result = lambda x=10, y=20: x + y
print(result())  # 30  ✓
'''

print("\n=== When to use Lambda ===")
# Lambda is useful with map(), filter(), sorted(), etc.

numbers = [1, 2, 3, 4, 5]

# Using map() with lambda
squared = list(map(lambda x: x ** 2, numbers))
print(squared)  # Output: [1, 4, 9, 16, 25]

print(list(map(lambda x:x+10, [1,2,3])))

# Using filter() with lambda
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # Output: [2, 4]

# Using sorted() with lambda
data = [('John', 25), ('Alice', 30), ('Bob', 20)]
sorted_by_age = sorted(data, key=lambda x: x[1])
print(sorted_by_age)  # Sorted by age

#p1. list of integers, extract the even int and make list of them

num = [1,2,3,4,5,6,7,8,9]

def even_identifier():
    evens = list(num)
    for x in evens[:]:
        if x % 2 == 1:
            evens.remove(x)
    return evens

print(even_identifier())

evens = list(filter(lambda x: x % 2 == 0, num))
print(evens)

#p2. the same index elements in two list plus each others, and create list and return
list1 = [1,2,3]
list2 = [10,20,30]
def index_sum():
    return [list1[i] + list2[i] for i in range(len(list1))]
print(index_sum())

# def index_sum():
#     sum_list = []
#     for i in range(len(list1)):
#         for z in range(len(list2)):
#             sum = list1[i] + list2[z]
#             sum_list.append(sum)
#         return sum_list

# print(index_sum())

'''
my_list = [1, 2, 3]

result = my_list.append(4)      # ❌ Don't do this! result = None
result = my_list.remove(1)      # ❌ Don't do this! result = None
result = my_list.sort()         # ❌ Don't do this! result = None
result = my_list.clear()        # ❌ Don't do this! result = None

my_list.append(4)               # ✓ Correct
my_list.remove(1)               # ✓ Correct
my_list.sort()                  # ✓ Correct
'''


# 	            break	            return
# Effect|	Exits current loop only	| Exits entire function
# Scope	|   Stops the loop          | the whole function