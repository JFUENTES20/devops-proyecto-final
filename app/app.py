from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TechSolutions Guatemala - DevOps Dashboard</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Segoe UI', sans-serif; background: #0f172a; color: #e2e8f0; }
        .header { background: linear-gradient(135deg, #1e40af, #7c3aed); padding: 30px; text-align: center; }
        .header h1 { font-size: 2.5em; color: white; margin-bottom: 5px; }
        .header p { color: #bfdbfe; font-size: 1.1em; }
        .container { max-width: 1200px; margin: 40px auto; padding: 0 20px; }
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 20px; margin-bottom: 30px; }
        .card { background: #1e293b; border-radius: 12px; padding: 25px; border: 1px solid #334155; }
        .card h3 { color: #60a5fa; margin-bottom: 15px; font-size: 1.1em; text-transform: uppercase; letter-spacing: 1px; }
        .status-badge { display: inline-block; padding: 5px 15px; border-radius: 20px; font-size: 0.85em; font-weight: bold; }
        .status-ok { background: #065f46; color: #6ee7b7; }
        .info-row { display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid #334155; }
        .info-row:last-child { border-bottom: none; }
        .info-label { color: #94a3b8; }
        .info-value { color: #e2e8f0; font-weight: 500; }
        .tech-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; }
        .tech-item { background: #0f172a; padding: 10px; border-radius: 8px; text-align: center; font-size: 0.9em; color: #60a5fa; }
        .footer { text-align: center; padding: 30px; color: #475569; border-top: 1px solid #1e293b; margin-top: 40px; }
        .api-links { display: flex; gap: 10px; flex-wrap: wrap; }
        .api-link { background: #1e40af; color: white; padding: 8px 15px; border-radius: 8px; text-decoration: none; font-size: 0.9em; }
        .api-link:hover { background: #2563eb; }
    </style>
</head>
<body>
    <div class="header">
        <h1>🚀 TechSolutions Guatemala</h1>
        <p>Infraestructura DevOps en la Nube - Sistemas Operativos II</p>
    </div>
    <div class="container">
        <div class="grid">
            <div class="card">
                <h3>Estado del Sistema</h3>
                <div class="info-row">
                    <span class="info-label">Aplicación</span>
                    <span class="status-badge status-ok">✓ Funcionando</span>
                </div>
                <div class="info-row">
                    <span class="info-label">Base de Datos</span>
                    <span class="status-badge status-ok">✓ Conectada</span>
                </div>
                <div class="info-row">
                    <span class="info-label">Docker Swarm</span>
                    <span class="status-badge status-ok">✓ Activo</span>
                </div>
                <div class="info-row">
                    <span class="info-label">CI/CD Pipeline</span>
                    <span class="status-badge status-ok">✓ Activo</span>
                </div>
            </div>
            <div class="card">
                <h3>Información del Servidor</h3>
                <div class="info-row">
                    <span class="info-label">Cloud</span>
                    <span class="info-value">Google Cloud Platform</span>
                </div>
                <div class="info-row">
                    <span class="info-label">Región</span>
                    <span class="info-value">us-central1-a</span>
                </div>
                <div class="info-row">
                    <span class="info-label">VM</span>
                    <span class="info-value">e2-micro</span>
                </div>
                <div class="info-row">
                    <span class="info-label">OS</span>
                    <span class="info-value">Ubuntu 22.04 LTS</span>
                </div>
                <div class="info-row">
                    <span class="info-label">IP Pública</span>
                    <span class="info-value">34.136.117.43</span>
                </div>
            </div>
            <div class="card">
                <h3>Tecnologías</h3>
                <div class="tech-grid">
                    <div class="tech-item">🐳 Docker</div>
                    <div class="tech-item">🐍 Python Flask</div>
                    <div class="tech-item">🐘 PostgreSQL</div>
                    <div class="tech-item">⚙️ GitHub Actions</div>
                    <div class="tech-item">☁️ GCP</div>
                    <div class="tech-item">🔄 Docker Swarm</div>
                </div>
            </div>
            <div class="card">
                <h3>API Endpoints</h3>
                <div class="api-links">
                    <a href="/" class="api-link">🏠 Home</a>
                    <a href="/health" class="api-link">❤️ Health</a>
                    <a href="/info" class="api-link">ℹ️ Info</a>
                    <a href="/status" class="api-link">📊 Status</a>
                </div>
            </div>
        </div>
    </div>
    <div class="footer">
        <p>José Daniel Fuentes Pérez | Sistemas Operativos II | 2026</p>
    </div>
</body>
</html>
"""

app = Flask(__name__)

@app.route('/')
def home():
    return HTML_TEMPLATE

@app.route('/health')
def health():
    return jsonify({"status": "ok", "servicio": "TechSolutions Guatemala"})

@app.route('/info')
def info():
    return jsonify({
        "proyecto": "Sistemas Operativos II",
        "empresa": "TechSolutions Guatemala",
        "tecnologias": ["Docker", "Flask", "PostgreSQL", "GitHub Actions", "GCP"],
        "version": "1.0.0"
    })

@app.route('/status')
def status():
    return jsonify({
        "app": "funcionando",
        "database": "conectada",
        "swarm": "activo",
        "hora": str(datetime.now())
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
    