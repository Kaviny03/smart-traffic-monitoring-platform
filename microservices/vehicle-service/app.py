from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def vehicle_status():
    return jsonify({
        "service": "Vehicle Service",
        "vehicles_detected": 120,
        "status": "running"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)