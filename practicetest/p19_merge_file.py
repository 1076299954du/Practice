"""链接2个目录"""
course_teacher_map = {}
with open("./datas/course_teacher", encoding="utf-8") as fin:
    for line in fin:
        line = line[:-1]
        course, teacher = line.split(",")
        course_teacher_map[course] = teacher

print(course_teacher_map)


with open("./course_student_grade_input", encoding="utf_8") as fin:
    for line in fin:
        line = line[:-1]
        course, sno, sname, grade = line.split(",")
        teacher = course_teacher_map.get(course)
        print(course, sno, sname, grade, teacher)
