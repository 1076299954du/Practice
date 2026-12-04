import calendar  # 日历模块
import datetime
import time

"""打印指定年份的日历"""
year = calendar.calendar(2023)
print(year)
"""判断年份是否是闰年"""
print(calendar.isleap(2023))
print(calendar.isleap(2020))
"""判断年份之间的闰年"""
print(calendar.leapdays(2000, 2023))

print(calendar.weekday(2023, 10, 19))

print("获取当前时间的时间戳", time.time())

print("获取当前时间", time.localtime())

date = time.localtime()
print("time.asctime", time.asctime(date))

print("mktime", time.mktime(time.localtime()))

print(time.strftime("%Y-%m-%d"))

date1 = "2023-10-19"
print("date1", time.strptime(date1, "%Y-%m-%d"))

date2 = datetime.date.today()
print("date2", date2, type(date2))
print("date2的各种方法:", "\n",
      date2.today(), "\n",
      date2.timetuple(), "\n",
      date2.year, "\n",
      date2.month, "\n",
      date2.today())
date3 = datetime.date.today().toordinal()
print("datetime,时间戳", datetime.date.fromordinal(date3))

date4 = datetime.date.today()
print("timedelta", date4 + datetime.timedelta(days=7))
print("********************")
"""时间戳转时间"""
now_timestamp = time.time()  # 获取当前时间的时间戳
# 时间戳先转成时间元组，strftime在转成指定格式
now_tuple = time.localtime(now_timestamp)
print("now_touple", now_tuple)
time_obj = datetime.datetime.fromtimestamp(1697773407)
print("time_obj的类型",type(time_obj))
print("now_tuple的类型", type(now_tuple))
t = time_obj.strftime("%Y/%m/%d %H:%M:%S", )
t1 = time.strftime("%Y/%m/%d %H:%M:%S", now_tuple)
print("时间戳转时间第一种", t)
print("时间戳转时间第二种", t1)
"""ctime()"""

new_timechuo = time.time()
t1 = time.ctime(new_timechuo)
print("ctime()方法", t1)
