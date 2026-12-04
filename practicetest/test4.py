import os
import datetime
import jieba.posseg as posseg
import pandas as pd

dir_path = "./wenzhang"
output = os.path.splitext(dir_path)
print(output)
S = (90, 100, 444)
print(S[1:])

import calendar

year = calendar.calendar(2024, w=4)
print(year)

print(calendar.isleap(2023))
print(calendar.isleap(2020))

begin_date = "2023-11-24"
end_date = "2023-10-19"
begin_date1 = datetime.datetime.strptime(begin_date, '%Y-%m-%d')
end_date1 = datetime.datetime.strptime(end_date, '%Y-%m-%d')
if begin_date1 <= end_date1:
    print("6666")
else:
    print("5555")

# with open("D:\小说\一念永恒.txt", encoding="utf_8") as fin:
#     content = fin.read()
# words = []
# for word, flag in posseg.cut(content):
#     if flag == "nr":
#         words.append(word)
#
# print(pd.Series(words).values_counts()[:20])
print("*****************")
str = "hello boy<[www.doiido.com]>byebye"
print(str.split("["))
print(str.split("[")[1])
print(str.split("[")[1].split("]")[0])
print(str.split("[")[1].split("]")[0].split("."))
