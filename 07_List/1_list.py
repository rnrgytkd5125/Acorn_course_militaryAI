# LIST - What is a List?

'''
A list is a data type that stores multiple values in one place.

Key Features:
1. Ordered
   - Each element has a position (index starting at 0)
   - [first, second, third, ...]

2. Can hold different types together
   - Integers, strings, floats all in one list
   - [1, "hello", 3.14]

3. Mutable (changeable)
   - Add, remove, or change elements
   - Can be modified after creation

   Common Methods:
   • append(item)         - Add one item to end: list.append(5)
   • remove(item)         - Remove specific item: list.remove(5)
   • pop()                - Remove last item: list.pop()
   • pop(index)           - Remove at position: list.pop(0)
   • insert(index, item)  - Add at specific position: list.insert(1, "new")
   • clear()              - Remove all items: list.clear()
   • extend(list)         - Add multiple items: list.extend([1, 2, 3])

Examples:
fruits = ["apple", "banana", "orange"]  # string list
numbers = [1, 2, 3, 4, 5]               # integer list
mixed = [10, 'dog', 3.14, True, [10,2,5]] # mixed type list
'''

#nessessite
# scores = []
# for i in range(4):
#     scores.append(int(input('num: ')))
# print(scores)

# total = 0
# for s in scores: #--> for i in range(len(scores))
#     total += s #--> total += scores[i]
# print(s)

#p0. input 10 integers, output sum and avg
scores = []
total = 0
for i in range(10):
    num = int(input('num: '))
    scores.append(num)
    total += num
print(f'list: {scores}, sum: {total}, avg: {total/10}')