# 04 Review: Nordex Service Sales Manager (Req 14088)

- Reviewed: 12-21-2026, blind (fresh agent; did not read 01_intake.md, 02_match.md or chat history)
- Inputs: 00_posting.md, 03_draft.md (resume text only, Fit note stripped), _shared/voice.md, _shared/ats.md, _shared/fact-bank.md (truth check only)
- Stage Check: **FAIL.** AI-tell score is 3 (passes ≤ 4). Truth check has 5 "stronger than the fact" items, so the stage is blocked until they're fixed in 03_draft.md or Tobi confirms them.
- Process note: a `05_render/` folder (PDF, PNG) already exists for this run. Stage 04 hadn't passed yet (AGENTS.md rule 5), so re-render after the fixes and have Tobi approve the new PDF, not the old one.

---

## 1. AI-tell check

**Score: 3 / 10** (target ≤ 4). Reads mostly human: odd, specific numbers, trade words, and stories that hold together. The tells are in the summary and in the shape of the Career Highlights.

Lines that read machine-written:
- Summary, sentence 3: "Sells uptime on gearboxes, bearings, couplings and hydraulic systems, builds the pricing and proposals behind each sale, and lives in West Branch, Iowa."
  - Why: a three-part sentence used for rhythm, and the third part is a non sequitur. Adding where he lives to a skills sentence reads like a generator working through a checklist. "Sells uptime" also comes close to a slogan.
  - Rewrite (facts on the page): "Sells uptime on gearboxes, bearings, couplings and hydraulic components and builds the pricing and proposals for larger projects. Based in West Branch, Iowa."
- Career Highlights: all three open with a label and colon ("Largest order:", "Multi-phase proposal:", "New business:").
  - Why: voice.md bans "bold lead-ins on every bullet," and three identical openers look templated.
  - Rewrite: drop the labels and let each line start with its verb ("Got a vendor to start making…", "Surveyed a food plant's bottling line…", "Opened more than 50…"). Or keep the label on the first line only.
- Headline: "COMMERCIAL SALES | PRICING, PROPOSALS AND UPTIME SELLING"
  - Why: a keyword banner. "Uptime selling" isn't a phrase recruiters use, so it reads made up.
  - Rewrite: "COMMERCIAL SALES | PRICING AND PROPOSALS | POWER TRANSMISSION AND FLUID POWER" (both terms are already on the page as product families, and both are Tobi's own words).
- Experience scope line: "selling parts, programs and installed systems"
  - Why: a mild rule-of-three for rhythm. Low priority. It's literal, so it can stay.
- Minor: "Take two to three after-hours calls a month and arrange two to three same-day couriers a month" repeats "a month," which is clunky but reads human. Optional: "Take two to three after-hours calls and arrange two to three same-day couriers a month to keep customers running."

What reads human (keep):
- "Got a vendor to start making a better-designed roll-neck bearing whose failure does less damage"
- "Everyone blamed the gearbox for a vibration that shook the building."
- "a sprocket under $4,000 replaced a quoted $23,000-plus gearbox and bearing job and avoided a crane"
- "16-inch rack-and-pinion slide gate driven by a 5 HP helical-bevel gearmotor"
- "Gear reducers were failing every six months, sometimes in weeks, from cracked housings."
- "one department first, two more asked for it, and it now runs as a test in a small division"
- Bullet lengths and shapes vary. No banned words. No em dashes in body text (the dash in line 1 is the file title, not the resume). No "I." The summary doesn't repeat the highlights.

---

## 2. ATS check

### Keyword coverage (stage-04 mode of extract-keywords)

High weight (title, first paragraph, or repeated 2+ times):
1. Service Sales (Manager) — high — title, repeated 4x — **Missing.** Not claimable as written.
2. Long-term service agreements — high — first paragraph, repeated 3x — **Missing.** Not claimable (Tobi has none).
3. Contract renewals / service contract renewals — high — first paragraph, duties — **Missing.** Not claimable.
4. Wind Turbine Generator (WTG) sales — high — first paragraph, duties — **Missing.** Not claimable.
5. Order intake — high — first paragraph, duties — **Missing.** Don't relabel invoiced sales as order intake.
6. Customer relationships / relationship-building — high — first paragraph, requirements — **Missing.** Claimable (F-SALES-03, F-STR-02, F-STORY-25).
7. Negotiate / commercial negotiations / negotiation — high — repeated 4x — **Missing.** Question for Tobi (price and lead-time negotiation only; never contract terms).
8. Pricing strategies / pricing structures — high — repeated 2x — **Present** ("Pricing Strategy," "pricing" in summary and bullets).
9. Commercial proposals — high — duties — **Present** (Areas of Expertise, Highlight 2).
10. Commercial sales — high — requirements, plus "Commercial Service Sales" in the summary — **Present** (headline, summary).
11. Sales strategies — high — duties, repeated — **Variant present** ("sales strategy" in the go-to-person bullet).
12. Customer needs / customer requirements — high — repeated 2x — **Missing.** Claimable (F-TECH-08, F-STORY-09: gathered application data, surveyed and checked prints).
13. Service Operations — high — first paragraph, duties — **Missing.** Not claimable.
14. Contract (terms / compliance / management) — high — repeated 4x — **Missing.** Not claimable.
15. Wind energy / renewable energy / power generation / industrial services — high — repeated — **Missing.** "Industrial" is present only as "Industrial Distribution Sales." Power generation is a question for Tobi.

Medium weight (requirements):
16. Closing deals — **Variant present** ("Closing"). Change to the exact phrase "Closing Deals."
17. Microsoft Office Suite — **Variant present** ("Microsoft 365"). Change to "Microsoft Office Suite (Microsoft 365)."
18. Best practices / knowledge-sharing / continuous improvement of sales processes and tools — **Missing.** Claimable (F-BUILD-06, F-LEAD-11, F-LEAD-04).
19. Market trends / competitive activity — **Missing.** "Competitive Interchanges" is adjacent. Question for Tobi.
20. Tender responses — **Missing.** Not claimable.
21. International customers — **Missing.** Not claimable.
22. Framework agreements / strategic sales initiatives — **Missing.** Not claimable as agreements.
23. Technical knowledge of wind turbine components and control systems — **Missing as written.** Adjacent components are present (gearboxes, bearings, couplings, hydraulics, VFDs, encoders), but wind can't be claimed.
24. Bachelor's in Engineering or Business — **Variant** (A.S., Engineering). Don't change: no bachelor's.
25. 5+ years closing deals — **Present** (dates, "10 years in outside B2B sales").
26. Safety — low, boilerplate — **Variant present** (MSHA Part 48, plant safety orientations, safety interlocks).
27. Travel up to 30% / driving — low — **Missing.** Implied by outside territory sales; doesn't need to go on the page.

**Coverage, high weight:** 3 Present of 15 = **20%** (4 of 15 = 27% counting variants). Target is ≥ 70%, but most of the missing high-weight terms are things Tobi doesn't have (LTSAs, renewals, WTG, contracts, Service Operations). Adding the truthful ones (customer relationships, customer requirements, and negotiation and power generation if Tobi confirms) brings it to about 33–40% at best. **70% can't be reached truthfully for this posting.** That's a fit fact, not a drafting flaw.

### ats.md "Don't" list
- Column grids or tables for keywords: pass (Areas of Expertise is one pipe-separated paragraph, 14 items, within 12–16)
- Icons, glyphs, photos, logos, text boxes: pass in the text; the render wasn't inspected
- Graduation year, GPA, high school: pass
- Street address, family status, salary: pass (city and state only)
- Employment-type labels: pass
- Gap explanations: pass
- Jobs older than 15–20 years: pass (earliest July 2011)

### ats.md "Do" list
- Standard section names: pass. "PROFESSIONAL EXPERIENCE, CONTINUED" is a common variant and acceptable.
- Job header format (Title, Company, City, ST | Month YYYY – Present): pass for both roles
- Months on every date: pass
- Exact posting phrasing where truthful: partial. Fix "Closing" → "Closing Deals" and "Microsoft 365" → "Microsoft Office Suite (Microsoft 365)," and add "Customer Relationships."

### Missing keywords Tobi could truthfully claim (gap questions or fact-backed edits)
- Customer relationships: fact-backed (F-SALES-03, F-STR-02). Edit, no question needed.
- Customer requirements: fact-backed (F-TECH-08, F-STORY-09). Edit, no question needed.
- Best practices / sales tools improvement: fact-backed (F-BUILD-06, F-LEAD-11). Edit, no question needed.
- Negotiation: question (see fix list).
- Power generation / utility customers: question.
- Market and competitive insight: question.
- Service sales (repair, rebuild or install work sold, beyond parts): question.

---

## 3. Recruiter screen (posting and resume text only)

Requirement grades:
- Negotiate LTSAs and service contract renewals — **Missing.** No agreement, contract or renewal language anywhere.
- Service sales strategies, pricing structures, commercial proposals — **Partial.** Strong on pricing and proposals ("built a proposal of just under $500,000, split into four phases"; "Go-to person for pricing, quoting and sales strategy"), nothing on service contracts.
- Partner with WTG Sales to maximize order intake — **Weak.** The nearest line is "Bring in manufacturers' application engineers, millwrights and customer engineers on larger projects."
- Lead commercial negotiations, including international customers — **Weak.** The $363,000 order implies a negotiation but never says so. Nothing international.
- Gather requirements; prepare contract terms, pricing, tender responses — **Weak.** "Surveyed a food plant's bottling line, filled gaps in its prints" shows requirements gathering. No contract terms or tenders.
- Internal coordination, contract compliance, handoff to Service Operations — **Partial.** "installed with a millwright crew," "Bring in manufacturers' application engineers…"
- Strategic initiatives, framework agreements — **Weak.** The VMI rollout ("one department first… a larger one") and the Dodge share shift come closest.
- Analyze customer needs, market trends, competitive activity — **Partial.** Root-cause projects and "competitive interchanges." No market analysis.
- Best practices, knowledge-sharing, process improvement — **Weak.** Only "trained three reps in territory planning and cold calling."
- Bachelor's or equivalent combination within the wind industry — **Weak.** A.S. Engineering plus 15 years, but none of it in wind.
- 5+ years closing deals in commercial sales — **Strong.** "Grew an Iowa and Illinois territory from under $500,000 to over $3 million"; "$363,000 order."
- Knowledge of LTSAs and contract negotiation — **Missing.**
- Organizational, analytical, communication, relationship skills — **Partial.** Analysis shows in the projects. Relationships are never named.
- Multiple priorities and projects — **Partial.** Four-phase proposal, after-hours calls, turnkey systems.
- Negotiation and customer engagement — **Partial.** Engagement yes, negotiation unstated.
- Independent and collaborative — **Strong.** Runs a territory solo and brings in engineers and millwrights.
- Microsoft Office — **Strong** ("Microsoft 365, Excel and VBA").
- Wind / renewable / power gen / industrial services (preferred) — **Partial.** Industrial plants only.
- Wind turbine components and controls (preferred) — **Partial.** Gearboxes, bearings, couplings, hydraulics, VFDs and encoders are the same component families, but not in wind.
- Travel 30% / driving — **Partial** (implied by outside sales).

**Call: Maybe.** He's a proven closer who lives in West Branch and knows the drivetrain and hydraulic parts a turbine runs on, but he has no LTSA, contract-negotiation or wind experience, and those three are the core of this job.

Ranked fixes (recruiter view):
1. Nothing on the page says "service." Bridge it in the summary with facts already there: inventory programs, same-day support, turnkey installs. (See combined fix 4.)
2. Negotiation is the most-repeated verb in the posting and appears nowhere. If the $363,000 order or vendor work involved negotiating price or lead time, say so. Needs a new fact: question for Tobi.
3. The posting asks for best practices, knowledge-sharing and better sales tools. The page has only "trained three reps." Needs a fact not on the page: question for Tobi (truth check found it's already in the fact bank; see combined fix 6).
4. Headline "UPTIME SELLING" means nothing to a wind recruiter. "Power transmission and fluid power" maps straight to drivetrain and pitch hydraulics.
5. Highlight 3 is ambiguous ("they produce about 75% of sales"). On a fast read it sounds like the 6 new accounts make 75% of sales, and when a recruiter later learns otherwise, it looks like puffery.
6. "Bring in manufacturers' application engineers, millwrights and customer engineers on larger projects" has no result. Cut it, or attach an outcome.

---

## 4. Truth check (against _shared/fact-bank.md)

### Blocking: stronger than the fact (5)
- T1. Summary: "hit forecast each of the last two years, the latest with 35% growth."
  - Maps to: F-SALES-24 (hit forecast each of the last two years) and F-SALES-01 (+35%, 11-01-2025 to 10-31-2026).
  - Problem: the fact bank never ties the 35% window to one of the two forecast years. F-SALES-24 says the forecast-based bonus was replaced starting 2026, so the "latest" forecast year may be 2025, not the 35% window. The sentence pairs two facts the bank keeps separate.
  - Fix: state them separately. "…to over $3 million, with sales up 35% over the last 12 months, and hit forecast each of the last two years." Or Tobi confirms the pairing (question Q1).
- T2. Summary: "builds the pricing and proposals behind each sale."
  - Maps to: F-LEAD-06 (go-to for pricing and quoting; inside sales reps quote under his direction), F-TOOL-10 (inside sales watches open quotes; Tobi follows the bigger projects), F-STORY-09.
  - Problem: "each sale" claims he personally prices every sale. The fact bank says inside sales does day-to-day quoting.
  - Fix: "builds the pricing and proposals for larger projects."
- T3. Highlight 3: "Opened more than 50 of today's active accounts, including 6 new accounts over $3,000 each in 2026; they produce about 75% of sales."
  - Maps to: F-SALES-15 (approved: "opened more than 50 of about 73 active accounts, which produce about 75% of sales"), F-SALES-24 ("6 new accounts over $3,000 each in 2026").
  - Problem: the numbers are right, but "they" can read as the 6 new accounts, which would be far stronger than the fact.
  - Fix: "Opened more than 50 of about 73 active accounts, which produce about 75% of sales, plus 6 new accounts over $3,000 each in 2026."
- T4. Summary: "Sells uptime on gearboxes, bearings, couplings and hydraulic systems."
  - Maps to: F-SALES-18 / F-SALES-23 (uptime and ROI), F-TECH-01, F-TECH-14.
  - Problem: F-TECH-14's Write rule is "specify and size hydraulic power units, pumps, cylinders and valves." Only one full circuit was sold (the mobile saw, to a machine builder). "Hydraulic systems" as a product line he sells overstates it.
  - Fix: "hydraulic components." The Areas of Expertise tag "Hydraulic Systems" can stay (F-TECH-14 covers systems work on dump hoppers and presses).
- T5. Experience scope line: "…to manufacturing, food, mining, ag and construction-materials plants and machine builders."
  - Maps to: F-MKT-06.
  - Problem: the Write rule is "agricultural cooperatives and farmers." His ag customers are co-ops, an agribusiness and farmers, not plants.
  - Fix: "…to manufacturing, food, mining and construction-materials plants, machine builders and agricultural cooperatives."

### Not found
- None.

### Traced
- Header contact line — F-CON-01
- Headline "Commercial sales," "Pricing," "Proposals," "Uptime selling" — F-JOB-01, F-LEAD-06, F-STORY-09, F-SALES-18
- "10 years in outside B2B sales and 15 years with Standard Bearings, an industrial distributor" — Snapshot, F-JOB-01, F-JOB-02
- "Grew an Iowa and Illinois territory from under $500,000 to over $3 million" — F-SALES-07, F-SALES-01, F-MKT-02 (uses the approved wording)
- "lives in West Branch, Iowa" — Snapshot, F-CON-01
- Highlight 1, roll-neck — F-SALES-08 (all three approved phrasings: "a better-designed bearing whose failure does less damage," "a $363,000 order," "about three months sooner," "more than $200,000 below the competing price"). Pairing the better design with the price is allowed by F-SALES-08. It doesn't claim "value selling against lower-priced competitors," so the F-SALES-22 no-pairing rule isn't triggered.
- Highlight 2, bottling line — F-STORY-09 ("food plant" is broader than "condiment plant," which is fine)
- Outside Sales header — F-JOB-01. Inside Sales header — F-JOB-02.
- "Run an Iowa and Illinois B2B territory… parts, programs and installed systems" — F-MKT-02, F-MKT-03, F-MKT-04, F-MKT-07, F-STORY-14, F-STORY-17 (ag wording flagged in T5)
- VMI fastener bullet — F-STORY-14
- "at least six turnkey conveyor systems at $12,000–20,000 each, installed with a millwright crew" — F-STORY-17 (approved wording)
- Gear reducer retention bullet — F-STORY-25 / F-STORY-02 (approved "scrapping multiple gearboxes, saving them thousands"; no adapter savings claimed)
- After-hours calls and couriers — F-SALES-14 [approx]
- "Bring in manufacturers' application engineers, millwrights and customer engineers" — F-LEAD-05
- Dodge bullet — F-TECH-12, F-STORY-19 (approved "moved a growing share"; no rep quote, no percent)
- "Go-to person for pricing, quoting and sales strategy at the branch; trained three reps in territory planning and cold calling" — F-LEAD-06 (approved wording), F-LEAD-01
- Inside sales lines (quoted, sourced, expedited; warehouse while learning; covered both after the lead retired) — F-JOB-02
- Bucket elevator project — F-STORY-01 (approved safe version)
- Gypsum reducer project — F-STORY-03 (approved "every six months to more than six years"; brand names kept off)
- Knife gate project — F-STORY-05
- Technical Skills, Mechanical — F-TECH-01
- Technical Skills, Fluid power — F-TECH-13, F-TECH-14, F-TECH-11
- Technical Skills, Drives and controls — F-TECH-09 (LS Electric, Leeson, Toshiba, SEW-EURODRIVE, Dart; not Allen-Bradley), F-TECH-15, F-STORY-23, F-TECH-02/03 (motors)
- Technical Skills, Sales — F-LEAD-01, F-SALES-05, F-STORY-09, F-STORY-16, F-STORY-24, F-MKT-07
- Technical Skills, Tools — F-TOOL-01, F-TOOL-02, F-TOOL-06, F-TOOL-03, F-TOOL-04 (not Salesforce, correctly)
- A.S., Engineering, no year — F-EDU-01
- Continental 200 Series — F-EDU-03
- Gates, Fenner, Global O-Ring and Seal, Dodge; WEG — F-EDU-03, F-EDU-08, F-EDU-07
- MSHA Part 48 surface and underground; plant safety orientations — F-EDU-02 (approved wording; "current" correctly omitted), F-EDU-06
- Minor note, not blocking: the retention bullet says "tracing the failures." F-STORY-02 describes one integral gearmotor failure. "Showing the problem was the configuration, not the brand" sits closer to F-STORY-25.

### Areas of Expertise tags (each traced)
- Commercial Proposals — F-STORY-09
- Pricing Strategy — F-LEAD-06, F-TOOL-03
- Value Selling — F-SALES-22
- Key Account Growth — F-SALES-05, F-SALES-16
- Closing — F-SALES-01, F-SALES-08 (generic; recommend "Closing Deals")
- Account Retention and Expansion — F-STORY-25 ("supports account retention"), F-SALES-16
- Vendor-Managed Inventory Programs — F-STORY-14, F-SALES-09 (consignment bins and reorder forms), F-TECH-13 (three crimp-station programs). The plural is supported.
- Pipeline and Forecasting — F-TOOL-10 ("pipeline OK in a skills tag"), F-TOOL-09, F-SALES-24
- Gearbox and Bearing Applications — F-TECH-01, F-STORY-03, F-SALES-08
- Hydraulic Systems — F-TECH-14
- Industrial Distribution Sales — F-JOB-01, Snapshot
- Competitive Interchanges — F-SALES-13, F-STORY-19, F-TECH-12
- Cross-Functional Coordination — F-LEAD-05
- New Business Development — F-SALES-15, F-STR-01

### Names
- Employer: "Standard Bearings" in every instance. No Weimer. Pass.
- Customers named: none. Pass.
- Identifiability (low risk, Tobi's call):
  - "a limestone mine" appears twice (VMI bullet, knife gate project). In a Davenport-based Iowa and Illinois territory, next to underground MSHA training, very few operations fit. voice.md sanctions this description. Optional softer version: "a mining operation."
  - "gypsum plant": a Davenport-based Iowa and Illinois territory holds very few gypsum plants, and a West Branch hiring manager may know the area. Optional: "a building-products plant."

### Implied-experience scan (must not imply)
- Wind-industry experience: none implied. No wind, turbine, renewable or energy terms. Pass.
- LTSAs: none implied. "Programs" and "Vendor-Managed Inventory Programs" are supply programs, not service agreements. "Account Retention" isn't renewals. Pass.
- Contract terms negotiation: none implied. No "negotiat-" or "contract" anywhere. Pass.
- Tenders or bid responses: none implied. "Proposal" is used for a quote. The public-bid wastewater story is correctly left off. Pass.
- International customers: none implied ("Iowa and Illinois territory"). Pass.
- People management: none implied. "Go-to person… at the branch" and "trained three reps" are F-LEAD-06's approved wording. No "lead," "managed" or "supervised." The headline doesn't say "Manager." Pass.

---

## Combined fix list (ranked by impact)

1. **[Truth, blocking T1]** Summary: "hit forecast each of the last two years, the latest with 35% growth." → Separate the two facts: "…to over $3 million, with sales up 35% over the last 12 months, and hit forecast each of the last two years." (F-SALES-01, F-SALES-24). Keep the pairing only if Tobi answers yes to Q1.
2. **[Truth, blocking T2]** Summary: "builds the pricing and proposals behind each sale" → "builds the pricing and proposals for larger projects" (F-LEAD-06, F-TOOL-10).
3. **[Truth, blocking T3]** Highlight 3 → "Opened more than 50 of about 73 active accounts, which produce about 75% of sales, plus 6 new accounts over $3,000 each in 2026." (F-SALES-15, F-SALES-24)
4. **[Truth, blocking T4 + Recruiter #1 + AI-tell]** Rewrite summary sentence 3 to bridge toward service sales, fix "hydraulic systems," and give the location its own sentence: "Sells gearboxes, bearings, couplings and hydraulic components on uptime and ROI to engineers and plant managers, backed by inventory programs and same-day support, and builds the pricing and proposals for larger projects. Based in West Branch, Iowa." (F-SALES-23 approved phrase, F-TECH-14, F-STORY-14, F-SALES-14, F-LEAD-06). Page 1 is at 98%, so pair this with fix 7.
5. **[Truth, blocking T5]** Scope line: "ag … plants" → "…to manufacturing, food, mining and construction-materials plants, machine builders and agricultural cooperatives." (F-MKT-06 Write rule)
6. **[Recruiter #3 / ATS]** Add the knowledge-sharing and process-improvement evidence the posting asks for, merged into the go-to bullet: "Go-to person for pricing, quoting and sales strategy at the branch; built quoting and itinerary tools other reps use and trained three reps in territory planning and cold calling." (F-LEAD-06, F-BUILD-06, F-LEAD-01). Fact-backed, no question needed.
7. **[Recruiter #6 / fit]** Cut "Bring in manufacturers' application engineers, millwrights and customer engineers on larger projects." It has no result, and cutting it frees the page-1 space fixes 4 and 6 need. Re-run the fit check.
8. **[Recruiter #4 / AI-tell]** Headline → "COMMERCIAL SALES | PRICING AND PROPOSALS | POWER TRANSMISSION AND FLUID POWER."
9. **[ATS, exact phrasing]** Areas of Expertise: "Closing" → "Closing Deals"; add "Customer Relationships" (F-SALES-03, F-STR-02; 15 items, within 12–16). Tools: "Microsoft 365" → "Microsoft Office Suite (Microsoft 365)" (F-TOOL-06). Highlight 2: "Surveyed a food plant's bottling line to gather requirements, filled gaps in its prints…" (F-STORY-09, F-TECH-08).
10. **[Questions for Tobi, logged; no edits until answered]**
    - Q1: "Would it be true if I said 'hit forecast in each of the last two years, including the 12 months to October 2026, when sales grew 35%'?" Which two years were the forecast years?
    - Q2: "Would it be true if I said 'negotiated price and lead time with vendors and customers on large orders, including a $363,000 bearing order'?" (Price and delivery only. Contract terms stay off.)
    - Q3: "Would it be true if I said 'sell to power-generation or utility customers'?" (Do any of the municipal accounts in F-MKT-03 run power plants?)
    - Q4: "Would it be true if I said 'sold repair, rebuild or installation services as well as parts'?" (Beyond the turnkey conveyor installs.)
    - Q5: "Would it be true if I said 'report competitive and market activity in my territory to management and vendors'?"
11. **[AI-tell]** Career Highlights: drop the "Label:" lead-ins on all three, or keep one. (voice.md: no bold lead-ins on every bullet)
12. **[Names, low, Tobi's call]** Consider "a mining operation" for one of the two "limestone mine" mentions and "a building-products plant" for "gypsum plant," to lower identifiability inside a small regional territory.
13. **[Process]** After fixes 1–9 are applied to 03_draft.md, re-render. The existing `05_render/` PDF predates this review, so Tobi must approve the new PDF.

Note on ATS coverage: even with every truthful fix applied, high-weight coverage tops out around 33–40%, against a 70% target. The gap is LTSAs, renewals, contracts, WTG and Service Operations, none of which Tobi has. This belongs in the go/no-go conversation, not in more keywords.

## Resolution (12-21-2026)
- Applied 1–9. Two changes from the reviewer's version: "Cross-Functional Coordination" became "Customer Relationships" (its bullet was cut), and "Hydraulic Systems" became "Hydraulic Components."
- 11 and 12 skipped: highlight labels are the shared template, and the customer descriptions are kept as in other runs.
- 13: re-rendered after the fixes. Page 1 at 96%, page 2 at 84%, no widows. The PDF is pending Tobi's approval.
- Questions 10 (Q1–Q5) go to Tobi. Check: passes. No truth items are open.
- 12-21-2026 second pass: Tobi answered the negotiation, VMI, bids and repair questions (F-SALES-25/26/27, F-STORY-14) and corrected F-JOB-02. New bullets were truth-checked separately. The summary's pricing-and-proposals clause was cut as stronger than the fact. Dodge bullet and New business highlight cut to fit. Page 1 at 99%, page 2 at 84%.
