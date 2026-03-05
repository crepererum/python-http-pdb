import argparse
from http.server import BaseHTTPRequestHandler, HTTPServer
import secrets

_session = None


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        global _session

        if self.path.startswith("/session/"):
            provided_session = self.path.removeprefix("/session/")
            if provided_session == _session:
                resp = input("> ")
                self.send_response(200)
                self.end_headers()
                self.wfile.write(resp.encode("utf-8"))
                return

        self.send_error(404)

    def do_POST(self) -> None:
        global _session

        if self.path == "/session":
            if _session is None:
                print("=== SESSION START ===")
                _session = secrets.token_hex()
                self.send_response(200)
                self.end_headers()
                self.wfile.write(_session.encode("utf-8"))
            else:
                self.send_error(503)

            return
        elif self.path.startswith("/session/"):
            provided_session = self.path.removeprefix("/session/")
            if provided_session == _session:
                if length := self.headers.get("content-length"):
                    print(self.rfile.read(int(length)).decode("utf-8"))
                self.send_response(200)
                self.end_headers()
                return

        self.send_error(404)

    def do_DELETE(self) -> None:
        global _session

        if self.path.startswith("/session/"):
            provided_session = self.path.removeprefix("/session/")
            if provided_session == _session:
                print("=== SESSION END ===")
                _session = None
                self.send_response(200)
                self.end_headers()
                return

        self.send_error(404)

    def log_message(self, format, *args) -> None:
        pass


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--addr", default="127.0.0.1", type=str)
    parser.add_argument("--port", default=8080, type=int)
    args = parser.parse_args()

    server_address = (args.addr, args.port)
    httpd = HTTPServer(server_address, Handler)
    httpd.serve_forever()


if __name__ == "__main__":
    main()
