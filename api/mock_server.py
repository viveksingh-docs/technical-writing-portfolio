"""Local fictional permissions API for trying the documented examples.

The test tokens simulate decisions; they implement no real authentication,
authorization or rate limiting. The service binds only to the loopback address.
"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import argparse
import json
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
RESPONSES = json.loads((ROOT / "openapi.json").read_text(encoding="utf-8"))[
    "paths"]["/v1/users/{user_id}/permissions"]["get"]["responses"]


def example(status):
    return RESPONSES[str(status)]["content"]["application/json"]["example"]


class PermissionsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        match = re.fullmatch(r"/v1/users/([^/]+)/permissions", urlsplit(self.path).path)
        if not match:
            self.send_error(404, "Route not found")
            return
        user_id = match.group(1)
        token = self.headers.get("Authorization")
        if token not in {"Bearer demo-admin", "Bearer demo-support", "Bearer demo-throttled"}:
            status = 401
        elif token == "Bearer demo-support":
            status = 403
        elif token == "Bearer demo-throttled":
            status = 429
        elif not re.fullmatch(r"usr_[0-9]+", user_id):
            status = 400
        elif user_id != "usr_1042":
            status = 404
        else:
            status = 200
        body = json.dumps(example(status), indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        if status == 429:
            self.send_header("Retry-After", str(RESPONSES["429"]["headers"]["Retry-After"]["example"]))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, _format, *_args):
        # Keep local test output concise; no authorization information is logged.
        pass


def create_server(port=8000):
    return ThreadingHTTPServer(("127.0.0.1", port), PermissionsHandler)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", default=8000, type=int)
    args = parser.parse_args()
    with create_server(args.port) as server:
        print(f"Demo listening at http://127.0.0.1:{server.server_port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
