"""The HTTP layer: who may talk to the server, what it accepts, and how it fails."""
from __future__ import annotations

import base64
import contextlib
import hashlib
import http.client
import io
import json
import os
import re
import select
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from urllib.parse import quote

from helpers import ROOT, RunningServer, make_root, quiet_app, server


class ServerCase(unittest.TestCase):
    data = True
    app_options = {}

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mock-interviewer-test-"))
        self.root = make_root(self.tmp, data=self.data)
        self.app = quiet_app(self.root, user_dir=self.tmp / "userdata", **self.app_options)
        self.srv = RunningServer(self.app)

    def tearDown(self):
        self.srv.close()
        shutil.rmtree(str(self.tmp), ignore_errors=True)


class LocalOnly(ServerCase):
    def test_binds_the_loopback_address_only(self):
        self.assertEqual(self.srv.srv.server_address[0], "127.0.0.1")

    def test_own_host_names_are_served(self):
        for host in ("127.0.0.1", "localhost"):
            status, _, body = self.srv.get("/api/sessions", headers={"Host": "%s:%d" % (host, self.srv.port)})
            self.assertEqual(status, 200, host)
            self.assertIsInstance(body, list)

    def test_other_host_headers_are_refused(self):
        for host in ("evil.example:%d" % self.srv.port, "localhost", "127.0.0.1:%d" % (self.srv.port + 1), "localhost.evil.example:%d" % self.srv.port, ""):
            with self.subTest(host=host):
                status, _, body = self.srv.get("/api/sessions", headers={"Host": host})
                self.assertEqual(status, 403)
                self.assertIn("error", body)
        status, _, _ = self.srv.get("/", headers={"Host": "evil.example"})
        self.assertEqual(status, 403, "the page itself is refused too")

    def test_origin_must_match_scheme_host_and_port(self):
        good = ["http://127.0.0.1:%d" % self.srv.port, "http://%s:%d" % ("localhost", self.srv.port)]
        bad = ["http://127.0.0.1:%d" % (self.srv.port + 1), "http://%s:3000" % "localhost", "https://127.0.0.1:%d" % self.srv.port,
               "http://evil.example", "null", "http://127.0.0.1"]
        for origin in good:
            status, _, _ = self.srv.post("/api/start", {"session": "sql-basics"}, headers={"Origin": origin})
            self.assertEqual(status, 200, origin)
        for origin in bad:
            with self.subTest(origin=origin):
                status, _, _ = self.srv.post("/api/start", {"session": "sql-basics"}, headers={"Origin": origin})
                self.assertEqual(status, 403)
                status, _, _ = self.srv.get("/api/sessions", headers={"Origin": origin})
                self.assertEqual(status, 403)

    def test_cross_site_fetch_metadata_is_refused_on_the_api(self):
        status, _, _ = self.srv.get("/api/sessions", headers={"Sec-Fetch-Site": "cross-site"})
        self.assertEqual(status, 403)
        status, _, _ = self.srv.get("/api/sessions", headers={"Sec-Fetch-Site": "same-site"})
        self.assertEqual(status, 403, "another port on localhost is same-site, not same-origin")
        status, _, _ = self.srv.get("/api/sessions", headers={"Sec-Fetch-Site": "same-origin"})
        self.assertEqual(status, 200)

    def test_a_request_line_written_as_a_full_address_gets_the_same_checks(self):
        # GET http://127.0.0.1:<port>/api/sessions HTTP/1.1: the routes read the path out of it, so the checks must too
        full = self.srv.origin + "/api/sessions"
        self.assertEqual(self.srv.get(full)[0], 200, "the page's own request, written the long way, still works")
        for site in ("cross-site", "same-site"):
            status, _, body = self.srv.get(full, headers={"Sec-Fetch-Site": site})
            self.assertEqual(status, 403, site)
            self.assertIn("only answers its own page", body["error"])
        status, _, body = self.srv.get(full, headers={server.TOKEN_HEADER: None})
        self.assertEqual(status, 403)
        self.assertEqual(body["error"], server.TOKEN_MESSAGE)
        status, _, _ = self.srv.post(self.srv.origin + "/api/run", {"session": "sql-basics", "review": True, "lang": "sql",
                                                                    "code": "SELECT 1"}, headers={"Sec-Fetch-Site": "cross-site"})
        self.assertEqual(status, 403)


class Key(ServerCase):
    """Every API path needs the key made at start-up, so a program that can reach the port but never saw the
    printed address can't list, read, save or run anything."""

    def requests(self):
        marker = self.tmp / "ran.txt"
        run = {"session": "case-opportunity-sizing", "review": True, "lang": "python",
               "code": "open(%r, 'w').write('ran')" % str(marker)}
        return marker, [("GET", "/api/sessions", None), ("GET", "/api/session?id=sql-basics", None),
                        ("GET", "/api/attempt?session=sql-basics", None), ("GET", "/api/review?session=sql-basics", None),
                        ("POST", "/api/start", {"session": "sql-basics"}),
                        ("POST", "/api/save", {"session": "sql-basics", "attemptId": "x", "state": {}}),
                        ("POST", "/api/run", run),
                        ("POST", "/api/run", dict(run, lang="sql", code="SELECT 1"))]

    def test_api_requests_without_the_right_key_are_refused(self):
        marker, calls = self.requests()
        token = self.app.token
        wrong = [None, "", "x" * len(token), token[:-1], token + "x", token[:-1] + ("A" if token[-1] != "A" else "B"),
                 token.upper() if token.upper() != token else token.lower(), "é" + token, "%s, %s" % (token, token)]
        for method, path, body in calls:
            for key in wrong:
                with self.subTest(path=path, method=method, key=key):
                    status, _, reply = self.srv.request(method, path, body=body, headers={server.TOKEN_HEADER: key})
                    self.assertEqual(status, 403)
                    self.assertIn("#t=", reply["error"])
        self.assertFalse(marker.exists(), "no code ran")
        self.assertFalse((self.tmp / "userdata").exists(), "no attempt was started or saved")

    def test_the_right_key_works(self):
        marker, _ = self.requests()
        self.assertEqual(self.srv.get("/api/sessions")[0], 200)
        status, _, reply = self.srv.post("/api/run", {"session": "case-opportunity-sizing", "review": True, "lang": "python",
                                                      "code": "open(%r, 'w').write('ran')" % str(marker)})
        self.assertEqual(status, 200, reply)
        self.assertTrue(marker.exists())
        status, _, _ = self.srv.get("/api/sessions", headers={server.TOKEN_HEADER: " %s " % self.app.token})
        self.assertEqual(status, 200, "spaces around the key are ignored")

    def test_the_page_needs_no_key_and_holds_none(self):
        status, _, page = self.srv.get("/", headers={server.TOKEN_HEADER: None})
        self.assertEqual(status, 200)
        self.assertNotIn(self.app.token.encode(), page)
        self.assertIn(b'"X-Mock-Token": KEY', page, "the page sends the key with its API calls")

    def test_each_start_makes_a_new_long_key(self):
        keys = {quiet_app(self.root).token for _ in range(5)} | {self.app.token}
        self.assertEqual(len(keys), 6)
        for key in keys:
            self.assertRegex(key, r"^[A-Za-z0-9_-]{43}$")


class Listing(ServerCase):
    def test_sessions_are_listed_by_track(self):
        status, _, listing = self.srv.get("/api/sessions")
        self.assertEqual(status, 200)
        order = [prefix for prefix, _ in server.TRACKS]
        positions = [order.index(item["id"].split("-")[0]) for item in listing]
        self.assertEqual(positions, sorted(positions))
        self.assertEqual(len(listing), len(list((self.root / "sessions").glob("*.json"))))
        self.assertEqual(listing[0]["track"], "SQL")
        self.assertEqual({item["track"] for item in listing}, {label for _, label in server.TRACKS})


class PostBodies(ServerCase):
    def test_content_type_must_be_exactly_json(self):
        body = json.dumps({"session": "sql-basics"}).encode()
        for ctype in ("text/plain", "text/plain; application/json", "application/x-www-form-urlencoded", "multipart/form-data",
                      "application/jsonp", None):
            with self.subTest(ctype=ctype):
                status, _, reply = self.srv.request("POST", "/api/start", raw=body, headers={"Content-Type": ctype})
                self.assertEqual(status, 415)
                self.assertIn("application/json", reply["error"])
        status, _, _ = self.srv.request("POST", "/api/start", raw=body, headers={"Content-Type": "Application/JSON; charset=utf-8"})
        self.assertEqual(status, 200, "a charset parameter is fine")

    def test_body_must_be_a_json_object(self):
        for raw in (b"[]", b'"text"', b"42", b"null", b"{not json", b"\xff\xfe"):
            with self.subTest(raw=raw):
                status, _, reply = self.srv.request("POST", "/api/start", raw=raw, headers={"Content-Type": "application/json"})
                self.assertEqual(status, 400)
                self.assertIn("error", reply)

    def test_very_deep_nesting_is_a_clear_400_not_a_500(self):
        status, _, a = self.srv.post("/api/start", {"session": "sql-basics"})
        self.assertEqual(status, 200)
        for depth in (990, 5000, 100000):
            raw = ('{"session": "sql-basics", "attemptId": "%s", "state": {"x": %s%s}}'
                   % (a["attemptId"], "[" * depth, "]" * depth)).encode()
            with self.subTest(depth=depth):
                status, _, reply = self.srv.request("POST", "/api/save", raw=raw, headers={"Content-Type": "application/json"})
                if depth == 100000:
                    self.assertEqual((status, reply.get("error")), (400, "The request body is not valid JSON."))
                else:  # shallow enough for some Pythons to parse and save: either answer is fine, a 500 is not
                    self.assertIn(status, (200, 400), reply)

    def test_oversized_body_is_refused(self):
        raw = json.dumps({"session": "sql-basics", "pad": "x" * (server.MAX_BODY_BYTES + 10)}).encode()
        status, _, reply = self.srv.request("POST", "/api/save", raw=raw, headers={"Content-Type": "application/json"})
        self.assertEqual(status, 413)
        self.assertIn("larger than", reply["error"])

    def test_missing_content_length_is_refused(self):
        con = socket.create_connection(("127.0.0.1", self.srv.port), timeout=10)
        try:
            con.sendall(("POST /api/start HTTP/1.1\r\nHost: %s\r\n%s: %s\r\nContent-Type: application/json\r\n\r\n"
                         % (self.srv.host, server.TOKEN_HEADER, self.app.token)).encode())
            reply = con.recv(65536).decode("latin-1")
        finally:
            con.close()
        self.assertTrue(reply.startswith("HTTP/1.0 411") or reply.startswith("HTTP/1.1 411"), reply[:40])


class Paths(ServerCase):
    def test_unknown_paths_are_404(self):
        for path in ("/server.py", "/sessions/sql-basics.json", "/data/workout-app/data.db", "/../index.html", "/index.htm",
                     "/api/nothing", "/userdata/attempts", "/favicon.ico"):
            with self.subTest(path=path):
                status, _, body = self.srv.get(path)
                self.assertEqual(status, 404)
                self.assertEqual(body, {"error": "not found"})
        status, _, _ = self.srv.post("/api/nothing", {})
        self.assertEqual(status, 404)

    def test_path_traversal_in_ids_is_refused(self):
        for sid in ("../server", "..%2Fserver", "sql-basics/../sql-basics", "/etc/passwd", ".hidden", "a" * 100, "", "sql basics", "sql-basics\n"):
            with self.subTest(session=sid):
                status, _, body = self.srv.get("/api/session?id=" + quote(sid, safe=""))
                self.assertEqual(status, 404)
                status, _, _ = self.srv.get("/api/attempt?session=" + quote(sid, safe=""))
                self.assertEqual(status, 404)
                status, _, _ = self.srv.post("/api/start", {"session": sid})
                self.assertEqual(status, 404)
        status, _, attempt = self.srv.post("/api/start", {"session": "sql-basics"})
        self.assertEqual(status, 200)
        for aid in ("../../escape", "../" + attempt["attemptId"], "x/y", None, 7, ["a"]):
            with self.subTest(attempt=aid):
                status, _, _ = self.srv.post("/api/save", {"session": "sql-basics", "attemptId": aid, "state": {}})
                self.assertEqual(status, 400)
        self.assertEqual(sorted(p.name for p in (self.tmp / "userdata").rglob("*")), sorted(["attempts", "sql-basics", attempt["attemptId"] + ".json"]))

    def test_other_methods_are_refused(self):
        for method in ("PUT", "DELETE", "PATCH", "OPTIONS"):
            with self.subTest(method=method):
                status, _, _ = self.srv.request(method, "/api/start", body={"session": "sql-basics"})
                self.assertEqual(status, 405)


class Headers(ServerCase):
    def test_security_headers_on_every_response(self):
        for path in ("/", "/api/sessions", "/api/nothing"):
            with self.subTest(path=path):
                _, res, _ = self.srv.get(path)
                self.assertEqual(res.getheader("X-Content-Type-Options"), "nosniff")
                self.assertEqual(res.getheader("X-Frame-Options"), "DENY")
                self.assertEqual(res.getheader("Cache-Control"), "no-store")
                self.assertIn("frame-ancestors 'none'", res.getheader("Content-Security-Policy"))

    def test_page_policy_allows_only_its_own_inline_script_and_style(self):
        status, res, page = self.srv.get("/")
        self.assertEqual(status, 200)
        html = page.decode("utf-8")
        policy = dict(part.strip().split(" ", 1) for part in res.getheader("Content-Security-Policy").split(";"))

        def sha(body):
            return "'sha256-%s'" % base64.b64encode(hashlib.sha256(body.encode("utf-8")).digest()).decode()

        scripts = re.findall(r"<script>(.*?)</script>", html, flags=re.S)
        styles = re.findall(r"<style>(.*?)</style>", html, flags=re.S)
        self.assertEqual(len(scripts), 1)
        self.assertEqual(policy["script-src"].split(), [sha(scripts[0])])
        self.assertEqual(policy["style-src"].split(), [sha(s) for s in styles])
        self.assertEqual(policy["default-src"], "'none'")
        self.assertEqual(policy["connect-src"], "'self'")
        self.assertNotIn("http", res.getheader("Content-Security-Policy"), "no outside source by default")
        self.assertNotIn("<script src", html, "the page loads no script file")

    def test_api_responses_are_json(self):
        _, res, _ = self.srv.get("/api/sessions")
        self.assertEqual(res.getheader("Content-Type"), "application/json; charset=utf-8")
        self.assertEqual(res.getheader("Content-Security-Policy"), server.API_CSP)


class MonacoPolicy(ServerCase):
    app_options = {"editor": "monaco"}

    def test_monaco_widens_the_policy_to_the_pinned_path_only(self):
        _, res, _ = self.srv.get("/")
        policy = res.getheader("Content-Security-Policy")
        self.assertIn(server.MONACO_BASE, policy)
        self.assertEqual(set(re.findall(r"https://[^ ;]+", policy)), {server.MONACO_BASE})
        self.assertTrue(server.MONACO_BASE.startswith("https://cdnjs.cloudflare.com/ajax/libs/monaco-editor/0.52.2/"))
        _, _, session = self.srv.get("/api/session?id=sql-basics")
        self.assertEqual(session["editor"], "monaco")

    def test_the_page_uses_the_same_pinned_path(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('const MONACO = "%s";' % server.MONACO_BASE.rstrip("/"), html)


class Failures(ServerCase):
    def test_unexpected_exception_is_a_json_500(self):
        def broken():
            raise RuntimeError("boom")

        self.app.list_sessions = broken
        status, _, body = self.srv.get("/api/sessions")
        self.assertEqual(status, 500)
        self.assertIn("RuntimeError: boom", body["error"])
        self.assertTrue(any("Traceback" in line for line in self.app.lines), "the traceback goes to the server's log")
        status, _, _ = self.srv.get("/api/session?id=sql-basics")
        self.assertEqual(status, 200, "the server keeps serving")

    def test_unknown_language_is_refused(self):
        for lang in ("text", "bash", "", None, ["sql"]):
            with self.subTest(lang=lang):
                status, _, body = self.srv.post("/api/run", {"session": "sql-basics", "review": True, "lang": lang, "code": "select 1"})
                self.assertEqual(status, 400)
                self.assertIn("Only sql and python", body["error"])

    def test_sql_on_a_session_without_a_database(self):
        status, _, body = self.srv.post("/api/run", {"session": "experiments-cuped", "review": True, "lang": "sql", "code": "select 1"})
        self.assertEqual(status, 400)
        self.assertIn("no practice database", body["error"])

    def test_code_must_be_text(self):
        status, _, body = self.srv.post("/api/run", {"session": "sql-basics", "review": True, "lang": "sql", "code": {"a": 1}})
        self.assertEqual(status, 400)

    def test_a_listed_table_missing_from_the_database(self):
        path = self.root / "sessions" / "sql-basics.json"
        s = json.loads(path.read_text(encoding="utf-8"))
        s["questions"][0]["tables"][0]["name"] = "no_such_table"
        path.write_text(json.dumps(s), encoding="utf-8")
        status, _, body = self.srv.get("/api/session?id=sql-basics")
        self.assertEqual(status, 500)
        self.assertIn("no_such_table", body["error"])

    def test_a_broken_session_file_is_reported_not_fatal(self):
        (self.root / "sessions" / "sql-basics.json").write_text("{", encoding="utf-8")
        status, _, body = self.srv.get("/api/session?id=sql-basics")
        self.assertEqual(status, 500)
        self.assertIn("could not be read as JSON", body["error"])
        status, _, listing = self.srv.get("/api/sessions")
        self.assertEqual(status, 200)
        self.assertIn("error", next(x for x in listing if x["id"] == "sql-basics"))


class MissingData(ServerCase):
    data = False

    def test_unbuilt_data_gives_a_clear_message(self):
        status, _, body = self.srv.get("/api/session?id=sql-basics")
        self.assertEqual(status, 503)
        self.assertIn("python3 build_data.py", body["error"])
        status, _, body = self.srv.post("/api/run", {"session": "sql-basics", "review": True, "lang": "sql", "code": "select 1"})
        self.assertEqual(status, 503)
        status, _, listing = self.srv.get("/api/sessions")
        flags = {x["id"]: x.get("dataMissing", False) for x in listing}
        self.assertTrue(flags["sql-basics"])
        self.assertFalse(flags["experiments-cuped"])
        status, _, _ = self.srv.get("/api/session?id=experiments-cuped")
        self.assertEqual(status, 200, "sessions without a dataset still open")

    def test_a_missing_database_file_inside_a_built_folder(self):
        (self.root / "data" / "workout-app").mkdir(parents=True)
        status, _, body = self.srv.get("/api/session?id=sql-basics")
        self.assertEqual(status, 503)
        self.assertIn("has no data.db", body["error"])


class CommandLine(unittest.TestCase):
    def run_main(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = server.main(list(args))
            except SystemExit as e:
                code = e.code
        return code, out.getvalue(), err.getvalue()

    def test_help_lists_the_options_and_no_host_option(self):
        p = subprocess.run([sys.executable, str(ROOT / "server.py"), "--help"], capture_output=True, text=True, timeout=30)
        self.assertEqual(p.returncode, 0)
        for flag in ("--port", "--data-dir", "--demo", "--editor", "--list"):
            self.assertIn(flag, p.stdout)
        self.assertNotIn("--host", p.stdout)
        self.assertIn("127.0.0.1", p.stdout)

    def test_a_taken_port_gives_a_message_not_a_traceback(self):
        sock = socket.socket()
        sock.bind(("127.0.0.1", 0))
        sock.listen(1)
        try:
            code, _, err = self.run_main("--port", str(sock.getsockname()[1]))
        finally:
            sock.close()
        self.assertEqual(code, 1)
        self.assertIn("already in use", err)
        self.assertNotIn("Traceback", err)

    def test_list_prints_every_session_and_true_totals(self):
        code, out, err = self.run_main("--list")
        self.assertEqual((code, err), (0, ""))
        sessions = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "sessions").glob("*.json"))]
        listed = [line.split()[0] for line in out.splitlines() if line.startswith("  ")]
        self.assertEqual(sorted(listed), sorted(s["id"] for s in sessions))
        questions = sum(len(s["questions"]) for s in sessions)
        parts = sum(len(q["parts"]) for s in sessions for q in s["questions"])
        minutes = sum(s["minutes"] for s in sessions)
        self.assertEqual(out.splitlines()[-1], "In all: %d sessions, %s questions, %s parts, %s minutes"
                         % (len(sessions), format(questions, ","), format(parts, ","), format(minutes, ",g")))
        per_track = [line for line in out.splitlines() if not line.startswith("  ") and not line.startswith("In all")]
        self.assertEqual(sum(int(line.split(": ")[1].split()[0]) for line in per_track), len(sessions))

    def test_bad_arguments(self):
        self.assertEqual(self.run_main("--port", "70000")[0], 2)
        self.assertEqual(self.run_main("--port", "abc")[0], 2)
        self.assertEqual(self.run_main("--editor", "vim")[0], 2)
        self.assertEqual(self.run_main("--demo", "--data-dir", "x")[0], 2)
        self.assertEqual(self.run_main("--host", "0.0.0.0")[0], 2)
        with tempfile.NamedTemporaryFile() as handle:
            code, _, err = self.run_main("--data-dir", handle.name)
        self.assertEqual(code, 2)
        self.assertIn("is a file", err)


@unittest.skipUnless(os.name == "posix", "signals and process groups are POSIX only")
class Stopping(unittest.TestCase):
    """Stopping the server, with Ctrl+C, kill (SIGTERM) or by closing its terminal (SIGHUP), ends the Python runs still
    going and removes the demo mode's temporary folder."""

    def stop_with(self, sig):
        tmp = Path(tempfile.mkdtemp(prefix="mock-interviewer-stop-"))
        self.addCleanup(shutil.rmtree, str(tmp), True)
        env = dict(os.environ, TMPDIR=str(tmp))  # the server's temporary folders land here, where they can be counted
        proc = subprocess.Popen([sys.executable, str(ROOT / "server.py"), "--demo", "--port", "0"], env=env,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        self.addCleanup(lambda: proc.poll() is None and proc.kill())
        ready, _, _ = select.select([proc.stdout], [], [], 30)
        self.assertTrue(ready, "the server printed its address")
        address = re.search(r"http://127\.0\.0\.1:(\d+)/#t=([\w-]{32,})  ", proc.stdout.readline())
        self.assertIsNotNone(address, "the printed address carries the key")
        port, key = int(address.group(1)), address.group(2)

        def post(path, body, timeout=60):
            con = http.client.HTTPConnection("127.0.0.1", port, timeout=timeout)
            try:
                con.request("POST", path, body=json.dumps(body), headers={"Host": "127.0.0.1:%d" % port,
                                                                          "Content-Type": "application/json",
                                                                          server.TOKEN_HEADER: key})
                res = con.getresponse()
                return res.status, json.loads(res.read().decode("utf-8"))
            finally:
                con.close()

        self.assertEqual(post("/api/start", {"session": "sql-basics"})[0], 200)
        self.assertEqual(len(list(tmp.glob("mock-interviewer-demo-*/attempts/sql-basics/*.json"))), 1)
        marker = tmp / "run.json"
        code = ("import json, os, time\n"
                "json.dump({'pid': os.getpid()}, open(%r, 'w'))\n"
                "os.replace(%r, %r)\n"
                "time.sleep(60)\n") % (str(marker) + ".part", str(marker) + ".part", str(marker))

        def run_in_background():
            try:
                post("/api/run", {"session": "case-opportunity-sizing", "review": True, "lang": "python", "code": code})
            except (OSError, http.client.HTTPException, ValueError):
                pass  # the server stops while this request is open

        threading.Thread(target=run_in_background, daemon=True).start()
        deadline = time.monotonic() + 20
        while not marker.exists() and time.monotonic() < deadline:
            time.sleep(0.05)
        pid = json.loads(marker.read_text())["pid"]
        proc.send_signal(sig)
        out, err = proc.communicate(timeout=30)
        self.assertEqual(proc.returncode, 0, err)
        self.assertIn("Stopped 1 Python run that was still going.", out)
        self.assertNotIn("Traceback", err)
        for _ in range(100):  # a killed process can take a moment to be reaped
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                break
            time.sleep(0.05)
        else:
            self.fail("the Python run outlived the server")
        self.assertEqual(sorted(p.name for p in tmp.iterdir()), ["run.json"],
                         "the run's and the demo's temporary folders are gone")

    def test_sigterm(self):
        self.stop_with(signal.SIGTERM)

    def test_sighup_when_the_terminal_closes(self):
        self.stop_with(signal.SIGHUP)

    def test_ctrl_c(self):
        self.stop_with(signal.SIGINT)


if __name__ == "__main__":
    unittest.main()
