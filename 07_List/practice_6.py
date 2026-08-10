#1-1 >> [0,1,2], [0,1]

#1-2 >> [['egg', 'salad', 'bread'], ['lamb', 'chicken'], ['apple']]

#1-3 >> [1, 2, 3, 4] None

#1-4 >> None

#1-5 >>[1, 2, 3, 4, 1, 2, 3, 4]

#1-6 >> False 6

#1-7 >> ['Korea', 'Japan', 'China', ['Seoul', [2, 3], 'Beijing']]

#1-8 >> ['orange', 'strawberry', 'melon'] ['banana', 'orange']

#1-9 >> ['Hankook', 'is', 'academic', 'located', 'South Korea']

#2 >> 3.<class 'str'>, <class 'str'>

#3 >> week3 = week1 + week2

#4-1
names = []
for i in range(3):
    member = input('input member: ')
    names.append(member)
print(f'member list: {names}')

#4-2
products = []
m = ''
while True:
    m = input('enroll products(enter to quit): ')
    products.append(m)
    if m == "":
        break
print(products[i], end=' ')

#4-3
n = int(input('how many students is: '))
scores = []
count = 0
for i in range(1, n+1):
    s = int(input(f"input student{i}'s score: "))
    scores.append(s)
    scores.sort(reverse=True)
    if s > 80:
        count += 1
print(f'sum: {sum(scores)}')
print(f'avg: {sum(scores)/n}')
print(f'over 80: {count} students')
print(scores)

#4-4
idioms = [
    ("개과천선", "잘못을 고치고 옳은 길에 들어섬"),
    ("구사일생", "죽을 고비를 여러번 겪으며 살아나다"),
    ("군계일학", "평범한 사람 가운데 뛰어난 사람"),
    ("무용지물", "아무짝에나 쓸모 없는 것"),
    ("동고동락", "고통과 즐거움을 함께 한다"),
    ("유비무환", "미리 준비해두면 근심 걱정이 없다"),
    ("입신양명", "사회적으로 인정받고 출세하여 이름을 세상에 드날림"),
    ("괄목상대", "다른 사람의 학식이나 업적이 크게 진보한 것을 말함"),
    ("막역지우", "생사를 같이 할 수 있는 친밀한 벗"),
    ("고장난명", "상대 없이 혼자서는 어떤 일을 이룰 수 없다")
]

from random import sample
answer = ''

for index in sample(range(len(idioms)), k=9):
    idiom, meaning = idioms[index][0], idioms[index][1]
    answer = input(f'what is the meaning of "{meaning}": ')
    if answer == idiom:
        print('correct, next!')
    else:
        while answer != idiom:
            answer = input(f'wrong! again: ')
        print(f'excellent, next!')