#!/usr/bin/env python3
"""Lightweight YAML-driven TCP / TLS / HTTP live probe server.

Reads probe targets from an inventory YAML file and serves a JSON status endpoint
plus a minimal live HTML dashboard. Optional URL token prefix returns HTTP 404 on '/'.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import socket
import ssl
import time
from typing import Any
import urllib.request
import yaml


def run_probe(probe: dict[str, Any], timeout: float = 3.0) -> dict[str, Any]:
    kind = probe.get("kind", "tcp")
    host = probe.get("host", "")
    port = int(probe.get("port", 443 if kind == "tls" else 80))
    t0 = time.monotonic()
    result: dict[str, Any] = {
        "id": probe.get("id", f"{host}:{port}"),
        "label": probe.get("label", f"{host}:{port}"),
        "kind": kind,
        "ok": False,
        "latency_ms": None,
        "detail": "",
    }
    try:
        if kind == "tcp":
            with socket.create_connection((host, port), timeout=timeout):
                result["ok"] = True
                result["detail"] = "TCP connected"
        elif kind == "tls":
            ctx = ssl.create_default_context()
            with socket.create_connection((host, port), timeout=timeout) as sock:
                with ctx.wrap_socket(sock, server_hostname=host) as ssock:
                    cert = ssock.getpeercert()
                    not_after = cert.get("notAfter", "") if cert else ""
                    result["ok"] = True
                    result["detail"] = f"TLS valid (expires: {not_after})"
        elif kind == "http":
            url = probe["url"]
            req = urllib.request.Request(url, headers={"User-Agent": "HomelabTopoMonitor/0.1"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                result["ok"] = 200 <= resp.status < 400
                result["detail"] = f"HTTP {resp.status}"
        else:
            result["detail"] = f"Unsupported probe kind: {kind}"
    except Exception as exc:
        result["detail"] = str(exc)[:120]
    result["latency_ms"] = round((time.monotonic() - t0) * 1000, 1)
    return result


def make_handler(probes: list[dict[str, Any]], token_prefix: str):
    prefix = ("/" + token_prefix.strip("/")) if token_prefix else ""

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, fmt: str, *args: Any) -> None:
            return

        def do_GET(self) -> None:
            path = self.path.split("?", 1)[0]
            if prefix:
                if not path.startswith(prefix):
                    self.send_error(404)
                    return
                path = path[len(prefix) :] or "/"

            if path == "/api/status":
                payload = {
                    "checked_at": datetime.now(timezone.utc).isoformat(),
                    "probes": [run_probe(p) for p in probes],
                }
                raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)
                return

            if path == "/":
                html = (
                    "<!doctype html><meta charset='utf-8'>"
                    "<title>Homelab Topo Monitor</title>"
                    "<body style='background:#020617;color:#e2e8f0;font-family:system-ui;padding:24px'>"
                    "<h2>Homelab Topo Monitor</h2><pre id='out'>Loading...</pre>"
                    "<script>fetch('./api/status').then(r=>r.json()).then(d=>"
                    "document.getElementById('out').textContent=JSON.stringify(d,null,2));</script>"
                    "</body>"
                ).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(html)))
                self.end_headers()
                self.wfile.write(html)
                return

            self.send_error(404)

    return Handler


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run YAML-driven Homelab live probe server.")
    parser.add_argument("-i", "--inventory", type=Path, default=Path("inventory.example.yaml"))
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8788)
    parser.add_argument("--token", default="", help="Optional URL path token prefix")
    args = parser.parse_args(argv)

    inv = yaml.safe_load(args.inventory.read_text(encoding="utf-8"))
    probes = inv.get("probes", [])
    server = ThreadingHTTPServer((args.host, args.port), make_handler(probes, args.token))
    hint = f"http://{args.host}:{args.port}/" + (f"{args.token.strip('/')}/" if args.token else "")
    print(f"Homelab Topo Monitor listening on {hint} ({len(probes)} probes)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
