from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def signal():
    return jsonify({
        "service": "Traffic Signal Service",
        "signal_status": "GREEN",
        "location": "Main Junction"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8001)