"""Serve the Northstar dashboard locally using Python's standard library."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)


class DashboardHandler(SimpleHTTPRequestHandler):
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".js": "text/javascript; charset=utf-8",
        ".json": "application/json; charset=utf-8",
        ".css": "text/css; charset=utf-8",
    }


if __name__ == "__main__":
    host, port = "127.0.0.1", 8000
    print(f"Northstar dashboard running at http://{host}:{port}")
    ThreadingHTTPServer((host, port), DashboardHandler).serve_forever()
