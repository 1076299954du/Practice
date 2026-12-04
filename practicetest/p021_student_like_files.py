"""统计每个兴趣的学生人数"""
like_count = {}
with open("D:\practice\practicetest\datas\many_texts\student_like.txt",encoding="utf-8") as fin:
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


