import json
from http.server import BaseHTTPRequestHandler, HTTPServer

class api_Data (BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/user/data":
            file_name = "crud.json"
            try:
                with open(file_name, "r") as file:
                    data = json.load(file)
                    # print(data)
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps(data).encode())
            except FileNotFoundError:
                self.send_response(404)
                self.end_headers()
                print ("file not found")
        else:
            self.send_response(404)
            self.end_headers()


def run():
    server_address = ('',7000)
    httpd = HTTPServer(server_address,api_Data)
    print(" this server is running on http://localhost:7000/user/data")
    httpd.serve_forever()

if __name__ == "__main__":
    run()