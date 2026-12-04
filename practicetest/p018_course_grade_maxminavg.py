"""计算每个班级的最高分最低分平均分"""
# key = course, vaule = grade_list
course_grades = {}
with open("./course_student_grade_input.txt", encoding="utf_8") as fin:
    for line in fin:
        line = line[:-1]
        """采用了元组解包的原理"""
        course, sno, sname, grade = line.split(",")
        # print(course, sno, sname, grade)
        if course not in course_grades:
            course_grades[course] = []
        course_grades[course].append(int(grade))
print(course_grades)
for course, grades in course_grades.items():
    print(
        course,
        max(grades),
        min(grades),
        round(sum(grades) / len(grades),2)
    )
