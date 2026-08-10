# with
'''
with open(file name, 'mode', encoding= ) as file object name
    # no need close!

'''
data = ['id, name, score\n', 
        '1,중현동,100\n', '2,김성민,90\n', 
        '3,박지,90\n', '4,최정,70\n']

fname = 'score3.txt'
with open(fname, 'w', encoding='utf-8') as f:
    f.writelines(data)

with open(fname, 'r', encoding='utf-8') as f:
    print(f.read())


# p0. 'read score2.txt file, and add rank in the file(sort it)
fname = 'score.txt'
with open(fname, 'r', encoding = 'utf-8') as f:
    lines = f.readlines() #['id, name, score\n', '1,kuk,100\n', '2,hyeon,90\n', '3,park,86\n', '4,kim,92\n', '5,Lee,60\n']

data = []
for line in lines[1:]:
    id, name, score = line.strip().split(',')
    data.append({'id': id, 'name': name, 'score': int(score)})
    print(line, type(line))  #4,kim,92 <class 'str'>

sorted_data = sorted(data, key=lambda x: x['score'], reverse=True) # -> class 'list'
print(sorted_data, type(sorted_data))

print(lines[0])
for rank, datas in enumerate(sorted_data, 1):
    print(f'{datas['id']},{datas['name']},{datas['score']}, {rank}'.strip('\n'))
