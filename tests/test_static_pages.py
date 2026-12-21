import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_static_pages  # noqa: E402


class StaticPagesTest(unittest.TestCase):
    def test_pages_render_without_javascript(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            build_static_pages.build(out)
            for name in ("index.html", "hub.html", "exposure.html", "vulnerabilities.html", "news.html", "sources.html", "cases.html"):
                text = (out / "static" / name).read_text(encoding="utf-8")
                self.assertIn("<main>", text)
                self.assertNotIn("<script", text)
            hub = (out / "static" / "hub.html").read_text(encoding="utf-8")
            self.assertIn('id="hub-neural-override"', hub)
            self.assertIn('href="https://', hub)  # source IDs resolve to links
            self.assertIn("static/hub.html", (out / "sitemap.xml").read_text(encoding="utf-8"))
            self.assertIn("CAMPAIGN-BRAZETSU-INFECTED-MARKETPLACE", (out / "static" / "cases.html").read_text(encoding="utf-8"))
            self.assertIn("Sitemap:", (out / "robots.txt").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
