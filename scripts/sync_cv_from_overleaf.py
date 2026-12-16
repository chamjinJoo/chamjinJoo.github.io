"""Download the current compiled PDF from a read-only Overleaf share link."""

from __future__ import annotations

import argparse
import base64
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
from urllib.request import urlopen

import fitz
import websocket


def chrome_executable() -> str:
    candidates = [
        os.environ.get("CHROME_BIN"),
        shutil.which("google-chrome"),
        shutil.which("google-chrome-stable"),
        shutil.which("chromium"),
        shutil.which("chrome"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    ]
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return candidate
    raise RuntimeError("Chrome was not found. Set CHROME_BIN to its executable path.")


def browser_connection(profile: Path, share_url: str) -> tuple[subprocess.Popen, websocket.WebSocket]:
    process = subprocess.Popen(
        [
            chrome_executable(),
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--disable-dev-shm-usage",
            "--no-first-run",
            "--no-default-browser-check",
            "--remote-allow-origins=*",
            "--remote-debugging-port=0",
            f"--user-data-dir={profile}",
            share_url,
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        port_file = profile / "DevToolsActivePort"
        deadline = time.monotonic() + 20
        while not port_file.exists():
            if process.poll() is not None or time.monotonic() >= deadline:
                raise RuntimeError("Chrome did not start its debugging endpoint.")
            time.sleep(0.2)
        port = port_file.read_text().splitlines()[0]
        while time.monotonic() < deadline:
            targets = json.load(urlopen(f"http://127.0.0.1:{port}/json", timeout=5))
            page = next((target for target in targets if target.get("type") == "page"), None)
            if page:
                connection = websocket.create_connection(page["webSocketDebuggerUrl"], timeout=30)
                return process, connection
            time.sleep(0.2)
        raise RuntimeError("Chrome did not open the Overleaf page.")
    except Exception:
        process.terminate()
        raise


def evaluate(connection: websocket.WebSocket, expression: str, request_id: int) -> object:
    connection.send(
        json.dumps(
            {
                "id": request_id,
                "method": "Runtime.evaluate",
                "params": {
                    "expression": expression,
                    "awaitPromise": True,
                    "returnByValue": True,
                },
            }
        )
    )
    while True:
        message = json.loads(connection.recv())
        if message.get("id") != request_id:
            continue
        result = message.get("result", {})
        if "exceptionDetails" in result:
            raise RuntimeError(f"Browser evaluation failed: {result['exceptionDetails']}")
        return result.get("result", {}).get("value")


def download_pdf(share_url: str) -> bytes:
    profile = Path(tempfile.mkdtemp(prefix="overleaf-cv-"))
    process = None
    connection = None
    try:
        process, connection = browser_connection(profile, share_url)
        deadline = time.monotonic() + 60
        download_link = None
        request_id = 1
        while time.monotonic() < deadline:
            download_link = evaluate(
                connection,
                "document.querySelector('a[href*=\"/download/project/\"][href*=\"output.pdf\"]')?.href || null",
                request_id,
            )
            request_id += 1
            if download_link:
                break
            time.sleep(1)
        if not download_link:
            raise RuntimeError("Overleaf did not display a compiled PDF download link.")

        # Request a fresh build so the file reflects the latest saved source.
        clicked = evaluate(
            connection,
            """(() => {
              const button = document.querySelector('button.compile-button');
              if (!button) return false;
              button.click();
              return true;
            })()""",
            request_id,
        )
        request_id += 1
        if not clicked:
            raise RuntimeError("Overleaf did not display a Recompile button.")
        deadline = time.monotonic() + 60
        while time.monotonic() < deadline:
            state = evaluate(
                connection,
                """({
                  link: document.querySelector('a[href*="/download/project/"][href*="output.pdf"]')?.href || null,
                  loading: document.querySelector('button.compile-button')?.getAttribute('data-ol-loading')
                })""",
                request_id,
            )
            request_id += 1
            if state["link"] and state["link"] != download_link and state["loading"] == "false":
                break
            time.sleep(1)
        else:
            raise RuntimeError("Overleaf did not finish a fresh PDF build.")

        # Fetch inside the authorized browser session; the build URL requires its cookies.
        result = evaluate(
            connection,
            """(async () => {
              const link = document.querySelector('a[href*="/download/project/"][href*="output.pdf"]');
              const response = await fetch(link.href, {credentials: 'include'});
              const bytes = new Uint8Array(await response.arrayBuffer());
              let binary = '';
              for (let i = 0; i < bytes.length; i += 8192) {
                binary += String.fromCharCode(...bytes.subarray(i, i + 8192));
              }
              return {status: response.status, type: response.headers.get('content-type'),
                      base64: btoa(binary)};
            })()""",
            request_id,
        )
        if not isinstance(result, dict) or result.get("status") != 200:
            status = result.get("status") if isinstance(result, dict) else None
            raise RuntimeError(f"Overleaf PDF download failed (HTTP {status}).")
        pdf = base64.b64decode(result["base64"])
        if not pdf.startswith(b"%PDF-"):
            raise RuntimeError("Overleaf returned a response that is not a PDF.")
        return pdf
    finally:
        if connection is not None:
            connection.close()
        if process is not None:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
        temp_root = Path(tempfile.gettempdir()).resolve()
        if profile.resolve().is_relative_to(temp_root):
            shutil.rmtree(profile, ignore_errors=True)


def same_cv(existing: bytes, latest: bytes) -> bool:
    """Ignore PDF build timestamps, while detecting text, links, or layout changes."""

    def links_without_xref(page: fitz.Page) -> list[dict[str, str]]:
        return [
            {key: str(value) for key, value in link.items() if key != "xref"}
            for link in page.get_links()
        ]

    with fitz.open(stream=existing, filetype="pdf") as previous, fitz.open(
        stream=latest, filetype="pdf"
    ) as current:
        if len(previous) != len(current):
            return False
        for old_page, new_page in zip(previous, current):
            if old_page.rect != new_page.rect or old_page.get_text() != new_page.get_text():
                return False
            if links_without_xref(old_page) != links_without_xref(new_page):
                return False
            if old_page.get_pixmap(alpha=False).samples != new_page.get_pixmap(
                alpha=False
            ).samples:
                return False
        return True


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("cv.pdf"))
    args = parser.parse_args()
    share_url = os.environ["OVERLEAF_VIEW_URL"]
    pdf = download_pdf(share_url)
    if args.output.exists() and same_cv(args.output.read_bytes(), pdf):
        print("CV PDF is already current.")
        return
    args.output.write_bytes(pdf)
    print(f"Updated {args.output} ({len(pdf)} bytes).")


if __name__ == "__main__":
    main()
