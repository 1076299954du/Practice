# for i in range(1, 10):
#     for j in range(1, i+1):
#         print("%d*%d=%d"%(i, j, i*j), end="\t")
#     print()
for item in range(100, 1000):
    i = item // 100;
    j = (item // 10) % 10;
    k = item % 10;
    if item == i ** 3 + j ** 3 + k ** 3:
        print(item)

# print()
