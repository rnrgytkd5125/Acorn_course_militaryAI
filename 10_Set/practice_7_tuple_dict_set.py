# 1
dict = {}
while True:
    name = input('enter word: ')
    if name == 'quit':
        break
    meaning = input(f'{name}"s meaning: ')
    print('already enrolled') if name in dict else dict.update({name: meaning})
print('-'*20)

search_word = input('pls write word what you want konw: ')
while True:
    if search_word != 'quit':
        print(f'meaning of {search_word} is {dict.get(search_word)}') if search_word in dict.keys() else print('is not defined in dict!')
    else:
        break



dict = {}
while True:
    name = input('enter word: ')
    if name == 'quit':
        break
    meaning = input(f'{name}"s meaning: ')
    print('already enrolled') if name in dict else dict.update({name: meaning})
print('-'*20)

while True:
    search_word = input('pls write word what you want konw: ')
    if search_word == 'quit':
        break
    print(f'meaning of {search_word} is {dict.get(search_word)}') if search_word in dict.keys() else print(f'{search_word}is not defined in dict!')

#2 >> 3번: 리스트는 변경가능하기 때문에 딕션너리의 키값으로 올 수가 없다. 키값으로는 hashable 값이 들어와야 한다.

#3 >> tuple is immutable, so it could not changed by indexing

#4 >> tuple

#5
# 1) my_variable 이름의 비어있는 튜플 생성
my_variable = ()

# 2) 숫자 1 이 저장된 튜플을 생성
my_variable.add(1)



# 3) 변수 t에 'a', 'b', 'c' 세 문자열을 갖는 튜플을 생성
# 4) 3)에서 생성한 변수 t가 ('A', 'b', 'c') 튜플을 가리키도록 수정
# 5) 다음 튜플을 리스트로 변경
# interest = ('삼성전자', 'LG전자', 'SK Hynix')
# 6) 다음 리스트를 튜플로 변경
# interest = ['삼성전자', 'LG전자', 'SK Hynix']
# 7) (1,2,3) 튜플에 값 4를 추가하여 (1,2,3,4)를 만든 후 출력
# 8) 다음 딕셔너리에서 ’B’에 해당하는 값 추출하고 삭제
# a = {‘A’:90, ‘B’:80, ‘C’:70}


#6
partyA = {"Park","Kim","Lee"}
partyB = {"Park","길동","몽룡"}

# 1) 파티에 참석한 모든 사람은?
set = partyA|partyB
print(set)

# 2) 2개의 파티에 모두 참석한 사람은?
set = partyA&partyB
print(set)

# 3) 파티 A에만 참석한 사람
set = partyA - partyB
print(set)

# 4) 파티 B에만 참석한 사람
set = partyB - partyA
print(set)
