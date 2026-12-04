import re

str1 = '123456\n123'
test1 = re.compile(r'\n')
test2 = re.compile('\\n')
test3 = re.compile('\n')
print(test1.findall(str1), test2.findall(str1), test3.findall(str1))
# 结果均可以匹配到换行符'\n'
print(r'\.'==".")
text1 = "\'Hello world\'"  # 输出被单引号包裹的Hello world
text2 = '\\Hello world\\'  # 输出被两个反斜线包裹的Hello world\
print(text1)
print(text2)
c = "hello"
d = "world"
print(f"{c} {d}")  # hello world