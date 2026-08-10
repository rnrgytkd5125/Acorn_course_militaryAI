#string method(objects function)
#       --> object.method()
'''
- transitter cap/lower: upper(), lower(), swapcase(), title(), capitalize()
                                          swaping case;        capitalize first word
                                                      capitalize first case every single words          

- searching: count(), find(), rfind(), index(), rindex(), startswith(), endswith()
- edit & replace: strip(), rstrip(), lstrip(), replace()
- split & join: split(), rsplit(), join() splitline()
- alignment: ljust(), rjust(), center()
- figuring: isdigit(), isnumeric(), isdecimal(), isalpha(), isalum(), islower(), isupper()
            isspace(), istitle(), isidentifier()
## r: right ; l: left
'''
# transitter cap/lower
text = 'i like python!'
print(text.title())

text = 'I LIKE PYTHON!'
print(text.capitalize())

#searching
text = 'I like python, i like swimming'
print(text.count('i '))
print(text.find('like')) #where is starting the "like"
print(text.find('like', 3)) #after index3, you can find the next like

print(text.index('swim'))
print(text.find('swarm')) # find: if not found, output -1
#print(text.index('swarm')) # find: if not found, output error

print(text.startswith('I')) 
print(text.endswith('mming'))

#p0(searching). following sentece, find all "like"
text = 'I like python, i like swimming, I like apple ~~~ I like kiwi!'
print(f'the word "like" is in {text.find('like',2)}, {text.find('like',17)}, {text.find('like',34)} and {text.find('like',38)}')

#edit & replace
text = '<span> hh python good~'
result = text.strip('<span>')
print(result)

text = '<span> hh python good~'
repl = text.replace('<span>','*span*')
print(repl)

# split & join
text = 'I like python, i like swimming, I like apple ~~~ I like kiwi!'
result = text.split() #according space, split whole to list output
print(result)

text = 'abcd.txt'
result = text.split('.',-1)
print(result)

text = 'one:two:three:four:five'
result = text.split(':',0)
print(result)


text = 'I like python, i like swimming, I like apple ~~~ I like kiwi!'
result = "-".join(result) # object(list!! do not as string) string front of join, output joining whole list.
result1 = "-".join(text) # object(list!! do not as string) string front of join, output joining whole list.
print(result)
print(result1)


# figuring
print('1234'.isdigit())
print('1234\u2155\u2156', '1234\u2155\u2156'.isnumeric())
print('123\u0663', '123\u0663'.isnumeric())
print('123\u0663', '123\u0663'.isdecimal())
print('123asd', '123asd'.isalpha())
print('asd', 'asd'.isupper())
print('asd', 'asd'.islower())
print('  \t \r\n ', '  \t \r\n '.isspace())
print('True is'.isidentifier())
print('false'.isidentifier())

print('\u2665'*10)







