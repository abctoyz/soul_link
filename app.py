import os
from flask import Flask, render_template_string, request
from flask_socketio import SocketIO, emit

# --- CONFIGURATION FOR CLOUD ---
app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key_cloud_123'
# Eventlet zaroori hai Render par fast chat ke liye
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')

# --- MOBILE UI TEMPLATE ---
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>Global Chat</title>
    <style>
        body { background-color: #0d1117; color: #c9d1d9; font-family: -apple-system, sans-serif; display: flex; flex-direction: column; height: 100vh; margin: 0; }
        .header { background: #161b22; padding: 15px; text-align: center; border-bottom: 1px solid #30363d; color: #238636; font-weight: bold; letter-spacing: 1px; }
        #chat-box { flex: 1; overflow-y: auto; padding: 15px; display: flex; flex-direction: column; gap: 10px; }
        .message { padding: 10px 15px; border-radius: 18px; max-width: 80%; word-wrap: break-word; font-size: 15px; line-height: 1.5; }
        .received { background: #21262d; align-self: flex-start; border-bottom-left-radius: 2px; border: 1px solid #30363d; }
        .sent { background: #238636; color: white; align-self: flex-end; border-bottom-right-radius: 2px; }
        .input-area { padding: 10px; background: #161b22; display: flex; gap: 10px; border-top: 1px solid #30363d; }
        input { flex: 1; padding: 12px; border-radius: 25px; border: 1px solid #30363d; background: #0d1117; color: white; outline: none; }
        button { background: #238636; border: none; padding: 0 20px; border-radius: 25px; color: white; font-weight: bold; cursor: pointer; }
    </style>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.0.1/socket.io.js"></script>
</head>
<body>
    <div class="header">ONLINE MODE</div>
    <div id="chat-box">
        <div class="message received" style="color: #8b949e;">Waiting for connection...</div>
    </div>
    <div class="input-area">
        <input type="text" id="msg-input" placeholder="Type message..." autocomplete="off">
        <button onclick="send()">➤</button>
    </div>

    <script>
        var socket = io();
        var chatBox = document.getElementById('chat-box');

        socket.on('connect', function() {
             // Connection confirm hone par user ko batao
             addMessage('Connected to Server!', 'received');
        });

        socket.on('message', function(msg) {
            addMessage(msg, 'received');
        });

        function send() {
            var input = document.getElementById('msg-input');
            var msg = input.value;
            if(msg.trim() !== "") {
                socket.emit('message', msg); 
                addMessage(msg, 'sent');
                input.value = '';
            }
        }

        function addMessage(msg, type) {
            var div = document.createElement('div');
            div.className = 'message ' + type;
            div.innerText = msg;
            chatBox.appendChild(div);
            chatBox.scrollTop = chatBox.scrollHeight;
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@socketio.on('message')
def handle_message(msg):
    print(f"Message: {msg}")
    # include_self=False (taki sender ko wapas msg na mile, usne local dekh liya hai)
    socketio.emit('message', msg, include_self=False)

if __name__ == '__main__':
    socketio.run(app)