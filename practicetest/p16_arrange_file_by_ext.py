"""按文件后缀整理文件"""
import os
import shutil
dir = "./arrange_dir"
# listdir函数  os 模块中返回目录的所有文件和文件夹名称列表
s = os.listdir(dir)
print(s)
for file in os.listdir(dir):
    # ext = os.path.splitext(file)
    # print(ext)
    # splitext os模块中返回指定路径名的根和扩展部分的元组
    ext = os.path.splitext(file)[1]
    ext = ext[1:]
    """isdir函数，判断某路径是否为目录"""
    if not os.path.isdir(f"{dir}/{ext}"):
        os.mkdir(f"{dir}/{ext}")
    source_path = f"{dir}/{file}"
    target_path = f"{dir}/{ext}/{file}"
    print(target_path)
    shutil.move(source_path, target_path)