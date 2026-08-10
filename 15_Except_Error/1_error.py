# exception: Error when running terminal

'''
- Error
    - Syntax Error: grammaly error in python lang
    - Logical Error
        : wrong string
        : indexing / slicing error
        : try to change the value even not initializing

========================================
1. SyntaxError - Code structure is wrong
========================================
# WRONG:
if x > 5
    print("greater")  # Missing colon

# CORRECT:
if x > 5:
    print("greater")


========================================
2. TypeError - Wrong data type
========================================
# WRONG:
result = "5" + 10  # Can't add string and int
# Error: TypeError: can only concatenate str (not "int") to str

# CORRECT:
result = int("5") + 10
print(result)  # Output: 15


========================================
3. ValueError - Invalid value
========================================
# WRONG:
number = int("hello")  # "hello" is not a number
# Error: ValueError: invalid literal for int()

# CORRECT:
number = int("123")
print(number)  # Output: 123


========================================
4. IndexError - Index out of range
========================================
# WRONG:
fruits = ["apple", "banana", "orange"]
print(fruits[5])  # Only indices 0,1,2 exist
# Error: IndexError: list index out of range

# CORRECT:
fruits = ["apple", "banana", "orange"]
print(fruits[0])  # Output: apple
print(fruits[2])  # Output: orange


========================================
5. KeyError - Dictionary key missing
========================================
# WRONG:
person = {"name": "John", "age": 30}
print(person["address"])  # Key doesn't exist
# Error: KeyError: 'address'

# CORRECT - Method 1:
if "address" in person:
    print(person["address"])
else:
    print("Key not found")

# CORRECT - Method 2 (Best):
address = person.get("address", "Unknown")
print(address)  # Output: Unknown


========================================
6. ZeroDivisionError - Divide by zero
========================================
# WRONG:
result = 10 / 0  # Can't divide by zero
# Error: ZeroDivisionError: division by zero

# CORRECT:
divisor = 5
if divisor != 0:
    result = 10 / divisor
    print(result)  # Output: 2.0


========================================
7. FileNotFoundError - File missing
========================================
# WRONG:
file = open("nonexistent.txt", "r")
# Error: FileNotFoundError: No such file or directory

# CORRECT - Using try-except:
try:
    with open("data.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found!")


========================================
8. UnboundLocalError - Variable not assigned
========================================
# WRONG:
x = 10
def function():
    print(x)  # Error! x is local but not assigned yet
    x = 5
# Error: UnboundLocalError

# CORRECT - Method 1:
x = 10
def function():
    x = 5  # Assign first
    print(x)
function()  # Output: 5

# CORRECT - Method 2:
x = 10
def function():
    global x  # Declare global ****
    print(x)
    x = 5
function()  # Output: 10


========================================
9. ModuleNotFoundError - Module not installed
========================================
# WRONG:
import nonexistent_module
# Error: ModuleNotFoundError: No module named 'nonexistent_module'

# CORRECT:
try:
    import numpy
    print("numpy imported successfully")
except ModuleNotFoundError:
    print("numpy not installed. Install with: pip install numpy")


========================================
10. OSError - Wrong file path direction
========================================
# WRONG:
file = open("C:\Users\test\file.txt", "r")
# Error: OSError - backslash is escape character

# CORRECT - Method 1 (Forward slash):
file = open("C:/Users/test/file.txt", "r")

# CORRECT - Method 2 (Raw string):
file = open(r"C:\Users\test\file.txt", "r")

# CORRECT - Method 3 (Best practice):
from pathlib import Path
file_path = Path("C:/Users/test/file.txt")
if file_path.exists():
    with open(file_path, "r") as file:
        content = file.read()
else:
    print("File not found")

'''
