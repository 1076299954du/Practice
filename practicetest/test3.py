"""统计学生成绩文件最高分最低分平均分"""


def compute_score():
    scores = []
    with open("student_grade_input", encoding="utf_8") as fin:
        for line in fin:
            line = line[:-1]
            fields, a,b = line.split(",")
            print(fields, a,b )
            scores.append(int(fields[-1]))
        print(scores)
    max_score = max(scores)
    min_score = min(scores)
    avg_score = round(sum(scores) / len(scores), 2)
    return max_score, min_score, avg_score


max_score, min_score, avg_score = compute_score()
print(f"max_score={max_score},min_score={min_score},avg_score = {avg_score}")
