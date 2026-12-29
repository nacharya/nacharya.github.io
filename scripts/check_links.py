#!/usr/bin/env python3
"""Fail if a page in the built site links to an internal page or file that is missing.

Usage: check_links.py SITE_DIR BASE_URL

External links are not checked, so another site being down never blocks a deploy.
"""
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src") and value:
                self.links.append(value.strip())


def exists(site, path):
    target = site / unquote(path).lstrip("/")
    return target.is_file() or (target / "index.html").is_file()


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    site = Path(sys.argv[1])
    base = sys.argv[2].rstrip("/") + "/"
    base_parts = urlsplit(base)

    pages = sorted(site.rglob("*.html"))
    if not pages:
        sys.exit(f"No HTML pages found in {site}")

    broken = set()
    for page in pages:
        parser = LinkParser()
        parser.feed(page.read_text(encoding="utf-8"))
        page_url = urljoin(base, page.relative_to(site).as_posix())
        for link in parser.links:
            url = urlsplit(urljoin(page_url, link))
            if url.scheme not in ("http", "https") or url.netloc != base_parts.netloc:
                continue
            if not url.path.startswith(base_parts.path):
                broken.add((page.relative_to(site).as_posix(), link))
            elif not exists(site, url.path[len(base_parts.path):]):
                broken.add((page.relative_to(site).as_posix(), link))

    for page, link in sorted(broken):
        print(f"{page}: broken link {link}")
    print(f"Checked {len(pages)} pages, {len(broken)} broken internal links")
    sys.exit(1 if broken else 0)


if __name__ == "__main__":
    main()
