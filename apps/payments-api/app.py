from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class PaymentsAPI(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/health":
            response = {
                "service": "FinServ Payments API",
                "status": "Healthy"
            }

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())

        else:
            self.send_response(404)
            self.end_headers()

server = HTTPServer(("0.0.0.0", 5000), PaymentsAPI)
print("Payments API running on port 5000")
server.serve_forever()
