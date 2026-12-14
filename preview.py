"""Preview the static site locally and reload the browser when files change."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import webbrowser


ROOT = Path(__file__).resolve().parent
WATCH_SUFFIXES = {".html", ".css", ".js", ".png", ".jpg", ".jpeg", ".svg"}


def version() -> str:
    """Return a stable fingerprint of the site files currently on disk."""
    changes = []
    for directory, subdirectories, filenames in os.walk(ROOT):
        subdirectories[:] = [name for name in subdirectories if not name.startswith(".")]
        for name in filenames:
            path = Path(directory) / name
            if path.suffix.lower() in WATCH_SUFFIXES:
                changes.append((str(path.relative_to(ROOT)), path.stat().st_mtime_ns))
    return hashlib.sha1(repr(sorted(changes)).encode()).hexdigest()


class PreviewHandler(SimpleHTTPRequestHandler):
    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self) -> None:
        if urlsplit(self.path).path == "/__version":
            body = version().encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        path = Path(self.translate_path(self.path))
        if path.is_dir():
            path /= "index.html"
        if path.is_file() and path.suffix.lower() == ".html":
            script = f"""<script>
const previewVersion = {json.dumps(version())};
setInterval(async () => {{
  try {{
    const response = await fetch('/__version');
    if (response.ok && (await response.text()) !== previewVersion) location.reload();
  }} catch (error) {{ /* The preview server may have stopped. */ }}
}}, 1000);
</script>"""
            page = path.read_text(encoding="utf-8").replace("</body>", script + "\n</body>")
            body = page.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()


def main() -> None:
    parser = argparse.ArgumentParser(description="Preview the site with automatic browser reload.")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--no-browser", action="store_true", help="Do not open a browser window.")
    args = parser.parse_args()
    os.chdir(ROOT)
    server = ThreadingHTTPServer(("127.0.0.1", args.port), PreviewHandler)
    url = f"http://127.0.0.1:{server.server_port}/"
    print(f"Preview: {url} (press Ctrl+C to stop)", flush=True)
    if not args.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
