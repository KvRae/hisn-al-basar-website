#!/usr/bin/env python3
"""Puts the download button of the direct version on both home pages, once a release has the install file.

The deployment runs it on its own copy, before the checks, so nobody has to change the pages for a release:
    python3 tools/release.py          asks GitHub
    python3 tools/release.py --test   as if there were a release, to look at the button. Undo it with git.

If GitHub can't be asked, this fails, and the site that is online stays as it is.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
LATEST = "https://api.github.com/repos/KvRae/hisn-al-basar-website/releases/latest"
FILE = "Hisn-Al-Basar.apk"


def is_out():
    """Whether the newest release has the file that the button leads to."""
    request = urllib.request.Request(LATEST, headers={"User-Agent": "Hisn-Al-Basar"})
    if token := os.environ.get("GH_TOKEN"):
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=30) as answer:
            return any(file["name"] == FILE for file in json.load(answer)["assets"])
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return False
        raise


def show(text):
    """The page [text] with every part that waits for the release in place of the one before it."""
    text, count = re.subn(r"<!-- UNTIL RELEASE -->.*?<!-- FROM RELEASE: (.*?) -->", r"\1", text, flags=re.S)
    if count != 3:
        sys.exit(f"Expected 3 parts that wait for the release, but found {count}")
    return text


def main():
    if "--test" not in sys.argv and not is_out():
        print("No release yet: the pages keep saying that it comes soon")
        return
    for page in (SITE / "index.html", SITE / "en/index.html"):
        page.write_text(show(page.read_text(encoding="utf-8")), encoding="utf-8")
    print("The download button is on both pages")


if __name__ == "__main__":
    main()
