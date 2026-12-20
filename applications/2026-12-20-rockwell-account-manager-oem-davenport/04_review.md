# 04 Review: Rockwell Automation, Account Manager, OEM (Davenport market)

Reviewed 12-20-2026 by a fresh blind-review agent. Inputs: `00_posting.md`, `03_draft.md` (resume text only, Fit note ignored), `_shared/voice.md`, `_shared/ats.md`, `_shared/fact-bank.md` (truth check only). Not read: `01_intake.md`, `02_match.md`, other application folders, `05_render/`.

**Stage check: FAIL for now.** AI-tell score 3 (passes). The truth check has 4 "stronger than the fact" items, and there is 1 customer-identification risk. These block stage 05 until they are fixed in `03_draft.md` or Tobi confirms them. Nothing was applied here; this file logs everything.

---

## 1. AI-tell check

**Score: 3 / 10** (target ≤ 4, passes)

Most of it reads like a person who has worked on a plant floor wrote it. A few structural patterns give it away.

Lines that read machine-written:
- Summary: "Grew an Iowa and Illinois territory from under $500,000 to over $3 million…", and Highlight 1: "Grew territory sales from under $500,000 in 2016 to over $3 million." This is the same sentence twice, a third of a page apart. voice.md allows repeating a number but not a sentence.
  - Rewrite (summary only; keep the dollar figures in the highlight): "Grew an Iowa and Illinois territory about sixfold, mostly through accounts opened by prospecting and cold calling, and increased sales 35% in the last 12 months." ("About 6x" is F-SALES-07.)
- Career Highlights: all three items open with a bold label and a colon ("Territory growth:", "OEM specification:", "Largest order:"). Three items that all have the same lead-in shape read as a template.
  - Rewrite: drop the label on the first item and start it with "Grew territory sales…". Keep "Largest order:" because that label adds information.
- Selected Projects: all three use the same shape: "Title, place. Problem sentence. Fix; result clause." Each one ends on a punchline ("and avoided a crane", "went to more than six years", "installed and working"). voice.md says "Not every project with a punchline."
  - Rewrite the gypsum project as one plain sentence: "Reducer reliability, gypsum plant. Gear reducers were cracking their housings every six months, sometimes in weeks; a change of brand and style, then one frame size up, got them past six years."
- "Bring in manufacturers' application engineers, millwrights and customer engineers on larger projects." This is a list of three. It's factual (F-LEAD-05), so it's a light tell. Leave it.

Lines that read human (keep them):
- "Everyone blamed the gearbox for a vibration that shook the building."
- "a quoted $23,000-plus gearbox and bearing job and avoided a crane"
- "sometimes in weeks"
- "16-inch rack-and-pinion slide gate with a 5 HP helical-bevel gearmotor"
- "it orders several hundred feet a year"
- "over $250,000 in equipment-heavy years"
- "Got a vendor to start making a better-designed roll-neck bearing"
- "the builder's customer ordered a second saw"
- "Covered inside sales and the warehouse at the same time after the warehouse lead retired"
- "PLC basics": an honest limit, which reads as human.

Banned words, self-rating adjectives, slogan openers and first-person "I" in bullets: none. The only em dash is in line 1, the document title, which is not body text. See fix #4.

---

## 2. ATS check

High-weight keywords (from the title, the first paragraph, or repeated 2+ times), checked against the resume:

- OEM: **Present** (headline, highlights, experience)
- technical sales: **Present** (summary, headline)
- industrial distribution: **Present** ("Industrial Distribution Sales")
- machine builders ("OEM machine builders"): **Present**
- plant engineers: **Present** (summary)
- CRM ("Dynamics Customer Relationship Management"): **Present** as "CRM". Dynamics itself is Missing and can't be claimed.
- customers and prospects: **Variant** ("prospecting")
- funnel / opportunities: **Variant** ("Pipeline and Forecasting")
- application knowledge / industry expertise: **Variant** ("application engineers", projects)
- bring the right resources / engage resources: **Variant** ("Bring in manufacturers' application engineers…")
- value proposition / outcome-based selling: **Variant** ("Value Selling", "uptime and ROI")
- Account Manager: **Missing** (title; can't be claimed as a title)
- relationships: **Missing**
- sales strategy: **Missing**
- sales goals / performance to goal: **Missing**
- solutions / solution design: **Missing**
- end-user: **Missing**
- negotiate pricing / T&Cs: **Missing**
- executive level: **Missing** (and must stay missing; see Truth)
- market share: **Missing**
- customer decision process: **Missing**

Coverage: Present 6 of 21 = **29%**. Present + Variant 11 of 21 = **52%**. Target is ≥ 70%, but only with true keywords.

Missing keywords Tobi could truthfully claim:
- These already have approved fact-bank wording, so stage 03 can add them without asking:
  - "Account Management" (voice.md example "Manage about 75 active accounts"; F-SALES-02, F-SALES-05). Use it to replace the "VFD Sizing and Selection" tag (see Truth).
  - "sales strategy" (F-LEAD-06 approved wording: "go-to person for pricing, quoting and sales strategy at the branch"; never "team lead" or "managed").
  - "solutions" / complete systems (F-STORY-17: "at least six" complete conveyor systems, "$12,000–20,000", installed with a millwright crew). Not on the resume now, and it's the best solution-selling evidence in the bank.
  - "end user" via "OEM and MRO" (F-SALES-04).
- These need Tobi's answer first (gap questions):
  - Does he negotiate pricing, discounts or terms with customers, and can he give an example?
  - What are his annual sales and GP goals, and how did he finish against them? (F-SALES-11 says goals exist; performance isn't recorded.)
  - Does he hold account reviews with customers?
- With the four fact-bank adds, coverage reaches about 15 of 21 = 71%.

Checks against the "Don't" list in ats.md:
- No tables or column grids, icons, photos, graduation year, GPA or street address: pass, as far as the text shows. Confirm in the stage 05 render.
- Standard section names: pass. The page 2 header "PROFESSIONAL EXPERIENCE, CONTINUED" may parse as a duplicate section. That's acceptable; stage 05 should check it in Jobscan.
- Areas of Expertise is one " | " paragraph with 16 items: pass.
- Job header format and months on every date: pass.
- Line 1 ("Tobi Huebbe — Rockwell Automation Account Manager, OEM"): if this becomes the PDF Title metadata or a visible header, the ATS and the recruiter's preview will show the posting title next to his name. That reads as if he holds the title. See fix #4.

---

## 3. Recruiter screen (posting + resume only, no fact bank)

Requirement grades:
- Bachelor's or equivalent years of relevant experience: **Strong** (A.S. Engineering plus 15 years in industrial distribution)
- 5+ years in technical sales / industrial distribution (preferred): **Strong** (Outside Sales Representative, April 2016 – Present)
- Portfolio of OEM customers and prospects: **Partial**. There are real OEM and machine-builder lines (ag OEM bearing, concrete pipe OEM chain, BOMs for a custom builder, interlock standard), but the territory reads as mostly plant/MRO.
- Sales strategy and plan to meet annual goals and grow share: **Partial**. Growth results are strong ("under $500,000 … over $3 million", "35%"). There's no plan or goal language.
- Understand OEM needs and how OEMs align with the end-user business: **Strong**. "sell to both its plant and its machine-build department"; "the builder's customer ordered a second saw."
- Executive-level relationships; VPs (preferred); selling to executives (preferred): **Weak**. The top contact named is "plant managers." That's honest; don't inflate it.
- Follow a sales process, keep a funnel, drive to closure: **Weak**. There's only the "Pipeline and Forecasting" tag, with no line behind it.
- Industry, applications, standards/regulations: **Partial**. Strong application depth, plus safety interlocks. No regulatory or standards work shown.
- Provide application knowledge and industry expertise: **Strong** (all three projects, the VFD/hydraulic sizing, the roll-neck bearing).
- Outcome-based selling / value proposition: **Strong**. "sells on uptime and ROI", and the sprocket-vs-gearbox save.
- Qualify, engage resources, coordinate solution design: **Strong**. "Bring in manufacturers' application engineers…"; knife gate designed with the manufacturer; BOM building.
- Coordinate account team, senior management, technical team: **Partial** (engineers yes, senior management no)
- Dynamics CRM: **Partial** (Epicor P21 CRM)
- Negotiate T&Cs, pricing, discounts: **Missing**
- Account reviews: **Missing**
- Automation product knowledge (Rockwell's whole offering): **Weak**. Controls content is "PLC basics", a few VFD brands and Dart controls. The resume's center of gravity is mechanical and fluid power.
- Travel up to 50%: **Partial** (implied by outside sales over two states, not stated)

**Call: Maybe, leaning advance to phone screen.** He's a proven local grower with real OEM design-in wins and industrial-distribution depth in the exact market, but he's thin on automation and has no executive-level selling. A Rockwell screener will probe both.

Ranked recruiter fixes:
1. The automation gap is the first thing a Rockwell screener will see. Put the automation signal that's already on the page up front. In the knife gate project, say he specified the encoder: "…driven by a 5 HP helical-bevel gearmotor, and specified its position encoder; installed and working." (F-STORY-05: "specified the encoder for position feedback.") Question for Tobi: any other controls, sensing, safety or motion items he has specified or sold? F-TECH-10 (motion/servos) is still unanswered.
2. Show sales-process discipline with a fact, not just a tag. This needs a new fact. Question for Tobi: does he have annual goals, and how did he finish against them? (See ATS gap questions.)
3. Stop spending summary space repeating the highlight (see AI-tell). Use the freed words for "OEM and MRO" or "sales strategy" language.
4. Add the turnkey conveyor systems (F-STORY-17) if there's room. It's the only complete-solution sale in his record, and the posting says "solutions" repeatedly. Space is tight (page 1 at 98% per the draft), so this is a stage 03 trade-off. The gypsum project is the weakest fit for an OEM role.
5. Negotiation: Missing. Ask Tobi before writing anything.
6. Don't try to close the executive gap on paper. "Plant managers" is the honest ceiling (F-SALES-23). Prep an interview answer instead.

---

## 4. Truth check (fact bank)

Header and contact
- "West Branch, IA | 319-499-2608 | thuebbe08@gmail.com | linkedin.com/in/tobi-huebbe": **Traced** F-CON-01

Headline
- "TECHNICAL SALES": **Traced** Snapshot, F-JOB-01
- "OEM AND MACHINE BUILDER ACCOUNTS": **Traced but stronger than the fact.** F-SALES-04 supports "OEM and MRO customers", and F-MKT-07 says the builders are "most not at a repeating-OEM level." The ag OEM account (F-STORY-21) was lost when the manufacturer took it direct. As a headline, this presents OEM/builder accounts as his book of business, when his book is mostly MRO. Fix: "TECHNICAL SALES | OEM AND MRO ACCOUNTS, VALUE SELLING" (F-SALES-04, voice.md's "OEM and MRO").
- "VALUE SELLING": **Traced** F-SALES-22

Professional Summary
- "10 years in outside sales and 15 years with Standard Bearings": **Traced** Snapshot, F-JOB-01, F-JOB-02
- "an industrial distributor in the Davenport market": **Traced** F-JOB-01
- "Grew an Iowa and Illinois territory from under $500,000 to over $3 million": **Traced** F-SALES-07, F-SALES-01, F-MKT-02
- "mostly through accounts opened by prospecting and cold calling": **Traced** F-SALES-05, F-SALES-15 (75% from opened accounts)
- "increased sales 35% in the last year": **Traced** F-SALES-01 (12 months to 10-31-2026; "last 12 months" is more exact)
- "Gets parts specified into machine builders' designs": **Traced** F-STORY-20
- "sells on uptime and ROI to plant engineers and plant managers": **Traced but stronger than the fact.** F-SALES-18 covers uptime/ROI conversations with "plant engineers and planners." F-SALES-23 says only that he "has met with plant managers … as part of a sale." The line merges the two into "sells on uptime and ROI to plant managers." It's also the line a Rockwell screener will lean on for "executive level," so it has to be exact. Fix: "Sells on uptime and ROI to plant engineers and planners, and has met with plant managers as part of a sale." Or ask Tobi: "Would it be true if I said 'sells on uptime and ROI to plant managers'?"

Areas of Expertise
- New Business Development: **Traced** F-SALES-05, F-STR-01
- Territory Management: **Traced** F-JOB-01, F-SALES-07, F-LEAD-07
- Machine Builder Accounts: **Traced** F-MKT-07, F-STORY-24, F-TECH-14
- Product Specification: **Traced** F-STORY-20
- Value Selling: **Traced** F-SALES-22
- Industrial Distribution Sales: **Traced** Snapshot, F-JOB-01
- Key Account Growth: **Traced** F-SALES-05, F-SALES-16
- Pipeline and Forecasting: **Traced** F-TOOL-10 ("pipeline" OK as a skills tag), F-TOOL-09 (per-account forecast)
- **VFD Sizing and Selection: Traced but stronger than the fact.** F-TECH-09: "at least 6, about two a year… Not his main line… never 'drives specialist.'" Putting it under an "Expertise" heading claims a specialty the fact bank rules out, and in a Rockwell application it suggests drives depth he doesn't have. Fix: replace the tag with "Account Management" (voice.md, F-SALES-02, F-SALES-05). The VFDs stay in Technical Skills.
- Power Transmission: **Traced** F-TECH-01
- Quotes and Proposals: **Traced** F-JOB-02, F-STORY-09
- Hydraulic and Pneumatic Systems: **Traced** F-TECH-14 ("systems including dump hoppers and presses"), F-TECH-11
- Competitive Interchanges: **Traced** F-SALES-13, F-STORY-19
- Plant Floor Troubleshooting: **Traced** Snapshot, F-STORY-01, F-TECH-07
- CRM and Activity Logging: **Traced** F-TOOL-01
- Consultative Selling: **Traced** F-SALES-18

Career Highlights
- "Grew territory sales from under $500,000 in 2016 to over $3 million.": **Traced** F-SALES-07
- "Opened more than 50 of today's active accounts; they produce about 75% of sales and grew 53% in the last 12 months.": **Traced** F-SALES-15 (approved wording)
- "Specified an upgraded bearing, with a different seal and grease fill, for an agricultural OEM: about 100,000 bearings and $220,000 a year.": **Traced** F-STORY-21. The account loss is interview context; be ready for "Do they still buy?"
- "Got a vendor to start making a better-designed roll-neck bearing whose failure does less damage; won a $363,000 order, delivered about three months sooner and over $200,000 under the competing price.": **Traced** F-SALES-08 (all approved phrases). It doesn't use "value selling" in the same line, so the F-SALES-22 rule is respected.

Professional Experience, Outside Sales
- "Outside Sales Representative, Standard Bearings, Davenport, IA | April 2016 – Present": **Traced** F-JOB-01
- "Run an Iowa and Illinois B2B territory … selling to machine builders, fab shops and OEMs": **Traced** F-MKT-02, F-MKT-07, F-SALES-04
- "…as well as manufacturing, food, ag, mining and construction-materials plants": **Traced but stronger than the fact (minor).** F-MKT-06 says to write "agricultural cooperatives and farmers." Its customers are co-ops and counter farmers, not "ag plants," and ethanol plants are never claimed. Fix: "…food, mining and construction-materials plants, and agricultural cooperatives."
- "Build the bill of materials for a custom equipment and conveyor builder's new jobs, sometimes helping with the design; one of the territory's best customers, over $250,000 in equipment-heavy years.": **Traced** F-STORY-24
- "Sized the cylinder and power unit for a custom machine builder's mobile scrap saw blade lift; the builder's customer ordered a second saw.": **Traced** F-TECH-14. This is the approved wording, and it correctly says "custom machine builder," not OEM.
- "Helped make Schmersal safety interlocks standard on the production machines an automotive parts maker builds in-house; sell to both its plant and its machine-build department.": **Traced** F-STORY-23, F-MKT-05 ("automotive parts supplier"; "maker" is equivalent)
- "Specified metric chains with an OEM that builds concrete pipe plants; it orders several hundred feet a year.": **Traced** F-STORY-22. **Name-rule risk:** see below.
- **"Size and sell VFDs, including LS Electric, Leeson and Toshiba drives, and Dart controls.": Traced but stronger than the fact.** F-TECH-09 says to write "sized and sold VFDs" (past tense), records about two a year and "not his main line," and says Leeson and Toshiba were "early on." Present-tense "Size and sell" plus three brands reads as an ongoing drives line. Fix: "Sized and sold VFDs, including LS Electric, Leeson and Toshiba drives, and specified Dart controls."
- "Bring in manufacturers' application engineers, millwrights and customer engineers on larger projects.": **Traced** F-LEAD-05
- "Since Standard Bearings became an authorized Dodge distributor, moved a growing share of gearbox, bearing and coupling sales to Dodge through plant specifications and competitive interchanges.": **Traced** F-TECH-12, F-STORY-19 (approved wording; no rep quote, no percent)
- "Trained three reps in territory planning and cold calling; built quoting and itinerary tools other reps use.": **Traced** F-LEAD-01, F-BUILD-06. It doesn't imply people management.

Professional Experience, Inside Sales
- "Inside Sales Representative, Standard Bearings, Davenport, IA | July 2011 – April 2016": **Traced** F-JOB-02
- "Quoted, sourced and expedited orders for the outside sales team.": **Traced** F-JOB-02
- "Learned the product lines hands-on by working in the warehouse while training on the inside sales desk.": **Traced** F-JOB-02
- "Covered inside sales and the warehouse at the same time after the warehouse lead retired, handling receiving, shipping and local deliveries until a replacement was hired.": **Traced** F-JOB-02

Selected Projects
- Bucket elevator vibration: **Traced** F-STORY-01 (the safe version, almost word for word)
- Reducer reliability, gypsum plant: **Traced** F-STORY-03 ("from failures every six months to more than six years")
- Custom knife gate, limestone mine: **Traced** F-STORY-05

Technical Skills
- Sales line: **Traced** F-LEAD-01, F-SALES-05, F-BUILD-03 / F-STORY-09 / F-STORY-16 (surveys), F-JOB-02, F-STORY-24 + F-TECH-14 (BOMs; "machine builders" plural rests on two builders)
- Drives and controls: "VFDs (LS Electric, Leeson, Toshiba, SEW-EURODRIVE), Dart controls, motors, PLC basics": **Traced** F-TECH-09, F-TECH-01, F-TECH-02/03. "PLC basics" is correct and must not grow.
- Mechanical: **Traced** F-TECH-01
- Fluid power: **Traced** F-TECH-14, F-TECH-13, F-TECH-11
- Tools: "Epicor P21 (CRM, quotes, activity logging), Microsoft 365, Excel and VBA, Fusion 360 CAD (prints for customers and machine shops)": **Traced** F-TOOL-01, F-TOOL-06, F-TOOL-03, F-TOOL-04

Education and Training
- "A.S., Engineering, Eastern Iowa Community Colleges" (no year): **Traced** F-EDU-01
- Continental 200 Series: **Traced** F-EDU-03
- Gates, Fenner, Global O-Ring and Seal, Dodge; WEG drive training: **Traced** F-EDU-03, F-EDU-08, F-EDU-07
- "MSHA Part 48 miner training, surface and underground; many customer plant safety orientations": **Traced** F-EDU-02, F-EDU-06 (doesn't say "current", which is correct)

**Not found: 0.** **Stronger than the fact: 4** (headline OEM framing, summary plant-managers line, VFD expertise tag, VFD bullet) plus 1 minor ("ag plants").

Name and identity checks
- Employer is "Standard Bearings" everywhere; "Weimer" never appears: **pass**
- No customer named. Schmersal, Dodge, Gates, Fenner, Continental, WEG and the drive brands are manufacturers: **pass**
- **Too specific to stay anonymous:** "an OEM that builds concrete pipe plants." There are very few concrete-pipe-plant OEMs anywhere. On a resume that says Davenport and an Iowa and Illinois territory, a reader in this market can likely match it to one company in his territory. Fix: "Specified metric chains with an industrial equipment OEM; it orders several hundred feet a year." Or ask Tobi whether he's comfortable with the current wording.
- Lower risk, accepted: "limestone mine" (voice.md uses "a limestone mining operation" as its own example), "gypsum plant", "agricultural OEM", "automotive parts maker", and roll-neck bearings without the plant type. Each matches more than one plausible company in the region.

Rockwell-specific checks
- Allen-Bradley or Rockwell product experience: **none claimed** in the body. The one risk is line 1's title, "…Rockwell Automation Account Manager, OEM", if it reaches the PDF metadata or a visible header (fix #4). Note: Dodge was once part of Rockwell, before 2007, but the Dodge line only describes Standard Bearings' authorization and doesn't imply Rockwell experience.
- PLC programming beyond basics: **none**. Only "PLC basics."
- Executive or VP-level selling: **none claimed**. The summary's "plant managers" clause needs tightening (fix #1) because a screener will read it as his executive evidence.
- People management: **none**. "Trained three reps" is training, and nothing says led, managed or supervised.

---

## Combined fix list (ranked by impact)

1. **[Truth: blocks]** Summary: "sells on uptime and ROI to plant engineers and plant managers" is stronger than F-SALES-18 (engineers and planners) and F-SALES-23 (has met with plant managers as part of a sale). Change to: "Sells on uptime and ROI to plant engineers and planners, and has met with plant managers as part of a sale." Or ask Tobi: "Would it be true if I said 'sells on uptime and ROI to plant managers'?"
2. **[Truth: blocks]** Experience bullet: "Size and sell VFDs, including LS Electric, Leeson and Toshiba drives, and Dart controls." is stronger than F-TECH-09 (past tense; Leeson/Toshiba early on; about two a year). Change to: "Sized and sold VFDs, including LS Electric, Leeson and Toshiba drives, and specified Dart controls."
3. **[Truth: blocks, plus ATS gain]** Areas of Expertise: "VFD Sizing and Selection" is stronger than F-TECH-09 ("not his main line… never 'drives specialist'"). Replace it with "Account Management" (voice.md, F-SALES-02, F-SALES-05). This also adds a variant of the posting title.
4. **[Implies Rockwell experience: check before render]** Line 1, "Tobi Huebbe — Rockwell Automation Account Manager, OEM": make sure it isn't the PDF Title metadata or a visible header. If it is, change it to "Tobi Huebbe Resume" (this also removes the em dash).
5. **[Name rule]** "Specified metric chains with an OEM that builds concrete pipe plants" can likely be matched to one company in his territory. Change to "an industrial equipment OEM", or get Tobi's OK on the current wording.
6. **[Truth: blocks]** Headline "OEM AND MACHINE BUILDER ACCOUNTS" is stronger than F-SALES-04 / F-MKT-07. Change to "TECHNICAL SALES | OEM AND MRO ACCOUNTS, VALUE SELLING". "Machine builder" still appears in the summary and Areas of Expertise.
7. **[AI-tell, frees space]** The summary repeats Highlight 1's sentence. Change the summary clause to: "Grew an Iowa and Illinois territory about sixfold, mostly through accounts opened by prospecting and cold calling, and increased sales 35% in the last 12 months." (F-SALES-07 "About 6x", F-SALES-01.)
8. **[ATS: fact already in the bank]** Add "sales strategy" using F-LEAD-06's approved wording. For example, start the training bullet with: "Go-to person for pricing, quoting and sales strategy at the branch;". Never "team lead," "managed" or "supervised."
9. **[Recruiter: automation signal]** Knife gate project: "…driven by a 5 HP helical-bevel gearmotor, and specified its position encoder; installed and working." (F-STORY-05)
10. **[Recruiter + ATS "solutions"]** If space allows, add the turnkey conveyor systems (F-STORY-17: "at least six", "$12,000–20,000", installed with a millwright crew). The gypsum project is the candidate to trim. This is a stage 03 call.
11. **[Truth: minor]** Experience intro: change "…food, ag, mining and construction-materials plants" to "…food, mining and construction-materials plants, and agricultural cooperatives" (F-MKT-06).
12. **[AI-tell: low]** Vary the shapes. Drop the "Territory growth:" label in the highlights, and rewrite the gypsum project as one sentence: "Gear reducers were cracking their housings every six months, sometimes in weeks; a change of brand and style, then one frame size up, got them past six years."

**Questions for Tobi** (gaps; no edits until he answers)
- Q1. "Would it be true if I said 'sells on uptime and ROI to plant managers'?" (fix #1)
- Q2. Is "an industrial equipment OEM" acceptable for the concrete pipe plant OEM, or does he prefer the current wording? (fix #5)
- Q3. Does he negotiate pricing, discounts or terms with customers? Give one example.
- Q4. What are his annual sales/GP goals, and how did he finish against them in 2025 and 2026?
- Q5. Does he hold formal account reviews with any customers?
- Q6. Any controls, sensing, safety or motion products specified or sold beyond VFDs, Dart controls, the knife-gate encoder and Schmersal interlocks? (F-TECH-10 is still open.)
- Q7. Can he count his machine builders and fab shops yet? (F-MKT-07 says "a dozen or more"; the resume can't use a number until he counts.)

Do not add, whatever the questions turn up: executive/VP selling, Allen-Bradley or Rockwell products, PLC programming, Dynamics CRM, or any management wording.

## Resolution (12-20-2026)
- Applied 1 (plant managers dropped from the summary; uptime/ROI kept to engineers and planners), 2, 3 ("Account Management" replaces "VFD Sizing and Selection"), 5 ("industrial equipment OEM"), 6 (headline "OEM and MRO Accounts"), 7, 8 (F-LEAD-06 wording), 9 and 11.
- 4: no change needed. The draft file title isn't rendered, and the PDF metadata reads "Tobi Huebbe Resume, Rockwell Automation".
- 10 and 12: skipped; space.
- Questions Q3–Q7 go to Tobi.
- Render: page 1 at 99%, page 2 at 84%, no widows. Check: passes. No truth items are open.
- 12-20-2026: Tobi changed the summary to "engineers and plant managers" and approved it as true (logged under F-SALES-23).
- 12-20-2026: F-TECH-15 added (prox sensors, limit switches); the drives and controls line now lists sensing and safety items.
- 12-20-2026: F-SALES-24 added (met sales goal two years running). Summary updated; "mostly through accounts opened by" became "through prospecting and cold calling" (F-SALES-05) to fit.
- 12-20-2026: F-SALES-24 rewritten with Tobi's explanation of the goal and bonus plan. The summary now says "hit forecast" (not "met sales goal"). Highlight 1 became "New business" with 6 new accounts over $3,000 in 2026; the $3M figure moved into the summary.
