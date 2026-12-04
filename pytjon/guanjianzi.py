def hello(Greetings=10, universe=20):
    print(Greetings, universe)
    return Greetings, universe


# print(hello(10,20))

fp = open('D:/test.text', 'w')
print("ddddadadada",file=fp)
fp.write("dgkjgkgkgkgkg")
fp.close()

with open ('D:/test.text', 'w') as file:
    file.write("及得及得解决的\t,jjdjdjjdap")


