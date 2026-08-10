# recursive function

# def self_call():
#     print('ha', end='')
#     self_call()

# self_call() #RecursionError: maximum recursion depth exceeded

def self_call(n):
    if n == 0:
        return 0
    else:
        print('ha', end='')
        self_call(n-1)

self_call(10)
print()

#p1. sum of int 1~n
total = 0
def add_ab(n):
    for i in range(1, n+1):
        global total
        total += i
    print(total)

add_ab(10)

#p2. recur func: sum of int 1~n
def add_recur(n):
    if n == 1:
        return 1
    return n + add_recur(n-1) # TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'

print(add_recur(10))
'''
  → 10 + add_recur(9)
            → 9 + add_recur(8)
                        → 8 + add_recur(7)
                                    → ...
                                    4 + add_recur(3)
                                        → 3 + add_recur(2)
                                                  → 2 + add_recur(1) returns 1 = 3 ✓


'''


# p3. fibbonaci => waste memoty argolythm
def fibo(n):
    if n <= 1:
       return n
    return fibo(n-2) + fibo(n-1)

print(fibo(5))
