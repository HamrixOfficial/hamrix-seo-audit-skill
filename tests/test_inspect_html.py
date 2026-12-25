import importlib.util
import pathlib
import unittest

path = pathlib.Path(__file__).resolve().parents[1] / "skills/technical-seo-audit/scripts/inspect_html.py"
spec=importlib.util.spec_from_file_location("inspect_html", path)
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class AuditTests(unittest.TestCase):
    def test_basic_markup(self):
        d=mod.inspect('<html lang="en"><title>A &amp; B</title><meta name="description" content="Example"><h1>Welcome <span>home</span></h1><a href="/about">About</a></html>',"https://example.com/path")
        self.assertEqual(d["inventory"]["title"],["A & B"])
        self.assertEqual(d["inventory"]["headings"][0]["text"],"Welcome home")
        self.assertEqual(d["inventory"]["links"],["https://example.com/about"])
        self.assertEqual(d["observations"],[])
    def test_conflict_revealed(self):
        d=mod.inspect('<link rel="canonical" href="/uk"><link rel="canonical" href="/us"><title>x</title><h1>y</h1>',"https://example.com")
        self.assertIn("Conflicting canonical declarations",d["observations"])
    def test_robot_hreflang(self):
        d=mod.inspect('<meta name="Googlebot" content="noindex"><link rel="alternate" hreflang="en-GB" href="/uk">',"https://example.com")
        self.assertEqual(d["inventory"]["robots_meta"][0]["content"],"noindex")
        self.assertEqual(d["inventory"]["hreflang"][0]["url"],"https://example.com/uk")
        self.assertIn("search index",d["not_measured"])
    def test_json_ld(self):
        d=mod.inspect('<script type="application/ld+json">{"@type":"Organization"}</script><script type="application/ld+json">{wrong}</script>',"https://example.com")
        self.assertEqual([x["valid_json"] for x in d["inventory"]["jsonld"]],[True,False])
    def test_missing_metadata(self):
        d=mod.inspect("<html></html>","https://example.com")
        self.assertIn("No nonempty title captured",d["observations"])
        self.assertIn("No H1 captured; inspect rendered page and intended primary heading",d["observations"])

if __name__ == "__main__":
    unittest.main()
