import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "scripts" / "validate-platforms.py"
TEMPLATE = ROOT / "templates" / "platform-page.html"

CATEGORY_NAMES = {
    "adult-video": "Adult Video Platforms",
    "creator-subscription": "Creator Subscription Platforms",
    "live-cam": "Live Cam Platforms",
    "adult-dating": "Adult Dating Platforms",
}

def safe_text(value):
    return html.escape(str(value), quote=True)

def main():
    if len(sys.argv) != 3:
        print("Usage: python scripts/build-platform-pages.py DATA_FILE OUTPUT_DIR")
        return 1

    data_file = Path(sys.argv[1])
    output_dir = Path(sys.argv[2])

    if not data_file.is_file():
        print("Error: data file not found.")
        return 1

    if not TEMPLATE.is_file():
        print("Error: platform template not found.")
        return 1

    validation = subprocess.run(
        [sys.executable, str(VALIDATOR), str(data_file)],
        capture_output=True,
        text=True
    )

    if validation.returncode != 0:
        print(validation.stdout)
        print(validation.stderr)
        return validation.returncode

    data = json.loads(data_file.read_text(encoding="utf-8"))
    template = TEMPLATE.read_text(encoding="utf-8")
    output_dir.mkdir(parents=True, exist_ok=True)

    for platform in data["platforms"]:
        slug = platform["slug"]
        page = template

        description = platform["description"]
        replacements = {
            "{{TITLE}}": safe_text(platform["name"]),
            "{{META_DESCRIPTION}}": safe_text(description[:155]),
            "{{CANONICAL_URL}}": safe_text(
                f"https://websitewire.co.in/platforms/{slug}/"
            ),
            "{{NAME}}": safe_text(platform["name"]),
            "{{DESCRIPTION}}": safe_text(description),
            "{{OFFICIAL_URL}}": safe_text(platform["url"]),
            "{{CATEGORY}}": safe_text(
                CATEGORY_NAMES[platform["category"]]
            ),
            "{{COUNTRIES}}": safe_text(
                ", ".join(platform["countries"])
            ),
            "{{AGE_POLICY}}": safe_text(platform["age_policy"]),
            "{{PRIVACY_SAFETY}}": safe_text(platform["privacy_safety"]),
            "{{PAYMENT_INFO}}": safe_text(platform["payment_info"]),
            "{{LAST_CHECKED}}": safe_text(platform["last_checked"]),
        }

        source_items = []
        for source in platform["sources"]:
            source_items.append(
                '<li><a href="' + safe_text(source) +
                '" target="_blank" rel="noopener noreferrer">' +
                safe_text(source) + '</a></li>'
            )

        replacements["{{SOURCES}}"] = "\n".join(source_items)

        for marker, value in replacements.items():
            page = page.replace(marker, value)

        if re.search(r"\{\{[A-Z_]+\}\}", page):
            print(f"Error: unresolved template marker for {slug}")
            return 1

        page_dir = output_dir / slug
        page_dir.mkdir(parents=True, exist_ok=True)
        (page_dir / "index.html").write_text(page, encoding="utf-8")
        print(f"Built: {page_dir / 'index.html'}")

    print(f"Build complete: {len(data['platforms'])} platform(s)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
