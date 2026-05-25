from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "mensaje": "¡Bienvenido a mi API DevOps!",
        "status": "funcionando",
        "hora": str(datetime.now())
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "ok"
    })

@app.route('/info')
def info():
    return jsonify({
        "proyecto": "Sistemas Operativos II",
        "tecnologias": ["Docker", "Flask", "PostgreSQL", "GitHub Actions", "GCP"],
        "version": "1.0.0"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)