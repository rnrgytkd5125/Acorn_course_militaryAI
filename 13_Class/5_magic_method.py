# line class

# field: length
# method: add, sub, eq

# if dont settle up default variable, then call instance must set the parameter!!!
'''
def __intit__(self)
    ....

line1 = Line(10) O -> Line() X
'''


class Line:
    def __init__(self, length=0): #make up field
        self.length = length
# method--------------------------------------------
    def __del__(self):   
        print(f'{self.length}삭제됨')

    def __repr__(self):
        return f'line length: {self.length}'

    def __add__(self, other): # input class in it again
        return self.length + other.length

    def __sub__(self, other):
        return self.length - other.length

    def __eq__(self, other):
        return self.length == other.length

    def __ne__(self, other):
        return self.length != other.length

    def __gt__(self, other):
        return self.length > other.length

    def __lt__(self, other):
        return self.length < other.length

    def __ge__(self, other):
        return self.length >= other.length

    def __le__(self, other):
        return self.length <= other.length


line1 = Line(100)
line2 = Line(200)

# print(line1 + line2)
# print(line1 - line2)
# print(line1 == line2)
# print(line1 > line2)
# print(line1 < line2)
# print(line1 <= line2)
# print(line1 >= line2)

del(line1)

#---------------------------------------------

class Money:
    def __init__(self, amount, currency='KRW'):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return f'{self.amount:,} {self.currency}'

    def __add__(self, other):
        if self.currency != other.currency:
            raise ValueError('서로 다른 통화는 더할 수 없습니다.')

        return Money(
            self.amount + other.amount,
            self.currency
        )

    def __sub__(self, other):
        if self.currency != other.currency:
            raise ValueError('서로 다른 통화는 뺄 수 없습니다.')

        return Money(
            self.amount - other.amount,
            self.currency
        )

    def __gt__(self, other):
        if self.currency != other.currency:
            raise ValueError('서로 다른 통화는 비교할 수 없습니다.')

        return self.amount > other.amount


money1 = Money(10000, 'KRW')
money2 = Money(5000, 'KRW')

total = money1 + money2
remain = money1 - money2

print(total)
print(remain)
print(money1 > money2)