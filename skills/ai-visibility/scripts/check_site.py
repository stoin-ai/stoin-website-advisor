"""Can machines read this website? Standard library only. Reads public pages, sends nothing.

    python check_site.py example.com
"""

import ipaddress
import json
import re
import socket
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
from urllib.robotparser import RobotFileParser

SEARCH = ["OAI-SearchBot", "Claude-SearchBot", "PerplexityBot", "Googlebot", "Bingbot"]
TRAINING = ["GPTBot", "ClaudeBot", "Google-Extended", "CCBot"]
UA = "Mozilla/5.0 (compatible; StoinWebsiteAdvisor/0.1)"


def public(url):
    p = urlsplit(url)
    if p.scheme not in ("http", "https") or p.port not in (None, 80, 443):
        raise ValueError("only ordinary web addresses")
    for a in socket.getaddrinfo(p.hostname, None):
        if not ipaddress.ip_address(a[4][0]).is_global:
            raise ValueError("not a public address")


class Redirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        public(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def get(url):
    try:
        public(url)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.build_opener(Redirects).open(req, timeout=15) as r:
            return r.geturl(), r.status, r.read(3_000_000).decode(r.headers.get_content_charset() or "utf-8", "replace")
    except urllib.error.HTTPError as x:
        return url, x.code, ""
    except (OSError, ValueError, LookupError) as x:
        return url, str(x)[:120], ""


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.words, self.skip, self.ld, self.in_ld = 0, 0, [], False
        self.links, self.title, self.in_title, self.about = [], "", False, ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "script" and "ld+json" in (a.get("type") or ""):
            self.in_ld = True
            self.ld.append("")
        if tag in ("script", "style", "noscript", "svg", "template"):
            self.skip += 1
        self.in_title = tag == "title" and not self.skip
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "meta" and (a.get("name") or "").lower() == "description":
            self.about = a.get("content") or ""

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "svg", "template"):
            self.skip, self.in_ld = max(0, self.skip - 1), False
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_ld:
            self.ld[-1] += data
        elif self.in_title:
            self.title += data
        elif not self.skip:
            self.words += len(data.split())


def things(node):
    if isinstance(node, list):
        for x in node:
            yield from things(x)
    elif isinstance(node, dict):
        if node.get("@type"):
            yield node
        for v in node.values():
            if isinstance(v, (dict, list)):
                yield from things(v)


def facts(node):
    """The values that must match the page: name, phone, address, hours."""
    out = {}
    for k in ("name", "telephone", "address", "openingHours", "openingHoursSpecification", "priceRange"):
        if node.get(k):
            out[k] = json.dumps(node[k], ensure_ascii=False)[:400] if isinstance(node[k], (dict, list)) else str(node[k])[:200]
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    start = sys.argv[1] if "://" in sys.argv[1] else "https://" + sys.argv[1]
    home, status, html = get(start)
    if not html:
        sys.exit(f"Could not open {start}: {status}. Nothing else was checked. The site may refuse this small checker; "
                 "that says nothing about whether AI assistants are let in.")
    page = Page()
    page.feed(html)
    out = {"address": home, "title": page.title.strip(), "description": page.about,
           "words_without_scripts": page.words}
    _, code, robots = get(urljoin(home, "/robots.txt"))
    if code == 200 and "<html" not in robots[:500].lower():
        rules = RobotFileParser()
        rules.parse(robots.splitlines())
        out["blocked_search_bots"] = [b for b in SEARCH if not rules.can_fetch(b, home)]
        out["blocked_training_bots"] = [b for b in TRAINING if not rules.can_fetch(b, home)]
    else:
        out["robots_txt"] = "none" if code == 404 else f"could not read ({code})"
    maps = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", robots) or [
        urljoin(home, x) for x in ("/sitemap.xml", "/sitemap_index.xml", "/wp-sitemap.xml")]
    out["sitemap"] = "not found at " + ", ".join(maps[:3])
    for m in maps[:3]:
        _, code, text = get(m)
        if code == 200 and "<loc>" in text:
            out["sitemap"] = m
            break
    site = (urlsplit(home).hostname or "").removeprefix("www.")
    own = list(dict.fromkeys(u.split("#")[0] for u in (urljoin(home, x) for x in page.links)
                             if (urlsplit(u).hostname or "").removeprefix("www.") == site
                             and not re.search(r"\.(pdf|jpe?g|png|webp|gif|zip)$", urlsplit(u).path, re.I)))
    own.sort(key=lambda u: not re.search(r"contact|about|service|pric|faq|room|menu", u, re.I))
    pages = [(home, page)]
    for u in [u for u in own if u.rstrip("/") != home.rstrip("/")][:5]:
        _, _, raw = get(u)
        if raw:
            p = Page()
            p.feed(raw)
            pages.append((u, p))
    out["pages_checked"] = [{"address": u, "words_without_scripts": p.words} for u, p in pages]
    found, broken, values = {}, 0, []
    for _, p in pages:
        for block in p.ld:
            try:
                for t in things(json.loads(block)):
                    kind = t["@type"] if isinstance(t["@type"], str) else ", ".join(map(str, t["@type"]))
                    found.setdefault(kind, set()).update(k for k in t if not k.startswith("@"))
                    v = {"type": kind, **facts(t)}
                    if ("telephone" in v or "address" in v or "openingHours" in str(v)) and v not in values:
                        values.append(v)
            except ValueError:
                broken += 1
    out["structured_data"] = {k: sorted(v) for k, v in found.items()}
    out["structured_data_values"] = values[:6]
    out["structured_data_broken_blocks"] = broken
    print(json.dumps(out, indent=1, ensure_ascii=False))
    print("\nNote: robots.txt shows what is asked for, not whether a firewall blocks these bots as well.")


if __name__ == "__main__":
    main()
