from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Flask9 Running"

@app.route("/submit", methods=["POST"])
def submit():
    data = request.json
    return jsonify({
        "message": f"Hello {data['name']} ({data['email']}) from Flask9!"
    })

app.run(host="0.0.0.0", port=5000)
