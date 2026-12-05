"""Compare HTTPS jsDelivr responses with assets from the checked-out release."""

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
def revision(ref):
    return subprocess.check_output(["git", "rev-parse", ref], cwd=ROOT, text=True).strip()

if revision(f"refs/tags/{args.tag}^{{commit}}") != revision("HEAD"):
    parser.error("check out the release tag before verifying CDN bytes")

for asset, mime in ASSETS.items():
    url = f"https://cdn.jsdelivr.net/gh/brajesh31-dev/FailureLens-AI@{args.tag}/{asset}"
    for attempt in range(6):
        try:
            with urlopen(url, timeout=20) as response:
                assert response.headers.get_content_type() == mime
                assert response.read() == (ROOT / asset).read_bytes()
            print(url)
            break
        except (OSError, AssertionError):
            if attempt == 5:
                raise
            time.sleep(10)
