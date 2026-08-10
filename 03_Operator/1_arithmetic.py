price = 74350
a = price // 10000
a1 = price % 10000
b = a1 // 5000
b1 = a1 % 5000
c = b1 // 1000
c1 = b1 % 1000
d = c1 // 500
d1 = c1 % 500
e = d1 // 100
e1 = d1 % 100
f = e1 // 10
f1 = e1 % 10

print(f'{price}won = {a}, {b}, {c}, {d}, {e}, {f}')