# list sort method
#   - list.sort(value): change original one
#   - list.reverse(): reverse -> list.sort(reverse=True)
#   - sorted(list): original list preserved

name = ['kim','lee','park','kim','Kim','hong','kuk'] #ASCII code: capital before lower one
new_n = sorted(name)
print(new_n)

name.sort()
print(name)

name.sort(key=str.upper)
print(name)

name = ['kim','lee','park','kim','Kim','hong','kuk']
name.reverse()
print(name)

scores = [2, 1, 5, 3, 7]
scores.sort()
print(scores)
scores.sort(reverse=True)
print(scores)


