from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def violation():
    return jsonify({
        "service": "Violation Service",
        "violations_today": 15,
        "type": "Red Signal Jump"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8003)