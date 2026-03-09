from flask import Flask, render_template, request
from recommender import generate_recommendation

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def home():

    recommendation = ""

    if request.method == "POST":

        gender = request.form["gender"]
        occasion = request.form["occasion"]
        weather = request.form["weather"]
        style = request.form["style"]

        recommendation = generate_recommendation(gender, occasion, weather, style)

    return render_template("index.html", recommendation=recommendation)

if __name__ == "__main__":
    app.run(debug=True)