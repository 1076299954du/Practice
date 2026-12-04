import time
import datetime


def func():
    print("执行任务")


def main():
    while True:
        """ #获取当前时间"""
        now = datetime.datetime.now()
        print(now)
        if now.hour == 16 and now.minute == 20:
            print("开始执行任务")
            func()
        time.sleep(60)


if __name__ == "__main__":
    main()
