
weigt = 78.45
height = 176
Bmi = weigt / (height + weigt)
print("身高是", weigt)
print("BMI是%.2f" % (Bmi))
print("Bmi是{:.2f}".format(Bmi))


def jinzhizhuanhuan():
    num = int(input("请输入一个十进制的整数"))
    print("二进制数", bin(num))
    print("八进制数", oct(num))


if __name__ == '__main__':
    while True:
        try:
            jinzhizhuanhuan()
            break
        except:
            print("只能输入整数")
