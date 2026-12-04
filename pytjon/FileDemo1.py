import requests

f = open("foo.txt", "r+")

for i in range(3):
    print(str(i) + ":" + f.readline(), end="")
# q = f.read()
# print(q)
f.close()


with open ("foo.txt", "r+") as e:
    print(e.readline())

print((120000*2.35/100) *2)
requests.get()
