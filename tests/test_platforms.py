import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "scripts" / "validate-platforms.py"

VALID_PLATFORM = {
    "slug": "example-platform",
    "name": "Example Platform",
    "url": "https://example.com/",
    "category": "adult-video",
    "countries": ["US"],
    "description": "An informational example entry for testing.",
    "age_policy": "Adults only; check official terms.",
    "privacy_safety": "See the official privacy and safety policies.",
    "payment_info": "Check official payment terms.",
    "sources": ["https://example.com/terms"],
    "last_checked": "2026-12-13"
}

class PlatformValidationTests(unittest.TestCase):
    def run_validator(self, platforms):
        data = {"directory": "Websitewire", "version": 1, "platforms": platforms}
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", encoding="utf-8", delete=False) as f:
            json.dump(data, f)
            path = f.name
        try:
            return subprocess.run(
                [sys.executable, str(VALIDATOR), path],
                capture_output=True, text=True
            )
        finally:
            Path(path).unlink(missing_ok=True)

    def test_valid_platform_passes(self):
        self.assertEqual(self.run_validator([VALID_PLATFORM.copy()]).returncode, 0)

    def test_missing_required_field_fails(self):
        item = VALID_PLATFORM.copy()
        del item["description"]
        self.assertNotEqual(self.run_validator([item]).returncode, 0)

    def test_duplicate_slug_fails(self):
        self.assertNotEqual(
            self.run_validator([VALID_PLATFORM.copy(), VALID_PLATFORM.copy()]).returncode, 0
        )

    def test_unknown_category_fails(self):
        item = VALID_PLATFORM.copy()
        item["category"] = "unknown"
        self.assertNotEqual(self.run_validator([item]).returncode, 0)

    def test_non_https_url_fails(self):
        item = VALID_PLATFORM.copy()
        item["url"] = "http://example.com/"
        self.assertNotEqual(self.run_validator([item]).returncode, 0)

if __name__ == "__main__":
    unittest.main()
