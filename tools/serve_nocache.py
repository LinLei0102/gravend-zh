import http.server, socketserver, functools, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dist"))
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()
    def log_message(self, fmt, *args):
        pass
with socketserver.TCPServer(("127.0.0.1", 8900), H) as httpd:
    httpd.allow_reuse_address = True
    httpd.serve_forever()
