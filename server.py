from http.server import HTTPServer, ThreadingHTTPServer, SimpleHTTPRequestHandler
import sys, time
import socketserver
from http import HTTPStatus


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        time.sleep(0.02)
        self.send_response(HTTPStatus.OK)
        self.end_headers()
        self.wfile.write(b'Hello world')

    def log_message(self, format, *args):
        pass  # no logging

def run(server_class):
    print("Listening on port 8080")
    httpd = socketserver.TCPServer(('', 8080), Handler)
    httpd.serve_forever()


if __name__ == "__main__":
    use_thread = False
    for arg in sys.argv[1:]:
        if arg.startswith("thread="):
            use_thread = arg.split("=", 1)[1] == "1"
    if use_thread:
        run(server_class=ThreadingHTTPServer)
    else:
        run(server_class=HTTPServer)