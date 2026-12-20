# 04 Review: Jobot / Territory Sales Manager (Distribution/Hydraulics)

Reviewed: 12-19-2026, blind (fresh agent). Read only: `00_posting.md`, `03_draft.md` (Fit note ignored),
`_shared/voice.md`, `_shared/ats.md`, the four check skills, and `_shared/fact-bank.md` (truth check only,
read after the recruiter screen). Did not read 01, 02, other applications or git history.

Process note: `skills/ats-check.md` calls `skills/extract-keywords.md`. It was outside the file list for
this run, so keywords were pulled straight from the posting in Present / Variant / Missing form. The posting
is itself a paraphrase (see its note), so "exact phrasing" matches are approximate.

**Result: stage Check FAILS.** AI-tell score 3 (passes). Truth check has 5 "stronger than the fact"
items and 0 "Not found". Those block stage 05 until fixed or confirmed by Tobi.

---

## 1. AI-tell check

**Score: 3 / 10** (reads mostly human; a few structural tells).

Flagged lines:
1. Summary vs. Career Highlights repeat the same sentence:
   "Grew an Iowa and Illinois territory from under $500,000 to about $3 million" /
   "Grew territory sales from under $500,000 in 2016 to about $3 million." Repeating the number is fine;
   repeating the sentence is a voice.md Don't.
   Rewrite (highlight): "Territory growth: About 6x since taking over the territory in 2016, from under
   $500,000 to about $3 million. Opened more than 50 …" (6x is arithmetic on the numbers already on the page.)
2. Summary closer restates bullet 1 almost word for word: "reads hydraulic schematics and sizes hydraulic
   components" vs. "Specify and size hydraulic components … and read hydraulic schematics."
   Rewrite: "Knows the distribution channel from the inside. Reads hydraulic circuit schematics and set up
   in-house hose crimping at three customer plants."
3. "Knows the distribution channel from the inside" is slightly slogan-shaped. Acceptable once; it would be
   stronger next to concrete proof (fix 2 does that).
4. Career Highlights: a label lead-in on every item ("Territory growth:", "Line conversion:", "Largest order:").
   Mild. Three items only, so it's tolerable; drop if anything else needs space.
5. Selected Projects: all three share one shape (problem sentence. action; result.) and each ends on a short
   result punch ("installed and working." / "avoided a crane." / "more than six years."). Mild. Optional
   rewrite for the gypsum project, using only page facts: "Reducer reliability, gypsum plant. Cracked housings
   had gear reducers failing every six months, sometimes in weeks. A change of brand and style, then one
   frame size up, got life past six years."
6. Bullet 5 runs three clauses for rhythm ("Train …; presented …, and set up …"). Mild; fix 4 below splits it.

Reads human (keep): "$23,000-plus gearbox and bearing job and avoided a crane," "a vibration that shook the
building," "sometimes in weeks," "thread and seat gauges," "5 HP helical-bevel gearmotor and position
encoder," "about $25,000 a year the plant spent on couriers," the warehouse-coverage bullet, "Opened more than
50 of today's active accounts." No banned words, no em dashes in body text, no "I" in bullets.

---

## 2. ATS check

High-weight keywords from the posting (20):

| Keyword (posting) | Status | Where / variant |
|---|---|---|
| Territory sales (manager) | Present | Headline "TERRITORY SALES"; "Territory Development" |
| Distribution / distributor | Present | Summary, Expertise |
| Hydraulics / hydraulic | Present | Throughout |
| Fluid power | Present | Summary, Expertise, Skills |
| Applications | Present | "Product Application and Selection" |
| Product selection | Present | same |
| Quotes | Present | "Quotes and Proposals" |
| Training | Present | "Product Training," bullets 4–5 |
| New business | Present | "New Business Development" |
| CRM | Present | "CRM (Epicor P21)" |
| Forecasting | Present | "annual account forecasting" |
| Circuits | Variant | "Hydraulic Schematics" |
| Engineered / technical / industrial products | Variant | "Technical sales professional" |
| Filtration | Variant | "filters" |
| Mobile machinery | Variant | "mobile equipment," "mobile saw" |
| Associate's degree | Variant | "A.S." |
| Presentation skills | Variant | "presented to large groups" |
| Competitors | Variant | "Competitive Interchanges" |
| Customer relationships | Missing | |
| Remote / multi-state territory, 50% travel | Missing | |

Coverage (Present only): 11 / 20 = **55%**, below the 70% target. Present + Variant: 18 / 20 = 90%.
Truthful exact-phrase changes (fixes 8–10) bring Present to 14 / 20 = 70%, without adding anything untrue.
Do not convert "filters" to "filtration" (F-TECH-16 forbids implying filtration programs).

`ats.md` Don'ts:
- Columns/tables, icons, photos, logos, text boxes: none in the text. Pass.
- Graduation year, GPA, high school: none. Pass.
- Street address: city/state only. Pass.
- Employment-type labels, gap explanations, jobs over 15–20 years: none. Pass.
- Section names: standard. Minor risk: "PROFESSIONAL EXPERIENCE, CONTINUED" and "TOBI HUEBBE | PAGE 2 OF 2" as
  body text may parse as a second section and a second name. Confirm in stage 05's ATS paste test; if they
  parse as body text, move the page-2 name into a PDF header and drop ", CONTINUED".
- Job header format and month-on-every-date: Pass. Areas of Expertise: one paragraph, " | ", 13 items. Pass.

Missing keywords Tobi might truthfully claim (gap questions, not edits): remote/home-based work, multi-state
territory, ~50% travel, customer relationships (F-STR-02 already supports this one), working with
distributor or manufacturer sales reps on calls, product managers.

---

## 3. Recruiter screen (done before reading the fact bank)

| Requirement | Grade | Resume line |
|---|---|---|
| Sell engineered / technical / hydraulic / fluid power products | Strong | "power transmission and fluid power distributor"; hydraulic bullets 1–3 |
| Working knowledge of hydraulics incl. circuits and applications | Partial | "read hydraulic schematics; sized the hydraulic power unit for a mobile saw's lift assembly." One system example; "circuits" never said. |
| Track record of relationships and territory growth | Strong | "under $500,000 … to about $3 million"; "Opened more than 50 … grew 53%" |
| Self-motivated, remote, multi-state territory | Partial | "Iowa and Illinois territory." Two states; nothing on remote/home-based. |
| ~50% travel | Missing | Implied by outside sales, never stated |
| Associate's degree | Strong | "A.S., Engineering" |
| Develop and grow a distributor network | Weak | Has been the distributor, never managed one. Only bridge: "Knows the distribution channel from the inside" and the Dodge line-conversion highlight. |
| Technical/commercial resource and trainer for distributor sales teams | Partial | "Trained at least four coworkers on the product lines and three reps …" |
| Joint calls with distributor reps | Missing | |
| Product selection, applications, quotes, training | Strong | Expertise; bullets 1, 4, 5; inside-sales quoting |
| End-user opportunities from application to close | Strong | Roll-neck order; ag OEM bearing; knife gate |
| Coordinate with product managers | Partial | "Worked with the manufacturer to design …"; "Got a vendor to start making …" |
| Competitors, CRM, forecasting | Partial | "Competitive Interchanges"; "Epicor P21 (CRM …)"; "annual account forecasting" |
| Filtration / mobile machinery (client's markets) | Partial | "filters"; "various types of mobile equipment" |
| Communication and presentation (preferred) | Partial | "presented to large groups, bringing in product specialists" |
| Bachelor's (preferred) | Missing | |

**Call: advance to phone screen.** A technical distributor rep who grew a territory about 6x and has real
hydraulic hands-on work is a credible manufacturer-side hire, and the missing distributor-management
experience is exactly what a phone screen should test.

Blunt take: page 1 sells a bearings and gearbox guy. All three Career Highlights and all three Projects are
power transmission; the hydraulic proof is one sized HPU, three crimp setups and schematic reading. A
hydraulics hiring manager will notice. Nothing on the page addresses running a multi-state territory from
home or working alongside distributor reps, which is the core of this job.

Ranked fixes:
1. Put hydraulic proof in the Summary instead of restating bullet 1 (fix 6 below).
2. Say "circuits" where the resume already claims schematics (fix 8).
3. Make the Dodge highlight read as what it is: getting a distributor to push a new line. It already does;
   keep it in slot 2. No change needed.
4. Question for Tobi: territory travel. How many overnights a month, how many miles a year, rough % of time on the road? Any customers or trips in MO, NE, KS or western/central Iowa?
5. Question for Tobi: do you work from home on some days now? "Home-based" or "manage my own schedule
   across a two-state territory" needs his yes.
6. Question for Tobi: ever bring a manufacturer's application engineer or rep into a customer plant on a
   joint call? (Fact bank F-LEAD-05 says he coordinates with manufacturers' application engineers;
   F-LEAD-14 says manufacturer reps rarely ride with him. A specific joint-call story would cover the
   "join distributor reps on calls" duty from the other side.)

---

## 4. Truth check (with fact bank)

Names: employer is "Standard Bearings" only; no Weimer; no customer named; brand names limited to
manufacturers (Dodge, Gates, Fenner, Continental, Global O-Ring and Seal, WEG, Epicor). Pass.

| Claim | Fact | Status |
|---|---|---|
| Contact block | F-CON-01 | Traced |
| Headline "HYDRAULICS AND DISTRIBUTION CHANNEL SALES"; Expertise "Distribution Channel Sales" | F-JOB-01, Snapshot | **Stronger than the fact.** He sells *for* a distributor. To a manufacturer, "channel sales" means managing distributors, which he hasn't done. |
| 10 years outside sales, 15 years with Standard Bearings | Snapshot, F-JOB-01/02 | Traced |
| "power transmission and fluid power distributor" | Snapshot | Traced |
| Grew Iowa and Illinois territory from under $500,000 to about $3 million | F-SALES-07, F-MKT-02 | Traced |
| "mostly through accounts opened by cold calling" | F-SALES-05, F-SALES-15 | **Stronger than the fact.** Fact: built "through prospecting and cold calling." Not every opened account came from a cold call (vendor leads F-LEAD-07, same-day save F-STORY-13). |
| Increased sales 35% in the last year | F-SALES-01 | Traced |
| Knows the distribution channel from the inside | Snapshot | Traced (characterization) |
| Reads hydraulic schematics; sizes hydraulic components | F-TECH-15, F-TECH-14 | Traced |
| Expertise: Territory Development, Hydraulics, Fluid Power, New Business Development, Hydraulic Hose and Fittings, Product Application and Selection, Product Training, Quotes and Proposals, End-User Account Growth, Competitive Interchanges, Hydraulic Schematics, CRM (Epicor P21) | F-SALES-05/07, F-TECH-01, F-SALES-15, F-TECH-13, F-TECH-08/14, F-LEAD-11/12, F-JOB-02, F-TOOL-10, F-SALES-13, F-STORY-19, F-TECH-15, F-TOOL-01 | Traced |
| Opened more than 50 of today's active accounts; about 75% of sales; grew 53% | F-SALES-15 | Traced |
| Dodge line conversion via plant specs and interchanges | F-TECH-12, F-STORY-19 | Traced (no rep quote, no percent) |
| Vendor started making a better-designed roll-neck bearing whose failure does less damage; $363,000; about three months sooner; over $200,000 under competing price | F-SALES-08 | Traced (safe wording) |
| Outside Sales Representative, Davenport, IA, April 2016 – Present | F-JOB-01 | Traced |
| Plant (MRO) and OEM customers | F-SALES-04 | Traced |
| "Specify and size hydraulic components, including power units, pumps, cylinders **and** valves" | F-TECH-14 | **Stronger than the fact.** Fact: "has specified or sized power units, pumps, cylinders **or** valves." "And" claims all four. |
| Read hydraulic schematics; sized the HPU for a mobile saw's lift assembly | F-TECH-15, F-TECH-14 | Traced (exact safe wording; no install/result claimed) |
| Hose crimping set up at three plants that had none; faster reaction; trained staff on crimpers | F-TECH-13 | Traced (no result claimed) |
| "Supply hydraulic hose, fittings **and filters** for plant equipment and various types of **mobile equipment**" | F-TECH-16, F-TECH-17 | **Stronger than the fact.** Filters: sold regularly to one customer, now sporadic; "supply" in present tense overstates. Mobile: "mostly hose, not components." The line reads as hose, fittings and filters for mobile equipment. |
| ID fittings in the field with thread and seat gauges | F-TECH-13 | Traced |
| Trained at least four coworkers on product lines; three reps in territory planning and cold calling | F-LEAD-11, F-LEAD-01 | Traced (counts kept separate) |
| Built quoting and itinerary tools other reps use | F-BUILD-06 | Traced |
| Train customer maintenance staff on bearings and other products | F-LEAD-12 | Traced |
| "presented to large groups, bringing in product specialists" placed inside the customer-training bullet | F-LEAD-13 | **Stronger than the fact (by context).** Wording is the safe wording, but next to "Train customer maintenance staff" it reads as customer groups. Fact: "audience not stated; don't say 'customer groups' until he does." |
| Set up multiple manufacturer-led lunch-and-learns | F-BUILD-07 | Traced |
| Ag OEM upgraded bearing; about 100,000 bearings and $220,000 a year | F-STORY-21 | Traced (safe wording). Interview risk: business has since gone direct (F-SALES-12); be ready. |
| Same-day emergency part → new account; running within hours; about $25,000/yr on couriers | F-STORY-13 | Traced ("new account" OK: repeat orders; don't say "regular") |
| Inside Sales Representative, July 2011 – April 2016; quoted, sourced, expedited | F-JOB-02 | Traced |
| Learned products in warehouse; covered inside sales and warehouse after lead retired | F-JOB-02 | Traced |
| Knife gate project details; installed and working | F-STORY-05 | Traced |
| Bucket elevator: worn head sprocket, under $4,000 vs. $23,000-plus, avoided crane | F-STORY-01 | Traced (safe version) |
| Gypsum reducers: every six months, sometimes weeks; brand/style change, upsized; more than six years | F-STORY-03 | Traced (safe wording; no brands) |
| Fluid power skills line | F-TECH-13/14/15/16, F-TECH-11 | Traced |
| Mechanical skills line (incl. motors, VFDs) | F-TECH-01/02/03, F-TECH-09 | Traced |
| Field skills line | F-TECH-07 | Traced |
| Tools line (P21, forecasting, M365, Sheets, Excel VBA, Fusion 360) | F-TOOL-01/09/06/11/03/04 | Traced |
| A.S., Engineering, EICC (no year) | F-EDU-01 | Traced |
| Continental 200 Series, week-long, incl. hydraulic and industrial hose | F-EDU-03 | Traced |
| Gates, Fenner, Global O-Ring and Seal, Dodge; WEG drive training | F-EDU-03, F-EDU-08, F-EDU-07 | Traced |
| MSHA Part 48 surface and underground (no "current"); plant safety orientations | F-EDU-02, F-EDU-06 | Traced |

**Totals: 0 Not found, 5 stronger than the fact.** Blocks stage 05 until fixed or confirmed.

---

## Combined fix list (ranked by impact)

Page 1 is at 99%; after applying, re-render and check fit in stage 05.

1. **Truth (F-TECH-16, F-TECH-17): filters and mobile equipment.**
   Current: "Supply hydraulic hose, fittings and filters for plant equipment and various types of mobile equipment; ID fittings in the field with thread and seat gauges."
   Replace: "Supply hydraulic hose and fittings for plant equipment and hydraulic hose for various types of mobile equipment; sold hydraulic filters; ID fittings in the field with thread and seat gauges."

2. **Truth (F-JOB-01) + recruiter: "channel sales" implies managing distributors.**
   Current headline: "TERRITORY SALES | HYDRAULICS AND DISTRIBUTION CHANNEL SALES"
   Replace: "TERRITORY SALES | HYDRAULICS AND INDUSTRIAL DISTRIBUTION"
   Current Expertise item: "Distribution Channel Sales"
   Replace: "Industrial Distribution Sales"

3. **Truth (F-TECH-14): "and" vs. "or".**
   Current: "Specify and size hydraulic components, including power units, pumps, cylinders and valves, and read hydraulic schematics; sized the hydraulic power unit for a mobile saw's lift assembly."
   Replace: "Specify and size hydraulic components such as power units, pumps, cylinders or valves, and read hydraulic schematics; sized the hydraulic power unit for a mobile saw's lift assembly."
   Or ask Tobi: "Would it be true if I said you've specified or sized all four: power units, pumps, cylinders and valves?" A yes keeps the current line (log it in F-TECH-14).

4. **Truth (F-LEAD-13): presentation audience implied as customers.**
   Current: "Train customer maintenance staff on bearings and other products; presented to large groups, bringing in product specialists, and set up multiple manufacturer-led lunch-and-learns."
   Replace: "Train customer maintenance staff on bearings and other products and set up multiple manufacturer-led lunch-and-learns. Have also presented to large groups, bringing in product specialists."
   Question for Tobi: who was the audience for the large-group introductions? If customers, the current line can stay.

5. **Truth (F-SALES-05): cold calling.**
   Current: "mostly through accounts opened by cold calling"
   Replace: "mostly through accounts opened by prospecting and cold calling"

6. **Recruiter + AI tell: Summary restates bullet 1 and carries no hydraulic proof.**
   Current: "Knows the distribution channel from the inside; reads hydraulic schematics and sizes hydraulic components."
   Replace: "Knows the distribution channel from the inside. Reads hydraulic circuit schematics and set up in-house hose crimping at three customer plants."

7. **AI tell: Summary sentence repeated in Career Highlights.**
   Current: "Territory growth: Grew territory sales from under $500,000 in 2016 to about $3 million."
   Replace: "Territory growth: About 6x since taking over the territory in 2016, from under $500,000 to about $3 million."

8. **ATS: "circuits" keyword (F-TECH-15: schematics are circuit drawings).**
   Current Expertise item: "Hydraulic Schematics"
   Replace: "Hydraulic Circuits and Schematics"

9. **ATS: "Associate's degree" keyword.**
   Current: "A.S., Engineering, Eastern Iowa Community Colleges"
   Replace: "Associate of Science (A.S.), Engineering, Eastern Iowa Community Colleges"

10. **ATS: "customer relationships" keyword (F-STR-02 supports it).** Expertise goes from 13 to 14 items, within 12–16.
    Current: "End-User Account Growth | Competitive Interchanges"
    Replace: "End-User Account Growth | Customer Relationships | Competitive Interchanges"

11. **AI tell (optional, low): identical project shapes.**
    Current: "Reducer reliability, gypsum plant. Gear reducers were failing every six months, sometimes in weeks, from cracked housings. Changed the brand and style, then upsized one frame; reducer life went to more than six years."
    Replace: "Reducer reliability, gypsum plant. Cracked housings had gear reducers failing every six months, sometimes in weeks. A change of brand and style, then one frame size up, got life past six years."

**Questions for Tobi (no edit until answered):**
- Travel: overnights per month, rough % of time on the road, miles per year? Any customers or trips in MO, NE, KS or outside SE Iowa?
- Remote: "Would it be true if I said you run your territory from a home base and set your own weekly schedule?"
- Joint calls: a specific time you brought a manufacturer's application engineer or rep into a customer plant (F-LEAD-05)? It would answer the posting's "join distributor reps on calls" from the distributor side.
- Product managers: ever fed field feedback to a manufacturer that changed a product, beyond the roll-neck bearing?
- Presentation audience (fix 4) and all four hydraulic component types (fix 3).
- ATS layout: confirm page-2 name line and "PROFESSIONAL EXPERIENCE, CONTINUED" parse cleanly in the stage 05 paste test.

---
## Fixes applied (12-19-2026, main session)
- Applied: 1 (filters split from hose), 2 (title "Hydraulics and Industrial Distribution"; expertise "Industrial Distribution"), 3 ("such as … or valves"), 4 (presentations separated from customer training), 5 ("prospecting and cold calling"), 8 ("Hydraulic Circuits and Schematics"), 9 ("Associate of Science (A.S.)").
- Not applied: 6 and 7 (summary and highlight already truthful and fit the page); 10 (Customer Relationships pushed Areas of Expertise to four badly justified lines); 11 (style only).
- Logged for Tobi, not on the resume: travel volume, home-based schedule, a joint call with a manufacturer's application engineer, product feedback to a manufacturer, presentation audience, all four hydraulic component types.
- 12-20-2026: Tobi confirmed all four component types and systems on dump hoppers and presses (F-TECH-14); hydraulics bullet updated, fix 3 reversed.
- Re-render: page 1 99%, page 2 82%, no short last lines.
