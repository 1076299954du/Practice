import datetime

birthday = "1997-3-22"
"""使用strptime解析时间的字符串"""
birthday_date = datetime.datetime.strptime(birthday, "%Y-%m-%d")
"""获取当前时间"""
curr_dateime = datetime.datetime.now()
"""使用strftime 格式化时间"""
date_time = curr_dateime.strftime('%Y-%m-%d %H:%M:%S, %A %B')
print(date_time)
"""获取两个时间的差值"""
minus_datetime = curr_dateime - birthday_date
print(minus_datetime)
print(minus_datetime.days / 365)
print(birthday_date, type(birthday_date), type(birthday))
