from waitress import serve
import time

def simple_app(environ, start_response):
    status = '200 OK'
    headers = [('Content-type', 'text/plain; charset=utf-8')]
    time.sleep(0.02)
    start_response(status, headers)
    return [b'Hello world']

if __name__ == '__main__':
    print("Listening on port 8081")
    serve(simple_app, host='0.0.0.0', port=8081, threads=8)
