"""Build and validate the public Pages artifact, with optional HTTPS checks."""

import argparse
import json
import re
import shutil
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://brajesh31-dev.github.io/FailureLens-AI/"
IDENTITY = "Maintained by Brajesh Kumar, also known online as Brajesh, brajesh31 and brajesh31-dev."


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
            if target and not urlsplit(target).netloc:
                path = urljoin(entry.text, target).removeprefix(BASE)
                if path and not path.startswith("#"):
                    read(path)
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist" / "pages")
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    if args.live:
        def read(path):
            with urlopen(urljoin(BASE, path), timeout=20) as response:
                assert response.url.startswith(BASE)
                return response.read()

        validate(read)
    else:
        shutil.copytree(ROOT / "site", args.output, dirs_exist_ok=True)
        (args.output / ".nojekyll").touch()
        validate(lambda path: (args.output / path).read_bytes())


if __name__ == "__main__":
    main()
