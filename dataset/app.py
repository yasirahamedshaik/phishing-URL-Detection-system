from flask import Flask, request, render_template
import joblib
import pandas as pd
from feature_extraction import extract_features

app = Flask(__name__)

# Load trained model
model = joblib.load("phishing_model_demo.pkl")


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        url = request.form["url"]

        features = extract_features(url)

        df = pd.DataFrame([features])

        prediction = model.predict(df)

        if prediction[0] == 1:
            result = "⚠️ Phishing Website"
        else:
            result = "✅ Legitimate Website"

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)