from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write("Hello from Python Docker 🚀")

server = HTTPServer(("0.0.0.0", 3002), Handler)
print("Python server running on port 3002")
server.serve_forever()
