"""统计每个兴趣的学生人数"""
from pathlib import Path

like_count = {}
data_file = Path(__file__).resolve().parent / "datas" / "many_texts" / "student_like.txt"
with open(data_file, encoding="utf-8") as fin:
    for line in fin:
        line = line[:-1]
        sname, likes = line.split(" ")
        like_list = likes.split(",")
        print(sname, likes, like_list)
        for like in like_list:
            if like not in like_count:
                like_count[like] = 0
            like_count[like] += 1

print(like_count)


