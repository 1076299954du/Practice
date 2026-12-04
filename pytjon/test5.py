fo = open("xiaoniu.txt", "rb+")
# 刷新缓冲区
fo.flush()
print
"文件名为: ", fo.name
print
"文件描述符为: ", fo.fileno()
print
"文件连接到一个终端设备:", fo.isatty()
# next 返回文件下一行
for index in range(5):
    line = fo.next()
print
"第 %d 行 - %s" % (index + 1, line),
print
fo.seek(0)
for line in fo.readlines():
    print
line,
# 关闭文件
fo.close()
