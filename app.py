from flask import Flask, jsonify, render_template_string
from datetime import datetime

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Aplikasi Flask Docker</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .container {
            text-align: center;
            background: rgba(255, 255, 255, 0.1);
            padding: 50px;
            border-radius: 20px;
            box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
            backdrop-filter: blur(4px);
            border: 1px solid rgba(255, 255, 255, 0.18);
        }
        h1 {
            font-size: 3em;
            margin-bottom: 20px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        .info {
            font-size: 1.2em;
            margin: 20px 0;
        }
        .emoji {
            font-size: 4em;
            margin: 20px 0;
        }
        .button {
            background: white;
            color: #667eea;
            border: none;
            padding: 15px 30px;
            font-size: 1em;
            border-radius: 25px;
            cursor: pointer;
            margin-top: 20px;
            transition: all 0.3s;
        }
        .button:hover {
            transform: scale(1.05);
            box-shadow: 0 5px 15px rgba(0,0,0,0.3);
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="emoji">🐳</div>
        <h1>Halo dari Docker!</h1>
        <div class="info">
            <p>✅ Aplikasi Flask berhasil berjalan dalam container</p>
            <p>⏰ Waktu Server: <span id="time">{{ time }}</span></p>
            <p>🚀 Status: <strong>Running</strong></p>
        </div>
        <button class="button" onclick="location.href='/api'">Lihat API</button>
    </div>
    
    <script>
        setInterval(() => {
            fetch('/api/time')
                .then(response => response.json())
                .then(data => {
                    document.getElementById('time').textContent = data.time;
                });
        }, 1000);
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return render_template_string(HTML_TEMPLATE, time=current_time)

@app.route('/api')
def api():
    return jsonify({
        'message': 'Selamat! Aplikasi Flask Anda berjalan di Docker',
        'status': 'success',
        'timestamp': datetime.now().isoformat(),
        'container': 'docker-flask-app'
    })

@app.route('/api/time')
def api_time():
    return jsonify({
        'time': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
