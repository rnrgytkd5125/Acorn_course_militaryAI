'''
package:
    - module

independent name space:


import module as abbr
    ex) import pandas      -> import pandas as pd
        pandas.read_csv()  -> pd.read_csv()

        import matplotlib.pyplot  -> import matplotlib.pyplot as plt
        matplotlib.pyplot.plot()  -> mp.plot()


refer to specific function in the module
    -> module.func()

        ex) import pandas as pd
        pd.DataFrame()

        import math
        math.pow()

        import datatime
        datetime.now()

    -> from moule import func(class) or vars
       from moule import func(class) or vars as abbr
       from datetiem import * -> refer all other than variable(private), magicmethod.
       
       ex) from datetime import date

'''
import calculator 
import statistic 

print(calculator.add(2,3))
print(calculator.sub(2,3))
print(calculator.mul(2,3))
print(calculator.div(2,3))

print(calculator.__name__) # should be with "import cal"
print(statistic.add(2,3))
print(statistic.__name__) # should be with "import cal"
# -> __name__: use it to separate with others 



# p0. create info.py module cluding function(show_info()) which output name and contact, use it by import

from info import Name

person = Name()

for _ in range(3):
    person.input_name()

print(person.get_name())

