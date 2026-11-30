"""Reading a page: its title and the links that stay on the same site."""
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit


class _Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = None
        self.hrefs = []
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self._in_title = True
        elif tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.hrefs.append(href)

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title = (self.title or "") + data


def extract_title(html):
    parser = _Page()
    parser.feed(html)
    return parser.title.strip() if parser.title and parser.title.strip() else None


def extract_links(html, current_path):
    """Paths on this site that the page links to, sorted, without duplicates, fragments or queries.

    A link to another site (https://...), a mail link or a link to the same page is left out.
    """
    parser = _Page()
    parser.feed(html)
    found = set()
    for href in parser.hrefs:
        parts = urlsplit(href)
        if parts.scheme or parts.netloc:                      # https://other.site/..., mailto:...
            continue
        path = urljoin(current_path, parts.path) if parts.path else current_path
        if path != current_path:
            found.add(path)
    return sorted(found)
