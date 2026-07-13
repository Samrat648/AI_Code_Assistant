from flask import Flask, render_template, request
from ai import generate_code

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        language = request.form["language"]
        task = request.form["task"]
        prompt = request.form["prompt"]

        result = generate_code(language, task, prompt)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)