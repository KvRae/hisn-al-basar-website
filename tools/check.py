#!/usr/bin/env python3
"""Checks the site before it goes online. Needs only Python 3.9 or later: python3 tools/check.py

- every link, anchor, picture, font and style leads to a file that exists
- nothing is loaded from another site, and there are no scripts
- each page has a title, a description, one h1, headings in order, and a twin in the other language
- canonical, hreflang and sitemap addresses match the pages
- both home pages have the same download links, and the address of the release is ready in them
- Arabic sentences use Arabic commas, semicolons and question marks. English inside them has dir="ltr"
- the verses on the home pages are the same, sign by sign
- every drawn title shows the words that it says
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

BASE = "https://kvrae.tech/hisn-al-basar-website/"
SITE = Path(__file__).resolve().parent.parent / "site"
RELEASE = "https://github.com/KvRae/hisn-al-basar-website/releases/latest/download/Hisn-Al-Basar.apk"
PLACEHOLDERS = ("APPGALLERY_LINK", "GOOGLE_PLAY_LINK")
LOADING_RELS = {"stylesheet", "icon", "preload", "apple-touch-icon"}
VOID = {"meta", "link", "br", "img", "hr", "input", "wbr"}
problems = []


class Page(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.name = file.relative_to(SITE).as_posix()
        self.url = BASE + self.name.removesuffix("index.html")
        self.ids, self.links, self.loads, self.headings = set(), [], [], []
        self.meta, self.alternates, self.canonical = {}, {}, None
        self.lang = self.dir = None
        self.title, self.verse, self._inside = "", "", None
        self._open, self._ltr = [], None
        self.text = file.read_text(encoding="utf-8")
        self.feed(self.text)

    def error(self, message):
        problems.append(f"{self.name}: {message}")

    def handle_starttag(self, tag, attributes):
        a = dict(attributes)
        if tag not in VOID:
            self._open.append(tag)
            if self._ltr is None and a.get("dir") == "ltr":
                self._ltr = len(self._open)
        if "id" in a:
            if a["id"] in self.ids:
                self.error(f"id {a['id']} is used twice")
            self.ids.add(a["id"])
        if tag == "html":
            self.lang, self.dir = a.get("lang"), a.get("dir")
        elif tag == "a":
            self.links.append(a.get("href", ""))
        elif tag == "link":
            rels = set(a.get("rel", "").split())
            if rels & LOADING_RELS:
                self.loads.append(a["href"])
            if "canonical" in rels:
                self.canonical = a["href"]
            if "alternate" in rels:
                self.alternates[a["hreflang"]] = a["href"]
        elif tag == "meta":
            self.meta[a.get("name") or a.get("property") or a.get("http-equiv")] = a.get("content", "")
        elif tag in ("script", "iframe", "form", "object", "embed"):
            self.error(f"<{tag}> isn't allowed here")
        elif re.fullmatch("h[1-6]", tag):
            self.headings.append(int(tag[1]))
        if tag == "img" and "alt" not in a:
            self.error("a picture has no alt text")
        if tag not in ("a", "link"):
            self.loads += [a[k] for k in ("src", "poster", "data") if a.get(k)]
        if any(k.startswith("on") for k in a) or "style" in a:
            self.error(f"<{tag}> has a script or style of its own, which the page's policy blocks")
        if tag in ("title", "blockquote"):
            self._inside = tag

    def handle_endtag(self, tag):
        while tag in self._open and self._open.pop() != tag:
            pass
        if self._ltr is not None and len(self._open) < self._ltr:
            self._ltr = None
        if tag == self._inside:
            self._inside = None

    def handle_data(self, data):
        if self.lang == "ar" and self._ltr is None and (wrong := re.search("[,;?]", data)):
            self.error(f"{wrong[0]} isn't Arabic punctuation, in “{data.strip()[:60]}”")
        if self._inside == "title":
            self.title += data
        elif self._inside == "blockquote":
            self.verse += data


def file_for(url):
    path = unquote(urlsplit(url).path).removeprefix(urlsplit(BASE).path)
    file = SITE / path
    return file / "index.html" if path == "" or path.endswith("/") else file


def is_ours(url):
    return url.startswith(BASE)


def check_page(page, pages):
    for href in page.links:
        url = urljoin(page.url, href)
        if not href or any(p in href for p in PLACEHOLDERS):
            page.error(f"empty or unfinished link {href!r}")
        elif not is_ours(url):
            if not url.startswith("https://"):
                page.error(f"{href} isn't https")
        elif not file_for(url).is_file():
            page.error(f"{href} leads nowhere")
        elif (anchor := urlsplit(url).fragment) and anchor not in pages[file_for(url)].ids:
            page.error(f"{href} has no such place")
    for href in page.loads + [page.meta[k] for k in ("og:image",) if k in page.meta]:
        url = urljoin(page.url, href)
        if not is_ours(url):
            page.error(f"loads {href} from another site")
        elif not file_for(url).is_file():
            page.error(f"{href} is missing")
    if page.headings.count(1) != 1 or page.headings[:1] != [1]:
        page.error("needs exactly one h1, before all other headings")
    if any(b > a + 1 for a, b in zip(page.headings, page.headings[1:])):
        page.error("skips a heading level")
    if not page.title or not page.meta.get("description"):
        page.error("has no title or description")
    if "default-src 'none'" not in page.meta.get("Content-Security-Policy", ""):
        page.error("has lost the policy that nothing loads from elsewhere")
    for said, drawing in re.findall(r'<span class="said">([^<]*)</span>(.*?)</(?:h1|h2|a)>', page.text, re.S):
        if said.split() != re.findall(r'data-word="([^"]*)"', drawing):
            page.error(f"the drawing of “{said}” is out of date: run tools/letters.py")
    if page.dir != ("ltr" if page.lang == "en" else "rtl"):
        page.error("language and direction don't match")
    if page.name == "404.html":
        return
    # Relative, so that the site also works at another address.
    if any(h.startswith("/") for h in page.links + page.loads):
        page.error("has a link that starts with /")
    if page.lang != ("en" if page.name.startswith("en/") else "ar"):
        page.error("is in the wrong folder for its language")
    if page.canonical != page.url:
        page.error(f"canonical is {page.canonical}")
    twin = page.name.removeprefix("en/")
    arabic, english = BASE + twin.removesuffix("index.html"), BASE + "en/" + twin.removesuffix("index.html")
    if page.alternates != {"ar": arabic, "en": english, "x-default": arabic}:
        page.error("hreflang addresses are wrong")
    if not (file_for(arabic).is_file() and file_for(english).is_file()):
        page.error("has no twin in the other language")


def main():
    pages = {file: Page(file) for file in sorted(SITE.rglob("*.html"))}
    for page in pages.values():
        check_page(page, pages)

    for css in SITE.rglob("*.css"):
        for url in re.findall(r"url\(([^)]+)\)", css.read_text(encoding="utf-8")):
            if "//" in url or not (css.parent / url.strip("'\"")).is_file():
                problems.append(f"{css.name}: {url} is missing or on another site")

    listed = set(re.findall(r"<loc>([^<]+)</loc>", (SITE / "sitemap.xml").read_text()))
    if listed != {p.url for p in pages.values() if p.name != "404.html"}:
        problems.append("sitemap.xml: doesn't list exactly the pages there are")

    home, english = pages[SITE / "index.html"], pages[SITE / "en/index.html"]
    if not home.verse or home.verse != english.verse:
        problems.append("the verse differs between the two home pages")
    downloads = []
    for page in (home, english):
        part = re.search(r"<!-- DOWNLOADS.*?-->(.*?)<!-- END DOWNLOADS -->", page.text, re.S)
        live = re.sub(r"<!--.*?-->", "", part[1], flags=re.S) if part else None
        downloads.append(live and re.findall(r'href="([^"]+)"', live))
        if not part or RELEASE not in part[1]:
            page.error("the download part doesn't have the address of the release")
    if None in downloads or downloads[0] != downloads[1]:
        problems.append("the download links differ between the two home pages, or their marks are gone")

    print("\n".join(problems) or f"{len(pages)} pages are fine")
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
