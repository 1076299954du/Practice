"""1.输出两数之和"""


def add_liangshuhe():
    while True:
        num1 = input("请输入第一个数：")
        num2 = input("请输入第二个数：")
        try:
            gentle = int(num1) + int(num2)
            print("第一个数{0}, 第二个数{1}, 它们的和是{2}".format(num1, num2, gentle))
            print(f"第一个数{num1}, 第二个数{num2}, 它们的和是{gentle}")
            break
        except ValueError:
            print("输入内容应为数字，请重新输入")


# add_liangshuhe()


"""2.输出数字的阶乘"""

"""使用for语句"""


def jiechengfor(n):
    if n < 0:
        raise ValueError("请输入一个非负整数")
    if n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result = result * i
        return result


# result = jiechengfor(5)
# print("阶乘结果为：", result)

"""3.计算圆的面积"""

import math


def circle_area():
    r = float(input("请输入圆的半径："))
    area = math.pi * r ** 2
    print("圆的面积%.3f" % area)


# circle_area()


"""4.给定区间求素数"""


def is_prime(number):
    if number <= 1:
        return False
    elif number == 2:
        return True
    else:
        for i in range(2, number):
            if number % i == 0:
                return False
    return True


def print_primes(begin, end):
    for number in range(begin, end + 1):
        if is_prime(number):
            print(f"{number} 是一个素数")


# print_primes(1, 25)

"""5.求N个数字的平方和"""


def Sum_of_squares(n):
    result = 0
    for i in range(1, n + 1):
        print(i ** 2)
        result = result + i * i
    print(result)


# Sum_of_squares(5)

"""6.计算列表中的和"""

list1 = [22, 55, 66, 77, 88, 88]
list2 = [33, 67, 56, 45, 677, 677, 56]


def list_total(list):
    total = 0
    for i in list:
        total = total + i
    return total


# print(f"列表中所有数的和是：", list_total(list1))

"""7.计算范围内的所有偶数"""


def print_even_number(start, end):
    result = []
    for i in range(start, end + 1):
        if i % 2 == 0:
            result.append(i)
    return result


print(f"范围之内的偶数", print_even_number(0, 10))

"""8.从列表中移除为偶数的元素"""


def remove_even_number_from_list(lst):
    for i in lst:
        if i % 2 == 0:
            lst.remove(i)
    return lst


print(remove_even_number_from_list(list1))

"""9.列表的去重"""


def get_unique_list(lst):
    result = []
    for item in lst:
        if item not in result:
            result.append(item)
    return result


print(f"原列表list2:, {list2}, 去重后的列表：", get_unique_list(list2))

"""10.列表的排序"""
list2.sort()
print(list2)

print("对列表2进行降序：", sorted(list2, reverse=True))
print("对列表2进行升序：", sorted(list2, reverse=False))

"""11.学生成绩排序"""
students = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 88,
    "Fsss": 555,
    "David": 95,
    "Eva": 90
}
students_sort = sorted(students, key=lambda x: x[0])
print(students_sort)

print("dangqianlujing ")