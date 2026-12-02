"""Check the static site links and validate the expected pages."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

DOCS = Path(__file__).resolve().parent.parent / "docs"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.links = []
        self.headings = 0
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        if "id" in attributes:
            identifier = attributes["id"]
            if identifier in self.ids:
                raise ValueError(f"{self.path.name}: duplicate id {identifier}")
            self.ids.add(identifier)
        if tag == "h1":
            self.headings += 1
        if tag in {"a", "link", "script"}:
            link = attributes.get("href", attributes.get("src"))
            if link:
                self.links.append(urlsplit(link))


def main():
    pages = {file.resolve(): Page(file) for file in DOCS.glob("*.html")}
    count = 0
    for page in pages.values():
        if page.headings != 1 or "content" not in page.ids:
            raise ValueError(f"{page.path.name}: expected one h1 and a main destination")
        for link in page.links:
            if link.scheme or link.netloc:
                continue
            target = (DOCS / link.path).resolve() if link.path else page.path.resolve()
            if not target.is_relative_to(DOCS) or not target.is_file():
                raise ValueError(f"{page.path.name}: broken link to {link.geturl()}")
            if link.fragment and (target not in pages or link.fragment not in pages[target].ids):
                raise ValueError(f"{page.path.name}: missing anchor {link.geturl()}")
            count += 1
    print(f"Checked {count} internal links across {len(pages)} pages.")


if __name__ == "__main__":
    main()
