"""Small web app that exposes Prometheus metrics at /metrics (no extra libraries).

  /        hello
  /health  {"status": "ok"}
  /slow    takes 0.5-1.5 seconds (to see latency on the graph)
  /error   returns HTTP 500 about half the time (to see errors on the graph)
  /metrics numbers for Prometheus
"""
import json
import os
import random
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ.get("PORT", "8000"))
KNOWN_PATHS = {"/", "/health", "/slow", "/error"}

LOCK = threading.Lock()
REQUESTS = {}        # (path, status) -> count
DURATION_SUM = {}    # path -> total seconds
DURATION_COUNT = {}  # path -> number of requests
START_TIME = time.time()


def record(path, status, seconds):
    label = path if path in KNOWN_PATHS else "other"  # keeps label values bounded
    with LOCK:
        REQUESTS[(label, status)] = REQUESTS.get((label, status), 0) + 1
        DURATION_SUM[label] = DURATION_SUM.get(label, 0.0) + seconds
        DURATION_COUNT[label] = DURATION_COUNT.get(label, 0) + 1


def render_metrics():
    lines = [
        "# HELP http_requests_total Total HTTP requests handled.",
        "# TYPE http_requests_total counter",
    ]
    with LOCK:
        for (path, status), n in sorted(REQUESTS.items()):
            lines.append(f'http_requests_total{{path="{path}",status="{status}"}} {n}')
        lines += [
            "# HELP http_request_duration_seconds Time spent handling requests.",
            "# TYPE http_request_duration_seconds summary",
        ]
        for path in sorted(DURATION_SUM):
            lines.append(f'http_request_duration_seconds_sum{{path="{path}"}} {DURATION_SUM[path]:.6f}')
            lines.append(f'http_request_duration_seconds_count{{path="{path}"}} {DURATION_COUNT[path]}')
    lines += [
        "# HELP app_start_time_seconds Unix time when the app started.",
        "# TYPE app_start_time_seconds gauge",
        f"app_start_time_seconds {START_TIME:.0f}",
    ]
    return ("\n".join(lines) + "\n").encode()


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/metrics":
            self._send(200, render_metrics(), "text/plain; version=0.0.4")
            return
        start = time.time()
        if self.path == "/":
            status, body = 200, {"message": "Hello from the monitored app!"}
        elif self.path == "/health":
            status, body = 200, {"status": "ok"}
        elif self.path == "/slow":
            time.sleep(random.uniform(0.5, 1.5))
            status, body = 200, {"message": "that was slow"}
        elif self.path == "/error":
            if random.random() < 0.5:
                status, body = 500, {"error": "simulated failure"}
            else:
                status, body = 200, {"message": "lucky, no error"}
        else:
            status, body = 404, {"error": "not found"}
        self._send(status, body)
        record(self.path, status, time.time() - start)

    def log_message(self, fmt, *args):
        pass  # keep container logs quiet


if __name__ == "__main__":
    print(f"Listening on port {PORT}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
