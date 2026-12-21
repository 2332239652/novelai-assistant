"""Check the published text catalog and relative Markdown links offline."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check():
    rows = json.loads((ROOT / "v5-501-styles.json").read_text(encoding="utf-8"))
    catalog = (ROOT / "v5-501-styles-codex.md").read_text(encoding="utf-8")
    sections = re.split(r"(?m)^## #(?=\d+ )", catalog)[1:]
    errors = []
    if len(rows) != 501 or len(sections) != 501:
        errors.append(f"Expected 501 entries, got JSON={len(rows)}, Markdown={len(sections)}")
    for i, (row, section) in enumerate(zip(rows, sections), 1):
        if row["id"] != i or not section.startswith(f"{i} | #{i:03d} "):
            errors.append(f"Unexpected ID at {i}")
        style = " ".join(row["style_string"].split())
        if not style or style not in " ".join(section.split()):
            errors.append(f"Style mismatch at {i}")
    for path in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8-sig")):
            if link.startswith(("https://", "http://", "#", "mailto:")):
                continue
            if not (path.parent / link.split("#")[0]).exists():
                errors.append(f"{path.name}: missing {link}")
    if errors:
        raise SystemExit("\n".join(errors))
    print("OK: 501 catalog entries and relative Markdown links")


if __name__ == "__main__":
    check()
