"""计算统计英语文章中词语出现最多的次数"""
word_count = {}
with open("./wenzhang", encoding="utf_8") as fin:
    for line in fin:
        line = line[:-1]
        words = line.split()
        for word in words:
            if word not in word_count:
                word_count[word] = 0
            word_count[word] += 1
# print(word_count.items())
print(sorted(
    word_count.items(),
    key=lambda x: x[-1],
    reverse=True
)[:10])


