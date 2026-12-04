import os

fo = open("foo.txt", "w+")
print("文件名: ", fo.name)
#print("是否已关闭", fo.close())
print("访问模式", fo.mode)
# fo.write('你好abc王晓明，hello ')
fo.write("就机构改革")
fo.close()
fo = open("foo.txt", "r")
print("内容", fo.read())
#print("末尾是否强制加空格",fo.softapace)
fo.close()
print("是否已关闭", fo.closed)

