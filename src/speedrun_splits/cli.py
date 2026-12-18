"""CLI + local server for ARA 1770 (stdlib only, 127.0.0.1:17700)."""
import json, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analyze, demo, grafico_svg
from .web import PAGE
PORT = 17700
def health(): return {"ok": True, "agente": "ara1770", "porta": PORT}
def _print(r):
    for m in r["metrics"]: print(m["k"], m["v"])
    for row in r["rows"]: print(row["k"], row["v"])
class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype):
        b = body.encode() if isinstance(body, str) else body
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path == "/": self._send(200, PAGE, "text/html; charset=utf-8")
        elif self.path == "/api/health": self._send(200, json.dumps(health()), "application/json")
        elif self.path == "/api/demo": self._send(200, json.dumps(demo()), "application/json")
        else: self._send(404, json.dumps({"error": "not found"}), "application/json")
    def do_POST(self):
        if self.path != "/api/splits":
            self._send(404, json.dumps({"error": "not found"}), "application/json"); return
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            self._send(200, json.dumps(analyze(data)), "application/json")
        except Exception as e:
            self._send(400, json.dumps({"error": str(e)}), "application/json")
    def log_message(self, *args): pass
def make_server(port=PORT): return ThreadingHTTPServer(("127.0.0.1", port), Handler)
def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    args = [x for i, x in enumerate(args) if not (x == "--lang" or (i and args[i-1] == "--lang"))]
    if not args or args[0] in ("--help", "-h"):
        print("usage: ara1770 <demo|splits <file.json>|grafico [out.svg]|serve|--version> [--lang en|pt|es]"); return 0
    cmd = args[0]
    if cmd in ("--version", "version"): print("ara1770 1.0.0"); return 0
    if cmd == "demo": _print(demo()); return 0
    if cmd == "splits":
        if len(args) < 2: print("usage: ara1770 splits <file.json>", file=sys.stderr); return 1
        with open(args[1], encoding="utf-8") as f: _print(analyze(json.load(f)))
        return 0
    if cmd == "grafico":
        svg = grafico_svg()
        if len(args) > 1:
            open(args[1], "w", encoding="utf-8").write(svg); print("wrote", args[1])
        else: sys.stdout.write(svg)
        return 0
    if cmd == "serve":
        srv = make_server(); print(f"ARA 1770 on http://127.0.0.1:{PORT}", flush=True); srv.serve_forever(); return 0
    print("unknown command:", cmd, file=sys.stderr); return 1
