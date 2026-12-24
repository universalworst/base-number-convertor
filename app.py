from flask import Flask, render_template, request
from converter import full_conversion

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    number = None
    base_start = None
    base_end = None
    result = None
    if request.method == "POST":
        number = request.form.get("number")
        print(number)
        base_start = request.form.get("base_start")
        print(base_start)
        base_end = request.form.get("base_end")
        print(base_end)
        result = full_conversion(number, base_start, base_end)
    return render_template("index.html", result=result, number=number, base_start=base_start, base_end=base_end)

@app.route("/convert")
def convert():
    return render_template("index.html")