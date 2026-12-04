import datetime
import time

"""获取当前时间"""
curr_dateime = datetime.datetime.now()
print(curr_dateime, type(curr_dateime))
# print(datetime.datetime.strftime(curr_datime))

# date time to string

str_time = curr_dateime.strftime("%Y-%m-%d %H:%M:%S, %A %B")
print(str_time)

print("year", curr_dateime.year)
print("month", curr_dateime.month)
print("day", curr_dateime.day)
print("hour", curr_dateime.hour)
print("minut", curr_dateime.minute)
print("second", curr_dateime.second)
