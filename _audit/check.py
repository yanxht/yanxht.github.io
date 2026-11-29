#!/usr/bin/env python3
"""Mechanical website checks for yanxht.github.io.

Runs against a Jekyll build directory and reports facts, not taste:

  - broken internal links and missing local assets
  - images without alt text
  - pages missing a title, description, or social (Open Graph) tags
  - banned terms in visible text
  - sitemap entries that do not resolve to a built page

Usage:
    python3 _audit/check.py --site /tmp/site-build
"""
import argparse
import datetime
import html.parser
import json
import os
import re
import sys

BANNED = ["Gen5", "PRISM", "AzSM", "Agent-as-Platform", "87--90"]
EM_DASH = "\u2014"


def image_dims(path):
    """Return (width, height) for an image, or None if unavailable."""
    try:
        from PIL import Image
        with Image.open(path) as im:
            return im.size
    except Exception:
        return None


class PageParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = None
        self.in_title = False
        self.title_buf = []
        self.meta = {}
        self.og = {}
        self.images = []          # (alt, src, ancestor classes)
        self.links = []           # hrefs
        self.text = []
        self.visible = True
        self.stack = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.stack.append((tag, a.get("class", "")))
        if tag == "title":
            self.in_title = True
        elif tag == "meta":
            if a.get("name"):
                self.meta[a["name"]] = a.get("content", "")
            if a.get("property"):
                self.og[a["property"]] = a.get("content", "")
        elif tag == "img":
            ctx = " ".join(c for _, c in self.stack)
            self.images.append((a.get("alt", ""), a.get("src", ""), ctx))
        elif tag == "a":
            if a.get("href"):
                self.links.append(a["href"])

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if self.in_title:
            self.title_buf.append(data)
        text = data.strip()
        if text:
            self.text.append(text)

    def finish(self):
        self.title = "".join(self.title_buf).strip()


def walk_pages(site):
    pages = []
    for root, _dirs, files in os.walk(site):
        if "index.html" in files:
            path = os.path.join(root, "index.html")
            rel = os.path.relpath(path, site)
            url = "/" if rel == "index.html" else "/" + os.path.dirname(rel) + "/"
            pages.append((url, path))
    return sorted(pages)


def check_page(site, url, path):
    with open(path, encoding="utf-8") as f:
        source = f.read()
    if 'http-equiv="refresh"' in source:
        return []  # redirect stub, not a content page
    parser = PageParser()
    parser.feed(source)
    parser.finish()

    findings = []
    if not parser.title:
        findings.append("missing <title>")
    if not parser.meta.get("description"):
        findings.append("missing meta description")
    if "og:title" not in parser.og or "og:description" not in parser.og:
        findings.append("missing Open Graph title/description")
    if "og:image" not in parser.og:
        findings.append("missing Open Graph image")

    for alt, src, ctx in parser.images:
        if not alt:
            findings.append(f"image without alt text: {src}")
        if src.startswith("/"):
            target = os.path.normpath(os.path.join(site, src.lstrip("/")))
            if not os.path.exists(target):
                findings.append(f"missing image: {src}")
                continue
            size = os.path.getsize(target)
            if size < 1500:
                findings.append(f"suspiciously small image ({size} bytes): {src}")
            dims = image_dims(target)
            if dims and "card-figure" in ctx and "card--wide" not in ctx and "is-panorama" not in ctx:
                w, h = dims
                if w / h > 3.5 or h / w > 3.5:
                    findings.append(f"figure with extreme aspect ratio in a standard card: {src}")

    for href in parser.links:
        if href.startswith("/") and not href.startswith("//"):
            clean = href.split("#")[0].split("?")[0]
            if clean.endswith(".pdf") or "." in os.path.basename(clean):
                target = os.path.normpath(os.path.join(site, clean.lstrip("/")))
                if not os.path.exists(target):
                    findings.append(f"broken asset link: {href}")
            else:
                target = os.path.normpath(os.path.join(site, clean.lstrip("/"), "index.html"))
                if not os.path.exists(target):
                    findings.append(f"broken page link: {href}")

    visible = " ".join(parser.text)
    for term in BANNED:
        if term.lower() in visible.lower():
            findings.append(f"banned term in text: {term}")
    if EM_DASH in visible:
        findings.append("em dash in text")

    return findings


def check_sitemap(site):
    sitemap = os.path.join(site, "sitemap.xml")
    if not os.path.exists(sitemap):
        return ["sitemap.xml missing"]
    with open(sitemap, encoding="utf-8") as f:
        content = f.read()
    urls = re.findall(r"<loc>(.*?)</loc>", content)
    findings = []
    for url in urls:
        path = url.replace("https://yanxht.github.io", "")
        target = os.path.normpath(os.path.join(site, path.lstrip("/"), "index.html"))
        if not os.path.exists(target):
            findings.append(f"sitemap URL does not resolve: {url}")
    return findings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", required=True)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    site = os.path.abspath(args.site)

    results = {}
    for url, path in walk_pages(site):
        results[url] = check_page(site, url, path)

    sitemap_findings = check_sitemap(site)

    total = sum(len(v) for v in results.values()) + len(sitemap_findings)
    print(f"Pages checked: {len(results)}")
    for url, findings in results.items():
        status = "OK" if not findings else f"{len(findings)} finding(s)"
        print(f"  {url:32} {status}")
        for f_ in findings:
            print(f"      - {f_}")
    if sitemap_findings:
        print("Sitemap:")
        for f_ in sitemap_findings:
            print(f"      - {f_}")
    print(f"Total findings: {total}")

    out = args.out or os.path.join(os.path.dirname(__file__),
                                   f"report-{datetime.date.today().isoformat()}.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write(f"# Website audit report ({datetime.date.today().isoformat()})\n\n")
        f.write(f"Mechanical check of {len(results)} pages.\n\n")
        if total == 0:
            f.write("All mechanical checks passed.\n\n")
        else:
            for url, findings in results.items():
                if findings:
                    f.write(f"## {url}\n")
                    for item in findings:
                        f.write(f"- {item}\n")
                    f.write("\n")
            if sitemap_findings:
                f.write("## sitemap.xml\n")
                for item in sitemap_findings:
                    f.write(f"- {item}\n")
                f.write("\n")
        f.write("## Next action\n\n- Address findings above, then rerun.\n")
    print(f"Report written to {out}")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
