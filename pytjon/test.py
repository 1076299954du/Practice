print("dddd")
a = [0, 1, 2]
b = ['wwwwwww']
print(type(b))
print(a[-2:-1])
print(type(a))
list1 = ['physics', 'chemistry', 1997, 2000, 'baidu', 'taoobao']
print(list1[1:3])
print(list1[-4:-1])
L = ['Google', 'Baidu', 'Taobao', 'edu360', 'xiaoniu']
print(L[-4:-1])


# print(type(list1))


def fun(arg1, arg2):
    print("arg1", arg1)
    print("arg2", arg2)
    arg1 = 100
    arg2.append(10)
    print("arg1", arg1)
    print("arg2", arg2)


n1 = 10
n2 = [22, 33, 44]
print("-----------------")
fun(n1, n2)
print("n1", n1)
print("n1", n2)
