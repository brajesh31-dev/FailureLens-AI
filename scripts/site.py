"""Build and validate the public Pages artifact, with optional HTTPS checks."""

import argparse
import json
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://brajesh31-dev.github.io/FailureLens-AI/"
IDENTITY = "Maintained by Brajesh Kumar, also known online as Brajesh, brajesh31 and brajesh31-dev."

SITE_FILES = frozenset({
    "404.html", "banner.svg", "guide.html", "humans.txt", "index.html", "logo.svg",
    "robots.txt", "sitemap.xml", "social.png", "styles.css",
    "screenshots/final-desktop.png", "screenshots/final-mobile.png", "screenshots/final-tablet.png",
})



class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tags = []
        self.visible = []
        self.structured = []
        self.in_script = False
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        self.in_script = tag == "script"

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_script = False

    def handle_data(self, data):
        (self.structured if self.in_script else self.visible).append(data)


def validate(read):
    urls = ET.fromstring(read("sitemap.xml")).findall(".//{*}loc")
    assert {item.text for item in urls} == {BASE, BASE + "guide.html"}
    assert f"Sitemap: {BASE}sitemap.xml" in read("robots.txt").decode()
    for entry in urls:
        relative = entry.text.removeprefix(BASE)
        html = read(relative or "index.html").decode()
        page = Page(html)
        meta = {
            attrs.get("name", attrs.get("property")): attrs.get("content", "")
            for tag, attrs in page.tags if tag == "meta"
        }
        assert "FailureLens AI" in re.search(r"<title>([^<]+)</title>", html)[1]
        assert meta["description"] and meta["author"] == "Brajesh Kumar"
        assert "noindex" not in meta.get("robots", "").lower()
        assert any(tag == "link" and attrs.get("rel") == "canonical"
                   and attrs.get("href") == entry.text for tag, attrs in page.tags)
        assert not re.search(r"Failure Investigator|ReverseBusinessFailure", html, re.IGNORECASE)
        for tag, attrs in page.tags:
            target = attrs.get("src") if tag == "img" else attrs.get("href")
            if target and not target.startswith("#"):
                base, resolved = urlsplit(BASE), urlsplit(urljoin(entry.text, target))
                if (resolved.scheme, resolved.netloc) == (base.scheme, base.netloc):
                    assert resolved.path.startswith(base.path)
                    read(resolved.path.removeprefix(base.path) or "index.html")
        assert meta["og:url"] == entry.text and meta["og:type"] == "website"
        assert meta["og:site_name"] == "FailureLens AI"
        assert meta["twitter:card"] == "summary_large_image"
        assert meta["twitter:creator"] == "@lord_Brajesh"
        for prefix in ("og", "twitter"):
            assert all(meta[f"{prefix}:{field}"] for field in ("title", "description", "image:alt"))
            image = meta[f"{prefix}:image"]
            assert image.startswith(BASE)
            assert read(image.removeprefix(BASE)).startswith(b"\x89PNG\r\n\x1a\n")
        if relative:
            continue
        assert IDENTITY in " ".join(page.visible)
        profiles = {"https://github.com/brajesh31-dev", "https://brajesh31.com"}
        assert profiles <= {attrs.get("href") for _, attrs in page.tags}
        graph = json.loads("".join(page.structured))["@graph"]
        entities = {item["@type"]: item for item in graph}
        assert set(entities) == {"Person", "WebSite", "WebPage", "SoftwareApplication", "SoftwareSourceCode"}
        person = entities["Person"]
        assert person["name"] == "Brajesh Kumar"
        assert set(person["alternateName"]) == {"Brajesh", "brajesh31", "brajesh31-dev"}
        ids = {item["@id"] for item in graph}
        for entity in graph:
            for value in entity.values():
                if isinstance(value, dict) and "@id" in value:
                    assert value["@id"] in ids
    assert "noindex" in read("404.html").decode()
    print("Public HTML, structured data, canonical routes, assets and sitemap passed")



def source(path):
    if path not in SITE_FILES:
        raise ValueError(f"Unsupported public artifact path: {path}")
    item = ROOT / "site" / path
    if item.is_symlink() or not item.is_file() or not item.resolve().is_relative_to(ROOT / "site"):
        raise ValueError(f"Invalid public site input: {path}")
    return item


def build(output):
    output.mkdir(parents=True)
    for name in sorted(SITE_FILES):
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source(name), target)
    (output / ".nojekyll").touch()
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True, cwd=ROOT).strip()
    (output / "revision.txt").write_text(sha + "\n", encoding="utf-8")
    validate(lambda path: (output / path).read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist" / "pages")
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--expected-sha")
    args = parser.parse_args()
    if args.expected_sha and (not args.live or not re.fullmatch(r"[a-f0-9]{40}", args.expected_sha)):
        parser.error("--expected-sha requires --live and a full commit SHA")
    if args.live:
        def fetch(path):
            url = urljoin(BASE, path)
            with urlopen(url, timeout=20) as response:
                assert response.url == url, f"Unexpected redirect: {path}"
                return response.read()

        def read(path):
            expected = source(path).read_bytes()
            result = fetch(path)
            assert result == expected, f"Deployed bytes differ: {path}"
            return result

        if args.expected_sha:
            assert fetch("revision.txt").decode().strip() == args.expected_sha, "Wrong deployed revision"
        for path in sorted(SITE_FILES):
            read(path)
        validate(read)
    else:
        build(args.output)


if __name__ == "__main__":
    main()
