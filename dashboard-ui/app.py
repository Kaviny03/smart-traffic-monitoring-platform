import os
from flask import Flask, render_template, jsonify
import requests

app = Flask(__name__)

# Industry Standard: URLs settings from environment variables
# Service names connect via Kubernetes internal DNS
SERVICES = {
    "vehicle": "http://vehicle-service:8000",
    "signal": "http://traffic-signal-service:8001",
    "camera": "http://camera-service:8002",
    "violation": "http://violation-service:8003",
    "emergency": "http://emergency-service:8004",
    "notification": "http://notification-service:8005"
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/service/<name>")
def service(name):
    if name not in SERVICES:
        return jsonify({"error": "Service not found"}), 404
    try:
        # Fetching data from the microservice
        r = requests.get(SERVICES[name], timeout=3)
        return jsonify(r.json())
    except Exception as e:
        return jsonify({"status": "service unreachable", "error": str(e)}), 503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)