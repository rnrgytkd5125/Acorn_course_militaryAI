# String
'''
String:
- A sequence of characters
- Created using: ' ' or " ", ''' ''', """ """
- Characteristics of strings:
  - Ordered sequence data type
  - Access each element using index(indexing)
  - Most frequently used data type
- String operations:
  - Indexing: string[k] => get value at position k
  - Slicing: string[start:stop:step]
    => get characters at step intervals from start to stop+1
  - Concatenation (+): concatenate two strings using + operator
  - Repetition (*): repeat strings using * operator
  - Membership (in): check if a character exists in string => True / False
  - Length: len() function => get the length of string
'''

#indexing: get one by one; string is immutable
text = 'python'
print(f'text[2] => {text[2]}')
print(f'text[-1] => {text[-1]}')
print(f'text[0] => {text[0]}')
print(f'text[-3] => {text[-3]}')

#text[0] = 'a' -> string is immutable

# slicing
'''
[start:stop]
[start:stop:step]
[start:]
[:stop+1]
'''
text = 'python prgramming'
print(f'text[3:7] => {text[3:7]}')
print(f'text[3:] => {text[3:]}')
print(f'text[:8] => {text[:8]}')
print(f'text[3:7:2] => {text[3:7:2]}')
print(f'text[:] => {text[:]}')
print(f'text[::2] => {text[::2]}')
print(f'text[::-1] => {text[::-1]}')

text2 = text[:]
print(id(text), id(text2))
text = 'hhh'
print(text, text2)

# Concatenation, ***the charc of two sentence should be coninceded 
name = 'hong'
address = 'mapogu seogyodong'
result = f'{name + ' ' + address}'
print(result)

#rep
greeting = 'hi!'
print(greeting*10)
print('*'*10)

#len
text = 'python prgramming'
print(len(text))

# in / not in => result will be true/false
print('p' in text)
print('p' not in text)
print('on' in text)

#p1. following string, get a "$" after every single terms.
text = 'python programming'
for i in range(0,18):
    print(text[i] + '$', end='')
print()

#ref(p1)
for ch in text:
    print(ch, end='$')
print()

temp = ''
for ch in text:
    temp += ch
print(temp)

#p2. every even terms of string switch to #
'''
result)
파#썬#재#있#요
'''
text = '파이썬은재미있어요'
for i in range(0,9,2):
    print(text[i] + '#', end='')
print(text[:-1])
print()

#ref(p2)
text = '파이썬은재미있어요'
temp = ''
n = len(text)
for idx in range(n):
    if idx % 2 != 0:
        ch = '#'
    else:
        ch = text[idx]
    temp += ch
print(temp, end='')
print()

#ref(p2)
n = len(text)
for idx in range(n):
    temp += '#' if idx % 2 != 0 else text[idx]
print(temp, end='')
print()

#ref(p2)
result = '#'.join(text[::2])
print(result, end='')
print()

#ref(p2)
temp = ''
for ch in text[::2]:
    temp += f'{ch}#'
print(temp[:-1])


#p3. input string first, and reverse it.
text = str(input('enter string: '))
print(text[::-1])

#ref(p3)
n = len(text)
i = 1
temp = ''
while i <= n:
    temp += text[i*-1]
    i += 1
print(temp)