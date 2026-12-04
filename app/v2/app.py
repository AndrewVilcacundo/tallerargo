from flask import Flask, jsonify, render_template_string
import os
import socket

app = Flask(__name__)
VERSION = "v2"

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Argo Rollouts Demo - {{ version|upper }}</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, sans-serif; }
        body {
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            background: linear-gradient(135deg, #064e3b 0%, #10b981 100%);
            color: #f8fafc;
        }
        .card {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.25);
            border-radius: 20px;
            padding: 2.5rem 3rem;
            max-width: 520px;
            width: 90%;
            text-align: center;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.45);
        }
        .badge {
            display: inline-block;
            background: #059669;
            color: #ffffff;
            font-weight: 700;
            font-size: 0.9rem;
            padding: 0.4rem 1rem;
            border-radius: 9999px;
            letter-spacing: 0.08em;
            margin-bottom: 1.25rem;
        }
        h1 { font-size: 2.5rem; margin-bottom: 0.75rem; }
        p { color: #ecfdf5; line-height: 1.6; margin-bottom: 1.5rem; }
        .meta {
            background: rgba(6, 78, 59, 0.55);
            border-radius: 12px;
            padding: 1rem;
            font-size: 0.9rem;
            color: #a7f3d0;
            display: flex;
            justify-content: space-around;
        }
        .meta strong { color: #ffffff; display: block; margin-top: 0.2rem; }
    </style>
</head>
<body>
    <div class="card">
        <span class="badge">NUEVA VERSIÓN · GREEN / CANARY</span>
        <h1>Aplicación {{ version|upper }}</h1>
        <p>Nueva versión con interfaz renovada. Desplegada progresivamente mediante Argo Rollouts sin interrupciones.</p>
        <div class="meta">
            <div>Versión<strong>{{ version }}</strong></div>
            <div>Estado<strong>Healthy (200)</strong></div>
            <div>Pod<strong>{{ hostname }}</strong></div>
        </div>
    </div>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML, version=VERSION, hostname=socket.gethostname())

@app.route("/health")
def health():
    return jsonify({"status": "healthy", "version": VERSION}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
