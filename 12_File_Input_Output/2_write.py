# write method
'''
object.write(str) -> write str in the file 
object.writelines(list) -> write the list in file, dont put \n 
'''

music = '''
기쁨 뒤에 슬픔이 오는 건
아름다운 마음이야
쫓아내지 말고 품어주어라
아주 예쁜 돌이 된단다
햇빛 뒤에 그늘이 있는 건
사랑스러운 모습이야
밝은 미소를 짓지 않아도
사랑할 이유가 많단다
너의 웃음과 조화로운 너의 눈물
이보다 더 좋은 것은 없어
흐린 날도 화창한 날도 시린 날도
끼우고 나면 다 퍼즐이 될 거야
기쁨 뒤에 슬픔이 오는 건
아름다운 마음이야
겁내지 말고 마주앉아라
찬란한 그림이 된단다
너의 웃음과 조화로운 너의 눈물
이보다 더 좋은 것은 없어
흐린 날도 화창한 날도 시린 날도
끼우고 나면 다 퍼즐이 될 거야
이보다 더 좋은 게 어딨어
슬프고도 외로운 밤이
찾아오지 않는 날
모든 게 애틋할 거야
너의 웃음과 조화로운 너의 눈물
기쁨 뒤에 슬픔이 오는 건
아름다운 마음이야
'''

f2 = open('music.txt', 'w', encoding='utf-8')
f2.write(music)
f2.close()

f = open('music.txt', 'r', encoding='utf-8')
print(f.read())
f.close()

#p0. 
data = input('''input your keystring: ''')
f3 = open('keystring.txt', 'w', encoding='utf-8')
f3.write(data)
f3.close()

f = open('keystring.txt', 'r', encoding='utf-8')
print(f.read())
f.close()

# p1. create data file(score.txt) including 5 students name and scores by keyboard input

'''
[file]
id, name, score
1, hong, 90
2, kuk, 100
....
5, hyeon, 100
'''
fname = 'score.txt'
data = open(fname, 'w', encoding='utf-8')
data.write('id, name, score\n')
for i in range(5):
    name = input('name: ')
    score = input('score: ')
    data.write(str(i+1)+',') 
    data.write(name+',')
    data.write(str(score)+'\n')
data.close()

data = open(fname, 'r', encoding='utf-8')
print(data.read())
data.close()


data = ['id, name, score\n', 
        '1,중현동,100\n', '2,김성민,90\n', 
        '3,박지,90\n', '4,최정,70\n']

fname = 'score2.txt'

with open(fname, 'w', encoding='utf-8') as f:
    f.writelines(data)

with open(fname, 'r', encoding='utf-8') as f:
    print(f.read())


#mode 'a(ppend)'
# Write first time
with open(fname, 'w') as f:
    f.write('Hello')

# Write second time (overwrites)
# with open(fname, 'w') as f:
#     f.write('HaHaHa!!!')

# Write second time (overwrites)
with open(fname, 'a') as f:
    f.write('HaHaHa!!!')

# Read
with open(fname, 'r') as f:
    print(f.read())