from flask import Flask, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({
        "message": "Flask Backend Running Successfully!",
        "project": "Jenkins CI/CD Pipeline Assignment",
        "status": "success",
        "version": "1.0"
    })

@app.route("/api/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "flask-backend"
    })

@app.route("/api/message")
def message():
    return jsonify({
        "message": "Hello from Flask Backend!",
        "deployment": "AWS EC2 with Jenkins CI/CD"
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
