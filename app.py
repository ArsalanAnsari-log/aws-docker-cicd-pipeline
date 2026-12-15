from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>🚀 Automated CI/CD Pipeline Live!</h1>
    <p>Deployed via GitHub Actions + Docker + AWS EC2</p>
    """

@app.route("/health")
def health():
    return jsonify(status="healthy", version=os.getenv("APP_VERSION", "1.0.0")), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
