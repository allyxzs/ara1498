import json
import os
import sys
import threading
import unittest
import urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from search_for_life.core import assess, demo, grafico_svg, DEMO_CASES
from search_for_life.web import I18N, pagina_html
from search_for_life.server import Handler
from http.server import ThreadingHTTPServer

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo_three_cases_earth_twin_strongest(self):
        d = demo()
        self.assertEqual(len(d["cases"]), 3)
        self.assertIn("Earth-twin", d["summary"]["strongest"])
        self.assertGreater(d["summary"]["strongest_probability"], 0.9)

    def test_acid_cloud_weak_signal(self):
        r = assess(DEMO_CASES[2])
        self.assertLess(r["probability"], 0.05)
        self.assertEqual(r["verdict"], "no-credible-signal")

    def test_disequilibrium_bonus(self):
        base = {"target": "T", "observations": [{"gas": "O2", "snr": 8, "repeats": 3}]}
        pair = {"target": "T", "observations": [{"gas": "O2", "snr": 8, "repeats": 3},
                                                 {"gas": "CH4", "snr": 8, "repeats": 3}]}
        factors = [c["factor"] for c in assess(pair)["contributions"]]
        self.assertIn("disequilibrium:CH4+O2", factors)
        self.assertGreater(assess(pair)["log10_odds"], assess(base)["log10_odds"])

    def test_false_positives_subtract_and_cap(self):
        case = {"target": "T",
                "observations": [{"gas": "O2", "snr": 10, "repeats": 5},
                                 {"gas": "CH4", "snr": 10, "repeats": 5}],
                "context": {"abiotic_ruled_out": 0.2},
                "false_positives": {"abiotic_oxygen": 1.0}}
        r = assess(case)
        self.assertTrue(any(c["factor"].startswith("false-positive") and c["log10_odds"] < 0
                            for c in r["contributions"]))
        # Cap: abiotic channels not ruled out -> at most strong-candidate.
        self.assertIn(r["verdict"], ("intriguing", "strong-candidate", "no-credible-signal"))

    def test_validation(self):
        with self.assertRaises(ValueError):
            assess({"target": "T", "observations": [{"gas": "XYZ", "snr": 5}]})
        with self.assertRaises(ValueError):
            assess({"observations": [{"gas": "O2"}]})
        with self.assertRaises(ValueError):
            assess({"target": "T", "observations": []})
        with self.assertRaises(ValueError):
            assess({"target": "T", "observations": [{"gas": "O2"}],
                    "context": {"abiotic_ruled_out": 2}})

    def test_deterministic_demo_and_chart(self):
        self.assertEqual(json.dumps(demo()), json.dumps(demo()))
        svg = grafico_svg()
        self.assertEqual(svg, grafico_svg())
        self.assertTrue(svg.startswith("<svg"))
        self.assertIn("disequilibrium:CH4+O2", svg)


class I18nTest(unittest.TestCase):
    def test_identical_keys(self):
        en = sorted(I18N["en"])
        self.assertEqual(sorted(I18N["pt"]), en)
        self.assertEqual(sorted(I18N["es"]), en)
        self.assertGreaterEqual(len(en), 15)
        for lang in I18N.values():
            self.assertTrue(all(v.strip() for v in lang.values()))

    def test_page_selector_and_default(self):
        html = pagina_html()
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', html)
        self.assertIn('localStorage.getItem("ara1498-lang")||"en"', html)
        self.assertIn('lang="en"', html)

    def test_readmes_cross_link(self):
        texts = {}
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                texts[name] = f.read()
            self.assertIn("assets/demo.gif", texts[name])
            self.assertIn("assets/print.png", texts[name])
        self.assertIn("README.pt-BR.md", texts["README.md"])
        self.assertIn("README.es.md", texts["README.md"])


class ServerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def test_health_demo_assess(self):
        with urllib.request.urlopen(self.base + "/api/health") as r:
            self.assertEqual(json.load(r), {"ok": True, "agente": "ara1498", "porta": 14980})
        with urllib.request.urlopen(self.base + "/api/demo") as r:
            self.assertEqual(len(json.load(r)["cases"]), 3)
        body = json.dumps({"target": "T", "observations": [{"gas": "O2", "snr": 6, "repeats": 2}]}).encode()
        req = urllib.request.Request(self.base + "/api/assess", data=body,
                                     headers={"content-type": "application/json"})
        with urllib.request.urlopen(req) as r:
            self.assertEqual(json.load(r)["target"], "T")
        with urllib.request.urlopen(self.base + "/") as r:
            self.assertIn("Search for Life Lab", r.read().decode())


if __name__ == "__main__":
    unittest.main()
