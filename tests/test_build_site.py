"""The public site must build from the docs and hold no broken links."""
import html
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_site  # noqa: E402


class SiteTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(dir=ROOT)
        cls.out = Path(cls.tmp.name) / "site"
        build_site.build(cls.out)
        cls.page = (cls.out / "index.html").read_text(encoding="utf-8")
        cls.roles = json.loads(re.search(r'id="role-data">(.*?)</script>', cls.page, re.S).group(1))

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_placeholders_are_filled(self):
        self.assertNotIn("{{", self.page)

    def test_links_resolve(self):
        ids = re.findall(r'\bid="([^"]+)"', self.page)
        self.assertEqual(len(ids), len(set(ids)), "duplicate ids")
        refs = {html.unescape(r) for r in re.findall(r'(?:href|src|srcset|data-copy)="([^"]+)"', self.page)}
        refs |= {r["samples"] for r in self.roles.values() if r["samples"]}
        for ref in refs - {"#"}:
            with self.subTest(ref=ref):
                in_repo = re.fullmatch(re.escape(build_site.REPO_URL) + r"/(?:blob|tree)/main/(.+)", ref)
                if ref.startswith("#"):
                    self.assertIn(ref[1:], ids)
                elif in_repo:
                    self.assertTrue((ROOT / in_repo.group(1)).exists())
                elif not ref.startswith("https://"):
                    self.assertTrue((self.out / ref).exists())

    def test_every_role_has_value_and_a_prompt(self):
        for role, entry in self.roles.items():
            with self.subTest(role=role):
                self.assertTrue(entry["value"] and entry["prompt"])
                self.assertIn(f'<option value="{role}">', self.page)


if __name__ == "__main__":
    unittest.main()
