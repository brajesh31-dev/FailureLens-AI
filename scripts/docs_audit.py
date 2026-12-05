"""List tracked documentation coverage and validate local link destinations."""

import argparse
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)|!\[[^\]\n]*\]\(([^)\n]+)\)")
FENCE = re.compile(r"^\s*```.*?^\s*```[^\n]*", re.MULTILINE | re.DOTALL)
HEAD = re.compile(r"^#{1,6} (.+)$", re.MULTILINE)


def anchors(text):
    seen = {}
    result = set()
    for heading in HEAD.findall(FENCE.sub("", text)):
        anchor = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        suffix = seen.get(anchor, 0)
        result.add(f"{anchor}-{suffix}" if suffix else anchor)
        seen[anchor] = suffix + 1
    return result


def links(path, content):
    for link in LINK.finditer(FENCE.sub("", content)):
        destination = (link[1] or link[2]).strip("<>")
        parsed = urlsplit(destination)
        if parsed.netloc or parsed.scheme or destination.startswith("/"):
            continue
        target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
        if not target.exists() or (
            parsed.fragment
            and target.is_file()
            and target.suffix == ".md"
            and unquote(parsed.fragment) not in anchors(target.read_text(encoding="utf-8"))
        ):
            yield destination


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--summary", action="store_true", help="print only the totals and failures")
    args = cli.parse_args()
    files = subprocess.check_output(["git", "ls-files", "*.md"], cwd=ROOT, text=True).splitlines()
    failures = []
    if not args.summary:
        print("| Path | Lines | Sections | Mermaid blocks | Local links |")
        print("| --- | ---: | ---: | ---: | --- |")
    for file in files:
        path = ROOT / file
        content = path.read_text(encoding="utf-8")
        errors = list(links(path, content))
        failures.extend((file, error) for error in errors)
        if not args.summary:
            print(f"| {file} | {len(content.splitlines())} | {len(anchors(content))} | "
                  f"{content.count('```mermaid')} | {'review' if errors else 'pass'} |")
    print(f"{len(files)} Markdown files reviewed. {len(failures)} broken local links.")
    for file, error in failures:
        print(f"{file}: {error}")
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
