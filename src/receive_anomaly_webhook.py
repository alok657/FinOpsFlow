
from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def receive_webhook():
    alert_data = request.get_json(silent=True)

    if not alert_data:
        return jsonify({"error": "Invalid JSON data"}), 400

    with open("logs/anomaly_alerts.log", "a", encoding="utf-8") as file:
        file.write(f"\n--- Alert Received: {datetime.now()} ---\n")
        file.write(str(alert_data) + "\n")

    print("Anomaly alert received successfully!")
    print(alert_data)

    return jsonify({
        "status": "success",
        "message": "Anomaly alert received"
    }), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
