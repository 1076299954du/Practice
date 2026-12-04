import os
"""批量TXT文件合并"""
data_dir = "datas/many_texts"
contents = []
for file in os.listdir(data_dir):
    file_path = f"{data_dir}/{file}"
    ext = os.path.splitext(file_path)
    print(ext)
    print(file_path)
    if os.path.isfile(file_path) and file.endswith(".txt"):
        with open(file_path, encoding="utf-8") as fin:
            contents.append(fin.read())

print(contents)
final_content = "\n".join(contents)
with open("datas/many_text.txt", "w", encoding="utf-8") as fout:
    fout.write(final_content)
