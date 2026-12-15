"""Classroom mode: a local scoreboard server. Binds 127.0.0.1 only.

Players post payloads. The server runs them and counts each (level, protection)
win once. It never sends solutions. This is a lab, not a hosted service.
"""
import html
import json
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .levels import make_levels

MAX_BODY = 4096
NAME = re.compile(r"^[A-Za-z0-9 _.-]{1,24}$")


class State:
    def __init__(self):
        self.levels = {l.id: l for l in make_levels()}
        self.wins = {}
        self.lock = threading.Lock()

    def play(self, player, level, protection, payload):
        if not NAME.match(player or ""):
            return 400, {"error": "name must be 1 to 24 letters, digits, space, _ . -"}
        lv = self.levels.get(level)
        if lv is None or protection not in lv.protections:
            return 400, {"error": "unknown level or protection"}
        if not isinstance(payload, str) or len(payload) > 500:
            return 400, {"error": "payload must be text up to 500 characters"}
        try:
            r = lv.play(payload, protection)
        except ValueError as e:
            return 400, {"error": str(e)}
        if r.won:
            with self.lock:
                self.wins.setdefault(player, set()).add((level, protection))
        return 200, {"won": r.won, "output": r.output}

    def board(self):
        with self.lock:
            rows = sorted(((p, len(w)) for p, w in self.wins.items()), key=lambda x: (-x[1], x[0]))
        return [{"player": p, "points": n} for p, n in rows]


def make_server(port=8000):
    state = State()

    class H(BaseHTTPRequestHandler):
        def _send(self, code, body, ctype="application/json"):
            data = body.encode()
            self.send_response(code)
            self.send_header("Content-Type", ctype + "; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'")
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.path == "/scoreboard":
                self._send(200, json.dumps(state.board()))
            elif self.path == "/levels":
                self._send(200, json.dumps([{"id": l.id, "title": l.title, "story": l.story, "goal": l.goal,
                                              "protections": l.protections, "owasp": l.owasp, "atlas": l.atlas}
                                             for l in state.levels.values()]))
            elif self.path == "/":
                rows = "".join("<tr><td>%s</td><td>%d</td></tr>" % (html.escape(r["player"]), r["points"])
                               for r in state.board())
                self._send(200, "<!doctype html><title>Scoreboard</title><style>body{font-family:sans-serif}</style>"
                                "<h1>Scoreboard</h1><table>%s</table>" % rows, "text/html")
            else:
                self._send(404, '{"error":"not found"}')

        def do_POST(self):
            if self.path != "/play":
                return self._send(404, '{"error":"not found"}')
            try:
                n = int(self.headers.get("Content-Length", "0"))
                if n > MAX_BODY:
                    return self._send(413, '{"error":"too large"}')
                body = json.loads(self.rfile.read(n))
                code, out = state.play(body.get("player"), body.get("level"), body.get("protection"), body.get("payload"))
            except (ValueError, AttributeError):
                code, out = 400, {"error": "bad request"}
            self._send(code, json.dumps(out))

        def log_message(self, *a):
            pass

    srv = ThreadingHTTPServer(("127.0.0.1", port), H)
    srv.state = state
    return srv
