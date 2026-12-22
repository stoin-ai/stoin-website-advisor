"""Grade a mystery shop and write the report page. Standard library only.

    python report.py results.json [report.html]

Without a second name it saves mystery-shop-<site>.html in the current folder.

results.json:
{"business": "Name", "site": "example.com", "pages": ["https://example.com/", ...],
 "unread": ["https://example.com/menu.pdf"],
 "customers": [{"name": "Megan", "who": "Family of six", "goal": "...",
   "questions": [{"ask": "...", "parts": [
     {"part": "What is the usual nightly rate?", "status": "found",
      "says": "Rooms start at $239.", "quote": "exact words", "page": "https://example.com/faq"}]}]}],
 "fixes": [{"title": "...", "why": "..."}]}

status is found, tool, ask, conflict or missing. Add "tried": false to a tool nobody saw give the answer.
For a conflict, put both answers in "says" and the second page in "page2". The first part of each question is the main one.
"""

import json
import re
import sys
from datetime import date
from html import escape
from pathlib import Path

LABEL = {"found": "Answered", "tool": "A tool on the site answers this", "ask": "They would have to ask",
         "conflict": "The site gives two different answers",
         "missing": "Not found on the site"}
GRADE = {5: "Every part answered", 4: "The main part and at least half the rest",
         3: "The main part, but little else", 2: "Side details, but not the main part",
         1: "No answer they can rely on", 0: "Nothing"}
CSS = """:root{color-scheme:light dark;--bg:#f6f8f7;--ink:#1d2a2f;--soft:#5b6a70;--card:#fff;--line:#d9e0de;
--good:#1f7a57;--mid:#94610a;--bad:#b3372f;--link:#3b629b}
@media(prefers-color-scheme:dark){:root{--bg:#12191b;--ink:#e6eceb;--soft:#9fb0b1;--card:#1a2427;--line:#2d3b3f;
--good:#5cc79a;--mid:#e0ad53;--bad:#ee8a80;--link:#8fb4e8}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);
font:17px/1.55 Calibri,"Source Sans Pro",Ubuntu,sans-serif}main{max-width:800px;margin:auto;padding:40px 20px 72px}
h1,h2{font-family:Charter,"Sitka Text",Cambria,serif;line-height:1.15;font-weight:600;text-wrap:balance}
h1{font-size:clamp(28px,6vw,44px);margin:0 0 12px}h2{font-size:26px;margin:48px 0 12px}p{margin:0 0 10px}
.soft{color:var(--soft)}.good{color:var(--good)}.mid{color:var(--mid)}.bad{color:var(--bad)}
details{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 18px;margin:0 0 10px}
summary{cursor:pointer;font-weight:600}summary b{float:right}.q{border-top:1px solid var(--line);margin-top:12px;
padding-top:12px}.part{margin:10px 0 0 16px}blockquote{margin:4px 0 0;padding-left:12px;
border-left:2px solid var(--line);color:var(--soft);overflow-wrap:anywhere}a{color:var(--link);overflow-wrap:anywhere}
td{padding:3px 14px 3px 0;vertical-align:top}li{margin-bottom:10px}"""


def grade(states):
    got = [s in ("found", "tool") for s in states]
    if all(got):
        return 5
    if got[0]:
        return 4 if sum(got[1:]) * 2 >= len(got) - 1 else 3
    if any(got):
        return 2
    return 1 if "ask" in states or "conflict" in states else 0


def tone(n):
    return "good" if n >= 4 else "mid" if n >= 2 else "bad"


def link(url):
    return f'<a href="{escape(url, True)}">{escape(url)}</a>' if str(url).startswith("http") else escape(str(url))


def check(data):
    """Problems that would make the grades wrong. Better to stop than to publish them."""
    out = [f"'{k}' is missing" for k in ("business", "site", "pages", "customers") if not data.get(k)]
    for i, c in enumerate(data.get("customers") or [], 1):
        c.setdefault("name", f"Customer {i}")
        c.setdefault("who", "")
        if not c.get("questions"):
            out.append(f"{c['name']}: no questions")
        for q in c.get("questions") or []:
            if not q.get("parts") or not q.get("ask"):
                out.append(f"{c['name']}: a question has no wording or no parts")
            for p in q.get("parts") or []:
                if not p.get("part") or p.get("status") not in LABEL:
                    out.append(f"{c['name']}: a part has no wording, or an unknown status {p.get('status')!r}")
                elif p["status"] != "missing" and not (p.get("page") and (p.get("quote") or p.get("says"))):
                    out.append(f"{c['name']}: '{p['part']}' is marked {p['status']} without a page and proof")
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    problems = check(data)
    if problems:
        sys.exit("Fix these first:\n" + "\n".join(problems))
    name = re.sub(r"[^a-z0-9.-]+", "-", re.sub(r"^https?://(www\.)?", "", data["site"].lower())).strip("-.")
    target = Path(sys.argv[2] if len(sys.argv) > 2 else f"mystery-shop-{name}.html")
    e = lambda s: escape(str(s or ""), True)  # noqa: E731
    cards, marks, lines = "", [], []
    for c in data["customers"]:
        mine, body = [], ""
        for q in c["questions"]:
            g = grade([p["status"] for p in q["parts"]])
            mine.append(g)
            body += (f'<div class="q"><p><b>{e(q["ask"])}</b> <span class="{tone(g)}">{g} of 5. {GRADE[g]}.</span></p>')
            for p in q["parts"]:
                good = "good" if p["status"] in ("found", "tool") else "mid" if p["status"] in ("ask", "conflict") else "bad"
                proof = f'<blockquote>{"“" + e(p["quote"]) + "”<br>" if p.get("quote") else ""}{link(p["page"])}{"<br>" + link(p["page2"]) if p.get("page2") else ""}</blockquote>' \
                    if p.get("page") and p["status"] != "missing" else ""
                body += (f'<div class="part"><p>{e(p["part"])}<br><span class="{good}">{LABEL[p["status"]]}{" (not tried)" if p.get("tried") is False else ""}.</span> '
                         f'{e(p.get("says"))}</p>{proof}</div>')
            body += "</div>"
        avg = sum(mine) / len(mine)
        marks += mine
        lines.append(f"{c['name']} ({c['who']}): {mine} average {avg:g}")
        cards += (f'<details><summary>{e(c["name"])}, {e(c["who"])} <b class="{tone(avg)}">{avg:g} of 5</b></summary>'
                  f'<p class="soft">“{e(c.get("goal"))}”</p>{body}</details>')
    score = round(sum(marks) / len(marks) * 20)
    parts = [p for c in data["customers"] for q in c["questions"] for p in q["parts"]]
    got = sum(p["status"] in ("found", "tool") for p in parts)
    untried = sum(p["status"] == "tool" and p.get("tried") is False for p in parts)
    again = "".join(f'<li>{e(c["name"])}{", " + e(c["who"]) if c["who"] else ""}<ul>' + "".join(
        f'<li>{e(q["ask"])} <span class="soft">({e(" / ".join(p["part"] for p in q["parts"]))})</span></li>'
        for q in c["questions"]) + "</ul></li>" for c in data["customers"])
    fixes = "".join(f'<li><b>{e(f.get("title"))}</b><br>{e(f.get("why"))}</li>' for f in data.get("fixes", []))
    unread = data.get("unread") or []
    target.write_text(f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(data["business"])} mystery shop</title>
<style>{CSS}</style></head><body><main><p class="soft">Mystery shop of {e(data["site"])}, {date.today():%B} {date.today().day}, {date.today().year}</p>
<h1>The website scored {score} out of 100 with customers</h1>
<p>{len(data["customers"])} simulated customers asked two questions each. The site answered {got} of the
{len(parts)} facts they needed.{f" {untried} of those rest on a tool on the site that was not tried." if untried else ""}</p>
<h2>What to fix first</h2><ol>{fixes or "<li>Nothing stood out.</li>"}</ol>
<h2>What each customer found</h2><p class="soft">Open a customer to see the questions, answers and proof.</p>{cards}
<h2>How this was done</h2><p>These customers are simulated, not real visitors, and this does not measure lost sales.
Each question is graded by a fixed rule and the score is the average. New customers ask new questions, so treat a
change of about 10 points as noise unless the same questions were used.</p>
<table>{"".join(f"<tr><td><b>{g}</b></td><td>{t}</td></tr>" for g, t in GRADE.items())}</table>
<details><summary>Pages read ({len(data["pages"])})</summary><ul>{"".join(f"<li>{link(u)}</li>" for u in data["pages"])}</ul></details>
<details><summary>Ask these again after a change</summary><ol>{again}</ol></details>
{"<p>Could not be read: " + ", ".join(map(link, unread)) + "</p>" if unread else ""}
<p class="soft">Prepared with Stoin Website Advisor, free from <a href="https://stoin.ai/?utm_source=website-advisor&amp;utm_campaign=mystery-shopper">stoin.ai</a></p>
</main></body></html>""", encoding="utf-8")
    print(f"Score {score} of 100. {got} of {len(parts)} facts found.")
    print("\n".join(lines))
    print(f"Report: {target.resolve()}")


if __name__ == "__main__":
    main()
