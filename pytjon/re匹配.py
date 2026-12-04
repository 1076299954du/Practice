import re

a = 'pyt,hon.org'
b = "pythonzorg"
some_text = 'alpha, beta,,,,gamma   delta'
c = "foobar"
# print(a == b)
#
# print(r'\n' == '\\n')
# ["python|perl"]
# """二选一的模式"""
# ["^abc"]
# "p(ython|erl)" """使用圆括号的子模式"""
print(re.match("p", "python"))
print(re.match('p', 'www.python.org'))
print(re.split(",", a))
print("空格",re.split(" ", some_text))
print(re.split("[,]+", some_text))
print(re.split("[, ]+", some_text))
print(re.split("o", c))
print(re.split("o(o)", c))

m = re.match(r'www\.(.*)\..{3}', 'www.python.org')
print(m)
print(m.group(1))