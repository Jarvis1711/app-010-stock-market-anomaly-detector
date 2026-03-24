from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/")
def home():
    return jsonify(
        app_name="Stock Market Anomaly Detector",
        app_number=10,
        summary="Alerts users when a specific stock moves outside its 30-day volatility range.",
        status="running"
    )


@app.post("/poc")
def poc():
    payload = request.get_json(silent=True) or {}
    return jsonify(
        message="Proof-of-concept endpoint reached",
        app_name="Stock Market Anomaly Detector",
        received=payload
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
