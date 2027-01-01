
import os
import socket
from http.server import BaseHTTPRequestHandler, HTTPServer

TEAM_CODE = os.getenv("TEAM_CODE", "T2-A34W")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        hostname = socket.gethostname()

        html = f"""
        <!DOCTYPE html>
        <html>
        <head><title>Team 2 - Tickets Web</title></head>
        <body>
            <h1>Tickets Web</h1>
            <h2>Team Code: {TEAM_CODE}</h2>
            <p>Pod: {hostname}</p>
            <p>Status: Online</p>
        </body>
        </html>
        """

        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())

HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
