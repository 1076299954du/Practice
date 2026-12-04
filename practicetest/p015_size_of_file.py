import os
"""获取路径下文件的大小"""
print(os.path.getsize("D:\小说\一念永恒.txt"))
sum_size = 0
for file in os.listdir("."):
    """isfile 判断路径是否为文件"""
    if os.path.isfile(file):
        """getszie 获取文件大小，返回字节"""
        sum_size += os.path.getsize(file)

print("目录下文件的大小:", sum_size/1000)