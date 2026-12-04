from flask import Flask, jsonify
import os

app = Flask(__name__)
VERSION = "v2-broken"

@app.route("/")
def index():
    return "Error interno en V2-broken", 500

@app.route("/health")
def health():
    return jsonify({"status": "unhealthy", "version": VERSION, "error": "Simulated healthcheck failure"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
