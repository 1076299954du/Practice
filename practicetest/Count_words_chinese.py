"""统计中文小说中词语出现的次数"""
import jieba
import re

word_count = {}
fin = open(r"D:\小说\一念永恒.txt", "r", encoding='utf-8').read()
# with open("D:\小说\一念永恒.txt", encoding="utf_8") as fin:
words = jieba.lcut(fin)
for word in words:
    if re.match("[\u4e00-\u9fa5]{2,4}", word):
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
sorted_word_count = sorted(word_count.items(), key=lambda x: x[1], reverse=True)[:20]  # 注意这里将排序结果赋值给了一个新变量
for name, count in sorted_word_count:
    print(name, count)

#     if len(word) ==1 :
#         continue
#     else:
#         word_count[word] = word_count.get(word, 0)+ 1
# temp = list(word_count.items())
# temp.sort(key=lambda x:x[1], reverse=True)
# for i in range(15):
#     word, word_count =temp [i]
#     print("{0:<10}".format(word,word_count))
