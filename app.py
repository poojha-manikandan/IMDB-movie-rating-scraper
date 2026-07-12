from flask import Flask, jsonify
from flask_cors import CORS
import pandas as pd

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "IMDb Movie Rating Scraper API Running"

@app.route("/movies")
def movies():

    try:
        df = pd.read_csv("movies.csv")

        data = df.to_dict(orient="records")

        return jsonify({
            "count": len(data),
            "movies": data
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        })

if __name__ == "__main__":
    app.run(debug=True)