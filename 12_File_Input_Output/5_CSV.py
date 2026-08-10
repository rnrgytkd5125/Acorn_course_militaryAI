# CSV file
'''
CSV(Comma Separate Values) module: import csv

- rb: csv.reader(file obj)
- wb: csv.writer(file obj)
'''

# csv wb

import csv
                            # without newline, \n one more
with open('student.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['name', 'korean', 'eng', 'math'])
    w.writerow(['hong', '90', '95', '88'])
    w.writerow(['kuk', '89', '70', '80'])

with open('student.csv', 'r', newline='', encoding='utf-8') as f:
    r = csv.reader(f)
    next(r) # skip header
    for row in r:
        print(row)

data2 = [['name', 'korean', 'eng', 'math'],
         ['hong', '90', '95', '88'],
         ['kuk', '89', '70', '80']]

with open('student2.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerows(data2)

with open('student.csv', 'r', newline='', encoding='utf-8') as f:
    r = csv.DictReader(f)

    for row in r:
        print(row)