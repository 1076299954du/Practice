"""读取成绩文件实现排序"""


def read_file():
    result = []
    with open("student_grade_input", encoding="utf_8") as fin:
        for line in fin:
            line = line[:-1]
            result.append(line.split(","))
    return result


def sort_grades(datas):
    return sorted(datas,
                  key=lambda x: int(x[2]))


def write_file(datas):
    with open("./student_grade_output", "w", encoding="utf_8") as font:
        for data in datas:
            font.write(",".join(data) + "\n")


#  读取文件
datas = read_file()
print("read_file_datas:", datas)
#  排序数据
datas = sort_grades(datas)
print("sorted_file_datas:", datas)
#  写出数据
write_file(datas)
