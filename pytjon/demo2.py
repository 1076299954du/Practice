# pwd = input("支付宝支付密码：")
# if pwd.isdigit():
#     print("支付数据h合法")
# else:
#     print("支付数据不合法")

from datetime import datetime
from dateutil import parser



# 将输入的年份转换为四位数
def convert_year(year):
    if year < 100:
        return year+2000
    else:
        return year


# 检查一个特定的日期是否是千年虫日期
def is_millennium_bug(date_str):
    try:
        date = datetime.strptime(date_str, '%Y-%m-%d')  # 将日期字符串转换为datetime对象
        year = convert_year(date.year)  # 将年份转换为四位数
        return year == 2000  # 检查年份是否为2000
    except ValueError:  # 如果日期字符串不能被解析为日期，返回错误
        return "Invalid date string."


print(is_millennium_bug('1972-01-01'))  # False
print(is_millennium_bug('2001-01-01'))  # True
print(is_millennium_bug('2100-01-01'))  # False




def is_millennium_bug(date_str):
    try:
        date = parser.parse(date_str)  # 将日期字符串解析为datetime对象
        return date.year == 2000  # 检查年份是否为2000
    except ValueError:  # 如果日期字符串不能被解析为日期，返回错误
        return "Invalid date string."


print(is_millennium_bug('1972-01-01'))  # False
print(is_millennium_bug('2001-01-01'))  # True
print(is_millennium_bug('2100-01-01'))  # False
