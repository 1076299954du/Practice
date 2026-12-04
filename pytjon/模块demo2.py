import copy

# print(dir(copy))
# lst = [i for i in dir(copy) if not i.startswith("_")]
# print("没有下划线", lst)
# print("33", copy.__all__)
# print(range.__doc__)
# import sys

# print("sys ", dir(sys))
# lst = [i for i in dir(sys) if not i.startswith("_")]
# print("wwww", lst)
# import webbrowser
# webbrowser.open("www.baidu.com")

# import fileinput
# for line in fileinput.input(inplace=True):
#     line = line.rstrip()
#     num = fileinput.lineno()
#     print('{:<50} # {:2d}'.format(line, num))
print(set(range(10)))
l = {0, 1, 2, 3, 0, 1, 2, 3, 4, 5}

print(type(l),l)
