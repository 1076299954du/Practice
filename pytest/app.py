from flask import Flask, render_template
import random
app = Flask(__name__)
hero =["艾格斯",
        "多莉",
        "黎九",
        "由利耶",
        "曼奇",
        "温妮",
        "伊芙",
        "贝儿",
        "西奥多拉",
        "茉莉",
        "伊利斯",
        "缪斯利",
        "格瑞塔",
        "菲比",
        "英格丽德",
        "米库娅",
        "米亚琪",
]

@app.route("/index")
def index():
    return render_template("index.html", hero = hero)

@app.route("/choujiang")
def choujiang():
        num  = random.randint(0, len(hero)-1)
        return render_template("index.html", hero = hero, h = hero[num])


app.run(debug=True)
