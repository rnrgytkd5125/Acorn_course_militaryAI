#multiline
multiline = '''
apple
banana
orange
'''
long_str = 'just one sentence, but too long to \
    express in one sentence, then you could use \
        backslash'
print(long_str)

#formatting
#method1: %s, %d, %f, %c, ....
name = 'Hong'
address = 'Seoul'
average = 83.5
total = 350
result = 'name=%s,addr=%s,avg=%.1f,total=%d'%(name, address, total, average)
print(result)

#method2: using format func
result = 'name=' + format(name, 's') + ', total=' + format(total, 'd')
print(result)

#method3: string{index} .format(var) 
#           'string{var} '.format(var=value)
result = 'name:{0}, address:{1}, total:{2}, avg:{3}'.format(name, address, total, average)
print(result)

result = 'name:{name}, age:{age}'.format(name='jjang',age=10)
print(result)

pi = 3.141592
result = 'pi{0:.2f}'.format(pi)
print(result)

result = 'pi{0:10.2f}'.format(pi)
print(result)

#word alignment: <, >, ^, (-)^/</>
print('-'*20)
text = 'python'
print('{}'.format(text))
print('{0}'.format(text))
print('{0:<10}'.format(text)) #left align, whole 10words
print('{0:->10}'.format(text)) #right align, whole 10words
print('{0:^10}'.format(text)) #middle align, whole 10words
print('{0:-^10}'.format(text)) #middle align, whole 10words, add '-' before/after
print('-'*20)

#method4. f-string -> f'string{var:format} string'
n=3
tea = 'green tea'
result = f'i would like to get a cup of {tea}, {n} time per a day'
print(result)

