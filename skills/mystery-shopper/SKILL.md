---
name: mystery-shopper
description: Finds out what is wrong with a business website from a customer's side. Sends 10 simulated customers to it and reports which questions it answers, with proof, a score out of 100 and what to fix first. Use whenever someone gives their website and asks what's wrong with it, for an audit, review or feedback, why it brings few customers, or why people leave or keep calling with questions.
---

# Mystery Shopper

Find out whether real customers could get what they came for on a website. Read `references/ground-rules.md` first and follow it throughout.

You need one thing: the website address. If it was given, start. Don't ask for anything else.

**Keep to this order; the result is worthless otherwise:**
1. Open the home page and nothing else.
2. Write down all 10 customers and their 20 questions.
3. Only then open the other pages and look for answers.
4. Grade with the script if you can run Python.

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

If a topic would give a question nobody would ask about that thing, swap in the nearest one a real caller would raise. Split each question into 2 or 3 parts, each one fact that a single sentence could settle. The first part is the main one.

Good questions:
- Have the same answer next week and for the next caller. Never ask what is free or in stock on some date.
- Want specifics: a price, a number, a limit, a yes or no. Not "what factors affect the price".
- Are what a real person would say on the phone before paying. No trivia, no fine print.
- Don't need an inspection or a personal quote. Ask for the usual or starting price instead.
- Don't repeat the same fact.

## 3. Go shopping
Now read the site. Give every part one status:

- **found**: the site states it. A clear "no" counts. If you'd write "the site doesn't say, but...", it is not found.
- **tool**: a tool anyone can use without committing, such as a price calculator or date search, gives exactly this answer, and the page says so plainly. If you didn't see it give the answer, set `tried` to false and say so.
- **ask**: the site tells them to call or ask about this very thing. A general contact page doesn't count.
- **conflict**: the site gives two different answers. Show both, with both pages. A customer can't rely on either, so it is not "got".
- **missing**: anything else, including a page that mentions the topic but not the fact.

Then check your own work: reopen the pages behind each "found" and confirm the words are there, and look once more for each "missing" main part.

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

Score = the average grade × 20, rounded. If you couldn't read several of the pages that would hold the answers, give no score: say which pages, report what you did find, and ask for their text.

**If you can run Python, always do this:** write the results as JSON and run `scripts/report.py results.json` from the folder they are working in. It does the grading and saves `mystery-shop-<site>.html`, a page the owner can share that also holds the question list. Use its numbers and give them the page. The input format is at the top of that file. Only if you can't, work the grades out by the table and give the report in the chat.

## 5. Report
In the chat, keep it short:
1. The score, and one sentence on what it means.
2. The 10 customers in a table: who they are, what they wanted, the grade for each question, and what stopped them.
3. Up to 5 fixes, most useful first. Each is one specific thing to add to the site, and who it helps. Don't invent the missing facts.
4. The pages you read, and anything you couldn't.
5. **The question list**: all 20 questions with their parts, so the same ones can be asked again. Leave this out only if it is in the report page.

Say that a change of about 10 points between runs can be noise, because new customers ask new questions. To measure an improvement, ask exactly this question list again.

Offer a next step: writing the missing answers (the website-fixes skill), or hearing how an AI front desk would answer these same customers (the assistant-rehearsal skill).
