"""Shared test helpers: a throwaway copy of the app with freshly built data, and a server on a free port."""
from __future__ import annotations

import atexit
import http.client
import json
import shutil
import sys
import tempfile
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import build_data  # noqa: E402
import server  # noqa: E402

_BUILT = None


def built_data() -> Path:
    """Every dataset, built once per test run into a temporary folder (removed at exit)."""
    global _BUILT
    if _BUILT is None:
        tmp = Path(tempfile.mkdtemp(prefix="mock-interviewer-data-"))
        atexit.register(shutil.rmtree, str(tmp), True)
        for name in build_data.DATASETS:
            build_data.build_dataset(name, tmp)
        _BUILT = tmp
    return _BUILT


def make_root(tmp: Path, data: bool = True) -> Path:
    """A copy of the app (page, sessions and, unless data=False, the built datasets) inside tmp."""
    root = Path(tmp) / "app"
    root.mkdir()
    shutil.copy2(str(ROOT / "index.html"), str(root / "index.html"))
    shutil.copytree(str(ROOT / "sessions"), str(root / "sessions"))
    if data:
        shutil.copytree(str(built_data()), str(root / "data"))
    return root


class RunningServer:
    """server.Server on 127.0.0.1 and a free port, in a background thread."""

    def __init__(self, app):
        self.app = app
        self.srv = server.Server(app, 0)
        self.port = self.srv.server_address[1]
        self.host = "127.0.0.1:%d" % self.port
        self.origin = "http://" + self.host
        self.thread = threading.Thread(target=self.srv.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True)
        self.thread.start()

    def close(self):
        self.srv.shutdown()
        self.srv.server_close()
        self.thread.join(timeout=5)

    def request(self, method, path, body=None, headers=None, raw=None):
        """(status, headers, parsed JSON or bytes). `body` is sent as JSON; `raw` as bytes, unchanged. The server's key
        is sent as the page sends it, unless `headers` sets X-Mock-Token (None leaves it out)."""
        hdrs = {"Host": self.host, server.TOKEN_HEADER: self.app.token}
        if body is not None:
            raw = json.dumps(body).encode("utf-8")
            hdrs["Content-Type"] = "application/json"
        hdrs.update(headers or {})
        hdrs = {k: v for k, v in hdrs.items() if v is not None}
        con = http.client.HTTPConnection("127.0.0.1", self.port, timeout=60)
        try:
            con.request(method, path, body=raw, headers=hdrs)
            res = con.getresponse()
            data = res.read()
            ctype = res.getheader("Content-Type") or ""
            parsed = json.loads(data.decode("utf-8")) if ctype.startswith("application/json") and data else data
            return res.status, res, parsed
        finally:
            con.close()

    def get(self, path, **kw):
        return self.request("GET", path, **kw)

    def post(self, path, body, **kw):
        return self.request("POST", path, body=body, **kw)


def quiet_app(root, **kw):
    """An App whose log lines are collected in app.lines instead of printed."""
    lines = []
    app = server.App(root, log=lines.append, **kw)
    app.lines = lines
    return app
