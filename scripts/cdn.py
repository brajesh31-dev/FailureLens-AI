"""Compare HTTPS jsDelivr responses with the exact Git blobs from a release tag."""

import argparse
import re
import subprocess
import time
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
ASSETS = {
    "site/logo.svg": "image/svg+xml",
    "site/banner.svg": "image/svg+xml",
    "site/social.png": "image/png",
    "site/styles.css": "text/css",
}

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("tag")
args = parser.parse_args()
if not re.fullmatch(r"v\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?", args.tag):
    parser.error("expected a version tag")

ref = f"refs/tags/{args.tag}"
commit = subprocess.check_output(
    ["git", "rev-parse", "--verify", f"{ref}^{{commit}}"], cwd=ROOT, text=True
).strip()
print(f"Verifying CDN assets for {args.tag} at {commit}")

for asset, mime in ASSETS.items():
    expected = subprocess.check_output(["git", "cat-file", "blob", f"{commit}:{asset}"], cwd=ROOT)
    url = f"https://cdn.jsdelivr.net/gh/brajesh31-dev/FailureLens-AI@{args.tag}/{asset}"
    for attempt in range(6):
        try:
            with urlopen(url, timeout=20) as response:
                assert response.headers.get_content_type() == mime, url
                assert response.read() == expected, f"CDN bytes differ from {commit}:{asset}"
            print(url)
            break
        except (OSError, AssertionError):
            if attempt == 5:
                raise
            time.sleep(10)
