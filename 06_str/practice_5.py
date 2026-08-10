#1-1 >> 21

#1-2 >> Python effectively language

#1-3 >>Python
# is
# a
# programming
# language
# LANGUAGE programming a is Python

#1-4 >> 문자열을,요

#2 >> 오른쪽 정렬 -> "    python"

#3
str1 = 'this is'
str2 = 'PythON'
print(str1.capitalize() + ' ' + str2.upper())

#4
text = str(input('input: '))
print(text.replace('o','$'))

#5
from datetime import date, datetime, timedelta
result = datetime.strptime(input('input date(y/m/d): '), '%Y/%m/%d') + timedelta(days=365*10)
print(result.strftime('%Y년%m월%d일'))

#6
a = input('input number: ')
for digit in a:
    print(digit, type(digit))
    print('\u2665' * int(digit))