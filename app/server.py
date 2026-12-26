#!/usr/bin/env python3
# IAM permission failure practice exercise
"""Small instrumented incident-tracking API for the CloudForge."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
import hmac
import json
import os
import threading
import time

STARTED = time.time()
VERSION = os.getenv("APP_VERSION", "dev")
# Writes are disabled unless a token is configured.
API_TOKEN = os.getenv("API_TOKEN", "")
# Failure simulation is for local practice only, so it is off by default.
ENABLE_SIMULATION = os.getenv("ENABLE_SIMULATION", "false").lower() == "true"
MAX_BODY_BYTES = 4096
MAX_INCIDENTS = 100

LOCK = threading.Lock()
STATE = {"healthy": True}
REQUESTS = {}  # (method, status) -> count
INCIDENTS = []  # in memory on purpose: lost on restart, not shared between replicas


def metrics_text():
    with LOCK:
        requests = sorted(REQUESTS.items())
        healthy = STATE["healthy"]
    lines = [
        "# HELP cloudforge_http_requests_total HTTP requests by method and status.",
        "# TYPE cloudforge_http_requests_total counter",
    ]
    for (method, status), count in requests:
        lines.append(f'cloudforge_http_requests_total{{method="{method}",status="{status}"}} {count}')
    lines += [
        "# HELP cloudforge_process_uptime_seconds Time since this process started.",
        "# TYPE cloudforge_process_uptime_seconds gauge",
        f"cloudforge_process_uptime_seconds {time.time() - STARTED:.2f}",
        "# HELP cloudforge_health_status Whether the application health check passes.",
        "# TYPE cloudforge_health_status gauge",
        f"cloudforge_health_status {1 if healthy else 0}",
    ]
    return "\n".join(lines) + "\n"


class Handler(BaseHTTPRequestHandler):
    server_version = "cloudforgeLab"
    sys_version = ""
    timeout = 10  # drop clients that stall

    def _send(self, status, body, content_type="application/json"):
        raw = (body if isinstance(body, str) else json.dumps(body)).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/":
            self._send(200, {"service": "cloudforge", "version": VERSION})
        elif path == "/health":
            healthy = STATE["healthy"]
            self._send(200 if healthy else 503, {"status": "healthy" if healthy else "unhealthy"})
        elif path == "/ready":
            self._send(200, {"ready": True})
        elif path == "/version":
            self._send(200, {"version": VERSION})
        elif path == "/metrics":
            self._send(200, metrics_text(), "text/plain; version=0.0.4; charset=utf-8")
        elif path == "/api/incidents":
            with LOCK:
                items = list(INCIDENTS)
            self._send(200, {"incidents": items})
        elif ENABLE_SIMULATION and path in ("/simulate/failure", "/simulate/recovery"):
            STATE["healthy"] = path.endswith("recovery")
            self._send(200, {"healthy": STATE["healthy"]})
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self):
        if urlparse(self.path).path != "/api/incidents":
            return self._send(404, {"error": "not found"})
        if not API_TOKEN:
            return self._send(403, {"error": "writes are disabled"})
        supplied = self.headers.get("Authorization", "").encode()
        if not hmac.compare_digest(supplied, f"Bearer {API_TOKEN}".encode()):
            return self._send(401, {"error": "unauthorized"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            return self._send(400, {"error": "invalid Content-Length"})
        if not 0 < length <= MAX_BODY_BYTES:
            return self._send(413, {"error": f"body must be 1-{MAX_BODY_BYTES} bytes"})
        try:
            data = json.loads(self.rfile.read(length))
            title = data["title"].strip()
        except (ValueError, KeyError, TypeError, AttributeError):
            title = ""
        if not title:
            return self._send(400, {"error": "JSON body with a non-empty 'title' string is required"})
        with LOCK:
            if len(INCIDENTS) >= MAX_INCIDENTS:
                item = None
            else:
                item = {"id": len(INCIDENTS) + 1, "title": title[:200]}
                INCIDENTS.append(item)
        if item is None:
            return self._send(429, {"error": "incident limit reached"})
        self._send(201, item)

    def log_request(self, code="-", size="-"):
        """One JSON log line per request, so logs can be filtered in CloudWatch."""
        method = self.command if self.command in ("GET", "POST") else "OTHER"
        status = int(code) if str(code).isdigit() else 0
        with LOCK:
            REQUESTS[(method, status)] = REQUESTS.get((method, status), 0) + 1
        print(json.dumps({
            "time": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "method": method,
            "path": urlparse(getattr(self, "path", "")).path,
            "status": status,
        }), flush=True)


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    print(json.dumps({"event": "start", "port": port, "version": VERSION}), flush=True)
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
