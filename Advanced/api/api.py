import json
from http.server import BaseHTTPRequestHandler, HTTPServer

class api_Data (BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/user/data":
            data = [
                {
                    "name" :"kushagra", 
                    "age" : 30, 
                    "country" : "india"
                },
                {
                    "name" :"ankit",
                    "age" : 27,
                    "country" : "india"
                },
                {
                    "name" :"ishika",
                    "age" : 27,
                    "country" : "india"
                }
            ]
            self.send_response(200)
            self.send_header("content-type","application/json")
            self.end_headers()
            self.wfile.write(json.dumps(data).encode())
        else : 
            self.send_response(400)
            self.end_headers()

def run():
    server_address = ('',7000)
    httpd = HTTPServer(server_address,api_Data)
    print(" this server is running on http://localhost:7000/user/data")
    httpd.serve_forever()

if __name__ == "__main__":
    run()