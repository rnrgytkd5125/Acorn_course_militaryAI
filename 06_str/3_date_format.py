#date/hours output format.
#module(cluster file the func, and dvars): datetime
# import: to use functions in the sep module

from datetime import date, datetime

#import datetime
#datetime.date.today

today = date.today()
year = today.year
month = today.month
day = today.day
time = datetime.today()
now = datetime.now()
cur_time = datetime.now().time()
hour = cur_time.hour
min = cur_time.minute
second = cur_time.second
micro_sec = cur_time.microsecond

print(f'today is {year}, {month}, {day}, now is {hour}:{min}:{second}.{micro_sec} .')

#cal date
from datetime import timedelta

today = date. today()
print(today + timedelta(days=365))


cur_time = datetime.now()
print(cur_time + timedelta(hours=10))

print(cur_time + timedelta(days= 2, hours=10))


#date/time output formatting
today = date.today()
cur_time = datetime.now()

# Y: years(4), y: year(2), H:24hors, I:12hours, p:AM PM
print(today.strftime('%Y-%m-%d %H:%M:%S'))
print(today.strftime('%y-%m-%d %I:%M:%S %p'))

#string date -> class datetime
str_date = '2026-07-31 17:13:50'
#print(type(str_date))
trans_date = datetime.strptime(str_date, '%Y-%m-%d %H:%M:%S') #tip. do not forget to settle format('%Y-%m-%d %H:%M:%S')
print(trans_date, type(trans_date))
print(trans_date.hour)