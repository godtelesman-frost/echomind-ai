from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class API(BaseHTTPRequestHandler):
    def _send(self, data, code=200):
        self.send_response(code)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())
    
    def do_GET(self):
        if self.path == '/':
            self._send({"status": "EchoMind AI Live!", "creator": "Mithun"})
        elif self.path == '/streak':
            self._send({"current_streak": 3, "longest_streak": 7})
        else:
            self._send({"error": "Not found"}, 404)
    
    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        body = json.loads(self.rfile.read(length)) if length else {}
        
        if self.path == '/chat':
            msg = body.get('message', '')
            self._send({
                "response": f"Hey Mithun! You said: {msg}\n\nStudy tip: 25 min focus, 5 min break!",
                "conversation_id": "123"
            })
        elif self.path == '/pomodoro/start':
            self._send({"message": "Timer started! 25 minutes. Go!"})
        else:
            self._send({"error": "Not found"}, 404)

print("🚀 EchoMind running on http://localhost:8000")
HTTPServer(('localhost', 8000), API).serve_forever()
