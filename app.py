import socket
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        page = f"""<html>
<body style="font-family:sans-serif;text-align:center;margin-top:80px">
  <h1>Ravindra's DevOps App - Automated version</h1>
  <p>Deployed with Jenkins, Docker, ECR and EKS</p>
  <p>Served by pod: <b>{socket.gethostname()}</b></p>
</body>
</html>"""
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(page.encode())

HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
