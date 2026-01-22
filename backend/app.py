from http.server import BaseHTTPRequestHandler, HTTPServer
import signal
import sys


class MyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/plain; charset=utf-8")
            self.end_headers()
            # Текст ответа строго по заданию
            self.wfile.write(bytes("Hello from Effective Mobile!", "utf-8"))
        else:
            self.send_error(404, "Not Found")


def run_server():
    # Слушаем порт 8080 внутри контейнера
    server_address = ("0.0.0.0", 8080)
    httpd = HTTPServer(server_address, MyServer)
    print("Server started on port 8080")

    # Обработка остановки (Graceful shutdown)
    def stop_handler(sig, frame):
        print("Stopping server...")
        httpd.server_close()
        sys.exit(0)

    signal.signal(signal.SIGTERM, stop_handler)
    signal.signal(signal.SIGINT, stop_handler)

    httpd.serve_forever()


if __name__ == "__main__":
    run_server()