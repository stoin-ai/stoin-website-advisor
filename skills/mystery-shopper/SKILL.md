---
name: mystery-shopper
description: Finds out what is wrong with a business website from a customer's side. Sends 10 simulated customers to it and reports which questions it answers, with proof, a score out of 100 and what to fix first. Use whenever someone gives their website and asks what's wrong with it, for an audit, review or feedback, why it brings few customers, or why people leave or keep calling with questions.
---

# Mystery Shopper

Find out whether real customers could get what they came for on a website. Read `references/ground-rules.md` first and follow it throughout.

All you need is the website address. If it was given, start.

**Keep to this order; the result is worthless otherwise:**
1. Open the home page and nothing else.
2. Write down all 10 customers and their 20 questions.
3. Only then open the other pages and look for answers.
4. If you can save files, make the report page. It is what the owner keeps and passes on; a chat reply alone is half the job.

## 1. Learn what kind of business it is
Open the home page only. Note what it sells (up to 8 things, most important first), who pays, and the area. Don't open other pages yet, and don't have a helper or subagent read them.

## 2. Write the customers before reading further
Questions written after reading a site drift toward what it already says, and every site looks good. So write all 10 now, and don't change them later.

Give the first thing it sells three customers, the second two, and the others one each until you have 10; go round again if you run out. Each customer asks two questions, on these topics:

| # | Question 1 | Question 2 |
|---|---|---|
| 1 | the usual price | what is included, what costs extra |
| 2 | whether it suits their situation | what most often goes wrong, and what happens then |
| 3 | the choices on offer | the usual price |
| 4 | how long it takes or how soon | cancelling, changing, refunds |
| 5 | rules and requirements | the full cost with extras |
| 6 | what happens on the day | who does the work, and their experience |
| 7 | hours, place or area covered | what is included, what costs extra |
| 8 | whether it suits their situation | why this business: guarantee, experience, track record |
| 9 | the choices on offer | deposits and ways to pay |
| 10 | how to start, or how far ahead to book | limits: size, number, age, distance |

If a topic would give a question nobody would ask about that thing, swap in the nearest one a real caller would raise. Split each question into 2 or 3 parts, each one fact that a single sentence could settle. The first is the main one.

Good questions:
- Have the same answer next week and for the next caller. Never ask what is free or in stock on some date.
- Want specifics: a price, a number, a limit, a yes or no. Not "what factors affect the price".
- Are what a real person would say on the phone before paying.
- Don't need an inspection or a personal quote. Ask for the usual or starting price instead.

## 3. Go shopping
Now read the site. Give every part one status:

- **found**: the site states it. A clear "no" counts. If you'd write "the site doesn't say, but...", it is not found.
- **tool**: a tool anyone can use without committing, such as a price calculator or date search, gives exactly this answer, and the page says so plainly. If you didn't see it answer, set `tried` to false.
- **ask**: the site tells them to call or ask about this very thing. A general contact page doesn't count.
- **conflict**: the site gives two different answers. Show both, with both pages. A customer can't rely on either, so it is not "got".
- **unread**: the page that should hold it would not open after two tries, or wasn't opened.
- **missing**: anything else, including a page that mentions the topic but not the fact.

Then check your own work: reopen the pages behind each "found" and confirm the words are there, and for each "missing" main part open the page about that very thing (the item, tour, event or booking page, or the business's other site).

## 4. Grade
The grade is a rule, never an opinion. "Got" means found or tool.

| Grade | When |
|---|---|
| 5 | every part got |
| 4 | the main part and at least half the others |
| 3 | the main part, but fewer than half the others |
| 2 | only side parts, not the main one |
| 1 | nothing got, but at least one "ask" or "conflict" |
| 0 | nothing |

Score = the average grade × 20, rounded. Leave out questions whose main part is unread, and say how many. If that is over a quarter, give no score. Always finish the report with what you have.

Work the grades out by the table, one question at a time, and show the sum. **If you can save files, also make the report page:** one HTML file called `mystery-shop-<site>.html` in the folder they are working in, with everything inside it and nothing loaded from elsewhere. Put in it the score and date, the fixes, every customer with each question, its status, the exact words found and a link to the page, how the grades work, the pages read and unread, and the question list. Say on the page that the customers are simulated.

## 5. Report
In the chat, keep it short:
1. The score, and one sentence on what it means.
2. The 10 customers in a table: who they are, what they wanted, the grade for each question, and what stopped them.
3. Up to 5 fixes, most useful first. Each is one specific thing to add to the site, and who it helps. Don't invent the missing facts.
4. The pages you read, and anything you couldn't.
5. **The question list**: all 20 questions with their parts, so the same ones can be asked again. Leave this out only if it is in the report page.

A change of about 10 points can be noise. To measure an improvement, ask exactly this question list again.

Offer a next step: writing the missing answers (the website-fixes skill), or hearing how an AI front desk would answer these same customers (the assistant-rehearsal skill).
