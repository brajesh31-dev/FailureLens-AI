"""Audit active source branding and the generated dashboard's indexing boundary."""

import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OLD = re.compile(
    r"Failure Investigator|ReverseBusinessFailure|Reverse Engineer a Business Failure|"
    r"failure-investigator|reverse-business-failure-api|codex-hackathon",
    re.IGNORECASE,
)
TEXT = {".css", ".html", ".json", ".md", ".py", ".svg", ".toml", ".ts", ".tsx", ".txt", ".xml", ".yaml", ".yml"}
SOURCE = ("api/", "web/", "site/", ".github/")
LEGACY_COMPOSE = "name: failure-investigator"


def run():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--dashboard", type=Path, help="check the generated production Next.js HTML")
    args = cli.parse_args()
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    paths = [
        ROOT / path for path in tracked
        if path.startswith(SOURCE) or path in {"README.md", "architecture.md", "docker-compose.yml"}
    ]
    errors = []
    count = 0
    for path in paths:
        if path.suffix not in TEXT:
            continue
        count += 1
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if path.name == "docker-compose.yml" and line == LEGACY_COMPOSE:
                continue
            if OLD.search(line):
                errors.append(f"{path.relative_to(ROOT)}:{line_number}")
    if errors:
        raise SystemExit("Obsolete branding in active source:\n" + "\n".join(errors))
    if args.dashboard:
        html = args.dashboard.read_text(encoding="utf-8")
        assert "FailureLens AI" in html
        assert "Maintained by Brajesh Kumar" in html
        assert "noindex" in html and "nofollow" in html
        assert not OLD.search(html)
    print(f"Checked {count} active source files and requested dashboard output")


if __name__ == "__main__":
    run()
