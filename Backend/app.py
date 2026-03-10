from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from logic import get_suggestion

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return send_from_directory("../Frontend", "index.html")


@app.route("/suggest", methods=["POST"])
def suggest():
    data = request.json
    note = data["note"]

    result = get_suggestion(note)

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
