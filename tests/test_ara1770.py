import json, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from speedrun_splits.core import clock, signed, analyze, demo, grafico_svg
from speedrun_splits.web import PAGE
from speedrun_splits.cli import health, make_server
ROOT = os.path.join(os.path.dirname(__file__), "..")
class Core(unittest.TestCase):
    def test_demo_numbers(self):
        r = demo()
        self.assertEqual(r["delta_sec"], 95); self.assertEqual(r["possible_save_sec"], 180)
        self.assertAlmostEqual(r["gold_pct"], 4/18*100); self.assertEqual(r["recommendation"], "close_to_pb")
    def test_pb_pace_and_clock(self):
        self.assertEqual(analyze({"current_total_sec": 3700})["recommendation"], "pb_pace")
        self.assertEqual(clock(3720), "1:02:00"); self.assertEqual(signed(-95), "-1:35")
    def test_gold_clamped_to_total(self):
        r = analyze({"gold_splits": 99, "total_splits": 10})
        self.assertEqual(r["gold_pct"], 100)
    def test_grafico_deterministic_palette(self):
        self.assertEqual(grafico_svg(), grafico_svg()); self.assertIn("#4ade80", grafico_svg())
    def test_i18n_keys_equal(self):
        m = re.search(r"const I18N = (\{.*\});\nconst FIELDS", PAGE, re.S)
        d = json.loads(m.group(1))
        self.assertEqual(set(d), {"en", "pt", "es"})
        self.assertEqual(set(d["en"]), set(d["pt"])); self.assertEqual(set(d["en"]), set(d["es"]))
        self.assertIn("localStorage", PAGE); self.assertIn('data-lang="pt"', PAGE)
    def test_readmes_link(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            txt = open(os.path.join(ROOT, f), encoding="utf-8").read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"): self.assertIn(other, txt)
            self.assertIn("assets/demo.gif", txt)
    def test_health_and_server(self):
        self.assertEqual(health(), {"ok": True, "agente": "ara1770", "porta": 17700})
        srv = make_server(0); port = srv.server_address[1]
        th = threading.Thread(target=srv.serve_forever, daemon=True); th.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health", timeout=5) as resp:
                self.assertTrue(json.load(resp)["ok"])
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/splits",
                data=json.dumps({}).encode(), headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=5) as resp:
                self.assertIn("metrics", json.load(resp))
        finally: srv.shutdown()
if __name__ == "__main__": unittest.main()
