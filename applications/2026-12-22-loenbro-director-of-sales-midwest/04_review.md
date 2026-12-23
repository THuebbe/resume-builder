# 04 Review — Loenbro, Director of Sales – Midwest Region

Blind review, 12-22-2026. The reviewer read only `00_posting.md`, `03_draft.md` (resume text without the Fit note), the `body` of `05_render/cover.json`, `_shared/voice.md`, `_shared/ats.md`, `_shared/fact-bank.md` (truth check only) and the stage-04 skills. It did not read `01_intake.md` or `02_match.md`.

**Stage status: FAIL.** There are 4 truth blockers (2 on the resume, 2 in the letter), 1 borderline item for Tobi to decide, and the ATS item count is too low. AI-tell scores pass: resume 3/10, letter 4/10.

---

## 1. AI-tell check (resume)

**Score: 3 / 10** (target ≤ 4). Overall it reads human. The trade detail and odd numbers carry it. The tells are about structure, not word choice.

Lines that read machine-written:
- **"SALES LEADERSHIP | REP DEVELOPMENT, PRICING STRATEGY AND ACCOUNT GROWTH"**: a three-item list used for rhythm. (It's also a truth problem; see section 4.)
- **All three Career Highlights open with a bold "Label:" lead-in** ("Branch leadership:", "Territory growth:", "Largest order:"). voice.md bans identical bold lead-ins on every bullet.
- **The summary and highlights say the same things in the same words:**
  - Summary: "the Davenport branch's informal sales lead for about 8 years … helped grow the branch from 3 to 6 people." Highlight 1: "As the branch's informal sales lead, helped grow the Davenport branch from 3 to 6 people." Bullet: "Go-to person … for about 8 years."
  - Summary: "Grew an Iowa and Illinois territory from under $500,000 to over $3 million." Highlight 2: "Grew territory sales from under $500,000 in 2016 to over $3 million."
  - Summary: "Has mentored reps for 10 years." Bullet: "Mentored reps for 10 years: …"
  - Repeating a number is fine, but these repeat whole sentences.
- **Summary sentence 3 is a three-part list** ("Grew …, with sales up 35% …, and hit forecast …"). That's minor, but combined with the banner it gives the page a cadence.

Lines that read human (keep):
- "Everyone blamed the gearbox for a vibration that shook the building." and "a sprocket under $4,000 replaced a quoted $23,000-plus gearbox and bearing job and avoided a crane."
- "a 16-inch rack-and-pinion slide gate driven by a 5 HP helical-bevel gearmotor"
- "Opened more than 50 of about 73 active accounts" (73 is an odd, real-looking number)
- "with no direct reports" (an honest limit)
- "Started in the warehouse and on deliveries to learn the products"
- "Got a vendor to start making a better-designed roll-neck bearing"

Proposed rewrites (using only facts already on the page; final wording is in the fix list):
- Banner: "INDUSTRIAL SALES | REP MENTORING AND TERRITORY GROWTH"
- Drop the bold lead-ins from at least two highlights. Plain sentences are fine.
- Leave the 3→6 branch growth and the $500K→$3M line in the summary only. Use the highlights for different facts.

## 1b. AI-tell check (cover letter)

**Score: 4 / 10**, right at the limit.

Flagged:
- **"I'll be direct about the one thing my resume can't hide:"** is a stylized confessional hook that shows up often in generated letters. It's also wrong on its face: paragraph 4 admits two more gaps (construction labor pricing, Salesforce).
- **"I sell the way your seller/doer model describes."** It mirrors the posting's jargon back as a punchline. (It's also a truth problem; see the cover-letter section.)
- **Two back-to-back three-part lists:** paragraph 2 ("I trained …, I mentor …, and I've taught …") and paragraph 3 ("I've sold …, I sell …, and I write …").
- **"I'd welcome a conversation about the role."** is a stock closer.

Human: the plain admission of no title and no Salesforce, the inside-rep-trains-the-next chain, and "I'd lean on your preconstruction and estimating leaders while I learn."

---

## 2. ATS check

Format against `ats.md`:
- Section names are all standard: Professional Summary, Areas of Expertise, Career Highlights, Professional Experience (with "Continued" on page 2), Selected Projects, Technical Skills, Education and Training. **Pass.**
- **Areas of Expertise: FAIL. It has 11 items; ats.md requires 12–16.** It is one paragraph with " | " separators, which passes.
- The job header lines follow the Title, Company, City, ST | Month YYYY – Present pattern, with months on every date. **Pass.**
- No graduation year, GPA, street address or employment-type labels. **Pass.**
- Tables, icons and photos can't be checked from text. The Fit note says pdftotext reads each line cleanly; stage 05 should confirm.
- Verify at stage 05 that draft line 1 ("Tobi Huebbe — Loenbro Director of Sales") is file metadata and does not render. If it rendered, it would read as though he holds the Director title, and it carries an em dash.

Keywords (extract-keywords, stage-04 mode). Format: keyword — weight — status on the resume.

High weight (title, first paragraph, or repeated):
- Director of Sales — high — **Missing** (it's the target title; can't claim it)
- Midwest / Midwest Region — high — **Missing** (true geographically; see fix 12)
- Sales leadership / leadership — high — **Present** ("Sales Leadership"), but the honesty problem is in section 4
- Key Account Managers (key account) — high — **Variant** ("Key Account Growth")
- Preconstruction (Coordinators) — high — **Missing** (can't claim)
- Business development — high — **Present**
- Client relationship management — high — **Variant** ("Industrial Customer Relationships")
- Estimating — high — **Missing** (can't claim)
- Seller/doer model — high — **Missing** (can't claim on the resume)
- Pursuit strategies — high — **Missing** (no fact for it)
- Revenue (and margin) goals / revenue growth targets — high — **Variant** ("sales up 35%," "hit forecast"; margin is held back from resumes by decision)
- Salesforce — high — **Missing** (Do-not-claim)
- Industrial … sales — high — **Present** ("Industrial sales professional")

Medium weight (requirements and skills):
- Pricing strategy — **Present** (banner, "Pricing and Sales Strategy")
- Proposals — **Present** ("Proposals and Bids")
- Presentations — **Missing**, and truthfully claimable (F-LEAD-13)
- Forecasts / pipelines — **Present** ("Pipeline and Forecasting," "hit forecast")
- Negotiation — **Present**
- Senior decision-makers — **Missing**, and truthfully claimable (F-SALES-23, plant managers)
- Multi-market client portfolios — **Variant** (Iowa and Illinois, many industries)
- Development of sales staff — **Variant** (mentoring, training)
- Recruiting / onboarding — **Missing**
- Client meetings / trade associations / events — **Missing** (association memberships are Do-not-claim)
- Market and competitor monitoring — **Missing**
- Safety culture — **Variant** (MSHA Part 48, plant safety orientations)
- Project delivery — **Variant** (turnkey conveyors installed, knife gate installed)
- Mining and metals — **Variant** ("mining" present; "metals" missing but true, F-MKT-03)
- Food and beverage — **Variant** ("food")
- Regional travel — **Variant** (an Iowa and Illinois territory implies it)
- Bachelor's (preferred) — **Missing** (A.S. Engineering only)

**Coverage of high-weight keywords: 3 of 13 Present (23%); 6 of 13 Present or Variant (46%). Target is 70%.**

**The 70% target can't be reached truthfully.** Six of the high-weight terms are construction, estimating, Salesforce or the title itself. The truthful ceiling is about 7 of 13 (54%), reached by adding "Midwest" and using the exact phrases "Client Relationship Management" and "Revenue Growth." It drops further if "Sales Leadership" changes (fix 5). This is a fit signal for the go/no-go, not something to fix with keywords.

Missing keywords Tobi could truthfully claim (most are already in the fact bank, so they are edits rather than questions):
- "Midwest" (Iowa and Illinois)
- "metals" (steel mills, aluminum plants; F-MKT-03)
- "plant managers" / senior decision-makers (F-SALES-23)
- "presented to large groups" (F-LEAD-13)
- "Client Relationship Management" (F-SALES-03)
- Question for Tobi: has he helped **onboard** new reps or branch hires (the inside rep he trained, the 3→6 growth)? If so, give the wording and log it in the fact bank.

---

## 3. Recruiter screen (posting + resume text only)

Each requirement, graded against the resume line that answers it:
- **8+ years industrial or construction-related sales: Strong.** "15 years at Standard Bearings … 10 in outside sales."
- **3+ years in a leadership capacity overseeing teams and/or regions: Weak.** "Informal sales lead … about 8 years," but also "with no direct reports." The resume argues with itself: highlight 1 says "direct the inside sales reps and warehouse lead," and the bullet says "no direct reports." A recruiter will notice and trust neither line.
- **Lead regional sales to revenue and margin goals: Partial.** "$500,000 to over $3 million," "up 35%," "hit forecast." That's one territory, not a region, and there's no margin.
- **Supervise and develop KAMs and Preconstruction Coordinators: Partial (develop) / Missing (supervise).** "Mentored reps for 10 years," "trained three reps."
- **Execute regional strategy set by VP/CRO: Weak.** Nothing shows him working inside a strategy set from above.
- **Align sales commitments with operational capacity: Weak.** "installed with a millwright crew"; "Bring in … millwrights."
- **Opportunity identification, pursuit strategy, Go/No-Go: Partial.** The roll-neck order and "Opened more than 50 … accounts." No Go/No-Go.
- **Pricing strategy and estimating: Partial.** "Go-to person for pricing, quoting and sales strategy." No estimating.
- **High-quality proposals and presentations: Partial.** "Proposals and Bids," municipal bids. Presentations aren't mentioned.
- **Forecasts, pipelines, Salesforce: Partial.** "hit forecast," "Epicor P21 (CRM …)." No Salesforce.
- **Client meetings, trade associations, events: Weak.** Nothing on the page.
- **Market and competitor monitoring: Missing.**
- **Recruiting, onboarding, staff development: Partial.** Training and mentoring are there; recruiting isn't.
- **Safety culture: Partial.** "MSHA Part 48 … surface and underground; many customer plant safety orientations."
- **Estimating, preconstruction, project delivery: Weak.** Turnkey conveyors and the installed knife gate. No construction.
- **Seller/doer model: Weak.** "turnkey conveyor systems … installed with a millwright crew."
- **Engaging senior decision-makers: Missing.**
- **Multi-market client portfolios: Partial.** "Iowa and Illinois," a wide list of industries, about 73 accounts.
- **Bachelor's preferred: Missing.** A.S., Engineering.
- **Iowa/Minnesota, on-site Cedar Rapids: Strong.** West Branch, IA.

**Call: Maybe, leaning reject.** He's local, with strong verified industrial sales growth and real mentoring, but the role is built on formally leading a team of KAMs and precon staff in construction services, and the resume shows neither.

Ranked recruiter fixes:
1. **Remove the contradiction between "direct the inside sales reps and warehouse lead" and "with no direct reports."** Keep the honest version in one place.
2. **Change the "SALES LEADERSHIP" banner.** Two lines below it, the summary says "informal." A skeptical screener reads that as overselling and discounts everything else.
3. **Show senior decision-maker contact.** The posting names it, and the page has nothing. Question for Tobi: has he sold to plant managers? (Answered in the fact bank; see fix 7.)
4. **Stop saying the leadership and territory facts three times.** Use the freed lines for posting items: presentations, forecasting process.
5. **Mirror the posting's market words.** "Midwest," "metals," "Client Relationship Management."
6. **Spell out the forecasting.** Question for Tobi: does he forecast his territory by account and review it with management? That answers "review and approve forecasts" better than a tag. (Answered in the fact bank: F-SALES-24, F-TOOL-09.)

---

## 4. Truth check (resume vs. fact bank)

Header and banner:
- Contact line: **Traced** (F-CON-01).
- **"SALES LEADERSHIP" (banner): Stronger than the fact. BLOCKER.**
  - The banner works as a professional title.
  - F-LEAD-15: "never a leadership title"; "Leadership is in his role, not his title."
  - F-LEAD-06: informal, no direct reports.
  - Nothing in the fact bank approves "Sales Leadership" as a headline.
- "Rep Development" (banner): **Traced** (F-LEAD-01, -02, -15).
- "Pricing Strategy" (banner): **Traced** (F-LEAD-06, go-to on pricing). Mild stretch; acceptable.
- "Account Growth" (banner): **Traced** (F-SALES-05, -07).

Professional Summary:
- "15 years at Standard Bearings … 10 in outside sales": **Traced** (Snapshot, F-JOB-01/02).
- "the Davenport branch's informal sales lead for about 8 years": **Traced** (F-LEAD-06).
- "Has mentored reps for 10 years": **Traced** (F-LEAD-15).
- "helped grow the branch from 3 to 6 people": **Traced** (F-BRANCH-01, exact approved wording; no GP figure used, which is correct).
- "Grew an Iowa and Illinois territory from under $500,000 to over $3 million": **Traced** (F-SALES-07, F-SALES-01, F-MKT-02).
- "sales up 35% over the last 12 months": **Traced** (F-SALES-01).
- "hit forecast each of the last two years": **Traced** (F-SALES-24; no tier or "exceeded").
- "Based in West Branch, Iowa": **Traced**.

Areas of Expertise:
- **"Sales Leadership": Stronger than the fact (borderline). Needs Tobi's decision.**
  - On its own, in a Director-of-Sales application whose key requirement is 3+ years "overseeing teams," the bare tag reads as formal leadership.
  - The fact bank supports informal leadership only, and no "Write" line covers this tag.
  - Honest option that keeps the ATS phrase: "Informal Sales Leadership." Or Tobi approves the bare tag in the voice.md form: "Would it be true if I said 'Sales Leadership' as a skill tag?" If yes, log it in the fact bank.
- "Rep Coaching and Development": **Traced** (F-LEAD-01, -02, -08, -15).
- "Sales Training": **Traced** (F-LEAD-01, F-LEAD-11).
- "Pricing and Sales Strategy": **Traced** (F-LEAD-06).
- "Territory Management": **Traced** (F-SALES-05, -07, F-MKT-01/02).
- "Key Account Growth": **Traced** (F-SALES-05, F-SALES-16).
- "Business Development": **Traced** (F-SALES-05, F-STR-01).
- "Proposals and Bids": **Traced** (F-SALES-26, F-STORY-14 proposal, F-STORY-09).
- "Contract and Pricing Negotiation": **Traced** (F-SALES-25 explicitly allows this tag).
- "Pipeline and Forecasting": **Traced** (F-TOOL-10 allows "pipeline" as a tag only; F-SALES-24, F-TOOL-09).
- "Industrial Customer Relationships": **Traced** (F-SALES-03).

Career Highlights:
- **"Branch leadership:" (lead-in): Stronger than the fact. BLOCKER** (fixed together with the next item). Another person holds the Branch Manager title and runs branch operations (F-LEAD-06). He doesn't lead the branch.
- **"direct the inside sales reps and warehouse lead on pricing, quoting, projects and delivery routes": Stronger than the fact. BLOCKER.**
  - F-LEAD-06 says they "follow his direction," but also: "Never write 'team lead,' 'managed' or 'supervised.'"
  - "Direct [people]" as a resume verb reads as supervision. It contradicts the "no direct reports" bullet and implies direct reports in exactly the application where that matters most.
  - It also blurs the scope: the warehouse lead follows him on delivery routes and freight billing, not pricing.
- "helped grow the Davenport branch from 3 to 6 people": **Traced** (F-BRANCH-01).
- "under $500,000 in 2016 to over $3 million": **Traced** (F-SALES-07).
- "Opened more than 50 of about 73 active accounts, which produce about 75% of sales": **Traced** (F-SALES-15, exact).
- "6 new accounts over $3,000 each in 2026": **Traced** (F-SALES-24).
- "Got a vendor to start making a better-designed roll-neck bearing whose failure does less damage": **Traced** (F-SALES-08).
- "$363,000 order, delivered about three months sooner and over $200,000 under the competing price": **Traced** (F-SALES-08, approved wording).

Professional Experience, Outside Sales:
- Job header, April 2016 – Present: **Traced** (F-JOB-01).
- Scope line (Iowa and Illinois; parts, repairs, programs, installed systems; manufacturing, food, mining, construction-materials, machine builders, ag co-ops): **Traced** (F-MKT-02/03/04/06/07, F-SALES-27, F-STORY-14, F-STORY-17).
- "Go-to person for pricing, quoting and sales strategy at the branch for about 8 years, with no direct reports": **Traced** (F-LEAD-06, approved wording).
- "Mentored reps for 10 years: trained an inside sales rep who then trained the next while overseeing the process …": **Traced, but the grammar misattributes it.** As written, the inside rep is the one "overseeing the process." The facts are fine (F-LEAD-15, -02, -01).
  - Unclear from the fact bank: whether the "three reps" (F-LEAD-01) overlap with the inside rep and the two outside reps. As written, it can read as six different people. Question for Tobi.
- "Wrote a coaching newsletter for newer reps, approved by management for 2027": **Traced** (F-LEAD-04, approved wording; not "publishes").
- "built an AI sales role-play practice tool (Copilot and Claude versions)": **Traced** (F-LEAD-10).
  - Nit: "and the quoting and itinerary tools other reps use" comes right after it, so a reader could take "other reps use" to cover the AI tool too. F-LEAD-10 forbids "used by the team." Separate the two.
- "the quoting and itinerary tools other reps use": **Traced** (F-BUILD-06).
- "Negotiate blanket orders, purchasing agreements and special pricing": **Traced** (F-SALES-25).
- "respond to municipal bids and bid on pricing contracts and capital projects": **Traced, slightly stronger in tense.** F-SALES-26 says "a few formal bids," and the approved wording is past tense ("responded to municipal bids"). Present tense implies routine bidding.
- "Sold at least six turnkey conveyor systems at $12,000–20,000 each, installed with a millwright crew": **Traced** (F-STORY-17).
- "sell repair and rebuild services alongside new parts": **Traced** (F-SALES-27).
- "Led a vendor-managed inventory program at a limestone mine from proposal through install as main contact between vendor and customer; two more departments asked for it": **Traced** (F-STORY-14).
- "Bring in manufacturers' application engineers, millwrights and customer engineers on larger projects": **Traced** (F-LEAD-05).

Professional Experience, Inside Sales:
- July 2011 – April 2016 and the duty line: **Traced** (F-JOB-02).
- "Started in the warehouse and on deliveries …, then moved to inside sales": **Traced** (F-JOB-02, follows the corrected order).
- Covering the warehouse after the lead retired: **Traced** (F-JOB-02).

Selected Projects:
- Bucket elevator: **Traced** (F-STORY-01, safe version).
- Reducer reliability: **Traced** (F-STORY-03, approved "more than six years"; no brand names, which is correct).
- Custom knife gate: **Traced** (F-STORY-05).

Technical Skills:
- Mechanical: **Traced** (F-TECH-01).
- Fluid power: **Traced** (F-TECH-11, -13, -14).
- Drives and controls (LS Electric, Leeson, Toshiba, SEW-EURODRIVE, Dart; sensors, limit switches, safety interlocks, encoders, motors): **Traced** (F-TECH-09, -15, F-STORY-05, -23, F-TECH-02/03). No Allen-Bradley, which is correct.
- Sales: **Traced** (F-LEAD-01, F-SALES-05, F-BUILD-03, F-STORY-24).
- Tools (P21 CRM, Microsoft 365, Excel/VBA, Fusion 360 prints): **Traced** (F-TOOL-01/02/03/04/06). No Salesforce, which is correct.

Education and Training:
- A.S. Engineering, no year: **Traced** (F-EDU-01).
- Continental 200 Series: **Traced** (F-EDU-03).
- Gates, Fenner, Global O-Ring and Seal, Dodge; WEG: **Traced** (F-EDU-03, -07, -08).
- MSHA Part 48 surface and underground; plant safety orientations: **Traced** (F-EDU-02, -06; "current" correctly not claimed).

Name and implication checks:
- Employer is always "Standard Bearings"; no Weimer anywhere. **Pass.**
- No customer named on the resume or in the letter. **Pass.**
- Leadership title implied: **Yes.** The "SALES LEADERSHIP" banner and the "Branch leadership:" lead-in.
- Direct reports implied: **Yes.** "direct the inside sales reps and warehouse lead."
- Formal people management implied: through the same two items. Otherwise mentoring is framed correctly.
- Construction estimating or construction-site leadership implied: **No** on the resume. ("bid on … capital projects" is distributor bidding and reads that way next to "Proposals and Bids.")
- Salesforce implied: **No.**

**Count: 3 items stronger than the fact (banner, "Branch leadership:" lead-in, "direct the …" clause), plus the borderline "Sales Leadership" tag. 0 Not found on the resume.**

---

## Cover letter (cover.json "body", plus the "title" field)

Truth:
- **"title" field: "Sales Leadership | Rep Development, Pricing Strategy and Account Growth": Stronger than the fact.** It's the same banner as the resume; fix both together.
- "I don't have a leadership title. For about 8 years I've been the informal sales lead at Standard Bearings' Davenport branch.": **Traced** (F-LEAD-06, -15). Honest; good.
- "The inside sales reps and our warehouse lead take direction from me on pricing, quoting, projects and delivery routes": **Traced in substance** (F-LEAD-06, "follow his direction"), but it lumps the two together. The warehouse lead follows him on delivery routes and freight billing, not pricing. Split it. It's acceptable in a letter that opens by saying he has no title.
- "I'm the person the branch comes to on sales strategy": **Traced** (F-LEAD-06).
- "Over that time the branch grew from 3 people to 6": **Traced** (F-BRANCH-01, softer than the approved wording; fine).
- Paragraph 2 (10 years mentoring; the inside rep chain; two outside reps; three reps in territory planning and cold calling; $500K→$3M; newsletter approved for 2027; AI role-play tool): **all Traced** (F-LEAD-15, -02, -01, F-SALES-05/07, F-LEAD-04, F-LEAD-10). The tool isn't claimed as used by others, which is correct.
- "Your customers are the plants I already call on: manufacturing, food, mining and metals, water": **Traced, but "water" is thin.**
  - Manufacturing, food, mining and metals are fine (F-MKT-03/04; steel mills, aluminum plants).
  - "Water" rests on "municipalities" (F-MKT-03) and one lost wastewater bid (F-STORY-10). Question for Tobi: does he sell to water or wastewater plants now? If not, say "municipalities" or drop it.
- **"I sell the way your seller/doer model describes.": Not found / stronger than the fact. BLOCKER.**
  - In construction services, seller/doer means the person who sells the work also delivers it.
  - Tobi sells turnkey conveyors and coordinates installation by a millwright crew (F-STORY-17). That's adjacent, not the same model, and the fact bank never mentions seller/doer.
  - The supporting examples that follow are traced.
- "I've sold turnkey conveyor systems installed with a millwright crew, I sell repairs and rebuilds alongside new parts, and I write proposals and bid on capital projects": **Traced** (F-STORY-17, F-SALES-27, F-SALES-26, F-STORY-14).
- "I haven't priced construction labor or worked in Salesforce": **Traced** (F-TOOL-02; Do-not-claim respected). Honest; good.
- **"I live in West Branch, about 30 minutes from Cedar Rapids": "30 minutes" is Not found. BLOCKER (small).** The fact bank has West Branch only. By the reviewer's estimate the drive is roughly 35–40 miles, closer to 40 minutes. Drop the number or have Tobi confirm it.

Implications:
- No leadership title claimed. The opener disclaims one. **Pass** (apart from the title field).
- Direct reports: "take direction from me" matches the fact and is framed by "no leadership title." **Pass.**
- Construction estimating or site leadership: explicitly disclaimed ("lean on your preconstruction and estimating leaders"). **Pass**, but the seller/doer line pulls the other way.
- Salesforce: explicitly disclaimed. **Pass.**

Other:
- The opener "the one thing my resume can't hide" is contradicted by paragraph 4, which names two more gaps.
- Two back-to-back three-part lists (paragraphs 2 and 3).
- Stock close.
- The letter doesn't mention plant managers (F-SALES-23), which answers a posting skill ("engaging senior decision-makers") the resume also misses.

---

## Combined fix list (ranked by impact)

1. **[Truth blocker · resume] Rewrite Highlight 1.**
   - Current: "Branch leadership: As the branch's informal sales lead, helped grow the Davenport branch from 3 to 6 people; direct the inside sales reps and warehouse lead on pricing, quoting, projects and delivery routes."
   - Why: "Branch leadership" and "direct" imply branch management and direct reports (F-LEAD-06: never managed or supervised, and another person is Branch Manager). It also contradicts "with no direct reports."
   - Proposed: "Informal sales lead at the Davenport branch for about 8 years, with no direct reports: the three inside sales reps take direction on quoting, pricing and projects, the warehouse lead on delivery routes and freight billing. Helped grow the branch from 3 to 6 people."
   - → Apply to 03_draft.md.
2. **[Truth blocker · resume + letter] Replace the "SALES LEADERSHIP | REP DEVELOPMENT, PRICING STRATEGY AND ACCOUNT GROWTH" banner** in 03_draft.md and the cover.json "title" field.
   - Why: it reads as a leadership title (F-LEAD-15), and it's a three-item list.
   - Proposed: "INDUSTRIAL SALES | REP MENTORING AND TERRITORY GROWTH."
   - → Apply.
3. **[Truth blocker · letter] Replace "I sell the way your seller/doer model describes."**
   - Why: not in the fact bank, and it overstates likeness to construction self-perform delivery.
   - Proposed: "The closest I've come to your seller/doer model is selling turnkey conveyor systems and coordinating the millwright crew that installs them. I also sell repairs and rebuilds alongside new parts, and I bid on capital projects."
   - → Apply.
4. **[Truth blocker · letter] "about 30 minutes from Cedar Rapids" isn't in the fact bank,** and it's likely nearer 40 minutes.
   - Proposed: "I live in West Branch, an easy drive to Cedar Rapids, and I'd welcome a conversation about the role."
   - → Apply, or **question for Tobi**: what's the real drive time?
5. **[Truth, borderline · resume] "Sales Leadership" tag.**
   - Default: change it to "Informal Sales Leadership." That's honest and keeps the ATS phrase.
   - Or ask Tobi: "Would it be true if I said 'Sales Leadership' as a skill tag, with the summary saying 'informal'?" If yes, log it in the fact bank.
   - → **Question for Tobi**, with the default applied until he answers.
6. **[ATS] Areas of Expertise has 11 items; the rule is 12–16.** Add truthful tags:
   - "Client Relationship Management" (F-SALES-03; the posting's exact phrase)
   - "Consultative Selling" (F-SALES-18)
   - "Revenue Growth" (F-SALES-01/07)
   - "Turnkey Project Sales" (F-STORY-17)
   - That makes 15. Optionally swap "Industrial Customer Relationships" for "Client Relationship Management" to stay at 14.
   - → Apply.
7. **[Recruiter/ATS] Fill the senior-decision-maker gap and remove a duplicate.**
   - The bullet "Go-to person for pricing, quoting and sales strategy at the branch for about 8 years, with no direct reports" is redundant once fix 1 is in.
   - Replace it with: "Sell on uptime and ROI to engineers and plant managers." (F-SALES-23, wording Tobi approved.)
   - Add the same idea to the letter's paragraph 3 if space allows.
   - → Apply.
8. **[AI tell · resume] Remove the repeated sentences and the identical lead-ins.**
   - Highlight 2 repeats the summary's $500K→$3M sentence. Replace it with: "Opened more than 50 of about 73 active accounts, which produce about 75% of sales; sales from accounts opened grew 53% in the last 12 months, plus 6 new accounts over $3,000 each in 2026." (F-SALES-15, F-SALES-24.)
   - Drop the "Territory growth:" and "Largest order:" lead-ins (and "Branch leadership:" goes with fix 1).
   - → Apply.
9. **[Letter] Fix the opener and the lumped direction line.**
   - "I'll be direct about the one thing my resume can't hide: I don't have a leadership title." → "I'll be direct: I don't have a leadership title."
   - "The inside sales reps and our warehouse lead take direction from me on pricing, quoting, projects and delivery routes" → "Our inside sales reps take direction from me on pricing, quoting and projects, and our warehouse lead on delivery routes and freight billing."
   - → Apply.
10. **[Truth nit · resume] Fix the dangling modifier in bullet 26.**
    - Proposed: "Mentored reps for 10 years: trained an inside sales rep, then oversaw that rep training the next; mentor two newer outside reps; trained three reps in territory planning and cold calling."
    - → Apply.
    - **Question for Tobi**: are the three reps (F-LEAD-01) different people from the inside rep and the two outside reps? If they overlap, word it so it doesn't read as six.
11. **[Truth nit · resume] Separate the AI tool from "other reps use"** (F-LEAD-10: never "used by the team").
    - Proposed: "Built the quoting and itinerary tools other reps use. Wrote a coaching newsletter for newer reps, approved by management for 2027, and built an AI sales role-play practice tool (Copilot and Claude versions)."
    - → Apply.
12. **[ATS] Add "Midwest" and "metals" to the scope line.**
    - Proposed: "Run a Midwest B2B territory in Iowa and Illinois for an industrial distributor, selling … to manufacturing, food, mining, metals and construction-materials plants, machine builders and agricultural cooperatives." (F-MKT-02, F-MKT-03.)
    - → Apply.
13. **[Truth nit · resume] "respond to municipal bids" → "responded to municipal bids"** (F-SALES-26: "a few"; approved wording is past tense).
    - → Apply.
14. **[Letter] "water" in the industry list rests on municipalities and one lost bid.**
    - → **Question for Tobi**: do you sell to water or wastewater plants now? If not, change it to "municipalities" or drop it.
15. **[Recruiter, space permitting] Add presentations and forecasting.**
    - Presentations: "Presented to large groups, bringing in product specialists" (F-LEAD-13).
    - Forecasting: "Forecast the territory by account and review it with management" (F-SALES-24, F-TOOL-09).
    - These answer "proposals and presentations" and "review … forecasts" without overclaiming.
    - → Apply if page 2 room allows (the Fit note shows page 2 at 85%).
16. **[AI tell · letter, low] Break up one of the two back-to-back three-part lists** (paragraphs 2 and 3), and swap the stock close for something specific.
    - → Apply after fixes 3, 4 and 9 settle the wording.
17. **[Verify at stage 05] Make sure draft line 1 ("Tobi Huebbe — Loenbro Director of Sales") doesn't render** on the PDF.

**Go/no-go note for Tobi (not a fix):** the truthful keyword ceiling is about 54% against a 70% target. The posting's core requirements are formal team leadership, preconstruction/estimating and Salesforce, and the honest resume can't cover them. The verdict above is "maybe, leaning reject." The letter's candor is the best asset for this application, so don't trade it for keyword matches.

## Resolution (12-22-2026)
- Applied 1–4, 6–13 and 16. Fix 5 default applied ("Informal Sales Leadership"). Lead-ins kept (shared template); the first label is now "Informal sales lead."
- Fix 15 skipped (space). The application-engineers bullet was cut so page 1 fits.
- Questions to Tobi: drive time; whether the three trained reps overlap the mentoring examples; current water/wastewater sales (dropped "water" from the letter until he answers).
- Render: resume page 1 at 98%, page 2 at 84%; letter fits one page; no widows. Check: passes.
- 12-22-2026: Tobi answered all three questions (F-LEAD-16 training chain, water/wastewater under F-MKT-03, drive time under F-CON-01). Mentoring bullet and letter paragraph 2 reworded so the people aren't counted twice; water and wastewater added; drive time set at 35–45 minutes.
