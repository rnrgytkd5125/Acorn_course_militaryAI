a = 10
b = 5

print(a+b)
print('Welcome')
print('반갑습니다. 국방/첨단 AI 솔루션 머신러닝 엔지니어 과정')

from typing import Callable, Union

def cal(func: Callable[[Union[int, float], Union[int, float]], int|float], 
        a: int, b: int):
    return func(a, b)  # ← Actually call the function

print(cal(lambda a, b: a + b, 2, 3)) 

