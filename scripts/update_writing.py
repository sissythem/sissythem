"""Rewrite the latest-writing list in README.md from the site's RSS feed.

Articles already linked in the featured block are skipped, so the two lists never repeat.
"""

import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

FEED_URL = "https://sissy.themeli.me/rss.xml"
README = Path("README.md")
LATEST_COUNT = 3
FEATURED = re.compile(r"<!-- featured:start -->(.*?)<!-- featured:end -->", re.S)
LATEST = re.compile(r"(<!-- latest:start -->\n).*?(<!-- latest:end -->)", re.S)


def fetch_items() -> list[tuple[str, str, int]]:
    with urllib.request.urlopen(FEED_URL, timeout=30) as response:
        root = ET.fromstring(response.read())
    items = []
    for item in root.iter("item"):
        title = item.findtext("title", "").strip()
        link = item.findtext("link", "").strip()
        year = parsedate_to_datetime(item.findtext("pubDate", "")).year
        items.append((title, link, year))
    if not items:
        sys.exit("The feed has no items; leaving README.md unchanged.")
    return items


def main() -> None:
    readme = README.read_text()
    featured = FEATURED.search(readme)
    if featured is None or LATEST.search(readme) is None:
        sys.exit("README.md is missing the featured or latest markers.")
    latest = [item for item in fetch_items() if item[1] not in featured.group(1)][:LATEST_COUNT]
    lines = "".join(f"- ✍️ [{title}]({link}), {year}\n" for title, link, year in latest)
    README.write_text(LATEST.sub(lambda m: m.group(1) + lines + m.group(2), readme))


if __name__ == "__main__":
    main()
