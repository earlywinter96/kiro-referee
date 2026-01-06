from flask import Flask, render_template, request
from referee import compare_tools

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    data = None
    if request.method == "POST":
        need = request.form["need"]
        data = compare_tools(need)

    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)
