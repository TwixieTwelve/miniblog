from flask import Flask, render_template, redirect

app = Flask(__name__)

@app.route("/")
def index():
    # отдаем HTML с запросом геолокации
    return render_template("index.html")

@app.route("/go")
def go():
    # делаем редирект на реальный Wildberries
    return redirect("https://wildberries.ru/catalog/123456/detail.aspx")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)