# TT AI - Fast Personal AI Server
# Optimized lightweight version for quicker responses
# Run with: python tt_ai_server_fast.py
# Requires: pip install flask

from flask import Flask, request, jsonify, render_template_string
from datetime import datetime
from functools import lru_cache

app = Flask(__name__)

# Pre-defined fast responses (no heavy processing)
FAST_RESPONSES = {
    "hello": "Hello! TT AI is ready and responding fast.",
    "hi": "Hi! What can I help you with quickly?",
    "time": lambda: f"Server time: {datetime.now().strftime('%H:%M:%S')}",
    "status": "TT AI is online and optimized for speed.",
    "help": "Ask me anything. I'm in fast demo mode.",
    "fast": "This server is tuned for quick replies!",
}

HTML = '''<!DOCTYPE html>
<html><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>TT AI Fast</title>
<style>
body{font-family:system-ui,sans-serif;background:#0a0e17;color:#e0e6ed;margin:0;padding:12px}
.container{max-width:720px;margin:auto;background:#151b26;border-radius:14px;padding:20px}
h1{color:#00b4ff;text-align:center;margin:0 0 6px}
.status{text-align:center;color:#4ade80;font-size:13px;margin-bottom:14px}
#chat{height:360px;overflow-y:auto;background:#0d1219;border-radius:10px;padding:12px;margin-bottom:12px;border:1px solid #1e2a3a}
.msg{margin:6px 0;padding:8px 12px;border-radius:10px;max-width:78%}
.user{background:#1e3a5f;margin-left:auto;text-align:right}
.ai{background:#1a2e1a}
#input{display:flex;gap:8px}
input{flex:1;padding:10px 14px;border-radius:8px;border:1px solid #2a3f5a;background:#0d1219;color:#fff;font-size:15px}
button{padding:10px 18px;background:#00b4ff;color:#0a0e17;border:none;border-radius:8px;font-weight:bold;cursor:pointer}
</style></head>
<body>
<div class="container">
<h1>TT AI</h1>
<div class="status">● Fast Mode • Low Latency</div>
<div id="chat"></div>
<div id="input">
<input id="msg" placeholder="Ask TT AI..." onkeydown="if(event.key==='Enter')send()">
<button onclick="send()">Send</button>
</div>
</div>
<script>
const chat=document.getElementById('chat');
function add(text,user){const d=document.createElement('div');d.className='msg '+(user?'user':'ai');d.textContent=text;chat.appendChild(d);chat.scrollTop=chat.scrollHeight}
async function send(){const i=document.getElementById('msg');const t=i.value.trim();if(!t)return;add(t,true);i.value='';
const r=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({m:t})});
const d=await r.json();add(d.r,false)}
add("TT AI Fast is ready. How can I help?",false);
</script></body></html>'''

@app.route('/')
def home():
    return render_template_string(HTML)

@lru_cache(maxsize=128)
def get_reply(msg: str) -> str:
    m = msg.lower().strip()
    for k, v in FAST_RESPONSES.items():
        if k in m:
            return v() if callable(v) else v
    return "Got it! Fast demo reply. Connect a local model later for real AI."

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json(silent=True) or {}
    msg = data.get('m', '')
    return jsonify({'r': get_reply(msg)})

@app.route('/status')
def status():
    return jsonify({'name':'TT AI','mode':'fast','status':'online'})

if __name__ == '__main__':
    print("TT AI Fast starting → http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, threaded=True)
