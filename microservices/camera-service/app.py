from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def camera():
    return jsonify({
        "service": "Camera Service",
        "camera_status": "active",
        "cameras_online": 12
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8002)