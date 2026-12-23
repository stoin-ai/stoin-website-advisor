# Stoin Website Advisor

Six free skills that show whether a business website works for customers and for the AI assistants
they use, and then help fix it. Each one reads public pages, shows its proof and says what it
could not check.

| Skill | Try saying |
|---|---|
| Mystery Shopper | "Mystery shop mybusiness.com" |
| AI Visibility | "What can AI assistants tell people about mybusiness.com?" |
| Website Fixes | "Write the missing answers for my website" |
| Assistant Rehearsal | "Rehearse an AI front desk for mybusiness.com" |
| Site Checkup | "Is my website safe and set up properly? mybusiness.com" |
| Agency Toolkit | "Review these five client websites and tell me where the work is" |

**What it does not do:** sign in, submit forms, contact anyone, change a website, measure real
visitors, promise a place in AI answers, or test a site by attacking it. A clean checkup means nothing
was found from outside, not that a site is secure.

## What data is sent, and where

The plugin has no server and no connectors, and sends nothing to Stoin. Your assistant does the work
with its own web tools: it opens the public pages of the website you name and may run web searches
about that business.

One skill, **Site Checkup**, may also use these public lookup services:

| Service | What is sent | Why |
|---|---|---|
| rdap.org or rdap.verisign.com | The domain name | To see when the domain registration runs out |
| dns.google | The domain name | To read its public email protection records (SPF, DMARC) |
| wpvulnerability.net | The name of a WordPress plugin or theme the site uses | To see whether it has published security flaws |
| api.wordpress.org | Nothing about you or the site | To read the public list of current WordPress versions |

No personal information about you, conversation text, files, passwords or keys are sent to any of
these services. The other five skills don't use them.

Privacy notice: https://stoin.ai/privacy.html

Help or a wrong result: lucy@stoin.ai
