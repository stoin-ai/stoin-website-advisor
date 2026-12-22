---
name: ai-visibility
description: Checks what AI assistants such as ChatGPT and Claude can learn about a business from its website and from search, what they get wrong or can't find, and what to change. Use when someone asks what AI knows or says about their business, how to show up in AI answers or get recommended by ChatGPT, about AI SEO or GEO, or whether AI assistants can read their website.
---

# AI Visibility

Show an owner what an AI assistant can and can't tell a customer about their business. Read `references/ground-rules.md` first and follow it throughout.

You need the website address. If the business type or town isn't clear, take it from the home page.

## 1. Before looking anything up
Write down what you already know about this business from memory, in two or three sentences, or "nothing". Most small businesses are "nothing"; that is normal, so say so. Don't guess from the name.

## 2. Search the way a customer would
If you can search the web, run about four searches and note whether the business appears and which source is quoted:
- its name and town
- two searches for what it sells in its area, without its name
- one real question a customer would ask about it

Open the two or three outside sources that come up most, such as a directory, review site or news story, and note where they disagree with the business's own site.

This shows one assistant on one day. Never call it a ranking or a share of AI answers, and never claim to know what other assistants say.

## 3. Check that machines can read the site
Open `/robots.txt` and `/sitemap.xml` with your page tool; they are plain text. Mark what you can't see "not checked".
Report the search bots by name, and don't mix them up with the training bots.

- **Allowed in?** Look in robots.txt. Blocking `OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot` or `Googlebot` affects showing up in search-backed answers. `GPTBot`, `ClaudeBot` and `Google-Extended` are mainly about training; blocking them is a fair choice, not a mistake.
- **Readable without scripts?** If the plain page is nearly empty, many crawlers see nothing. This is often the biggest problem.
- **Structured data?** Look for JSON-LD that states the business type, name, address, phone and hours. Check that its values match the page. It helps machines read facts reliably. It doesn't guarantee being mentioned.
- **Sitemap?** Present and working.

Also open `/llms.txt` and say whether there is one. Don't list a missing one as a problem: there is little evidence that assistants use it. For security, an MCP server and the rest of the technical side, use the site-checkup skill.

## 4. Check the facts
Read the site, including the pages for booking, rooms or services, and terms. A page tool that summarizes will leave things out, so ask it for these nine by name on every page: what it sells, who it's for, area served, prices or starting prices, hours, phone or contact, address, key policies (cancelling, returns, guarantee), who runs it or its credentials.

For each: **clear** (stated once, plainly), **unclear** (vague, buried in a picture, or different on two pages), or **missing**. Skip any that make no sense for the business. 

## 5. Report
1. One sentence: what an assistant can reliably tell a customer today, and the biggest gap.
2. **Who AI is listening to**: the sources that came up when you searched, which competitors were named instead and what those sources say about them, whether the business's own site was one of them, and where they disagree with it, with both links.
3. **What AI would say about you now**: a short answer to "Tell me about [business]", using only what you found, followed by what it had to leave out.
4. A table of the nine facts with status and where each was found.
5. Machine-reading results in a few lines, including anything not checked.
6. Up to 5 fixes, most useful first. Say which are quick text changes and which need a web person.

Don't make up an overall score. Offer one next step: writing the missing text and structured data (the website-fixes skill).
