#!/usr/bin/env python3
"""Local-only HTML evidence inventory. Does not fetch or render URLs."""
import argparse
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse

class Inventory(HTMLParser):
    def __init__(self, url):
        super().__init__(convert_charrefs=True)
        self.url = url
        self.data = {"title": [], "descriptions": [], "robots_meta": [], "canonicals": [],
                     "hreflang": [], "headings": [], "links": [], "jsonld": [], "lang": None}
        self.capture = None
        self.buffer = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.data["lang"] = a.get("lang")
        if tag == "title" or tag in {"h1","h2","h3"}:
            self.capture, self.buffer = tag, []
        elif tag == "meta":
            name = (a.get("name") or "").lower()
            if name == "description":
                self.data["descriptions"].append(a.get("content", ""))
            elif name in {"robots","googlebot","bingbot"}:
                self.data["robots_meta"].append({"name": name, "content": a.get("content","")})
        elif tag == "link":
            rel = (a.get("rel") or "").lower().split()
            href = a.get("href")
            if href and "canonical" in rel:
                self.data["canonicals"].append(urljoin(self.url, href))
            if href and "alternate" in rel and a.get("hreflang"):
                self.data["hreflang"].append({"language": a["hreflang"], "url": urljoin(self.url,href)})
        elif tag == "a" and a.get("href"):
            self.data["links"].append(urljoin(self.url,a["href"]))
        elif tag == "script" and (a.get("type") or "").split(";")[0].strip().lower() == "application/ld+json":
            self.capture, self.buffer = "jsonld", []

    def handle_data(self, data):
        if self.capture:
            self.buffer.append(data)

    def handle_endtag(self, tag):
        if (tag == "script" and self.capture == "jsonld") or tag == self.capture:
            raw = "".join(self.buffer).strip()
            if self.capture == "jsonld":
                try:
                    value = json.loads(raw)
                    self.data["jsonld"].append({"valid_json": True, "type": type(value).__name__})
                except json.JSONDecodeError as err:
                    self.data["jsonld"].append({"valid_json": False, "error": err.msg})
            elif self.capture == "title":
                self.data["title"].append(" ".join(raw.split()))
            else:
                self.data["headings"].append({"level": int(tag[1]), "text": " ".join(raw.split())})
            self.capture, self.buffer = None, []

def inspect(html, url):
    parser = Inventory(url)
    parser.feed(html)
    parser.close()
    d = parser.data
    findings = []
    if not any(d["title"]):
        findings.append("No nonempty title captured")
    if len(d["title"]) > 1:
        findings.append("Multiple title elements captured")
    if len(set(d["canonicals"])) > 1:
        findings.append("Conflicting canonical declarations")
    if not any(x["level"] == 1 for x in d["headings"]):
        findings.append("No H1 captured; inspect rendered page and intended primary heading")
    if any(not x["valid_json"] for x in d["jsonld"]):
        findings.append("At least one JSON-LD block is not valid JSON")
    d["links"] = list(dict.fromkeys(d["links"]))
    return {"input_url": url, "method": "saved-html-only", "inventory": d,
            "observations": findings,
            "not_measured": ["HTTP status and headers","robots.txt","rendered DOM","search index",
                             "Core Web Vitals","ranking","conversion"]}
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("html",type=Path)
    p.add_argument("--url",required=True,help="URL that the snapshot represents")
    args=p.parse_args()
    url = urlparse(args.url)
    if url.scheme not in ("http","https") or not url.netloc:
        p.error("--url must be an absolute HTTP(S) URL")
    if args.html.stat().st_size > 10_000_000:
        p.error("HTML snapshot exceeds 10 MB")
    print(json.dumps(inspect(args.html.read_text(encoding="utf-8",errors="replace"),args.url),indent=2,ensure_ascii=False))
if __name__ == "__main__":
    main()
