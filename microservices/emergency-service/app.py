from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def emergency():
    return jsonify({
        "service": "Emergency Service",
        "ambulance_detected": True,
        "priority_signal": "enabled"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8004)