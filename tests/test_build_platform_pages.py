import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILDER = ROOT / "scripts" / "build-platform-pages.py"

PLATFORM = {
    "slug": "example-platform",
    "name": "Example Platform",
    "url": "https://example.com/",
    "category": "adult-video",
    "countries": ["US", "GB"],
    "description": "An informational platform description.",
    "age_policy": "Adults only; check official terms.",
    "privacy_safety": "Read the official privacy policy.",
    "payment_info": "Check official payment terms.",
    "sources": ["https://example.com/terms"],
    "last_checked": "2026-12-13"
}

class BuildPlatformPagesTests(unittest.TestCase):
    def test_builds_platform_page(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "platforms.json"
            output = Path(tmp) / "output"
            data.write_text(json.dumps({"platforms": [PLATFORM]}), encoding="utf-8")

            result = subprocess.run(
                [sys.executable, str(BUILDER), str(data), str(output)],
                capture_output=True, text=True
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            page = output / "example-platform" / "index.html"
            self.assertTrue(page.exists())
            html = page.read_text(encoding="utf-8")
            self.assertIn("Example Platform", html)
            self.assertIn("https://example.com/", html)

    def test_escapes_untrusted_html(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "platforms.json"
            output = Path(tmp) / "output"
            item = PLATFORM.copy()
            item["name"] = "<script>alert(1)</script>"
            data.write_text(json.dumps({"platforms": [item]}), encoding="utf-8")

            result = subprocess.run(
                [sys.executable, str(BUILDER), str(data), str(output)],
                capture_output=True, text=True
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            html = (output / "example-platform" / "index.html").read_text(encoding="utf-8")
            self.assertNotIn("<script>alert(1)</script>", html)
            self.assertIn("&lt;script&gt;", html)

if __name__ == "__main__":
    unittest.main()
