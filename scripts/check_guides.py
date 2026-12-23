"""Check that every guide has the right sections, working page links and a place in the README."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = ["**Use this when:**", "## Check first", "## Fix it", "## Escalate if"]
LINK = re.compile(r"\[[^\]]+\]\(([^)\s]+)\)")

errors = []
readme = (ROOT / "README.md").read_text(encoding="utf-8")

for page in [ROOT / "README.md", *sorted((ROOT / "guides").glob("*.md"))]:
    text = page.read_text(encoding="utf-8")
    name = page.relative_to(ROOT).as_posix()

    for link in LINK.findall(text):
        if not link.startswith(("http", "mailto:", "#")):
            if not (page.parent / link.split("#")[0]).exists():
                errors.append(f"{name}: broken link to {link}")

    if page.parent.name == "guides" and not page.name.startswith("_"):
        positions = [text.find(section) for section in SECTIONS]
        if -1 in positions or positions != sorted(positions):
            errors.append(f"{name}: sections are missing or out of order")
        if name not in readme:
            errors.append(f"{name}: not listed in README.md")

print("\n".join(errors) or "All guides are fine.")
sys.exit(bool(errors))
