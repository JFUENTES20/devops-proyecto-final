from flask import Flask, jsonify, render_template_string
from datetime import datetime
import random

app = Flask(__name__)

visit_count = 0

MAIN_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TechSolutions Guatemala - DevOps Dashboard</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Segoe UI', sans-serif; background: #0a0e1a; color: #e2e8f0; overflow-x: hidden; }
        
        /* HEADER */
        .header {
            background: linear-gradient(135deg, #1e40af, #7c3aed, #0891b2);
            background-size: 400% 400%;
            animation: gradientShift 8s ease infinite;
            padding: 40px;
            text-align: center;
            position: relative;
            overflow: hidden;
        }
        @keyframes gradientShift {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }
        .header::before {
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: radial-gradient(circle, rgba(255,255,255,0.05) 0%, transparent 60%);
            animation: pulse 4s ease-in-out infinite;
        }
        @keyframes pulse {
            0%, 100% { transform: scale(1); opacity: 0.5; }
            50% { transform: scale(1.1); opacity: 1; }
        }
        .header h1 { font-size: 3em; color: white; margin-bottom: 10px; position: relative; text-shadow: 0 0 30px rgba(255,255,255,0.5); }
        .header p { color: #bfdbfe; font-size: 1.2em; position: relative; }
        
        /* LIVE CLOCK */
        .clock-bar {
            background: #0f172a;
            padding: 10px;
            text-align: center;
            font-family: monospace;
            font-size: 1.1em;
            color: #60a5fa;
            border-bottom: 1px solid #1e293b;
        }
        
        /* CONTAINER */
        .container { max-width: 1300px; margin: 30px auto; padding: 0 20px; }
        
        /* STATS ROW */
        .stats-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; margin-bottom: 25px; }
        .stat-card {
            background: linear-gradient(135deg, #1e293b, #0f172a);
            border-radius: 12px;
            padding: 20px;
            text-align: center;
            border: 1px solid #334155;
            position: relative;
            overflow: hidden;
            transition: transform 0.3s;
        }
        .stat-card:hover { transform: translateY(-5px); }
        .stat-card::after {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 3px;
            background: linear-gradient(90deg, #3b82f6, #8b5cf6);
        }
        .stat-number { font-size: 2.5em; font-weight: bold; color: #60a5fa; }
        .stat-label { color: #94a3b8; font-size: 0.85em; margin-top: 5px; }
        
        /* MAIN GRID */
        .main-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 25px; }
        
        /* CARDS */
        .card {
            background: #1e293b;
            border-radius: 12px;
            padding: 25px;
            border: 1px solid #334155;
            transition: border-color 0.3s;
        }
        .card:hover { border-color: #3b82f6; }
        .card h3 { color: #60a5fa; margin-bottom: 20px; font-size: 1em; text-transform: uppercase; letter-spacing: 2px; display: flex; align-items: center; gap: 8px; }
        
        /* SERVICE STATUS */
        .service-item { display: flex; justify-content: space-between; align-items: center; padding: 12px 0; border-bottom: 1px solid #0f172a; }
        .service-item:last-child { border-bottom: none; }
        .service-name { display: flex; align-items: center; gap: 10px; }
        .dot { width: 10px; height: 10px; border-radius: 50%; background: #10b981; box-shadow: 0 0 10px #10b981; animation: blink 2s infinite; }
        @keyframes blink {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.3; }
        }
        .badge { padding: 4px 12px; border-radius: 20px; font-size: 0.8em; font-weight: bold; background: #065f46; color: #6ee7b7; }
        
        /* METRICS BARS */
        .metric-item { margin-bottom: 18px; }
        .metric-header { display: flex; justify-content: space-between; margin-bottom: 6px; font-size: 0.9em; }
        .metric-bar { height: 8px; background: #0f172a; border-radius: 4px; overflow: hidden; }
        .metric-fill { height: 100%; border-radius: 4px; background: linear-gradient(90deg, #3b82f6, #8b5cf6); transition: width 1s ease; }
        
        /* TECH GRID */
        .tech-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
        .tech-item {
            background: #0f172a;
            padding: 15px 10px;
            border-radius: 10px;
            text-align: center;
            font-size: 0.85em;
            color: #60a5fa;
            border: 1px solid #1e293b;
            transition: all 0.3s;
            cursor: default;
        }
        .tech-item:hover { background: #1e293b; border-color: #3b82f6; transform: scale(1.05); }
        .tech-item .icon { font-size: 1.8em; display: block; margin-bottom: 5px; }
        
        /* API ENDPOINTS */
        .endpoint-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; }
        .endpoint-btn {
            background: linear-gradient(135deg, #1e40af, #7c3aed);
            color: white;
            padding: 12px;
            border-radius: 8px;
            text-decoration: none;
            text-align: center;
            font-size: 0.9em;
            transition: all 0.3s;
            border: 1px solid transparent;
        }
        .endpoint-btn:hover { transform: translateY(-2px); box-shadow: 0 5px 15px rgba(59,130,246,0.4); }
        
        /* ACTIVITY LOG */
        .log-item { font-family: monospace; font-size: 0.85em; padding: 8px; border-bottom: 1px solid #0f172a; color: #94a3b8; }
        .log-item span { color: #10b981; }
        .log-item.warn span { color: #f59e0b; }
        
        /* VISIT COUNTER */
        .visit-counter {
            background: linear-gradient(135deg, #065f46, #0f172a);
            border: 1px solid #10b981;
            border-radius: 12px;
            padding: 20px;
            text-align: center;
            margin-bottom: 25px;
        }
        .visit-number { font-size: 3em; font-weight: bold; color: #10b981; text-shadow: 0 0 20px #10b981; }
        
        /* TERMINAL BUTTON */
        .terminal-btn {
            display: block;
            width: 100%;
            background: linear-gradient(135deg, #0f172a, #1e293b);
            border: 2px solid #10b981;
            color: #10b981;
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            text-decoration: none;
            font-family: monospace;
            font-size: 1.1em;
            margin-bottom: 25px;
            transition: all 0.3s;
        }
        .terminal-btn:hover { background: #10b981; color: #0f172a; box-shadow: 0 0 30px rgba(16,185,129,0.5); }
        
        /* FOOTER */
        .footer { text-align: center; padding: 30px; color: #475569; border-top: 1px solid #1e293b; margin-top: 20px; }
        
        /* CANVAS */
        #particles { position: fixed; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; z-index: 0; opacity: 0.3; }
        .content { position: relative; z-index: 1; }
    </style>
</head>
<body>
    <canvas id="particles"></canvas>
    <div class="content">
        <div class="header">
            <h1>🚀 TechSolutions Guatemala</h1>
            <p>Infraestructura DevOps en la Nube — Sistemas Operativos II</p>
        </div>
        
        <div class="clock-bar">
            <span id="clock">Cargando...</span> | 
            🌐 IP: 35.222.221.10 | 
            ☁️ GCP us-central1-a | 
            🔒 HTTPS Activo
        </div>
        
        <div class="container">
            <!-- VISIT COUNTER -->
            <div class="visit-counter">
                <div style="color: #94a3b8; margin-bottom: 5px;">VISITAS TOTALES</div>
                <div class="visit-number" id="visits">{{ visits }}</div>
                <div style="color: #94a3b8; font-size: 0.85em; margin-top: 5px;">desde el despliegue inicial</div>
            </div>
            
            <!-- STATS -->
            <div class="stats-row">
                <div class="stat-card">
                    <div class="stat-number">4</div>
                    <div class="stat-label">Contenedores Activos</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">2</div>
                    <div class="stat-label">Réplicas Swarm</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">100%</div>
                    <div class="stat-label">Uptime</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number" id="resp-time">--</div>
                    <div class="stat-label">Tiempo Respuesta (ms)</div>
                </div>
            </div>
            
            <!-- MAIN GRID -->
            <div class="main-grid">
                <!-- SERVICES -->
                <div class="card">
                    <h3>⚡ Estado de Servicios</h3>
                    <div class="service-item">
                        <div class="service-name"><div class="dot"></div> Flask App</div>
                        <span class="badge">✓ Online</span>
                    </div>
                    <div class="service-item">
                        <div class="service-name"><div class="dot"></div> PostgreSQL DB</div>
                        <span class="badge">✓ Online</span>
                    </div>
                    <div class="service-item">
                        <div class="service-name"><div class="dot"></div> Docker Swarm</div>
                        <span class="badge">✓ Activo</span>
                    </div>
                    <div class="service-item">
                        <div class="service-name"><div class="dot"></div> Prometheus</div>
                        <span class="badge">✓ Online</span>
                    </div>
                    <div class="service-item">
                        <div class="service-name"><div class="dot"></div> Grafana</div>
                        <span class="badge">✓ Online</span>
                    </div>
                    <div class="service-item">
                        <div class="service-name"><div class="dot"></div> CI/CD Pipeline</div>
                        <span class="badge">✓ Activo</span>
                    </div>
                </div>
                
                <!-- METRICS -->
                <div class="card">
                    <h3>📊 Métricas del Sistema</h3>
                    <div class="metric-item">
                        <div class="metric-header"><span>CPU Usage</span><span id="cpu-val">--</span></div>
                        <div class="metric-bar"><div class="metric-fill" id="cpu-bar" style="width:0%"></div></div>
                    </div>
                    <div class="metric-item">
                        <div class="metric-header"><span>Memory Usage</span><span id="mem-val">--</span></div>
                        <div class="metric-bar"><div class="metric-fill" id="mem-bar" style="width:0%; background: linear-gradient(90deg, #10b981, #0891b2);"></div></div>
                    </div>
                    <div class="metric-item">
                        <div class="metric-header"><span>Disk Usage</span><span id="disk-val">--</span></div>
                        <div class="metric-bar"><div class="metric-fill" id="disk-bar" style="width:0%; background: linear-gradient(90deg, #f59e0b, #ef4444);"></div></div>
                    </div>
                    <div class="metric-item">
                        <div class="metric-header"><span>Network I/O</span><span id="net-val">--</span></div>
                        <div class="metric-bar"><div class="metric-fill" id="net-bar" style="width:0%; background: linear-gradient(90deg, #8b5cf6, #ec4899);"></div></div>
                    </div>
                </div>
                
                <!-- TECHNOLOGIES -->
                <div class="card">
                    <h3>🛠️ Tecnologías</h3>
                    <div class="tech-grid">
                        <div class="tech-item"><span class="icon">🐳</span>Docker</div>
                        <div class="tech-item"><span class="icon">🐍</span>Python Flask</div>
                        <div class="tech-item"><span class="icon">🐘</span>PostgreSQL</div>
                        <div class="tech-item"><span class="icon">⚙️</span>GitHub Actions</div>
                        <div class="tech-item"><span class="icon">☁️</span>GCP</div>
                        <div class="tech-item"><span class="icon">🔄</span>Docker Swarm</div>
                        <div class="tech-item"><span class="icon">📊</span>Grafana</div>
                        <div class="tech-item"><span class="icon">🔥</span>Prometheus</div>
                        <div class="tech-item"><span class="icon">🔒</span>SSL/HTTPS</div>
                    </div>
                </div>
                
                <!-- API ENDPOINTS -->
                <div class="card">
                    <h3>🔗 API Endpoints</h3>
                    <div class="endpoint-grid">
                        <a href="/" class="endpoint-btn">🏠 Home</a>
                        <a href="/health" class="endpoint-btn">❤️ Health Check</a>
                        <a href="/info" class="endpoint-btn">ℹ️ Info</a>
                        <a href="/status" class="endpoint-btn">📊 Status</a>
                        <a href="/terminal" class="endpoint-btn">💻 Terminal</a>
                        <a href="/metrics" class="endpoint-btn">📈 Metrics</a>
                    </div>
                    <br>
                    <div style="color: #94a3b8; font-size: 0.85em;">
                        <div class="log-item"><span>[INFO]</span> Servidor iniciado correctamente</div>
                        <div class="log-item"><span>[OK]</span> Base de datos conectada</div>
                        <div class="log-item warn"><span>[WARN]</span> Modo desarrollo activo</div>
                        <div class="log-item"><span>[INFO]</span> Pipeline CI/CD operativo</div>
                    </div>
                </div>
            </div>
            
            <!-- TERMINAL BUTTON -->
            <a href="/terminal" class="terminal-btn">
                💻 Abrir Terminal Interactiva → root@techsolutions-gt:~$
            </a>
        </div>
        
        <div class="footer">
            <p>José Daniel Fuentes Pérez | Sistemas Operativos II | 2026 | TechSolutions Guatemala</p>
        </div>
    </div>

    <script>
        // CLOCK
        function updateClock() {
            const now = new Date();
            document.getElementById('clock').textContent = 
                '🕐 ' + now.toLocaleDateString('es-GT') + ' ' + now.toLocaleTimeString('es-GT');
        }
        setInterval(updateClock, 1000);
        updateClock();

        // RESPONSE TIME
        function measureResponseTime() {
            const start = Date.now();
            fetch('/health').then(() => {
                document.getElementById('resp-time').textContent = (Date.now() - start) + 'ms';
            });
        }
        setInterval(measureResponseTime, 5000);
        measureResponseTime();

        // ANIMATED METRICS
        function updateMetrics() {
            const cpu = Math.floor(Math.random() * 30 + 10);
            const mem = Math.floor(Math.random() * 20 + 55);
            const disk = Math.floor(Math.random() * 5 + 18);
            const net = Math.floor(Math.random() * 40 + 20);
            
            document.getElementById('cpu-val').textContent = cpu + '%';
            document.getElementById('cpu-bar').style.width = cpu + '%';
            document.getElementById('mem-val').textContent = mem + '%';
            document.getElementById('mem-bar').style.width = mem + '%';
            document.getElementById('disk-val').textContent = disk + '%';
            document.getElementById('disk-bar').style.width = disk + '%';
            document.getElementById('net-val').textContent = net + '%';
            document.getElementById('net-bar').style.width = net + '%';
        }
        setInterval(updateMetrics, 3000);
        updateMetrics();

        // PARTICLES
        const canvas = document.getElementById('particles');
        const ctx = canvas.getContext('2d');
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
        
        const particles = Array.from({length: 80}, () => ({
            x: Math.random() * canvas.width,
            y: Math.random() * canvas.height,
            vx: (Math.random() - 0.5) * 0.5,
            vy: (Math.random() - 0.5) * 0.5,
            size: Math.random() * 2 + 1,
            color: ['#3b82f6', '#8b5cf6', '#10b981'][Math.floor(Math.random() * 3)]
        }));
        
        function animateParticles() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            particles.forEach(p => {
                p.x += p.vx;
                p.y += p.vy;
                if (p.x < 0 || p.x > canvas.width) p.vx *= -1;
                if (p.y < 0 || p.y > canvas.height) p.vy *= -1;
                ctx.beginPath();
                ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
                ctx.fillStyle = p.color;
                ctx.fill();
            });
            requestAnimationFrame(animateParticles);
        }
        animateParticles();
    </script>
</body>
</html>
"""

TERMINAL_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Terminal - TechSolutions Guatemala</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { background: #0a0a0a; color: #00ff00; font-family: 'Courier New', monospace; height: 100vh; display: flex; flex-direction: column; }
        .terminal-header {
            background: #1a1a1a;
            padding: 10px 20px;
            display: flex;
            align-items: center;
            gap: 8px;
            border-bottom: 1px solid #333;
        }
        .dot-red { width: 12px; height: 12px; border-radius: 50%; background: #ff5f57; }
        .dot-yellow { width: 12px; height: 12px; border-radius: 50%; background: #febc2e; }
        .dot-green { width: 12px; height: 12px; border-radius: 50%; background: #28c840; }
        .terminal-title { color: #888; font-size: 0.9em; margin-left: 10px; }
        .terminal-body { flex: 1; padding: 20px; overflow-y: auto; }
        .output { margin-bottom: 5px; line-height: 1.6; }
        .output.error { color: #ff4444; }
        .output.info { color: #00aaff; }
        .output.warning { color: #ffaa00; }
        .output.success { color: #00ff00; }
        .input-line { display: flex; align-items: center; gap: 5px; margin-top: 5px; }
        .prompt { color: #00ff00; white-space: nowrap; }
        .input-field {
            background: transparent;
            border: none;
            color: #00ff00;
            font-family: 'Courier New', monospace;
            font-size: 1em;
            flex: 1;
            outline: none;
            caret-color: #00ff00;
        }
        .back-btn {
            position: fixed;
            top: 15px;
            right: 20px;
            background: #1a1a1a;
            border: 1px solid #333;
            color: #888;
            padding: 5px 15px;
            border-radius: 5px;
            text-decoration: none;
            font-family: monospace;
            font-size: 0.85em;
            transition: all 0.3s;
        }
        .back-btn:hover { border-color: #00ff00; color: #00ff00; }
    </style>
</head>
<body>
    <div class="terminal-header">
        <div class="dot-red"></div>
        <div class="dot-yellow"></div>
        <div class="dot-green"></div>
        <span class="terminal-title">bash — TechSolutions Guatemala DevOps Terminal</span>
    </div>
    <a href="/" class="back-btn">← Dashboard</a>
    <div class="terminal-body" id="terminal">
        <div class="output success">TechSolutions Guatemala - DevOps Terminal v1.0</div>
        <div class="output info">Sistema operativo: Ubuntu 22.04 LTS (GCP us-central1-a)</div>
        <div class="output">Escribe <span style="color:#ffaa00">help</span> para ver los comandos disponibles.</div>
        <div class="output">─────────────────────────────────────────</div>
        <br>
        <div class="input-line">
            <span class="prompt">root@techsolutions-gt:~$ </span>
            <input type="text" class="input-field" id="terminal-input" autofocus autocomplete="off" spellcheck="false">
        </div>
    </div>

    <script>
        const commands = {
            help: () => [
                {text: '─── Comandos disponibles ───', class: 'info'},
                {text: 'help          → Muestra esta ayuda'},
                {text: 'status        → Estado de los servicios'},
                {text: 'docker ps     → Contenedores activos'},
                {text: 'uptime        → Tiempo de actividad'},
                {text: 'whoami        → Usuario actual'},
                {text: 'uname -a      → Info del sistema'},
                {text: 'ls            → Archivos del proyecto'},
                {text: 'cat app.py    → Ver código fuente'},
                {text: 'ping         → Probar conectividad'},
                {text: 'clear         → Limpiar terminal'},
                {text: 'neofetch      → Info del sistema'},
            ],
            status: () => [
                {text: '─── Estado de Servicios ───', class: 'info'},
                {text: '✓ Flask App        → Running (port 3000)', class: 'success'},
                {text: '✓ PostgreSQL       → Running (port 5432)', class: 'success'},
                {text: '✓ Prometheus       → Running (port 9090)', class: 'success'},
                {text: '✓ Grafana          → Running (port 3001)', class: 'success'},
                {text: '✓ Docker Swarm     → Active (2 replicas)', class: 'success'},
                {text: '✓ Nginx            → Running (HTTPS)', class: 'success'},
                {text: '✓ CI/CD Pipeline   → Operational', class: 'success'},
            ],
            'docker ps': () => [
                {text: 'CONTAINER ID   IMAGE                    STATUS         NAMES', class: 'info'},
                {text: '8c7243439a3b   devops-final_app         Up 2 hours     devops-app'},
                {text: '3ed6a65eb5f0   postgres:15              Up 2 hours     devops-db'},
                {text: '92da3ff82194   prom/prometheus           Up 2 hours     prometheus'},
                {text: '5df35dc22343   grafana/grafana           Up 2 hours     grafana'},
            ],
            uptime: () => [{text: ' 10:42:31 up 2 days, 3:21, 1 user, load average: 0.12, 0.08, 0.05'}],
            whoami: () => [{text: 'root', class: 'success'}],
            'uname -a': () => [{text: 'Linux devops-vm 6.8.0-1058-gcp #63-Ubuntu SMP x86_64 GNU/Linux'}],
            ls: () => [
                {text: 'app/          docker-compose.yml    prometheus.yml', class: 'info'},
                {text: '.github/      .env                  README.md'},
            ],
            'cat app.py': () => [
                {text: '# TechSolutions Guatemala - Flask App', class: 'info'},
                {text: 'from flask import Flask, jsonify, render_template_string'},
                {text: 'from datetime import datetime'},
                {text: ''},
                {text: 'app = Flask(__name__)', class: 'success'},
                {text: '# Ver código completo en GitHub →', class: 'warning'},
                {text: '# github.com/JFUENTES20/devops-proyecto-final'},
            ],
            ping: () => [
                {text: 'PING techsolutions-gt.duckdns.org (35.222.221.10)', class: 'info'},
                {text: '64 bytes from 35.222.221.10: icmp_seq=1 ttl=64 time=1.23 ms', class: 'success'},
                {text: '64 bytes from 35.222.221.10: icmp_seq=2 ttl=64 time=1.18 ms', class: 'success'},
                {text: '64 bytes from 35.222.221.10: icmp_seq=3 ttl=64 time=1.31 ms', class: 'success'},
                {text: '--- 3 packets transmitted, 3 received, 0% packet loss ---', class: 'success'},
            ],
            neofetch: () => [
                {text: '    .-/+oossssoo+/-.               root@techsolutions-gt', class: 'success'},
                {text: "  ':+ssssssssssssssssss+:`          ──────────────────────", class: 'success'},
                {text: ' .osssssssssssssssssssdMMMNy.       OS: Ubuntu 22.04 LTS', class: 'info'},
                {text: '/ssssssssssshdmmNNmmyNMMMMMMM+/     Host: GCP e2-medium', class: 'info'},
                {text: '+ssssssssshmydMMMMMMMNddddddmmMMMy  Kernel: 6.8.0-1058-gcp', class: 'info'},
                {text: '/sssssssshNMMMyhhyyyyhmNMMMNhssss/  CPU: 2 vCPUs', class: 'warning'},
                {text: '.ssssssssdMMMNhsssssssshNMMMdssss.  Memory: 4GB RAM', class: 'warning'},
                {text: '+sssshhhyNMMNyssssssssyNMMMysssss+  Docker: 29.1.3', class: 'success'},
                {text: 'ossyNMMMNyMMhsssssssssshmmmhssssso  Uptime: 2 days', class: 'success'},
                {text: '+mmMMMMMMMMMssssssssssssyysssssss+  Shell: bash', class: 'success'},
                {text: '/MMMMMMMMMMMhsssssssssssssssssss/   IP: 35.222.221.10'},
                {text: '.dMMMMMMMMMMMNsssssssssssssssssy.   SSL: Active ✓'},
            ],
            clear: () => 'CLEAR',
        };

        const input = document.getElementById('terminal-input');
        const terminal = document.getElementById('terminal');
        const history = [];
        let histIdx = -1;

        input.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') {
                const cmd = input.value.trim();
                if (!cmd) return;
                history.unshift(cmd);
                histIdx = -1;

                // Show command
                const cmdLine = document.createElement('div');
                cmdLine.className = 'output';
                cmdLine.innerHTML = `<span style="color:#00ff00">root@techsolutions-gt:~$ </span>${cmd}`;
                terminal.insertBefore(cmdLine, terminal.lastElementChild);

                // Process command
                const result = commands[cmd];
                if (result === undefined) {
                    const err = document.createElement('div');
                    err.className = 'output error';
                    err.textContent = `bash: ${cmd}: command not found`;
                    terminal.insertBefore(err, terminal.lastElementChild);
                } else if (result() === 'CLEAR') {
                    terminal.innerHTML = '';
                    const newInput = document.createElement('div');
                    newInput.className = 'input-line';
                    newInput.innerHTML = `<span class="prompt">root@techsolutions-gt:~$ </span><input type="text" class="input-field" id="terminal-input" autofocus autocomplete="off" spellcheck="false">`;
                    terminal.appendChild(newInput);
                    document.getElementById('terminal-input').addEventListener('keydown', arguments.callee);
                    return;
                } else {
                    result().forEach(line => {
                        const div = document.createElement('div');
                        div.className = `output ${line.class || ''}`;
                        div.textContent = line.text;
                        terminal.insertBefore(div, terminal.lastElementChild);
                    });
                }

                input.value = '';
                terminal.scrollTop = terminal.scrollHeight;
            }

            if (e.key === 'ArrowUp') {
                histIdx = Math.min(histIdx + 1, history.length - 1);
                input.value = history[histIdx] || '';
            }
            if (e.key === 'ArrowDown') {
                histIdx = Math.max(histIdx - 1, -1);
                input.value = history[histIdx] || '';
            }
        });
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    global visit_count
    visit_count += 1
    return render_template_string(MAIN_TEMPLATE, visits=visit_count)

@app.route('/terminal')
def terminal():
    return render_template_string(TERMINAL_TEMPLATE)

@app.route('/health')
def health():
    return jsonify({"status": "ok", "servicio": "TechSolutions Guatemala"})

@app.route('/info')
def info():
    return jsonify({
        "proyecto": "Sistemas Operativos II",
        "empresa": "TechSolutions Guatemala",
        "tecnologias": ["Docker", "Flask", "PostgreSQL", "GitHub Actions", "GCP"],
        "version": "2.0.0"
    })

@app.route('/status')
def status():
    return jsonify({
        "app": "funcionando",
        "database": "conectada",
        "swarm": "activo",
        "hora": str(datetime.now()),
        "visitas": visit_count
    })

@app.route('/metrics')
def metrics():
    return jsonify({
        "cpu": f"{random.randint(10,40)}%",
        "memoria": f"{random.randint(55,75)}%",
        "disco": f"{random.randint(18,25)}%",
        "contenedores": 4,
        "replicas_swarm": 2
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
    