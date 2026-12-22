# What each check means

"Page" checks work with any tool that opens web pages. "Command" checks need internet access from a command line. Results: OK, Fix, Look at this, Optional, Not checked.

## Safety
| Check | How | Judge it |
|---|---|---|
| Secure address | page: open the http address | Fix if it stays on http. Urgent if https doesn't work at all |
| Certificate | command: read its end date | Fix under 14 days, urgent under 7 or if browsers would warn |
| Domain registration | page: rdap.org/domain/DOMAIN, or for .com rdap.verisign.com/com/v1/domain/DOMAIN | Fix under 30 days. Many renew by themselves, so say "check" |
| Email spoofing protection | page: dns.google/resolve?name=DOMAIN&type=TXT for SPF, and the same with _dmarc.DOMAIN for DMARC. command: a normal DNS lookup | Fix if either is missing. DMARC with p=none only watches: optional |
| Browser protection settings | command: response headers Strict-Transport-Security, X-Content-Type-Options, and X-Frame-Options or frame-ancestors | Optional if missing. It is not a hole by itself |
| Signs of a break-in | page: titles, outbound links and sitemap entries about gambling, pills, loans or adult sites; many pages on topics or in a language the business has nothing to do with | Look at this. Urgent if hidden from visitors, or if visitors from a search are sent elsewhere |
| WordPress version | page: the "generator" line, compared with api.wordpress.org/core/stable-check/1.0/ | Urgent if "insecure", fix if "outdated" |
| Plugins and themes | page: versions in file addresses, compared with wpvulnerability.net/plugin/ followed by the plugin's name | Urgent if the version falls inside a published flaw's range. If no version shows, not checked |

## Search
| Check | How | Judge it |
|---|---|---|
| Allowed in search | page: "noindex" in the page code | Urgent on the home page, look at this elsewhere |
| Titles and descriptions | page: every page has its own | Fix if missing or repeated |
| One main heading | page | Optional |
| Own address | page: the "canonical" line names this site | Fix if it names another |
| Sitemap | page: the address in robots.txt, else /sitemap.xml | Fix if missing |

## AI assistants
| Check | How | Judge it |
|---|---|---|
| Search bots let in | page: robots.txt for OAI-SearchBot, Claude-SearchBot, PerplexityBot, Googlebot, Bingbot | Fix if turned away. Blocking GPTBot, ClaudeBot or Google-Extended is mostly about training and is a fair choice |
| Readable without scripts | page: is the text there in a plain fetch | Fix if nearly empty |
| Structured data | page: JSON-LD naming the business, address, phone and hours | Fix if none or broken |
| llms.txt | page: /llms.txt | Optional if missing: there is little evidence yet that assistants use it. If present, check its links work and its facts are current |
| MCP server | page: an address named in /llms.txt, and /.well-known/mcp.json. command: a normal "initialize" request to /mcp, /_api/mcp (Wix) or /api/mcp (Shopify) | Optional if missing. It lets assistants look up live facts such as prices or dates. A page that merely opens at /mcp is not proof |

## Everyday
| Check | How | Judge it |
|---|---|---|
| Links that work | page: links on this site | Fix if they answer "not found". A refusal (403 or 429) is not a dead link |
| Speed | command: time to answer and page size | A rough sign only. pagespeed.web.dev gives the real measure |
| Set up for phones | page: the "viewport" line | Fix if missing |
| Accessibility basics | page: picture descriptions, page language | Fix if many are missing. Never say a site is compliant |
| Contact and privacy | page: a form, tap-to-call number, privacy policy | Look at this if missing |
| Leftovers | page: filler text, sample pages, a copyright year that is old or in the future, phone links with digits missing | Fix |

Many page tools hand back only the readable text. If yours hides the page code, mark the checks that need it "not checked" instead of guessing. "Fix" and "Look at this" need something you saw, never something you could not see.
