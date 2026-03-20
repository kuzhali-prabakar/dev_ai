from flask import Flask, request, jsonify
from model import calculate_premium, check_risk

app = Flask(__name__)

@app.route("/")
def home():
    return "AI Insurance API Running"

@app.route("/premium", methods=["POST"])
def premium():
    data = request.json
    city = data.get("city")
    weather = data.get("weather")

    premium = calculate_premium(city, weather)
    return jsonify({"weekly_premium": premium})

@app.route("/claim", methods=["POST"])
def claim():
    data = request.json
    weather = data.get("weather")

    if check_risk(weather):
        return jsonify({"status": "Approved", "payout": 500})
    else:
        return jsonify({"status": "Rejected"})

if __name__ == "__main__":
    app.run(debug=True)