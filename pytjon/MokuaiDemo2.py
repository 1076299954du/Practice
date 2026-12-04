def hello2():
    print("jjjdjdjdjddjjd")


def test():
    hello2()


# if __name__ == '__main__': test()

print(__name__)

if __name__ == "__main__":
    print("This script is running directly.")
else:
    print("This script is being imported.")
