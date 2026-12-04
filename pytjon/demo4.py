class MyClass:
    # """定义一个MyClass类"""
    def __init__(self, name):
        self.name = name

    def __add__(self, other):
        return self.name + other.name

    def func(self):
        return 'hello world'


# 实例化一个类
my_class = MyClass("李四")
print(my_class.func())
# stu1 = MyClass("张三")
# stu2 = MyClass("李四")
# s = stu1 + stu2
# print(s)
