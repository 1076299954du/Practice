import copy
import random


print(dir(copy))
new_list = [n for n in dir(copy) if not n.startswith("_")]
print("*************")
print(new_list)
print("--------------")
print(copy.__all__)
print("-----------")

print(help(copy.copy))
print(copy.__file__)

num = range(0, 100)   # 范围在0到100之间，需要用到range()函数。
nums = random.sample(num, 10)    # 选取10个元素
print(nums)