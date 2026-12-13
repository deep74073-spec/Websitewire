import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

CATEGORIES = {
    "adult-video",
    "creator-subscription",
    "live-cam",
    "adult-dating"
}

REQUIRED = {
    "slug", "name", "url", "category", "countries",
    "description", "age_policy", "privacy_safety",
    "payment_info", "sources", "last_checked"
}

def valid_https(value):
    try:
        parsed = urlparse(value)
        return (
            parsed.scheme == "https"
            and bool(parsed.hostname)
            and not parsed.username
            and not parsed.password
        )
    except (TypeError, ValueError):
        return False

def validate(data):
    errors = []

    if not isinstance(data, dict):
        return ["Root must be a JSON object"]

    platforms = data.get("platforms")
    if not isinstance(platforms, list):
        return ["platforms must be a list"]

    seen = set()

    for index, item in enumerate(platforms):
        label = f"Platform #{index + 1}"

        if not isinstance(item, dict):
            errors.append(f"{label}: must be an object")
            continue

        missing = REQUIRED - item.keys()
        if missing:
            errors.append(f"{label}: missing fields: {', '.join(sorted(missing))}")
            continue

        for field in REQUIRED - {"countries", "sources"}:
            if not isinstance(item[field], str) or not item[field].strip():
                errors.append(f"{label}: {field} must be a non-empty string")

        slug = item["slug"]
        if isinstance(slug, str):
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
                errors.append(f"{label}: invalid slug")
            if slug in seen:
                errors.append(f"{label}: duplicate slug: {slug}")
            seen.add(slug)

        if item["category"] not in CATEGORIES:
            errors.append(f"{label}: invalid category")

        if not valid_https(item["url"]):
            errors.append(f"{label}: url must be a valid HTTPS URL")

        countries = item["countries"]
        if (
            not isinstance(countries, list)
            or not countries
            or any(not isinstance(c, str) or not re.fullmatch(r"[A-Z]{2}", c) for c in countries)
        ):
            errors.append(f"{label}: countries must contain ISO-style two-letter codes")

        sources = item["sources"]
        if (
            not isinstance(sources, list)
            or not sources
            or any(not valid_https(url) for url in sources)
        ):
            errors.append(f"{label}: sources must be a non-empty list of HTTPS URLs")

        try:
            date.fromisoformat(item["last_checked"])
        except (TypeError, ValueError):
            errors.append(f"{label}: last_checked must use YYYY-MM-DD format")

    return errors

def main():
    if len(sys.argv) != 2:
        print("Usage: python scripts/validate-platforms.py data/platforms.json")
        return 2

    path = Path(sys.argv[1])

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"Cannot read JSON: {error}")
        return 2

    errors = validate(data)

    if errors:
        for error in errors:
            print("ERROR:", error)
        return 1

    print(f"Validation passed: {len(data['platforms'])} platform(s)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
