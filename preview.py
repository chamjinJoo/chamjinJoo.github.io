"""Preview the static site locally and reload the browser when files change."""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import webbrowser

import markdown


ROOT = Path(__file__).resolve().parent
WATCH_SUFFIXES = {".html", ".md", ".css", ".js", ".png", ".jpg", ".jpeg", ".svg"}
INCLUDE_PATTERN = re.compile(
    r"{%\s*capture\s+(?P<variable>\w+)\s*%}"
    r"{%\s*include\s+content/(?P<name>[\w-]+)\.md\s*%}"
    r"{%\s*endcapture\s*%}\s*"
    r"{{\s*(?P=variable)\s*\|\s*markdownify\s*}}"
)


def render_markdown_includes(page: str) -> str:
    """Render the small set of Jekyll includes used by the homepage locally."""
    page = re.sub(r"\A---\r?\n---\r?\n", "", page)

    def replace(match: re.Match[str]) -> str:
        source = ROOT / "_includes" / "content" / f"{match['name']}.md"
        return markdown.markdown(
            source.read_text(encoding="utf-8"),
            extensions=["extra", "attr_list"],
        )

    return INCLUDE_PATTERN.sub(replace, page)


def render_markdown_page(path: Path) -> str:
    """Render a blog post and its relative Markdown content for local preview."""
    source = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n(?P<front>.*?)\r?\n---\r?\n?(?P<body>.*)\Z", source, re.S)
    if not match:
        return markdown.markdown(source, extensions=["extra", "attr_list"])

    metadata = dict(
        line.split(":", 1) for line in match["front"].splitlines() if ":" in line
    )
    metadata = {key.strip(): value.strip() for key, value in metadata.items()}
    if metadata.get("layout") != "post":
        raise ValueError(f"Unsupported local layout in {path}")

    page = (ROOT / "_layouts" / "post.html").read_text(encoding="utf-8")
    for key in ("title", "notion_url"):
        page = page.replace(f"{{{{ page.{key} | escape }}}}", html.escape(metadata[key], quote=True))
    body = (path.parent / "content.md").read_text(encoding="utf-8")
    display_math = []
    inline_math = []

    def protect_display_math(match: re.Match[str]) -> str:
        token = f"POSTDISPLAYMATH{len(display_math)}END"
        display_math.append((token, match.group(1)))
        return f"\n\n{token}\n\n"

    def protect_inline_math(match: re.Match[str]) -> str:
        token = f"POSTINLINEMATH{len(inline_math)}END"
        inline_math.append((token, match.group(1)))
        return token

    body = re.sub(
        r"(?ms)^\$\$[ \t]*\n(.*?)\n\$\$[ \t]*$", protect_display_math, body
    )
    body = re.sub(r"(?<!\$)\$(?!\$)([^\n$]+?)\$(?!\$)", protect_inline_math, body)
    rendered = markdown.markdown(body, extensions=["extra", "attr_list", "toc"])
    for token, expression in display_math:
        rendered = rendered.replace(
            f"<p>{token}</p>",
            f'<div class="math-display">\\[{html.escape(expression)}\\]</div>',
        )
    for token, expression in inline_math:
        rendered = rendered.replace(token, f'<span class="math-inline">\\({html.escape(expression)}\\)</span>')
    return page.replace(
        "{{ content }}",
        rendered,
    )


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
            path /= "index.html" if (path / "index.html").exists() else "index.md"
        if path.is_file() and path.suffix.lower() in {".html", ".md"}:
            script = f"""<script>
const previewVersion = {json.dumps(version())};
setInterval(async () => {{
  try {{
    const response = await fetch('/__version');
    if (response.ok && (await response.text()) !== previewVersion) location.reload();
  }} catch (error) {{ /* The preview server may have stopped. */ }}
}}, 1000);
</script>"""
            page = (
                render_markdown_page(path)
                if path.suffix.lower() == ".md"
                else render_markdown_includes(path.read_text(encoding="utf-8"))
            )
            page = page.replace("</body>", script + "\n</body>")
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
