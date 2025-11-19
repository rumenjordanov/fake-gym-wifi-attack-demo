# ------------------------------------------------------------
#  Remote Logging Server (Educational Demo)
#  Copyright (c) 2025 Rumen Yordanov
#  For educational use only.
# ------------------------------------------------------------

from http.server import BaseHTTPRequestHandler, HTTPServer

class LogHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(length).decode('utf-8', errors='ignore')

        print("\n=== Received log event ===")
        print("Path:", self.path)
        print("Body:", body)
        print("==========================\n")

        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"OK")

    
    def log_message(self, format, *args):
        return

if __name__ == "__main__":
    
    host = "192.168.4.17"   
    port = 8080             

    print(f"Listening on http://{host}:{port}/log")
    server = HTTPServer((host, port), LogHandler)
    server.serve_forever()
