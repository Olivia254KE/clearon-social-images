# Clearon social schedule log

Note (2026-11-18 run 1): clearonlogistics.co.ke could not be reached from the session (web fetch blocked), so no article-specific figures were used. Facts below are standard trade definitions only. The Claude Docs content plan connector was not available; fallback article list used.

## Assets made in run 2026-12-08 06:51 (cloud scheduled task; 9 Dec Wednesday set)
Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Metricool not used. Claude Docs not read (rotation as in CLAUDE.md §5: Week 4 Wed = cost-of-choosing-clearing-agent-on-price-alone). No Buffer API keys: queues read and posts sent through the Buffer MCP connectors (plan.py --scheduled; publish.py schedule --via mcp).
Pages read this run: cost-of-choosing-clearing-agent-on-price-alone, china-cargo-arrival-mombasa-to-delivery, supplier-documents-checklist-china-to-kenya, container-transit-to-uganda-through-mombasa.
Lanes 9 Dec: costs/process, origin-neutral (A, B), China (C, D), transit Uganda (E). Example scenario: A (first this week).
Photos (all last used 1 Dec, 8 days before): docs-calculator_01 (A slide 1, Story A, A video hook), harbour-cranes-wide_01 (B, Story B, B video), yard-night_01 (C), ship-bow-portrait_01 (D strip), container-trailer-sky_01 (E). No new photos: unsplash.com, www.pexels.com and api.* still unreachable from this session (connection refused, HTTP 000); images.unsplash.com reachable but photos can't be found or licence-checked without the search pages.
- 9 A CAROUSEL + EXAMPLE SCENARIO, 6 slides `posters/2026-12-09_a_four-questions_01..06.jpg`, PDF `posters/docs/2026-12-09_a_four-questions.pdf`: "Picture this: two clearing quotes. One is much cheaper. Ask both agents the same 4 questions": Q1 what exactly is included (duty and levy estimates, agent fees, or both?) / why: some agents underestimate costs to win the business, then present the real figure once you're committed; Q2 if my duty estimate is wrong, whose problem is it? / why: a duty reassessment nobody warned you about; Q3 will you check documents and permits before my goods ship? / why: problems surface once cargo has arrived, when options are far more limited; Q4 will I hear from you during transit, proactively? / why: a cheap service often means only a final "your cargo is ready" message; CTA slide (paper): "Compare like for like", transparent itemised breakdown upfront. EXAMPLE badge on every slide; outline Q1–Q4 numerals, white "Why it matters" panels. Source: cost-of-choosing-clearing-agent-on-price-alone/. QA: fixed (slide 6 logo/footer contrast and spacing; question slides re-balanced before review; reviewer pass).
- 9 A video `posters/videos/2026-12-09_a_four-questions.mp4` (+ _cover.jpg): native 9:16 hook (docs-calculator_01) + slides 2–5; seed 20261210; wipe; piano; 7 s per slide; tagline "ITEMISED QUOTES · ANY ORIGIN"; 41.6 s; offset 5100. QA: pass.
- 9 B `posters/2026-12-09_b_compare-quote.jpg`: CTA "Get a quote you can actually compare": photo top, paper panel, dashed "ONE TOTAL / KES ??,???" card vs navy "ITEMISED" card (each cost its own line, what's included in writing), "Send us on WhatsApp: supplier's invoice and packing list, where it ships from, FCL/LCL/air", any-origin line. Source: cost-of-choosing… (itemised breakdown upfront). Lane: origin-neutral. QA: fixed (hard-edged logo scrim → feathered radial gradient).
- 9 B video `posters/videos/2026-12-09_b_compare-quote.mp4` (+ _cover.jpg): seed 20261211; wipe_up; maritime; no backdrop; tagline "ITEMISED · CLEARED AND DELIVERED"; 13.6 s; offset 5100. QA: fixed (re-rendered from the fixed still).
- 9 C `posters/2026-12-09_c_storage-clock.jpg`: DID YOU KNOW, "The clock starts at discharge": domestic cargo moves to the nominated CFS with free storage periods already running; free storage periods are short, so have documents prepared and your clearing agent ready before the ship docks. Night photo under navy gradient, teal stopwatch disc, white tip panel. Source: china-cargo-arrival-mombasa-to-delivery/ (FAQ + Step 1). Lane: China. QA: fixed (redone from scratch: the first version, a Jamhuri Day planning tip with a 12 Dec date tile, repeated the 5 Dec E tip and device).
- 9 D `posters/2026-12-09_d_quiz-coc.jpg`: A/B/C QUIZ, "Who provides the Certificate of Conformity for regulated products?" A supplier / B a KEBS-appointed inspection body (answer, in the caption) / C clearing agent; note: only regulated products need it; supplier still provides invoice, packing list and product data. Paper layout, colour logo, full-height ship photo strip. Source: supplier-documents-checklist-china-to-kenya/. Lane: China. QA: fixed (photo strip run full height; option width).
- 9 E `posters/2026-12-09_e_term-tr8.jpg`: TERM OF THE DAY, TR8 = Transit Inwards / Outwards Customs Declaration, the KRA declaration submitted for transit cargo (e.g. a container from Mombasa to Uganda) with the required bond; transit cargo must follow the authorised route and meet the applicable time limits. White term chip over photo, navy panel. Source: container-transit-to-uganda-through-mombasa/. Lane: transit (Uganda). QA: fixed (feathered scrim; alt text corrected).
- Stories `posters/stories/2026-12-09_a_four-questions_story.jpg` (IG sticker → cost-of-choosing page; cue "The 4 questions are in our guide · WhatsApp") QA: fixed (sticker zone widened to ~200 px); `posters/stories/2026-12-09_b_compare-quote_story.jpg` (IG sticker → wa.me) QA: fixed (2 rounds: scrim seam, sticker zone, then a feathered top edge; final round self-checked).
- Retry image `posters/2026-12-07_b_check-first_v3.jpg`: re-save of 7 Dec B v2 for the X retry. QA: pass.
Device note for variety: new devices today: outline Q1–Q4 numerals with "Why it matters" panels, ONE TOTAL vs ITEMISED cards, stopwatch disc, A/B/C quiz answer boxes, TR8 term chip.

## Scheduled this run (2026-12-08 06:51)
Quality gate: 15 new files (6 slides + PDF, B, C, D, E, 2 Stories, 2 videos + covers) + 1 retry image, 29 captions. One fresh reviewer agent, 2 rounds, then a self-checked fix to Story B. Passed first time: A slides 1–6, PDF, both videos, E's design, the retry image, and the A, B, D, Story and X captions. Dropped: none (first C replaced).
Buffer 2:
- Instagram 9 Dec 07:30 A REEL (6b178300fefd84487b3ea5ac); 08:00 Story A (sticker → cost-of-choosing UTM instagram 2026-12-09_a) (6b178300fefd84487b3ea5fc); 10:00 C (6b178300633bd0885bae71fc) → 10/10. Pending until slots free under the cap: 13:00 D, 18:00 B REEL, 18:30 Story B, 20:30 E.
- TikTok 9 Dec 07:30 A VIDEO (6b17832cfefd84487b3eba8a); 10:00 C (6b17832d2b7208a76144efd6); 13:00 D (6b17832efefd84487b3ebb4a); 18:00 B VIDEO (6b17832f8f7a00e624f18669); 20:30 E (6b17832f8f7a00e624f18699)
- Threads 9 Dec 07:30 A carousel (6) (6b178330633bd0885bae8f08); 10:00 C (6b178331b0e92e6cb1bf91c6); 18:00 B (6b178332b0e92e6cb1bf9271)
Buffer:
- X 9 Dec 08:00 link cost-of-choosing (6b17836b2b7208a761450618); 10:30 A (slides 1, 2, 3, 6) (6b17836c8f7a00e624f1958f); 12:00 C (6b17836d633bd0885bae9e27); 17:00 B (6b17836d633bd0885bae9e50); 20:00 retry of 7 Dec B (6b17836e2b7208a7614506bd). D is not on X today (its slot carries the retry).
- Facebook 9 Dec 08:00 Story A (6b17836eb0e92e6cb1bfa2f8); 10:00 link cost-of-choosing (6b1783702b7208a761450a56); 13:00 A carousel (6) (6b1783712b7208a761450ae8); 17:00 C (6b1783712b7208a761450b1e) → 10/10. Pending: 18:30 Story B, 20:00 B.
- LinkedIn 9 Dec 11:00 link cost-of-choosing (6b178372ca111b1e872b56ae); 13:00 A PDF document (6b178373fefd84487b3eda59); 17:00 B (6b1783738f7a00e624f19780)
All 23 posts accepted, no errors.
Failures:
- X 7 Dec 17:00 B (6b14e2448f3fff7d72ba5646, `posters/2026-12-07_b_check-first_v2.jpg`) errored at send time with Buffer "An unknown error has occurred". Handled: retried once with the image re-saved as `_v3` and the same caption, at X 9 Dec 20:00 (6b17836e2b7208a7614506bd); there was no free X slot on 8 Dec. Original left in place, not deleted.
- Older errors (IG 23 Nov, Threads 25 Nov, IG 29 Nov Story, IG 7 Dec Story A) were already handled in earlier runs.
- Cap fills (same session): 08:02 IG 9 Dec 13:00 D (6b178f76b0e92e6cb1c520af), 18:00 B REEL (6b178f77633bd0885bb4764e), FB 18:30 Story B (6b178f78ca111b1e87310d49); 10:03 IG 18:30 Story B (sticker wa.me) (6b17abcfee2d0d48821d8dac), FB 20:00 B (6b17abcf94f7f1d40f7bb78f); 13:04 IG 20:30 E (6b17d62215858faa63fc4d40). 9 Dec is now complete on every channel: IG 7 (incl. 2 Stories), TikTok 5, Threads 3, X 5, FB 6 (incl. 2 Stories), LinkedIn 3. All 29 posts accepted by Buffer. Every 8 Dec post checked so far (07:30–13:00 on IG/FB) published without error.

### Summary (run 2026-12-08 06:51)
1. Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Assets pushed in 0d70a0f; all 18 raw URLs returned 200.
2. Quality gate: 15 new files + 1 retry image, 29 captions; one fresh reviewer agent, 2 rounds, plus a final self-checked fix to Story B's scrim. Passed first time: A slides 1–6 + PDF, both videos, E's design, the retry image, and the A, B, D, Story and X captions. Changed: B and E scrims feathered (B video and cover re-rendered); C redone from scratch (the Jamhuri Day planning tip repeated 5 Dec E, so it became a "the clock starts at discharge" did-you-know); D photo strip extended to full height; Story A/B sticker zones widened; E alt text and FB link wording corrected. Dropped: none.
3. Slots filled for Wed 9 Dec, all 29: see "Scheduled this run" and the cap fills. A is a 6-slide EXAMPLE-scenario carousel (photo docs-calculator_01, "4 questions to ask both agents"), used as the IG/TikTok Reel (wipe, piano), the Threads and FB carousel, X slides 1–3 + 6, and the LinkedIn PDF. B is an itemised-quote CTA (harbour-cranes-wide_01) with a Reel (wipe_up, maritime). C is China free storage (yard-night_01), D is a China Certificate of Conformity quiz (ship-bow-portrait_01), E is TR8 Uganda transit (container-trailer-sky_01). Lanes: costs/process ×2, China ×2, transit ×1.
4. New creative: outline Q1–Q4 numerals with "Why it matters" panels, ONE TOTAL vs ITEMISED cards, stopwatch disc, A/B/C quiz answer boxes, TR8 term chip. Photos added: none (search hosts still blocked; see 8).
5. Failed posts: X 7 Dec 17:00 B ("unknown error"), retried once at X 9 Dec 20:00 with the image re-saved as _v3. No new failures.
6. Seasonal: none on 9 Dec. The planned Jamhuri reminder was dropped as a repeat of 5 Dec E. Jamhuri Day greeting card is due on Sat 12 Dec (card E).
7. Empty in the next 2 days: all of Thu 10 Dec, left for the 9 Dec 06:51 run (Week 4 Thu = importing-chemicals-into-kenya-nema / importing-telecommunications-equipment-into-kenya). Wed 9 Dec: none.
8. Owner action: the photo search hosts (unsplash.com, www.pexels.com, api.*) are still unreachable from this cloud session despite the 7 Dec allowlist change. Comment added to the open [ACTION NEEDED] issue #1. Note for the next runs: the free-photo pool is now thin (used 1 Dec or earlier: harbour-cranes-wide_01 and docs-calculator_01 are now used; remaining: port-sea-banner_01, yard-night-aerial_01, plus photos from 2 Dec onward as they age past 7 days).

## Assets made in run 2026-12-09 06:51 (cloud scheduled task; 10 Dec Thursday set)
Themes: Week 4 Thu = importing-chemicals-into-kenya-nema + importing-telecommunications-equipment-into-kenya. Lanes: sector ×2 (chemicals, telecom), China ×1, India ×1, origin-neutral gateway ×1. Pages read as text this run: the two Week 4 pages, shipping-from-china-to-kenya, vehicle-spare-parts-india-to-kenya.
- 10 A CAROUSEL, 6 slides `posters/2026-12-10_a_nema-first_01..06.jpg`, PDF `posters/docs/2026-12-10_a_nema-first.pdf`: "Register with NEMA before you import" (paint, solvents, chemicals). 01 who's covered (paints, solvents, industrial chemicals, oils and lubricants, agrochemicals named as hazardous categories in related NEMA schedules); 02 register first (NEMA warned unregistered importing is a criminal offence; regulations in force 4 Nov 2024); 03 what the application asks for (CAS number, HS code, toxicity data, environmental persistence, safety handling, registration status in country of origin; safety data from the supplier early); 04 transit through Kenya needs a separate transport permit + refundable deposit bond (+ prior informed consent where applicable); 06 WhatsApp CTA. Hook photo-free (navy, drawn hazard-diamond outline + flask icon); slides 2–5 light paper with outline numerals. Source: importing-chemicals-into-kenya-nema/. QA: fixed (round 1: hook photo container-doors-lowangle_01 repeated 3 Dec E's twin → made photo-free; slide 4 note overlapped the tiles; slide 6 spacing; orphaned "4").
- Story A `posters/stories/2026-12-10_a_nema-first_story.jpg`: native 9:16, photo-free, cue "4 things to know are in our guide · WhatsApp". QA: fixed (photo-free with the hook).
- 10 A video `posters/videos/2026-12-10_a_nema-first.mp4` (+ _cover.jpg): Story A as the 9:16 hook + slides 2–5; seed 20261211; wipe; pluck; 6.5 s; 39.1 s; offset 4850. QA: fixed (re-rendered after the slide fixes).
- 10 B `posters/2026-12-10_b_telecom-licence.jpg`: CTA "Importing phones or routers? Check your licence first." Fact: existing TEC and Vendor licence holders must separately apply for the new Communications Equipment Distributor (CED) Licence. Ask: product list, supplier's country, current CA licence. Photo yard-night-aerial_01 (top) + navy panel, 3-box ask card. Source: importing-telecommunications-equipment-into-kenya/. QA: fixed (CA/CED spelled out; colon in the closing line).
- Story B `posters/stories/2026-12-10_b_telecom-licence_story.jpg` (sticker → wa.me). QA: fixed (logo scrim; copy).
- 10 B video `posters/videos/2026-12-10_b_telecom-licence.mp4` (+ _cover.jpg): seed 20261212; wipe_up; ambient; 7 s; 13.6 s; offset 5100. QA: fixed (re-rendered from the fixed still).
- 10 C `posters/2026-12-10_c_china-air-sea.jpg`: THIS OR THAT, China air (urgent, high-value, lightweight or time-sensitive; electronics, fashion goods, medical supplies) vs sea FCL/LCL (bulk: furniture, machinery, building materials, commercial stock). Teal card, two white option rows with A/B discs over terminal-aerial_02. Source: shipping-from-china-to-kenya/. QA: fixed (logo on a navy chip).
- 10 D `posters/2026-12-10_d_spot-invoice.jpg`: SPOT THE MISTAKE, India spare parts invoice line "Auto parts · 1 lot"; hint: spare parts are spread across many HS codes. Answer in caption: vague descriptions such as "auto parts" invite queries; ask for an itemised invoice with part numbers, brand and quantity + matching packing list. Photo-free navy header with a file-search icon over a paper invoice. Source: vehicle-spare-parts-india-to-kenya/. QA: fixed (2 photo swaps rejected: container-stack-texture_01 used 3 Dec; port-sea-banner_01 = port-sea-panorama_01 used 4 Dec → photo-free).
- 10 E `posters/2026-12-10_e_qotd-gateway.jpg`: QUESTION OF THE DAY "Mombasa or JKIA: where does your cargo clear?" (we clear at both, delivery or pickup coordinated). Navy panel left + sts-crane-portrait_01 right. QA: pass.
- Link posts (X, FB, LinkedIn): importing-telecommunications-equipment-into-kenya (CA Type Approval scope, Trade Facilitation Platform, sequential chain). Note: the site's link-preview image for this page is the spare-parts picture (site metadata), not fixable from here.
Photos: yard-night-aerial_01, terminal-aerial_02, sts-crane-portrait_01 (all not used in the 7 days before). The free photo pool is now exhausted until 3 Dec's photos age out: 11 Dec can use photos last used 3 Dec (ship-crane-bluehour_01, container-stack-texture_01, terminal-aerial_01, container-doors_02/-lowangle_01, containers-dark-sky_01, terminal-topdown_01, terminal-carriers_01, container-canyon_01).
Device note: new devices today: drawn hazard diamond, 2-column check tiles, 3-box WhatsApp ask card, teal this-or-that option rows, invoice table with dashed hint box, split navy panel + portrait crane with gateway option rows.

## Scheduled this run (2026-12-09 06:51)
Quality gate: 17 files (6 slides + PDF, B, C, D, E, 2 Stories, 2 videos + covers) + 29 captions. One fresh reviewer agent, 3 rounds (round 3 = D only). Passed first time: slides 2, 3, 5, E, both video edits' structure, and the link, C, D, E, A (non-Reel) and B (FB/LinkedIn) captions. Dropped: none.
Buffer 2:
- Instagram 10 Dec 07:30 A REEL (6b18d48f6c8b830c75f84231); 08:00 Story A (sticker → NEMA guide UTM instagram 2026-12-10_a) (6b18d49be1411cd087749e5e); 10:00 C (6b18d49b6c8b830c75f84f38) → 10/10. Pending until the cap frees: 13:00 D, 18:00 B REEL, 18:30 Story B (sticker wa.me), 20:30 E.
- TikTok 10 Dec 07:30 A VIDEO (6b18d4c2e1411cd08774b8b0); 10:00 C (6b18d4c394ff6218563bd2bc); 13:00 D (6b18d4c39deff8d778e5fdd9); 18:00 B VIDEO (6b18d4c4ee4647a4ea56cec1); 20:30 E (6b18d4c503621d507166c22c)
- Threads 10 Dec 07:30 A carousel (6) (6b18d4dae1411cd08774c584); 10:00 C (6b18d4dbe1411cd08774c5b3); 18:00 B (6b18d4dc6c8b830c75f87aea)
Buffer:
- X 10 Dec 08:00 link telecom (6b18d4f894ff6218563bede3); 10:30 A (slides 1, 2, 4, 6) (6b18d4f9e1411cd08774ce30); 12:00 C (6b18d4f9ee4647a4ea56f042); 17:00 B (6b18d4fae1411cd08774ce84); 20:00 D (6b18d4fbee4647a4ea56f083)
- Facebook 10 Dec 08:00 Story A (6b18d52203621d507166f75a); 10:00 link telecom (6b18d52494ff6218563c050f); 13:00 A carousel (6) (6b18d5249deff8d778e63c3b); 17:00 C (6b18d52594ff6218563c058d) → 10/10. Pending: 18:30 Story B, 20:00 B.
- LinkedIn 10 Dec 11:00 link telecom (6b18d526ee4647a4ea570679); 13:00 A PDF document (6b18d5279deff8d778e63ee4); 17:00 B (6b18d5279deff8d778e63f1a)
All 23 posts accepted, no errors.
Failures: none new. Older errors (IG 23 Nov, Threads 25 Nov, IG 29 Nov Story, IG 7 Dec Story A, X 7 Dec B) were already handled in earlier runs.
- Cap fills (same session): 08:06 IG 10 Dec 13:00 D (6b18e1f2e1411cd0877b0fd0), IG 18:00 B REEL (6b18e1f39deff8d778ec5268), FB 20:00 B (6b18e1f394ff62185641ffae); 10:06 IG 18:30 Story B (sticker wa.me) (6b18fe02e4418da6b9f7d1db), FB 18:30 Story B (6b18fe033b428e50b400e82f); 13:05 IG 20:30 E (6b192807eb5b90a482002667). 10 Dec is now complete on every channel: IG 7 (incl. 2 Stories), TikTok 5, Threads 3, X 5, FB 6 (incl. 2 Stories), LinkedIn 3. All 29 posts accepted. Every 9 Dec post due by 13:00 published without error (no error posts on either account since 8 Dec).

### Summary (run 2026-12-09 06:51)
1. Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Assets pushed in 0a98cfa; all 17 raw URLs returned 200.
2. Quality gate: 17 files + 29 captions; one fresh reviewer agent, 3 rounds (round 3 = D only). Passed first time: A slides 2, 3, 5, E, and the link, C, D, E and B (FB/LinkedIn) captions. Changed: A hook and Story A made photo-free (the photo was the twin of 3 Dec E's); slide 4 overlap fixed; slide 6 spacing; B, Story B and the B captions now spell out CA/CED, with the comma splice fixed; Story B logo scrim; C logo on a navy chip; D made photo-free after two photo-reuse rejects; A Reel caption no longer says "swipe"; both videos re-rendered. Dropped: none.
3. Slots filled for Thu 10 Dec, all 29: A is a 6-slide carousel "Register with NEMA before you import" (chemicals sector, photo-free hook), used as the IG/TikTok Reel (wipe, pluck), the Threads and FB carousel, X slides 1/2/4/6 and the LinkedIn PDF. B is a telecom CTA "Check your licence first" (yard-night-aerial_01) with a Reel (wipe_up, ambient). C is China air or sea (this or that, terminal-aerial_02). D is India spare parts, spot the mistake (photo-free). E is Mombasa or JKIA, question of the day (sts-crane-portrait_01). Link posts: the telecom Type Approval guide. Lanes: sector ×2, China, India, gateway. No scenario today.
4. New creative: drawn hazard diamond, 2-column check tiles, 3-box WhatsApp ask card, teal this-or-that option rows, invoice table with a dashed hint box. Photos added: none (search hosts still blocked, issue #1).
5. Failed posts: none new.
6. Seasonal: none on 10 Dec. Jamhuri Day greeting card is due Sat 12 Dec (card E).
7. Empty in the next 2 days: all of Fri 11 Dec, left for the 10 Dec 06:51 run (Week 4 Fri = "Planning Q1 imports?" with shipping-from-china-to-kenya, shipping-from-india-to-kenya and the quote checklist). Thu 10 Dec: none. Photo pool: every library photo has been used in the last 7 days except those last used 3 Dec, which become free on 11 Dec (listed above).
8. Owner action: no new action. Still open: photo search hosts unreachable (issue #1). Note: the site's link-preview image for importing-telecommunications-equipment-into-kenya is the spare-parts picture (site SEO metadata); worth correcting on the website.

## Assets made in run 2026-12-10 06:51 (cloud scheduled task; 11 Dec Friday set)
Themes: Week 4 Fri = "Planning Q1 imports?" with shipping-from-china-to-kenya, shipping-from-india-to-kenya and the quote checklist. Lanes: India ×1 (A), China ×2 (B, E), Dubai ×1 (D), origin-neutral costs ×1 (C). Pages read as text this run: shipping-from-china-to-kenya, shipping-from-india-to-kenya, reading-a-clearing-agent-quote, shipping-from-dubai-to-kenya (also fetched: uk, landed-cost, CNY-2027; not used).
- 11 A CAROUSEL, 6 slides `posters/2026-12-11_a_q1-costs_01..06.jpg`, PDF `posters/docs/2026-12-11_a_q1-costs.pdf`: "Planning Q1 imports? Price the whole trip." 01 hook (ship-crane-bluehour_01 top band, navy panel, Freight/Clearance/Delivery chips); 02 Check 1 match the mode to the order (small urgent consignment → air may suit; 4 CBM non-urgent → compare LCL rates; container-load → FCL may suit); 03 Check 2 LCL is not automatically cheaper (minimum charges, origin handling, consolidation fees, destination handling; compare complete LCL cost with FCL); 04 Check 3 plan orders around container capacity (regular importers; drawn container with unused space); 05 Check 4 lowest freight rate ≠ lowest overall import cost (handling, transit time, customs requirements, cost of waiting); 06 WhatsApp CTA (proforma invoice + packing list; air/LCL/FCL, each cost on its own line). Slides 2–5 light paper with "Check N" tags. Source: shipping-from-india-to-kenya/. QA: fixed (r1: Check 1 "quote may not include…" repeated 2 Dec A → replaced; slide 5 re-laid out; slide 6 "proforma"; r2: the urgent-parts air example repeats 4 Dec B → "a small, urgent consignment").
- Story A `posters/stories/2026-12-11_a_q1-costs_story.jpg`: native 9:16 (ship-crane-bluehour_01 band, 4 check chips, cue "Full guide: tap the link · or WhatsApp us"), sticker → India page UTM instagram 2026-12-11_a. QA: fixed (chip 1 updated; hard scrim edge feathered).
- 11 A video `posters/videos/2026-12-11_a_q1-costs.mp4` (+ _cover.jpg): Story A as 9:16 hook + slides 2–5; seed 20261212; wipe; maritime; 6.5 s; 39.1 s; offset 4850. QA: fixed (re-rendered after slide/Story fixes).
- 11 B `posters/2026-12-11_b_china-quote.jpg`: CTA "Shipping from China in Q1? Your quote depends on 5 things": size and weight, air or sea, LCL or FCL, cargo type and handling, delivery point in Kenya; five numbered icon tiles; "Send these 5 on WhatsApp"; any-origin line. Photo container-stack-texture_01 top band. Source: shipping-from-china-to-kenya/ ("Shipping costs vary depending on…"). QA: fixed (navy corner scrim behind logo; origin line).
- Story B `posters/stories/2026-12-11_b_china-quote_story.jpg` (sticker → wa.me; image carries the number for FB). QA: fixed (feathered logo scrim, no hard edge).
- 11 B video `posters/videos/2026-12-11_b_china-quote.mp4` (+ _cover.jpg): seed 20261213; wipe_up; piano; tagline "FROM CHINA · CLEARED AND DELIVERED"; 7 s; 13.6 s; offset 5100. QA: fixed (re-rendered from fixed still).
- 11 C `posters/2026-12-11_c_myth-duty.jpg`: MYTH VS FACT, "Another clearing agent will get my duty and VAT lower" → duty, IDF, RDL and VAT are calculated the same way for the same goods whoever clears them; roughly identical across quotes; compare the agent's own fee and inclusions. terminal-aerial_01 top + diagonal teal fact panel. Question: "Which line on a clearing quote do you check first?" Source: reading-a-clearing-agent-quote/ (FAQ). QA: pass.
- 11 D `posters/2026-12-11_d_dubai-list.jpg`: QUESTION OF THE DAY "Buying from Dubai? What's on your list?" (electronics, textiles, spare parts, perfumes, machinery, wholesale retail goods). containers-dark-sky_01 top band, teal panel, white 2-column card. Source: shipping-from-dubai-to-kenya/. QA: fixed (r1 layout looked like 10 E → rebuilt).
- 11 E `posters/2026-12-11_e_fill-step.jpg`: FILL IN THE BLANK, China process steps 1–6 with step 5 blank (answer in caption: customs clearance in Kenya). Light photo-free 2×3 tile grid. Source: shipping-from-china-to-kenya/. QA: pass.
- Link posts (X, FB, LinkedIn): shipping-from-india-to-kenya; angle: accurate cargo details up front reduce the risk of avoidable quotation adjustments + which Incoterm your supplier quotes. QA: fixed (r1 overlapped B's "send 5 things").
Photos: ship-crane-bluehour_01, container-stack-texture_01, terminal-aerial_01, containers-dark-sky_01 (all last used 3 Dec). New devices: "Check N" mode-match rows with answer pills, cost stack + compare panel, drawn part-filled container, rate ≠ total bar, five icon tiles, diagonal myth/fact split, teal panel with white goods card, step grid with dashed blank tile.
Note: tools/plan.py's "photos free" list misses usage logged on lines without an ISO date (e.g. "Photos (all last used 1 Dec…)" and summary lines), so it reported 9 Dec photos as free. This run checked photo use by LOG section instead. Not changed in this run.

## Scheduled this run (2026-12-10 06:51)
Quality gate: 12 images + PDF + 2 videos/covers + 29 captions; one fresh reviewer agent, 3 rounds. Passed first time: A slides 1, 3, 4, C, E; captions B, C, D, E. Dropped: none.
Buffer 2:
- Instagram 11 Dec 07:30 A REEL (6b1a260d263843d08b3dac50); 08:00 Story A (sticker → India guide) (6b1a260e563a660e2798f627); 10:00 C (6b1a265edaef79825d7982bd) → 10/10. Pending until the cap frees: 13:00 D, 18:00 B REEL, 18:30 Story B, 20:30 E.
- TikTok 11 Dec 07:30 A VIDEO (6b1a260ddaef79825d796c17); 10:00 C (6b1a265eea9a707d3941d25c); 13:00 D (6b1a267b263843d08b3dc533); 18:00 B VIDEO (6b1a2642263843d08b3dbd88); 20:30 E (6b1a267c263843d08b3dc53b)
- Threads 11 Dec 07:30 A carousel (6) (6b1a260fea9a707d3941b369); 10:00 C (6b1a265fc0e3979f17c4f645); 18:00 B (6b1a2642c0e3979f17c4ebde)
Buffer:
- X 11 Dec 08:00 link India (6b1a267cea9a707d3941d89b); 10:30 A (slides 1, 2, 5, 6) (6b1a262cdaef79825d797337); 12:00 C (6b1a265fdaef79825d7982c5); 17:00 B (6b1a2643daef79825d797d30); 20:00 D (6b1a267bc0e3979f17c4fbfb)
- Facebook 11 Dec 08:00 Story A (6b1a260ec0e3979f17c4d880); 10:00 link India (6b1a267fea9a707d3941dc31); 13:00 A carousel (6) (6b1a262ceaf8fcd7aca33b79); 17:00 C (6b1a2660daef79825d7982c7) → 10/10. Pending: 18:30 Story B, 20:00 B.
- LinkedIn 11 Dec 11:00 link India (6b1a2680daef79825d798992); 13:00 A PDF document (6b1a262dea9a707d3941c565); 17:00 B (6b1a2644c0e3979f17c4ec41)
All 23 posts accepted, no errors.
Failures: none new (no error posts on either account). Older errors were already handled in earlier runs.
- Cap fills (same session): 08:03 IG 11 Dec 13:00 D (6b1a327edaef79825d7c33b7), IG 18:00 B REEL (6b1a327f563a660e279bef45), FB 18:30 Story B (6b1a327feaf8fcd7aca61e1a). Today's 07:30 IG Reel and 08:00 Stories published without error.
- Cap fills: 10:02 IG 18:30 Story B (sticker wa.me) (6b1a4e86263843d08b47bd62), FB 20:00 B (6b1a4e87c0e3979f17cef8cd). FB 11 Dec complete. No error posts on either account (checked 10:02).
- Cap fill: 13:03 IG 20:30 E (6b1a78def8bdb4a1b1c94383). 11 Dec is now complete on every channel: IG 7 (incl. 2 Stories), TikTok 5, Threads 3, X 5, FB 6 (incl. 2 Stories), LinkedIn 3. All 29 posts accepted. No error posts on either account for 9–11 Dec (checked 13:03).

### Summary (run 2026-12-10 06:51)
1. Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Assets pushed in f49deae; all 17 raw URLs returned 200.
2. Quality gate: 12 images + PDF + 2 videos/covers + 29 captions; one fresh reviewer agent, 3 rounds. Passed first time: A slides 1, 3, 4, C, E, and the B, C, D, E captions. Changed: A Check 1 replaced twice (the quote-scope fact repeated 2 Dec A, then the urgent-parts air example repeated 4 Dec B; it is now "match the mode to the order"); slide 5 re-laid out; slide 6 now says proforma invoice; B and Story B logo scrims added and feathered; Story A scrim edge feathered; D rebuilt (it looked like 10 E); link posts given a new angle (avoidable quote adjustments, Incoterm) because they overlapped B; C question freshened; alt text updated to match. Dropped: none.
3. Slots filled for Fri 11 Dec, all 29: see "Scheduled this run" and the cap fills. A is a 6-slide carousel "Planning Q1 imports? Price the whole trip" (India lane, ship-crane-bluehour_01 hook), used as the IG/TikTok Reel (wipe, maritime), the Threads and FB carousel, X slides 1/2/5/6 and the LinkedIn PDF. B is a China CTA "Your quote depends on 5 things" (container-stack-texture_01) with a Reel (wipe_up, piano). C is a myth vs fact on duty/VAT being the same whoever clears (terminal-aerial_01). D is a Dubai question of the day (containers-dark-sky_01). E is a China process fill-in-the-blank (photo-free). Link posts: India freight guide. No scenario today.
4. New creative: mode-match rows with answer pills, LCL cost stack, drawn part-filled container, five icon tiles, diagonal myth/fact split, teal panel with white goods card, step grid with dashed blank. Photos added: none (search hosts still blocked, issue #1).
5. Failed posts: none new.
6. Seasonal: none on 11 Dec. The Jamhuri Day greeting card is due Sat 12 Dec (card E). Chinese New Year 2027 (6 Feb) "order before factories close" posts start from late December.
7. Empty in the next 2 days: all of Sat 12 Dec, left for the 11 Dec 06:51 run (Jamhuri Day: greeting card as E). Fri 11 Dec: none. Photo pool for 12 Dec: photos last used 4 Dec become free (terminal-topdown_01, container-canyon_01, port-sea-panorama_01/banner_01, terminal-aerial-overcast_01, cranes-sky_01, bulker-golden-hour_01, ship-tugs_01/-wide_01, crane-containers-sky_01, air-night-apron_01); plan.py's "free" list is unreliable (see the note above).
8. Owner action: no new action. Still open: photo search hosts unreachable (issue #1).


## Assets made in run 2026-12-11 06:51 (cloud scheduled task; 12 Dec Saturday set, Jamhuri Day)
Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Metricool not used. Claude Docs not read (Week 4 has no Saturday entry; lane cycling per CLAUDE.md §5). No Buffer API keys: queues read and posts sent through the Buffer MCP connectors (plan.py --scheduled; publish.py schedule --via mcp).
Pages read this run: importing-from-india-to-kenya-products-and-rules, the-most-expensive-decision-youll-make-isnt-choosing-a-shipping-company-its-choosing-when-to-place-your-order, common-mistakes-when-shipping-from-china-to-kenya-and-how-to-avoid-them, clearing-agent-for-solar-energy-equipment-kenya, clearing-agent-icd-nairobi (also fetched, unused: solar-equipment-import-kenya, sitemap).
Lanes 12 Dec: India (A), China (B), sector: solar (C), gateway: ICD Nairobi (D), seasonal: Jamhuri Day (E). Link posts: China (common mistakes).
Photos (none used 5–11 Dec): ship-tugs_01 (A hook, Story A, A video hook), crane-containers-sky_01 (B, Story B), terminal-topdown_01 (C right strip), terminal-carriers_01 (D top band), bulker-golden-hour_01 (E, native crop). No new photos added (search hosts still unreachable, issue #1).
- 12 A CAROUSEL, 6 slides `posters/2026-12-12_a_india-rules_01..06.jpg`, PDF `posters/docs/2026-12-12_a_india-rules.pdf`: "Importing from India? The product decides the rules". 02 pharmaceuticals (Pharmacy and Poisons Board registration; import permit per consignment; local representative; plan months ahead); 03 motorcycles/vehicles/auto parts (age, valuation, incentive rules; assembly kits vs complete units; new-versus-used policy, counterfeit risk); 04 machinery (classification, certification or exemption routes; used units attract valuation scrutiny; incentive schemes); 05 steel/building materials (conformity certificates; steel duty changed through regional stays, confirm at HS level); 06 WhatsApp CTA (teal-to-navy). Slides 2–5: paper with a tabbed "PRODUCT n OF 4" folder card. Source: importing-from-india-to-kenya-products-and-rules/. QA: fixed (r1: navy corner scrim behind the hook logo).
- Story A `posters/stories/2026-12-12_a_india-rules_story.jpg`: native 9:16, 4 product chips, cue "Full guide: tap the link · or WhatsApp us"; sticker → India products page UTM instagram 2026-12-12_a. QA: fixed (r2: hard scrim edge → radial fade).
- 12 A video `posters/videos/2026-12-12_a_india-rules.mp4` (+ _cover.jpg): Story A hook + slides 2–5; seed 20261213; wipe_up; pluck; 6.5 s; 39.1 s; offset 4850; headline "Product decides the rules". QA: fixed (re-rendered after the Story fix).
- 12 B `posters/2026-12-12_b_order-when.jpg`: CTA "Ordering Q1 stock from China? Decide when, not just what": three decision bars (what to buy / how to ship it: sea, air, consolidation or a dedicated shipment / when to place the order, often gets the least attention, teal) + WhatsApp ask (product, supplier's city, date you need it in stock). Sources: the-most-expensive-decision… (three decisions), common-mistakes-when-shipping-from-china… #8 (plan around your sales cycle; air when timing is critical, caption only). QA: pass.
- Story B `posters/stories/2026-12-12_b_order-when_story.jpg` (sticker → wa.me; number in image for FB). QA: pass.
- 12 B video `posters/videos/2026-12-12_b_order-when.mp4` (+ _cover.jpg): seed 20261214; wipe; maritime; 7 s; 13.6 s; offset 5100; tagline "FROM CHINA · PLANNED AROUND YOUR STOCK DATE". QA: pass.
- 12 C `posters/2026-12-12_c_solar-regulators.jpg`: DID YOU KNOW, "One solar shipment can involve 4 regulators": KRA duty and levies, KEBS conformity, EPRA vendor licensing, NEMA battery take-back (EPR) rules; missing any one can hold an otherwise compliant shipment. Paper layout, right photo strip with teal sun disc, 2×2 icon tiles. Source: clearing-agent-for-solar-energy-equipment-kenya/. QA: fixed (r1: hub layout had empty cards and looked like B → redesigned; "EPR" explained).
- 12 D `posters/2026-12-12_d_icd-free-days.jpg`: THIS OR THAT, "Clearing at ICD Nairobi: when do your free demurrage days start?" A carrier haulage (Through B/L): typically at ICD discharge; B merchant haulage: can start at Mombasa discharge, rail transit eats into them. Teal panel, twin route tracks with a timer marker. Source: clearing-agent-icd-nairobi/. QA: fixed (r1: spacing, logo scrim).
- 12 E `posters/2026-12-12_e_jamhuri-day.jpg`: Jamhuri Day greeting (12 December; "From all of us at Clearon Logistics, to every Kenyan business that trades with the world"), Kenyan flag-colour bar, no closure claims. QA: fixed (r1: first crop of ship-pink-sky_01 was mostly empty sky and the flag bar sat on the ship → bulker-golden-hour_01).
- Link posts (X, FB, LinkedIn): common-mistakes-when-shipping-from-china-to-kenya-and-how-to-avoid-them (9 mistakes, "most shipping problems are avoidable").
Device note: new devices today: tabbed product folder cards, three decision bars with the third highlighted, side photo strip with sun disc + icon tiles, twin haulage tracks with timer marker, flag-colour bar greeting.

## Scheduled this run (2026-12-11 06:51)
Quality gate: 12 images + PDF + 2 videos/covers + 29 captions; one fresh reviewer agent, 3 rounds. Passed first time: A slides 2–6, B, Story B, both videos (B), PDF, 28 of 29 captions. Changed: A hook scrim; Story A scrim (twice) and A video re-render; C redesigned; D spacing + scrim; E new photo; IG/TikTok A caption ("Watch", "Save this Reel"); E alt text corrected. Dropped: none.
Buffer 2:
- Instagram 12 Dec 07:30 A REEL (6b1b76f2f8a960ad80e81861); 08:00 Story A (6b1b770d8bef3245b355926a); 10:00 C (6b1b770dd26164b7b9e5bbdf) → 10/10.
- TikTok 12 Dec 07:30 A VIDEO (6b1b770ed26164b7b9e5bc20); 10:00 C (6b1b770e661563a3c281ec9a); 13:00 D (6b1b770f623bb2854046e25b); 18:00 B VIDEO (6b1b773a04d05f6a736c014f); 20:30 E (6b1b773bd26164b7b9e5bffc)
- Threads 12 Dec 07:30 A carousel (6) (6b1b773c623bb2854046eed8); 10:00 C (6b1b773d04d05f6a736c0153); 18:00 B (6b1b773d8bef3245b3559ad9)
Buffer:
- X 12 Dec 08:00 link China mistakes (6b1b7755623bb2854046f659); 10:30 A (slides 1, 2, 5, 6) (6b1b7755661563a3c281f7ec); 12:00 C (6b1b7756623bb2854046f661); 17:00 B (6b1b77568bef3245b355a0ca); 20:00 D (6b1b7757661563a3c281f7ed)
- Facebook 12 Dec 08:00 Story A (6b1b777d04d05f6a736c07ac); 10:00 link (6b1b777e8bef3245b355a3ac); 13:00 A carousel (6) (6b1b777ed26164b7b9e5c8f4); 17:00 C (6b1b777ff8a960ad80e82701) → 10/10.
- LinkedIn 12 Dec 11:00 link (6b1b7780d26164b7b9e5c8f6); 13:00 A PDF document (6b1b77818bef3245b355a417); 17:00 B (6b1b7781623bb2854046f868)
Pending until the cap frees (same session): IG 13:00 D, 18:00 B REEL, 18:30 Story B, 20:30 E; FB 18:30 Story B, 20:00 B.
All 25 posts accepted, no errors. Failures: none new (the error posts in both accounts are from 23 Nov–7 Dec and were handled in earlier runs).
- Cap fills: 08:06 IG 12 Dec 13:00 D (6b1b84d704d05f6a736f2428), IG 18:00 B REEL (6b1b84d8661563a3c285517d), FB 18:30 Story B (6b1b84d9623bb285404a4c27). Today's 07:30 IG Reel and 08:00 Stories published without error.
- Cap fills: 10:06 IG 12 Dec 18:30 Story B (sticker wa.me) (6b1ba0f3d26164b7b9f0c089), FB 20:00 B (6b1ba0f38bef3245b3613ef7). FB 12 Dec complete. No error posts on either account (checked 10:06).
- Cap fill: 13:06 IG 12 Dec 20:30 E (6b1bcb1de8ba298c78b5638a). 12 Dec is now complete on every channel: IG 7 (incl. 2 Stories), TikTok 5, Threads 3, X 5, FB 6 (incl. 2 Stories), LinkedIn 3. All 29 posts accepted. No error posts on either account for 10–12 Dec (checked 13:06).

### Summary (run 2026-12-11 06:51)
1. Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Assets pushed in fc0298e; all 17 raw URLs returned 200.
2. Quality gate: 12 images + PDF + 2 videos/covers + 29 captions; one fresh reviewer agent, 3 rounds. Passed first time: A slides 2–6, B, Story B, the B video, the PDF, and 28 of 29 captions. Changed: A hook logo scrim; Story A scrim made a soft radial fade (2 rounds) and the A video re-rendered; C redesigned (empty hub cards, looked like B; "EPR" explained); D spacing and logo scrim; E re-shot on bulker-golden-hour_01 (the first crop was mostly empty sky and the flag bar collided with the ship); IG/TikTok A caption ("Watch", "Save this Reel"); IG/TikTok C/D/E questions moved above the contact line; E alt text corrected. Dropped: none.
3. Slots filled for Sat 12 Dec, all 29 (see "Scheduled this run" and the cap fills). A: 6-slide carousel "Importing from India? The product decides the rules" (India lane, ship-tugs_01 hook), used as the IG/TikTok Reel (wipe_up, pluck), the Threads and FB carousel, X slides 1/2/5/6 and the LinkedIn PDF. B: China CTA "Decide when, not just what" (crane-containers-sky_01) with a Reel (wipe, maritime). C: did you know, solar's 4 regulators (sector; terminal-topdown_01 strip). D: this or that, ICD Nairobi free demurrage days under carrier vs merchant haulage (gateway; terminal-carriers_01). E: Jamhuri Day greeting (bulker-golden-hour_01). Link posts: China common-mistakes guide. No scenario today.
4. New creative: tabbed product folder cards, three decision bars with the third highlighted, side photo strip with a sun disc and icon tiles, twin haulage tracks with a timer marker, flag-colour bar greeting. Photos added: none (search hosts still blocked, issue #1).
5. Failed posts: none new.
6. Seasonal: Jamhuri Day greeting card (12 Dec, E on IG/TikTok), no closure claims. Next: Christmas/Boxing Day (25–26 Dec) planning reminders in the week before; Chinese New Year 2027 (6 Feb) "order before factories close" posts from late December.
7. Empty in the next 2 days: all of Sun 13 Dec, left for the 12 Dec 06:51 run (Sunday recap carousel from the 7–12 Dec tips). Sat 12 Dec: none.
8. Owner action: no new action. Still open: photo search hosts unreachable (issue #1). Note: the background timer for the cap fills is limited to 2 h per wait, so one wait had to be restarted (no effect on posts).

## Assets made in run 2026-12-12 06:51 (cloud scheduled task; 13 Dec Sunday set)
Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Metricool not used. Claude Docs not read (Sunday recap; rotation as in CLAUDE.md §5). No Buffer API keys: queues read and posts sent through the Buffer MCP connectors (plan.py --scheduled; publish.py schedule --via mcp).
Pages read this run: sourcing-from-china-kenyan-importers, china-cargo-arrival-mombasa-to-delivery, vehicle-spare-parts-india-to-kenya, reading-a-clearing-agent-quote, clearing-agent-for-solar-energy-equipment-kenya (recap re-checks), transit-cargo-through-kenya, how-to-track-your-shipment-from-china-to-kenya-a-complete-guide-2026, india-to-kenya-freight-guide-fcl-lcl-air, how-to-calculate-landed-cost-in-kenya, freight-forwarder-vs-clearing-agent-kenya, sitemap.
Lanes 13 Dec: recap, mixed (A); transit Uganda/Rwanda/DRC (B); China (C); India (D); costs (E). Link posts: process (freight forwarder vs clearing agent).
Photos (none used 7–12 Dec): container-canyon_01 (A hook, Story A, A video hook), container-doors_02 (C top band), cranes-sky_01 (D full bleed). B, Story B and E have no photo. No new photos added (search hosts still unreachable, issue #1). Note: plan.py missed photo uses logged without ISO dates (e.g. port-dusk-ships_01 on 7 Dec, the 8 Dec photos); check LOG prose too.
- 13 A SUNDAY RECAP CAROUSEL, 7 slides `posters/2026-12-13_a_week-tips_01..07.jpg`, PDF `posters/docs/2026-12-13_a_week-tips.pdf`. Hook: container-canyon_01 top band, navy fade, 5-tip grid, "Save it" + Swipe. Tip slides: light paper, navy headline card with ghost number and icon tile, body line, white DO THIS box, source line. Slide 7: teal-to-navy WhatsApp CTA. Tips restated as first posted:
  - Mon 7 Dec E catalogue photos aren't proof, order a sample (sourcing-from-china-kenyan-importers/);
  - Wed 9 Dec C the clock starts at discharge, free storage periods short (china-cargo-arrival-mombasa-to-delivery/);
  - Thu 10 Dec D "Auto parts · 1 lot" invites queries, itemised invoice (vehicle-spare-parts-india-to-kenya/);
  - Fri 11 Dec C duty, IDF, RDL and VAT the same whoever clears, compare the agent's own fee (reading-a-clearing-agent-quote/);
  - Sat 12 Dec C one solar shipment, 4 regulators incl. NEMA battery take-back (EPR) (clearing-agent-for-solar-energy-equipment-kenya/).
  QA: fixed (r1: slide 3 CFS spelled out, slide 5 icon/indent + second line, slide 6 EPR wording, slide 7 progress-line contrast; r2: slide 6 balance).
- 13 A video `posters/videos/2026-12-13_a_week-tips.mp4` (+ _cover.jpg): Story A hook + slides 2–6; seed 20261214; wipe_up; piano; 6.5 s; 45.6 s; offset 4850; headline "5 tips from this week". QA: fixed (re-rendered twice after the Story A scrim fixes).
- 13 B `posters/2026-12-13_b_transit-file.jpg`: CTA "4 things your transit file needs" (cargo for Uganda, Rwanda or the DRC): photo-free paper layout, vertical dashed route spine from a MOMBASA label, 4 numbered stops (RCTG transit bond, executed in the destination country and accepted by KRA; destination entry declaration lodged in advance; KRA road manifest (C2); agent with an active RCTG bond in ASYCUDA), navy border stop "missing any one can hold your cargo here", WhatsApp ask (B/L or booking, destination city, consignee's country). Source: transit-cargo-through-kenya/. Lane: transit. QA: fixed (r1: photo-band version looked like 12 Dec B → r2: 2×2 paper tiles looked like 12 Dec C → r3: route spine; pass).
- 13 B video `posters/videos/2026-12-13_b_transit-file.mp4` (+ _cover.jpg): seed 20261215; wipe; maritime; no backdrop; tagline "TRANSIT TO UGANDA · RWANDA · DRC"; 7 s; 13.6 s; offset 5100. QA: fixed (re-rendered from final B).
- 13 C `posters/2026-12-13_c_track-number.jpg`: QUICK TIP "Track it by the container number": container-doors_02 top band, white tracking search-bar mock-up with status chips (departed port, in transit, arrived at Mombasa, customs cleared), B/L and AWB line, plan tax and port fee payments. Source: how-to-track-your-shipment-from-china-to-kenya-a-complete-guide-2026/. Lane: China. QA: fixed (logo scrim, then feathered).
- 13 D `posters/2026-12-13_d_india-modes.jpg`: QUICK POLL "FCL, LCL or air: which is yours?" (shipping from India): full-bleed cranes-sky_01 under a navy gradient, three glass rows A FCL steady larger volumes / B LCL smaller or mixed volumes / C Air urgent, high-value or time-critical cargo. Source: india-to-kenya-freight-guide-fcl-lcl-air/. Lane: India. QA: fixed (r1: three white mode cards repeated 8 Dec B device and "priced by chargeable weight" repeated a Nov fact → redesigned; r2: headline contrast).
- 13 E `posters/2026-12-13_e_term-rdl.jpg`: TERM OF THE DAY RDL, Railway Development Levy: 2% of CIF value (CIF × 2% chips), up from 1.5% under the Tax Laws Amendment Act 2024 effective Dec 2024; IDF currently 2.5% (confirm current rate); together add 4.5% before duty and VAT; neither avoidable on a standard commercial import. Teal, navy logo chip. Source: how-to-calculate-landed-cost-in-kenya/. Lane: costs. QA: fixed (r1: the first version, CIF value, repeated the 21 Nov term → RDL).
- Stories `posters/stories/2026-12-13_a_week-tips_story.jpg` (IG sticker → reading-a-clearing-agent-quote UTM instagram 2026-12-13_a; "Save it" eyebrow, footer number for FB) and `posters/stories/2026-12-13_b_transit-file_story.jpg` (IG sticker → wa.me; warning stop carries "Send your B/L on WhatsApp"). QA: fixed (Story A logo scrim feathered; Story B rebuilt with B).
- Link posts (X, FB, LinkedIn): freight-forwarder-vs-clearing-agent-kenya (forwarder moves the cargo, clearing agent gets it released; only a KRA-licensed agent lodges declarations via iCMS).
Device note: new devices today: paper tip cards with ghost numbers + DO THIS box, vertical route spine with numbered stops and a border stop, tracking search-bar mock-up with status chips, full-bleed photo with glass A/B/C rows, CIF × rate formula chips.

## Scheduled this run (2026-12-12 06:51)
Quality gate: 13 images + PDF + 2 videos/covers + 29 captions; one fresh reviewer agent, 3 rounds. Passed first time: slides 1, 2, 4; captions except A (EPR wording), Threads C, IG/TikTok D, LinkedIn B, E. Changed: see QA notes above. Dropped: none (the CIF term was replaced by RDL).
Buffer 2:
- Instagram 13 Dec 07:30 A REEL (6b1ccb23bc9ba00e32472dff); 08:00 Story A (6b1ccb24f30f22d706a687cb); 10:00 C (6b1ccb24bc9ba00e32472e08) → 10/10. Pending until the cap frees (same session): 13:00 D, 18:00 B REEL, 18:30 Story B, 20:30 E.
- TikTok 13 Dec 07:30 A VIDEO (6b1ccb466424bceeb2f84564); 10:00 C (6b1ccb47bc9ba00e324736fa); 13:00 D (6b1ccb476424bceeb2f8459a); 18:00 B VIDEO (6b1ccb48e4127730e13e61a5); 20:30 E (6b1ccb49bc9ba00e324736fd)
- Threads 13 Dec 07:30 A carousel (7) (6b1ccb666424bceeb2f8468c); 10:00 C (6b1ccb676424bceeb2f8468d); 18:00 B (6b1ccb67bc9ba00e32473de9)
Buffer:
- X 13 Dec 08:00 link forwarder vs agent (6b1ccb85f30f22d706a69917); 10:30 A (slides 1, 2, 5, 7) (6b1ccb86f30f22d706a69919); 12:00 C (6b1ccb86e4127730e13e6ce0); 17:00 B (6b1ccb87669944ad5fb304d5); 20:00 D (6b1ccb87bc9ba00e32474532)
- Facebook 13 Dec 08:00 Story A (6b1ccbb9eb81417f37ebcc10); 10:00 link (6b1ccbbb6424bceeb2f85b3a); 13:00 A carousel (7) (6b1ccbbc669944ad5fb31110); 17:00 C (6b1ccbbceb81417f37ebcc19) → 10/10. Pending: 18:30 Story B, 20:00 B.
- LinkedIn 13 Dec 11:00 link (6b1ccbbdbc9ba00e32474adc); 13:00 A PDF document (6b1ccbbe669944ad5fb31120); 17:00 B (6b1ccbbe6424bceeb2f85b44)
All 23 posts accepted, no errors. Failures: none new (error posts in both accounts are from 23 Nov–7 Dec and were handled in earlier runs).
- Cap fills: 08:05 IG 13 Dec 13:00 D (6b1cd627bc9ba00e32499866), IG 18:00 B REEL (6b1cd628f30f22d706a8badd), FB 18:30 Story B (6b1cd628eb81417f37ede5d5). FB 20:00 B refused by the 10/10 cap (no post created), retried after 10:00. Today's 07:30 IG Reel and 08:00 Stories published without error.
- Cap fills: 10:05 IG 13 Dec 18:30 Story B (sticker wa.me) (6b1cf235e4127730e147c126), FB 20:00 B (6b1cf235bc9ba00e3250477e). FB 13 Dec complete. IG 20:30 E pending until after 13:00.
- Cap fill: 13:05 IG 13 Dec 20:30 E (6b1d1c64f30f22d706bb9f60). 13 Dec is now complete on every channel: IG 7 (incl. 2 Stories), TikTok 5, Threads 3, X 5, FB 6 (incl. 2 Stories), LinkedIn 3. All 29 posts accepted. No error posts on either account for 10–13 Dec (checked 13:05).

### Summary (run 2026-12-12 06:51)
1. Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Assets pushed in f654b9e; all 18 raw URLs returned 200.
2. Quality gate: 13 images + PDF + 2 videos/covers + 29 captions; one fresh reviewer agent, 3 rounds. Passed first time: recap slides 1, 2, 4 and most captions. Changed: slide 3 (CFS spelled out), slide 5 (icon/indent, second line), slide 6 (EPR wording, balance), slide 7 (progress-line contrast, SEND US panel); Story A and C logo scrims (then feathered); B redesigned twice (photo band → 2×2 tiles → vertical route spine) with Story B and the video re-made; D redesigned (full-bleed photo, glass rows, no repeated "priced by" fact) plus headline contrast; E switched from CIF value (term of the day on 21 Nov) to RDL; captions: EPR wording, Threads C question, D option markers, LinkedIn B unsourced line removed. Dropped: none.
3. Slots filled for Sun 13 Dec, all 29 (see "Scheduled this run" and the cap fills). A: 7-slide Sunday recap "This week's 5 import tips" (container-canyon_01 hook) as the IG/TikTok Reel (wipe_up, piano), Threads and FB carousel, X slides 1/2/5/7 and the LinkedIn PDF. B: transit CTA "4 things your transit file needs" (photo-free route spine) with a Reel (wipe, maritime). C: quick tip, track by container number (China; container-doors_02). D: quick poll, FCL/LCL/air from India (cranes-sky_01). E: term of the day, RDL (costs; no photo). Link posts: freight forwarder vs clearing agent. No scenario today.
4. New creative: paper tip cards with ghost numbers and a DO THIS box, vertical route spine with a border stop, tracking search-bar mock-up, full-bleed photo with glass A/B/C rows, CIF × rate formula chips. Photos added: none (search hosts still blocked, issue #1).
5. Failed posts: none new. One cap refusal (FB 20:00 B at 08:05) created no post and was filled at 10:05.
6. Seasonal: none today. Next: Christmas/Boxing Day (25–26 Dec) planning reminders from about 18 Dec; Chinese New Year 2027 (6 Feb) "order before the factories close" posts from late December.
7. Empty in the next 2 days: all of Mon 14 Dec, left for the 13 Dec 06:51 run (one day ahead). Sun 13 Dec: none.
8. Owner action: no new action. Still open: photo search hosts unreachable (issue #1). Note: plan.py misses photo uses that LOG.md records without ISO dates, so photo recency was checked by hand this run.

## Assets made in run 2026-12-13 06:51 (cloud scheduled task; Mon 14 Dec set)
Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Metricool not used. Claude Docs not read (Week 4 rotation done; lane cycling per CLAUDE.md §5, pages not used in 28 days). No Buffer API keys: queues read and posts sent through the Buffer MCP connectors (plan.py --scheduled; publish.py schedule --via mcp).
Pages read this run: importing-machinery-from-china-to-kenya, q1-2027-import-planning-checklist-kenya, importing-textiles-from-india-to-kenya, usa-to-kenya-freight-guide-fcl-lcl-air, kenya-single-window-system-explained (also fetched, unused: dubai-to-kenya-freight-guide-fcl-lcl-air, sitemaps).
Lanes 14 Dec: China machinery/sector (A), any origin (B), India textiles (C), USA (D), origin-neutral planning (E). Link posts: Single Window (compliance/process).
Photos (none used 7–13 Dec; checked against LOG prose, not only plan.py): warehouse-racks_01 (A, Story A, A video), docs-files_01 (B, Story B, B video), ship-aerial_02 (D slide 1), containers-teal-sky_01 (E). C and D slides 2–6 have no photo. No new photos added (search hosts still unreachable, issue #1).
- 14 A `posters/2026-12-14_a_machine-incentive.jpg`: EDUCATIONAL "Check the incentive before you order the machine": Manufacture Under Bond can exempt qualifying enterprises from import duty and VAT on plant and machinery, with conditions (selling only a limited share of output locally); eligibility must be confirmed before import; equipment cleared under standard terms generally can't claim the exemption back. Device: "right order" vs "import first, ask later" chip lanes. Source: importing-machinery-from-china-to-kenya/. QA: pass.
- Story A `posters/stories/2026-12-14_a_machine-incentive_story.jpg` (IG sticker → machinery page UTM instagram 2026-12-14_a). QA: pass.
- 14 A video `posters/videos/2026-12-14_a_machine-incentive.mp4` (+ _cover.jpg): seed 20261215; wipe_up; ambient; 7 s; 13.6 s; offset 5100; headline "Check incentives first". QA: pass.
- 14 B `posters/2026-12-14_b_invoice-first_v2.jpg`: CTA "Send us the invoice before you pay the supplier": one large unpaid invoice sheet ("pay after we check") on the docs-files_01 photo with attachment tabs (commercial invoice, packing list, product & supplier's location) + WhatsApp button, any origin. Sources: q1-2027-import-planning-checklist-kenya ("check product rules before you pay"; "our team reviews them and advises on the duties, taxes and any permits required"). QA: fixed (r1: unsourced "proforma is fine" line removed; stacked list rows replaced by the invoice-and-tabs device).
- Story B `posters/stories/2026-12-14_b_invoice-first_story_v2.jpg` (IG sticker → wa.me; number in image for FB). QA: fixed (r1: logo scrim, rebuilt from B v2).
- 14 B video `posters/videos/2026-12-14_b_invoice-first_v2.mp4` (+ _cover.jpg): seed 20261216; wipe; piano; 7 s; 13.6 s; offset 5100; headline "Invoice before you pay". QA: fixed (re-rendered from B v2).
- 14 C `posters/2026-12-14_c_dye-line_v2.jpg`: DID YOU KNOW "A small dye line can hold up a whole fabric shipment": dyes and finishing chemicals may fall under NEMA's separate chemicals process, which needs planning ahead for the annual licence; check them before you order. Device: hang-tag on teal. Source: importing-textiles-from-india-to-kenya/. QA: fixed (r1: packing-list table → hang-tag, cue "before you order"; r2: navy logo tab).
- 14 D CAROUSEL, 6 slides `posters/2026-12-14_d_usa-file_01..06.jpg`, PDF `posters/docs/2026-12-14_d_usa-file.pdf`: EXAMPLE SCENARIO "Picture this: your order is ready in the USA", a US order file filling one field per slide: price term (ex-works or delivered to the port/airport), who handles US export documents, carton dimensions and weights (guessed measurements can mean the final bill differs from the quote), Kenyan delivery address (clearance and delivery planned together); CTA slide (invoice, packing list with weights and carton sizes, supplier location + delivery address → air/LCL/FCL recommendation and itemised estimate). Source: usa-to-kenya-freight-guide-fcl-lcl-air/. QA: fixed (r1: rebuilt from a "4 questions" format that repeated 9 Dec A, mode question dropped as a repeat of 13 Dec D; r2: navy-on-white highlight bars for contrast, navy logo tab).
- 14 E `posters/2026-12-14_e_quote-order-day.jpg`: QUOTE CARD "Clearance starts the day you order, not the day the ship docks." (Clearon Logistics); containers-teal-sky_01. QA: pass.
- Link posts (X, FB, LinkedIn): kenya-single-window-system-explained (KenTrade/TradeNet/iCMS/NESWIS are layers of one system; regulators process permits through TradeNet; one missing agency document can hold the whole clearance chain).
Device note: new devices today: right-order vs wrong-order chip lanes, invoice sheet with attachment tabs, cargo hang-tag on teal, order file filling one field per slide.
Note: today's (13 Dec) recap tip 2 says domestic cargo moves to the nominated CFS; the q1-2027 checklist page read today says the CFS nomination directive was suspended and containers are still cleared at the port in Mombasa (as of December 2026). Clearon's own pages disagree; future posts should use the q1-2027 wording.

## Scheduled this run (2026-12-13 06:51)
Quality gate: 13 images + PDF + 2 Stories + 2 videos/covers + 29 captions; one fresh reviewer agent, 3 rounds. Passed first time: A, Story A, A video, E. Changed: B (+ Story B and video), C, D (+ PDF), captions (B proforma removed, Threads A ask, D rewritten, E ask). Dropped: none.
Buffer 2:
- Instagram 14 Dec 07:30 A REEL (6b1e1a464e5641fbcc9d5979); 08:00 Story A (6b1e1a47bee0e9daaebb1ec0); 10:00 C (6b1e1a474e5641fbcc9d597b) → 10/10. Pending until the cap frees (same session): 13:00 D, 18:00 B REEL, 18:30 Story B, 20:30 E.
- TikTok 14 Dec 07:30 A VIDEO (6b1e1a48cc218f1d9781ec0d); 10:00 C (6b1e1a682efac0defcf5888b); 13:00 D carousel (6b1e1a69cc218f1d9781f01a); 18:00 B VIDEO (6b1e1a6957640054285585bd); 20:30 E (6b1e1a6a57640054285585c0)
- Threads 14 Dec 07:30 A (6b1e1a8fcc218f1d9781f14e); 10:00 C (6b1e1a8fcc218f1d9781f14f); 18:00 B (6b1e1a90cc218f1d9781f150)
Buffer:
- X 14 Dec 08:00 link Single Window (6b1e1a90bee0e9daaebb265e); 10:30 A (6b1e1a9174fb1334092e7039); 12:00 C (6b1e1a9174fb1334092e703b); 17:00 B (6b1e1a925764005428558ddc); 20:00 D slides 1, 2, 3, 6 (6b1e1a9374fb1334092e703d)
- Facebook 14 Dec 08:00 Story A (6b1e1ab54e5641fbcc9d65fa); 10:00 link (6b1e1ab72efac0defcf5992e); 13:00 A (6b1e1ab72efac0defcf59932); 17:00 C (6b1e1ab8cc218f1d978200d9) → 10/10. Pending: 18:30 Story B, 20:00 B.
- LinkedIn 14 Dec 11:00 link (6b1e1ab95764005428559d28); 13:00 A (6b1e1ab9bee0e9daaebb3e2f); 17:00 D PDF document (6b1e1ababee0e9daaebb3e31)
All 23 posts accepted, no errors. Failures: none new (no error posts on either account for 11–14 Dec, checked 07:00).
- Cap fills: 08:05 IG 14 Dec 13:00 D carousel (6) (6b1e2795cc218f1d97855532), IG 18:00 B REEL (6b1e2796cc218f1d97855536), FB 18:30 Story B (6b1e2796cc218f1d97855625). Today's 07:30 IG Reel and 08:00 IG Story published without error. Pending: IG 18:30 Story B (after 10:00), IG 20:30 E (after 13:00), FB 20:00 B (after 10:00).
- Cap fills: 10:05 IG 14 Dec 18:30 Story B (sticker wa.me) (6b1e43aa74fb1334093901fe), FB 20:00 B (6b1e43ab74fb1334093901ff). FB 14 Dec complete. IG 20:30 E pending until after 13:00.
- Cap fill: 13:05 IG 14 Dec 20:30 E (6b1e6df274fb1334094528e4). 14 Dec is now complete on every channel: IG 7 (incl. 2 Stories), TikTok 5, Threads 3, X 5, FB 6 (incl. 2 Stories), LinkedIn 3. All 29 posts accepted. No error posts on either account for 12–14 Dec (checked 13:05).

### Summary (run 2026-12-13 06:51)
1. Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Assets pushed in 34701e9; all 17 raw URLs returned 200.
2. Quality gate: 13 images + PDF + 2 Stories + 2 videos/covers + 29 captions; one fresh reviewer agent, 3 rounds. Passed first time: A, Story A, A video, E. Changed: B (unsourced "proforma" line removed; list rows → invoice sheet with attachment tabs) with Story B (logo scrim) and the B video re-made; C (packing-list table → hang-tag on teal; cue "before you order"; navy logo tab); D (rebuilt from a "4 questions" format that repeated 9 Dec A into a US order file; mode question dropped as a repeat of 13 Dec D; contrast fix with white highlight bars; navy logo tab); captions (B, Threads A ask, D rewrite, E ask). Dropped: none.
3. Slots filled for Mon 14 Dec, all 29 (see "Scheduled this run" and the cap fills). A: machinery incentives, Manufacture Under Bond (China/sector; warehouse-racks_01), IG/TikTok Reel (wipe_up, ambient). B: CTA, send the invoice before you pay (any origin; docs-files_01), Reel (wipe, piano). C: did you know, NEMA dye line (India textiles; no photo, teal). D: 6-slide EXAMPLE scenario carousel, US order file (USA; ship-aerial_02 hook), LinkedIn PDF. E: quote card (containers-teal-sky_01). Link posts: Kenya Single Window.
4. New creative: right/wrong-order chip lanes, invoice sheet with attachment tabs, cargo hang-tag, order file filling one field per slide, navy logo tab on teal. Photos added: none (search hosts still unreachable, issue #1).
5. Failed posts: none (no error posts 11–14 Dec on either account).
6. Seasonal: none today. Next: Christmas/Boxing Day planning reminders from about 18 Dec; Chinese New Year 2027 (6 Feb) "order before the factories close" posts from late December.
7. Empty in the next 2 days: Tue 15 Dec, all slots, left for the 14 Dec 06:51 run (one day ahead). Mon 14 Dec: none.
8. Owner action: no new action. Still open: photo search hosts unreachable (issue #1). Content note: Clearon's site is inconsistent on CFS nomination (china-cargo-arrival vs the q1-2027 checklist, which says the directive was suspended); the 13 Dec recap tip 2 used the older wording.

## Assets made in run 2026-12-14 06:51 (cloud scheduled task; Tue 15 Dec set)
Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Metricool not used. Claude Docs not read (lane cycling per CLAUDE.md §5). No Buffer API keys: queues read and posts sent through the Buffer MCP connectors (plan.py --scheduled; publish.py schedule --via mcp).
Pages read this run: importing-ceramic-tiles-from-india-to-kenya, buying-on-alibaba-shipping-to-kenya, exporting-avocados-from-kenya, documents-dubai-suppliers-kenya-imports, canton-fair-2027-kenyan-importers, comesa-eac-preferential-tariffs-kenya (also fetched, unused: demurrage-vs-storage-charges…, sitemaps).
Lanes 15 Dec: India tiles/sector (A), China/Alibaba (B), exports from Kenya (C), Dubai (D), China/Canton Fair (E). Link posts: EAC/COMESA preferential tariffs (compliance/costs).
Photos (none used 8–14 Dec, checked against LOG prose): port-dusk-ships_01 (A, Story A, A video), ship-pink-sky_01 (B inset, Story B, B video), terminal-aerial-overcast_01 (D slide 1). C and E have no photo. No new photos added (search hosts still unreachable, issue #1).
- 15 A `posters/2026-12-15_a_tile-certificate.jpg`: EDUCATIONAL "Get the certificate before the tiles ship" (importing ceramic tiles from India): tiles are among the construction products that commonly need a Certificate of Conformity under KEBS PVoC; inspection and certification in India by a KEBS-appointed contractor, before shipment; confirm the draft within 48 hours, KEBS won't allow amendments after issue. Device: certificate card with DRAFT stamp + teal 48 h panel. Source: importing-ceramic-tiles-from-india-to-kenya/. QA: fixed (r1 headline 9→7 words; r1–r2 logo over cranes → photo band starts below a navy header).
- Story A `posters/stories/2026-12-15_a_tile-certificate_story.jpg` (IG sticker → tiles page UTM instagram 2026-12-15_a). QA: fixed (r1 logo scrim, cue lifted).
- 15 A video `posters/videos/2026-12-15_a_tile-certificate.mp4` (+ _cover.jpg): seed 20261216; wipe_up; pluck; 7 s; 13.6 s; offset 5100; headline "Certificate before shipping". QA: fixed (re-rendered after A fixes).
- 15 B `posters/2026-12-15_b_one-shipment.jpg`: CTA "Buying from 3 Alibaba suppliers? Make it one shipment": light paper layout, rounded ship photo inset with "One shipment for Kenya" chip, supplier A/B/C stack with converging lines into a navy "received, measured and combined at a warehouse in China" box, warning "every supplier must deliver on time, or the cargo waits for the next consolidation", WhatsApp ask (each supplier's city, packing lists, ready dates). Source: buying-on-alibaba-shipping-to-kenya/. QA: fixed (r1 hard-edged scrim and skeleton too close to A → paper redesign).
- Story B `posters/stories/2026-12-15_b_one-shipment_story.jpg` (IG sticker → wa.me; number in image for FB). QA: fixed (r1 paper redesign).
- 15 B video `posters/videos/2026-12-15_b_one-shipment.mp4` (+ _cover.jpg): seed 20261217; wipe; maritime; 7 s; 13.6 s; offset 5100; headline "Make it one shipment". QA: fixed (re-rendered from B redesign).
- 15 C `posters/2026-12-15_c_avocado-sea-air.jpg`: THIS OR THAT "Sea or air for your avocados?": A sea from Mombasa in refrigerated containers, considerably cheaper per kg but needs a robust cold chain across a transit measured in weeks; B air through JKIA, usual route for high-value, time-sensitive produce such as French beans and flowers; avocado increasingly moves by sea. Device: full-width navy | teal split columns with OR badge on the seam, paper header. Source: exporting-avocados-from-kenya/. QA: fixed (r1 stacked rows too close to 10 Dec C → split columns; r2 column dead space).
- 15 D CAROUSEL, 7 slides `posters/2026-12-15_d_dubai-papers_01..07.jpg`, PDF `posters/docs/2026-12-15_d_dubai-papers.pdf`: "Bought in Dubai? Your papers must tell the same story": 02 origin = where it was made (much sold in Dubai made elsewhere, re-exported; customs looks at where manufactured); 03 invoice + packing list from the same final order, not a pro forma; 04 Certificate of Origin, true country of origin, recognised authority; 05 Certificate of Conformity where PVoC applies (KEBS lists the UAE as its own zone; check each line); 06 insurance from a Kenya-licensed insurer, a price with overseas cover can mean paying twice; 07 WhatsApp CTA. Device: white document card with tab + folded corner + "who usually provides it" row. Source: documents-dubai-suppliers-kenya-imports/. QA: fixed (r1 heading near fold, empty card space).
- 15 E `posters/2026-12-15_e_canton-phase.jpg`: QUESTION OF THE DAY "Canton Fair 2027: which phase are you buying in?" Phase 1 15–19 Apr Advanced Manufacturing; Phase 2 23–27 Apr Quality Home Life; Phase 3 1–5 May Better Life (141st session, organiser's dates, confirm before travel). Navy, three ticket rows. Source: canton-fair-2027-kenyan-importers/. QA: pass.
- Link posts (X, FB, LinkedIn): comesa-eac-preferential-tariffs-kenya (preference needs a valid COMESA or EAC Certificate of Origin; without it customs applies the standard EAC CET rate; rules of origin = substantially produced or transformed).
Device note: new devices today: DRAFT-stamped certificate + 48 h panel, supplier stack converging into one box on paper, navy|teal split columns with OR seam badge, document card with tab/fold and "who provides it" row, three phase ticket rows.

## Scheduled this run (2026-12-14 06:51)
Quality gate: 13 images + PDF + 2 Stories + 2 videos/covers + 29 captions; one fresh reviewer agent, 3 rounds. Passed first time: E, all captions. Changed: A (headline, logo/photo band) + Story A + A video, B (paper redesign) + Story B + B video, C (split columns, spacing), D (heading, card rows, hook size). Dropped: none.
Buffer 2:
- Instagram 15 Dec 07:30 A REEL (6b1f6b5dbee0e9daae1ef972); 08:00 Story A (6b1f6b72bee0e9daae1efe75); 10:00 C (6b1f6b735f81751efe491955) → 10/10. Pending until the cap frees (same session): 13:00 D, 18:00 B REEL, 18:30 Story B, 20:30 E.
- TikTok 15 Dec 07:30 A VIDEO (6b1f6b734e5641fbcc01a265); 10:00 C (6b1f6b74cc218f1d97e6896b); 13:00 D carousel (6b1f6b8e5f81751efe491ebc); 18:00 B VIDEO (6b1f6b8e5764005428baadb0); 20:30 retry of 13 B transit still (6b1f6b8f5764005428baadb8)
- Threads 15 Dec 07:30 A (6b1f6ba0cc218f1d97e68ba0); 10:00 E (6b1f6ba14e5641fbcc01aa3a); 18:00 B (6b1f6ba14e5641fbcc01aa3c)
Buffer:
- X 15 Dec 08:00 link EAC/COMESA (6b1f6bb8409ff95798adabea); 10:30 A (6b1f6bb95f81751efe492737); 12:00 C (6b1f6bb9bee0e9daae1f075e); 17:00 B (6b1f6bba409ff95798adabf0); 20:00 D slides 1, 2, 3, 7 (6b1f6bba5f81751efe49273c)
- Facebook 15 Dec 08:00 Story A (6b1f6bde409ff95798adb318); 10:00 link (6b1f6be0cc218f1d97e698fc); 13:00 A (6b1f6be1409ff95798adb31c); 17:00 C (6b1f6be14e5641fbcc01b589) → 10/10. Pending: 18:30 Story B, 20:00 B.
- LinkedIn 15 Dec 11:00 link (6b1f6be3bee0e9daae1f0978); 13:00 A (6b1f6be34e5641fbcc01b5b2); 17:00 D PDF document (6b1f6be4cc218f1d97e69903)
All 23 posts accepted, no errors.
Failures:
- TikTok 13 Dec 18:00 B VIDEO (6b1ccb48e4127730e13e61a5, `posters/videos/2026-12-13_b_transit-file.mp4`) errored at send time: "The media for this post hit some delays while processing". Handled: not deleted; retried once as the still `posters/2026-12-13_b_transit-file.jpg` with the same caption at TikTok 15 Dec 20:30 (6b1f6b8f5764005428baadb8), so 15 E runs on Instagram (and Threads) only. Older error posts (23 Nov–7 Dec) were handled in earlier runs.
- Cap fills 08:06: IG 15 Dec 13:00 D carousel (7) (6b1f79704e5641fbcc04f2b0), IG 18:00 B REEL (6b1f7971409ff95798b197bd), FB 18:30 Story B (6b1f797d5f81751efe4c9371). FB 20:00 B refused by the 10/10 cap (no post created); retry after 10:00.
- Failures (new, Meta outage 14 Dec ~07:30–08:00): IG 14 Dec 07:30 A REEL (6b1e1a464e5641fbcc9d5979, "issue with this social network, retry later"), IG 08:00 Story A (6b1e1a47bee0e9daaebb1ec0, "failed due to a recent Meta outage… retry"), FB 08:00 Story A (6b1e1ab54e5641fbcc9d65fa, "issue with this social network"), Threads 07:30 A (6b1e1a8fcc218f1d9781f14e, "unknown error"). Nothing to fix in the files (platform outage). None deleted. Retries (once each): Threads 14 A → today 14 Dec 13:00, same caption and image (6b1f7971409ff95798b197bf; Threads stays at 3 posts today); IG 14 A Reel → IG 15 Dec 20:30 after the cap frees at 13:05 (replaces 15 E on Instagram; E still runs on Threads). IG and FB Story A: not retried, no free Story slot on 14 or 15 Dec (precedent 7 Dec).

## Assets made in run 2026-12-15 06:51 (cloud scheduled task; Wed 16 Dec set)
Push check: OK (main = origin/main after fetch; dry-run "Everything up-to-date"). Metricool not used. Claude Docs not read (lane cycling per CLAUDE.md §5). No Buffer API keys: queues read and posts sent through the Buffer MCP connectors (plan.py --scheduled; publish.py schedule --via mcp).
Pages read this run: importing-tyres-from-india-to-kenya, importing-led-lighting-from-china-to-kenya, letters-of-credit-for-kenyan-importers, temporary-importation-into-kenya, exporting-macadamia-nuts-from-kenya, italy-to-kenya-freight-guide-air-fcl (also fetched, unused: south-korea-to-kenya-freight-guide-fcl-lcl-air; Incoterm angle used 8 Dec B).
Lanes 16 Dec: India tyres/sector (A), China LED/sector (B), origin-neutral trade finance (C), any-origin compliance, temporary importation (D, EXAMPLE scenario), exports from Kenya (E). Link posts: Italy/Europe (air vs FCL).
Photos (each last used 8 Dec or earlier): trucks-aerial_01 (A rail, Story A, A video), container-doors_03 (B rail, Story B, B video; twin container-doors_01 not used), containers-topdown_01 (E). C and D have no photo. No new photos added (search hosts still unreachable, issue #1). Note: harbour-cranes-wide_01 was used on 9 Dec B, so it was dropped from C.
- 16 A `posters/2026-12-16_a_tyre-checks_v2.jpg`: EDUCATIONAL "Tyres from India? 3 checks before you order", side-rail photo layout with tyre-tread number discs: 1 new, not used (used tyres for commercial vehicles are on Kenya's prohibited list); 2 itemise every line (type, size, brand, quantity, value; "tyres" alone invites questions); 3 budget the EPR fee ("Rubber and Tyres" listed in the EPR Regulations 2024 at KSh 150 per item; the agent lodges the EPR Import Certificate during clearance; NEMA producer registration remains the importer's obligation). Source: importing-tyres-from-india-to-kenya/. QA: fixed (r1: logo scrim, layout too close to 12 Dec B, so rebuilt as a side rail).
- Story A `posters/stories/2026-12-16_a_tyre-checks_v2_story.jpg` (IG sticker → tyres page UTM instagram 2026-12-16_a). QA: fixed (r1: feathered logo scrim, cue lifted out of the sticker zone).
- 16 A video `posters/videos/2026-12-16_a_tyre-checks_v2.mp4` (+ _cover.jpg): seed 20261217; wipe; piano; 7 s; 13.6 s; offset 5100; headline "Tyres from India: 3 checks"; tagline "FROM INDIA · CLEARED AND DELIVERED". QA: fixed (re-rendered from A v2).
- 16 B `posters/2026-12-16_b_led-epra_v2.jpg`: CTA "Selling LED lights? Check EPRA before you order": paper layout with right photo rail and an "On EPRA's labelling list" card (self-ballasted lamps, double-capped fluorescent lamps, ballasts for fluorescent lamps; registration per model, with test reports from an accredited laboratory). Ask: model list and supplier's city on WhatsApp; any-origin line. Source: importing-led-lighting-from-china-to-kenya/. QA: fixed (r1: bars replaced with aligned lamp icons; eyebrow gap).
- Story B `posters/stories/2026-12-16_b_led-epra_v2_story.jpg` (IG sticker → wa.me; number in the image for FB). QA: fixed (r1: same as B, CTA lifted).
- 16 B video `posters/videos/2026-12-16_b_led-epra_v2.mp4` (+ _cover.jpg): seed 20261218; wipe_up; pluck; 7 s; 13.6 s; offset 5100; headline "Check EPRA first". QA: fixed (re-rendered from B v2).
- 16 C `posters/2026-12-16_c_term-lc_v2.jpg`: TERM OF THE DAY "Letter of credit (LC)": a bank's written undertaking to pay the overseas supplier only once documents prove the agreed conditions were met, typically including proof of shipment; three-step flow (bank issues LC → supplier ships and presents documents → documents match, supplier paid); watch out: banks work strictly against the documents, so even a minor discrepancy can delay payment. Teal, photo-free, colour logo on a white chip. Source: letters-of-credit-for-kenyan-importers/. QA: fixed (r1 photo repeat + template twin of A → paper; r2 paper run → teal; r3 "(LC)" contrast → navy, self-checked).
- 16 D CAROUSEL + EXAMPLE SCENARIO, 7 slides `posters/2026-12-16_d_temp-import_v2_01..07.jpg`, PDF `posters/docs/2026-12-16_d_temp-import_v2.pdf`: "Picture this: your equipment comes to Kenya for a trade show, then goes home". 01 hook: ATA Carnet card crossed out ("NOT IN KENYA") vs customs bond card; 02 Kenya is not currently part of the ATA Carnet system; 03 customs bond guarantee under the EAC Customs Management Act via a licensed bond provider; 04 the bond guarantees the duty if goods aren't re-exported within the agreed period (qualifies: professional equipment, exhibition goods, commercial samples, goods for testing/repair/demonstration); 05 re-export on time → bond discharged, no duty; miss it → bond called, duty payable in full; 06 Kenya-side bond provider and clearing agent before it ships; 07 WhatsApp CTA. Source: temporary-importation-into-kenya/. QA: fixed (r1: progress line y, hook look-alike of 14 Dec D → photo-free carnet vs bond hook, eyebrows relabelled; r2: hook body contrast).
- 16 E `posters/2026-12-16_e_macadamia-qotd_v3.jpg`: QUESTION OF THE DAY "Macadamia: kernels or in-shell?": A kernels from a licensed processor are the default export product; B the standard AFA exporter licence excludes raw macadamia; check with AFA in writing before you sign. Full-bleed containers-topdown_01 under a navy gradient, side-by-side answer chips. Source: exporting-macadamia-nuts-from-kenya/. QA: fixed (r1 teal contrast + A/B device repeat; r2 look-alike of 15 Dec E → photo-led v3; r3 eyebrow set in white, self-checked ≥8:1).
- Link posts (X, FB, LinkedIn): italy-to-kenya-freight-guide-air-fcl (air suits time-sensitive, smaller or valuable consignments; FCL 20ft/40ft suits large orders, heavy cargo, machinery, furniture; lowest freight quote isn't always the best option).
Device note: new devices today: photo side rail with tyre-tread number discs, lamp-label card with icon rows, teal dictionary card with three-step flow, crossed-out carnet vs bond document cards, full-bleed photo with side-by-side answer chips.

## Scheduled this run (2026-12-15 06:51)
Quality gate: 13 images + PDF + 2 Stories + 2 videos/covers + 32 captions; one fresh reviewer agent, 3 rounds (final two contrast fixes self-checked). Passed first time: captions (except 2 wording fixes). Changed: everything (see QA notes above). Dropped: none.
Today's (15 Dec) gaps filled: IG 18:30 Story B 15 (6b20bd3f7590199976f0508e); FB 20:00 B 15 (6b20bd3ff0389ed5ed42a483); IG 20:30 retry of 14 A Reel (6b20bd407590199976f0508f; the retry planned last run had not been created).
Buffer 2:
- Instagram 16 Dec 07:30 A REEL (6b20bdaf832793e4d40f1cb0); 08:00 Story A (6b20bdaf7590199976f0781c); 10:00 C (6b20bdb0832793e4d40f1d67) → 10/10. Pending until the cap frees (same session): 13:00 D carousel, 18:00 B REEL, 18:30 Story B, 20:30 E.
- TikTok 16 Dec 07:30 A VIDEO (6b20bd627590199976f05cb2); 10:00 C (6b20bd6368aa17b865997e2b); 13:00 D carousel (6b20bd64832793e4d40ef530); 18:00 B VIDEO (6b20bd65d80f7d039031ecf4); 20:30 E (6b20bd6668aa17b865997e34)
- Threads 16 Dec 07:30 A (6b20bd89f0389ed5ed42b19b); 10:00 C (6b20bd89832793e4d40efbe5); 18:00 B (6b20bd8a861d5eba49fa4c0b)
Buffer:
- X 16 Dec 08:00 link Italy (6b20bd8b832793e4d40efbe7); 10:30 A (6b20bd8bf0389ed5ed42b1c7); 12:00 C (6b20bd8cf0389ed5ed42b1c9); 17:00 B (6b20bd8cf0389ed5ed42b1ca); 20:00 D slides 1, 2, 3, 7 (6b20bd8d832793e4d40efbe8)
- Facebook 16 Dec 08:00 Story A (6b20bdc47590199976f07cbb); 10:00 link (6b20bdc5f0389ed5ed42c7cd); 13:00 A (6b20bdc6d80f7d0390320927); 17:00 C (6b20bdc6861d5eba49fa642a) → 10/10. Pending: 18:30 Story B, 20:00 B.
- LinkedIn 16 Dec 11:00 link (6b20bdadf0389ed5ed42c318); 13:00 A (6b20bdaef0389ed5ed42c319); 17:00 D PDF document (6b20bdae861d5eba49fa553f)
All 26 posts accepted, no errors.
Failures: no new error posts (checked 06:55). Existing errors (13 Dec TikTok B video, 14 Dec IG A Reel, IG Story A, FB Story A, Threads A) were handled in earlier runs; the IG 14 A Reel retry is now actually scheduled (15 Dec 20:30, above). None deleted.
- Cap fills 08:05: IG 16 Dec 13:00 D carousel (7) (6b20cab1eb329bc9ebc68871), IG 18:00 B REEL (6b20cab256bbeac778095079), FB 18:30 Story B (6b20cab276fbc494e9a0d725). Pending: IG 18:30 Story B and IG 20:30 E (after 10:00 and 13:00), FB 20:00 B (after 10:00).
- Failure (new): IG 15 Dec 08:00 Story A (6b1f6b72bee0e9daae1efe75, `posters/stories/2026-12-15_a_tile-certificate_story.jpg`) errored: "An unknown error has occurred. Please retry". The file is a 1080×1920 baseline JPEG that passed qa_check, and FB Story A with the same image was sent, so it is a platform error. Not deleted, not retried: no free Story slot on 15 or 16 Dec (precedent 7 and 14 Dec). Today's 07:30 IG Reel, TikTok video and Threads A were sent without error.
- Cap fills 10:05: IG 16 Dec 18:30 Story B (sticker wa.me) (6b20e6b0a5cb3e7f610d50b5), FB 20:00 B (6b20e6b0dc6fd2a39f4385b4). FB 16 Dec complete. IG 20:30 E pending until after 13:00. Today's 10:00 posts sent without error.
- Cap fill 13:03: IG 16 Dec 20:30 E (6b21105df8cd075af7ab0945). 16 Dec is now complete on every channel: IG 7 (incl. 2 Stories), TikTok 5, Threads 3, X 5, FB 6 (incl. 2 Stories), LinkedIn 3. All 29 posts plus the 3 posts filling today's gaps were accepted. No new error posts on either account since the 08:00 IG Story A failure (checked 13:03).

### Summary (run 2026-12-15 06:51)
1. Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Assets pushed to main after the gate; all 22 raw URLs returned 200. WIP backups went to the session branch only before the gate passed.
2. Quality gate: 13 images + PDF + 2 Stories + 2 videos/covers + 32 captions; one fresh reviewer agent, 3 rounds; the final two contrast fixes were self-checked (white on navy ≥8.4:1, navy on teal 6.5:1). Passed first time: video structure, all facts, captions except 2 wording fixes. Changed: A (side rail + feathered logo scrim), Story A, B (lamp-icon rows), Story B, C (photo repeat → teal paper-free card), D (photo-free carnet vs bond hook, progress line, eyebrows, contrast), E (photo-led v3), both videos re-rendered. Dropped: none.
3. Slots filled for Wed 16 Dec, all 29, plus 3 of today's gaps (IG 18:30 Story B, FB 20:00 B, IG 20:30 retry of the 14 A Reel). A: India tyres, 3 checks (trucks-aerial_01), Reel (wipe, piano). B: CTA, LED lighting, check EPRA first (China; container-doors_03), Reel (wipe_up, pluck). C: term of the day, letter of credit (neutral; no photo, teal). D: 7-slide EXAMPLE scenario carousel, temporary importation (no ATA Carnet, customs bond; no photo; LinkedIn PDF). E: question of the day, macadamia kernels or in-shell (exports; containers-topdown_01). Link posts: Italy air vs FCL.
4. New creative: photo side rail with tyre-tread number discs, lamp-label card, teal dictionary card with 3-step flow, crossed-out carnet vs bond cards, side-by-side answer chips on a full-bleed photo. Photos added: none (search hosts still unreachable, issue #1; not retried this run).
5. Failed posts: IG 15 Dec 08:00 Story A (unknown platform error). Not retried, because no Story slot is free on 15 or 16 Dec; not deleted. The 14 Dec IG A Reel retry, missed by the last run, is now scheduled for 15 Dec 20:30.
6. Seasonal: none today. Next: Christmas/Boxing Day planning reminders from about 18 Dec; Chinese New Year 2027 (6 Feb) "order before the factories close" posts from late December.
7. Empty in the next 2 days: Thu 17 Dec, all slots, left for the 16 Dec 06:51 run (one day ahead). Tue 15 and Wed 16 Dec: none.
8. Owner action: no new action. Still open: photo search hosts unreachable (issue #1).

## Assets made in run 2026-12-16 06:51 (cloud scheduled task; Thu 17 Dec set)
Push check: OK (main = origin/main after fetch; dry-run "Everything up-to-date"). Metricool not used. Claude Docs not read (lane cycling per CLAUDE.md §5). No Buffer API keys: queues read and posts sent through the Buffer MCP connectors (plan.py --scheduled; publish.py schedule --via mcp).
Pages read this run: importing-furniture-from-china-to-kenya, importing-water-pumps-from-india-to-kenya, south-korea-to-kenya-freight-guide-fcl-lcl-air, container-transit-mombasa-to-uganda-guide, importing-spare-parts-from-dubai-to-kenya, importing-sanitary-ware-from-china-to-kenya (also fetched, unused: demurrage-vs-storage-charges-in-kenya-whats-the-difference-and-how-to-avoid-both, which would repeat 20 Nov A and 12 Dec D).
Lanes 17 Dec: China furniture/sector (A), India water pumps/sector (B), South Korea (C), transit Uganda (D, EXAMPLE scenario), Dubai spare parts (E). Link posts: China sanitary ware.
Photos (each last used 9 Dec or earlier, checked against LOG prose): harbour-cranes-wide_01 (A, Story A, A video), ship-bow-portrait_01 (B, Story B, B video), yard-night_01 (C), container-trailer-sky_01 (D slide 1). E and D slides 2–7 have no photo. No new photos added (search hosts still unreachable, issue #1; not retried).
- 17 A `posters/2026-12-17_a_furniture-packing_v3.jpg`: EDUCATIONAL "Furniture from China: packing decides your freight bill": drawn flat-pack vs assembled box diagram; flat-pack usually takes far less space (assembled in Kenya), assembled ships more air; furniture usually fills a container's space long before its weight limit; LCL usually billed per CBM or per tonne, whichever is greater, so the cubic metres decide the bill; ask the supplier for packed carton sizes and weights for both options. Source: importing-furniture-from-china-to-kenya/. QA: fixed (r1 "usually" ×2, placeholder graphics, photo/device too close to 30 Nov B → harbour-cranes-wide_01 + box diagram; r2 strip clipped by footer, duplicate labels, VS contrast; r3 self-checked).
- Story A `posters/stories/2026-12-17_a_furniture-packing_v3_story.jpg` (IG sticker → furniture page UTM instagram 2026-12-17_a; cue above sticker zone; FB number in footer). QA: fixed (r1/r2 scrim feathering, sticker zone; r3 self-checked).
- 17 A video `posters/videos/2026-12-17_a_furniture-packing_v3.mp4` (+ _cover.jpg): seed 20261218; wipe; maritime; 7 s; 13.6 s; offset 5100; headline "Flat-pack or assembled?"; tagline "FROM CHINA · CLEARED AND DELIVERED". QA: fixed (re-rendered from A v3).
- 17 B `posters/2026-12-17_b_pump-order_v2.jpg`: CTA "Water pumps from India: send us 3 things first", stencilled crate shipping label (invoice lines: itemised model by model, power source and rating, controllers/cables/panels/spares on their own lines; size & weight: crated dimensions and gross weight, pumps are heavy for their size; ships from: supplier's city and state, best port Nhava Sheva, Mundra, Mumbai or another). Source: importing-water-pumps-from-india-to-kenya/. QA: fixed (r1 logo crowding + numbered-rows repeat → crate label); r2 pass.
- Story B `posters/stories/2026-12-17_b_pump-order_v2_story.jpg` (IG sticker → wa.me; WhatsApp number on the image for FB). QA: fixed (r1 header below y=260); r2 pass.
- 17 B video `posters/videos/2026-12-17_b_pump-order_v2.mp4` (+ _cover.jpg): seed 20261219; wipe_up; ambient; 7 s; 13.6 s; offset 5100; headline "Pumps from India: send 3 things". QA: fixed (re-rendered from B v2); r2 pass.
- 17 C `posters/2026-12-17_c_korea-vehicle.jpg`: QUICK TIP "Vehicles from South Korea: talk to us before you buy one" (vehicles also come from South Korea, but they have their own Kenyan import requirements). Full-bleed yard-night_01, teal callout with car icon. Source: south-korea-to-kenya-freight-guide-fcl-lcl-air/. QA: redone from scratch in a simpler format (r1 mode-picker repeated 8 Dec B; r2 product chips repeated 5 Dec D) and self-checked.
- 17 D CAROUSEL + EXAMPLE SCENARIO, 7 slides `posters/2026-12-17_d_uganda-route_01..07.jpg`, PDF `posters/docs/2026-12-17_d_uganda-route.pdf`: "Picture this: your container lands in Mombasa, bound for Kampala": 01 hook (photo + Mombasa→Kampala ticket strip); route tracker Mombasa/Nairobi/Malaba-Busia/Uganda; 02 documents must match (B/L, invoice, packing list, destination); 03 Northern Corridor via Nairobi to Malaba or Busia (crossing depends on consignee, cargo, transit conditions); 04 often an e-seal follows the truck (RECTS, run by Kenya, Uganda and Rwanda revenue authorities; SCT cargo generally exempt unless flagged; leaving the route or a seal problem can hold up the consignment); 05 five causes of delay (mismatched documents, bond not in place, late hand-over, truck availability, special cargo); 06 on to Kampala, Entebbe, Jinja, Mbale, Mukono, Mbarara, send documents before the vessel arrives; 07 WhatsApp CTA. Source: container-transit-mombasa-to-uganda-guide/. QA: fixed (r1 TR8/RCTG/Naivasha/"not imported" repeats, door-delivery overclaim, hook look-alike, dead space → rebuilt; r2 slide 7 highlight overlap, slide 4 "often" caveat, slide 6 space; r3 self-checked).
- 17 E `posters/2026-12-17_e_dubai-parts-qotd_v2.jpg`: QUESTION OF THE DAY "Your next parts order: new, used or a mix?" (spare parts from Dubai): three equal tiles A New / B Used / C A mix; settle it before you pay, condition decides which rules apply; KEBS has contracted QISJ to inspect and certify used spare parts from the UAE, inspection centre in Ras Al Khor Industrial Area 2, Dubai. Light paper, no photo. Source: importing-spare-parts-from-dubai-to-kenya/. QA: fixed (r1 biased option colour, dead space); r2 pass.
- Link posts (X, FB, LinkedIn): importing-sanitary-ware-from-china-to-kenya (ceramic breaks; agree carton strength, corner protection and palletising before production; ask for each carton's gross weight and dimensions; LinkedIn adds: needed in the finishing phase, work back from the on-site date).
Device note: new devices today: drawn flat-pack vs tall box diagram, stencilled crate shipping label on cardboard, single-message vehicle callout on a full-bleed night photo, Mombasa→Kampala ticket strip + 4-stop corridor route tracker, three equal hard-shadow option tiles on paper.

## Scheduled this run (2026-12-16 06:51)
Quality gate: 13 images + PDF + 2 Stories + 2 videos/covers + 29 captions; one fresh reviewer agent, 2 rounds (r1: 2 pass / 9 fix; r2: B, Story B, E, video B pass; final A/Story A/D/video A fixes and the C redo self-checked against the rubric). Dropped: none.
Buffer 2:
- Instagram 17 Dec 07:30 A REEL (6b220ef1ff6a6920646adb49); 08:00 Story A (6b220ef239263067903e7ef3); 10:00 C (6b220ef311a78920f865147f) → 10/10. Pending until the cap frees (same session): 13:00 D carousel, 18:00 B REEL, 18:30 Story B, 20:30 E.
- TikTok 17 Dec 07:30 A VIDEO (6b220f1511a78920f8651e88); 10:00 C (6b220f165737ad864465966f); 13:00 D carousel (6b220f173bd148c2c9a93cf4); 18:00 B VIDEO (6b220f1839263067903e8bf6); 20:30 E (6b220f195737ad8644659670)
- Threads 17 Dec 07:30 A (6b220f4015fab30c3c5532e9); 10:00 C (6b220f4139263067903e96f2); 18:00 B (6b220f4115fab30c3c5532ea)
Buffer:
- X 17 Dec 08:00 link sanitary ware (6b220f423bd148c2c9a952b7); 10:30 A (6b220f4215fab30c3c5532ed); 12:00 C (6b220f43ff6a6920646b01e0); 17:00 B (6b220f433bd148c2c9a95399); 20:00 D slides 1, 2, 3, 7 (6b220f44ff6a6920646b029d)
- Facebook 17 Dec 08:00 Story A (6b220f675737ad864465aafc); 10:00 link (6b220f6a11a78920f8654860); 13:00 A (6b220f6b5737ad864465ac17); 17:00 C (6b220f6b15fab30c3c553ced) → 10/10. Pending: 18:30 Story B, 20:00 B.
- LinkedIn 17 Dec 11:00 link (6b220f6c11a78920f86548c3); 13:00 A (6b220f6d15fab30c3c553cf1); 17:00 D PDF document (6b220f6d3bd148c2c9a95f05)
All 23 posts accepted, no errors.
Failures: no new error posts (checked 06:55). Existing errors (14 Dec FB Story A, Threads A, IG A Reel, IG Story A; 15 Dec IG Story A) were handled in earlier runs. None deleted.
- Cap fills 08:01: IG 17 Dec 13:00 D carousel (7) (6b221b3715fab30c3c586d3c), FB 18:30 Story B (6b221b373bd148c2c9ac7eb4). Today's 07:30 and 08:00 posts sent without error.
- Cap fills 10:01–10:06: IG 17 Dec 18:00 B REEL (6b22373639263067904a649b), IG 18:30 Story B (sticker wa.me) (6b22386a39263067904b2400), FB 20:00 B (6b22386b15fab30c3c61ca34). FB 17 Dec complete. IG 20:30 E pending until after 13:00. Today's 10:00 posts sent without error.
- Cap fill 13:07: IG 17 Dec 20:30 E (6b2262e6b300b6f92829598a). 17 Dec is now complete on every channel: IG 7 (incl. 2 Stories), TikTok 5, Threads 3, X 5, FB 6 (incl. 2 Stories), LinkedIn 3. All 29 posts accepted. No new error posts on either account today (checked 13:07); today's 07:30, 08:00, 10:00 and 13:00 posts sent without error.
- Note: the weekly evaluation task still runs after the move (INSIGHTS rewritten for week 7–13 Dec, pulled in at 10:06). Its new direction (product-led China/India topics, term of the day at most weekly, Stories first to skip under the cap) applies from the next run; the 17 Dec set already leads with furniture from China and water pumps from India.

### Summary (run 2026-12-16 06:51)
1. Push check: OK (main = origin/main after fetch; dry-run "Everything up-to-date"). Assets pushed to main after the gate; all 18 raw URLs returned 200. A pre-gate WIP backup went to the session branch only. One LOG push was rejected because the weekly INSIGHTS commit had landed on main; rebased and pushed.
2. Quality gate: 13 images + PDF + 2 Stories + 2 videos/covers + 29 captions; one fresh reviewer agent, 2 rounds. Round 1: 2 pass / 9 fix. Round 2: B, Story B, E and video B passed. A, Story A, D slides 4/6/7 and video A got final mechanical fixes (clipping, overlap, an "often" caveat), self-checked. C was redone from scratch in a simpler format (both earlier versions repeated 8 Dec B or 5 Dec D) and self-checked. Dropped: none.
3. Slots filled for Thu 17 Dec, all 29. A: furniture from China, packing decides freight (China; harbour-cranes-wide_01), IG Reel + TikTok video (wipe, maritime). B: CTA, water pumps from India, send 3 things first (India; ship-bow-portrait_01), IG Reel + TikTok video (wipe_up, ambient). C: quick tip, vehicles from South Korea (South Korea; yard-night_01). D: 7-slide EXAMPLE scenario carousel, container from Mombasa to Kampala (transit Uganda; container-trailer-sky_01 hook; LinkedIn PDF). E: question of the day, Dubai spare parts new/used/mix (Dubai; no photo). Link posts: China sanitary ware packing.
4. New creative: drawn flat-pack vs tall box diagram, stencilled crate shipping label, single-message vehicle callout, Mombasa→Kampala ticket strip + 4-stop corridor tracker, equal hard-shadow option tiles. Photos added: none (search hosts still unreachable, issue #1; not retried).
5. Failed posts: none new. Earlier errors were already handled; none deleted.
6. Seasonal: none today. Next: Christmas/Boxing Day "sort documents and payments early" reminder from 18 Dec; Chinese New Year 2027 (6 Feb) "order before the factories close" posts from late December.
7. Empty in the next 2 days: Fri 18 Dec, all slots, left for the 17 Dec 06:51 run (one day ahead). 16 and 17 Dec: none.
8. Owner action: no new action. Still open: photo search hosts unreachable (issue #1).

## Assets made in run 2026-12-17 20:51 (CATCH-UP run from the evening check; Fri 18 Dec set)
Why: the 20:51 evening check found no posts scheduled for Fri 18 Dec on any of the six channels. The 17 Dec 06:51 main run did not happen (LOG.md has no 17 Dec run, and nothing was in either queue after 17 Dec 20:30). This catch-up run filled all 29 slots for 18 Dec.
Push check: OK (main = origin/main after fetch; dry-run "Everything up-to-date"). Metricool not used. Claude Docs not read (lane cycling per CLAUDE.md §5). No Buffer API keys: queues read and posts sent through the Buffer MCP connectors (plan.py --scheduled; publish.py schedule --via mcp).
Pages read this run: importing-generators-from-china-to-kenya, importing-electrical-cables-from-india-to-kenya, cost-of-shipping-from-uk-to-kenya, importing-mobile-phones-from-dubai-to-kenya, kebs-mark-verification-kenya (also fetched, unused: shipping-from-uk-to-kenya-guide, importing-perfumes-from-dubai-to-kenya).
Lanes 18 Dec: China generators/sector (A), India electrical cables/sector (B), UK (C), Dubai phones (D carousel), seasonal Christmas/Boxing Day reminder (E). Link posts: origin-neutral compliance (KEBS mark verification).
Photos (none in LOG from the 12–17 Dec sets, checked against LOG prose): sts-crane-portrait_01 (A, Story A, A video), ship-crane-bluehour_01 (B band, Story B, B video), ship-aerial_01 (C), air-night-apron_01 (D slide 1; crew small, no faces, no handler branding). E has no photo, and nor do D slides 2–6. No new photos added (search hosts not retried, issue #1).
- 18 A `posters/2026-12-18_a_generator-checks.jpg`: EDUCATIONAL "Generators: declare the fuel, share the size": (1) diesel or petrol residue and a starter battery are dangerous-goods concerns in transport; we confirm with the shipping line or airline how the units can travel; (2) very large sets may not fit a standard container and can need open-top, flat-rack or breakbulk handling. Device: crane photo top with two icon-disc rule cards. Source: importing-generators-from-china-to-kenya/. QA: fixed (r1 headline/body mismatch and "the line" wording → retitled); r2 pass.
- Story A `posters/stories/2026-12-18_a_generator-checks_story.jpg` (IG sticker → generators page UTM instagram 2026-12-18_a; header at y≥260; cue above the sticker zone). QA: fixed (r1 same as A); r2 pass; then a headline/row overlap fix, self-checked.
- 18 A video `posters/videos/2026-12-18_a_generator-checks.mp4` (+ _cover.jpg): seed 20261219; wipe; maritime; 7 s; 13.6 s; offset 5100; headline "Generators: declare the fuel"; tagline "FROM CHINA · CLEARED AND DELIVERED". QA: fixed (re-rendered from the corrected A); r2 pass.
- 18 B `posters/2026-12-18_b_cable-contract.jpg`: CTA "Buying cable from India? Write this in the contract": paper layout, photo band, a purchase-contract extract card (Clause 1: goods that fail the relevant Kenya Standard at the port are shipped back at the supplier's cost; Clause 2: the supplier confirms which test reports it holds for these exact cables; buyer/supplier signature lines). Ask: the invoice and the list of test reports on WhatsApp. Source: importing-electrical-cables-from-india-to-kenya/. QA: pass.
- Story B `posters/stories/2026-12-18_b_cable-contract_story.jpg` (IG sticker → wa.me; number in the footer for FB). QA: pass.
- 18 B video `posters/videos/2026-12-18_b_cable-contract.mp4` (+ _cover.jpg): seed 20261220; wipe_up; piano; 7 s; 13.6 s; offset 5100; headline "Cable from India? Read this". QA: pass.
- 18 C `posters/2026-12-18_c_uk-myth.jpg`: MYTH VS FACT "My UK goods need a Certificate of Conformity before they ship": fact: the UK is outside KEBS's PVoC programme, so there is no CoC before shipping; depending on the goods, KEBS may inspect them on arrival; the HS code decides the duty, KEBS inspection and permits. Device: quote headline over an aerial ship photo, rotated MYTH stamp, opaque fact card. Source: cost-of-shipping-from-uk-to-kenya/. QA: fixed (r1 look-alike of 11 Dec C, translucent panel, red strike → stamp layout; r2 orphaned word → shortened line, self-checked).
- 18 D CAROUSEL, 6 slides `posters/2026-12-18_d_dubai-phones_01..06.jpg`, PDF `posters/docs/2026-12-18_d_dubai-phones.pdf`: "Phones from Dubai? 4 checks before you pay": 02 the CED licence covers importing; CEV holders must buy from licensed distributors; 03 type approval once per model; a distributor may only import type-approved equipment; 04 valid IMEI; dial *#06# and text the 15-digit number to 1555, or use the CA's online checker; keep proof of brand authority; 05 separate invoice lines for phones, chargers and accessories (different HS codes); declare lithium batteries and power banks; 06 WhatsApp CTA. Device: ghost numeral + teal icon tile + white note bar. Source: importing-mobile-phones-from-dubai-to-kenya/. QA: fixed (r1 missing progress line on slide 1, logo inconsistent on slide 6, eyebrow contrast, "CA" not spelled out, numerals in the margin); r2 pass.
- 18 E `posters/2026-12-18_e_holiday-blank.jpg`: FILL IN THE BLANK + SEASONAL "Public holidays next week": 25 Dec Christmas Day, 26 Dec Boxing Day; "My documents for the next shipment will be with my clearing agent by ___"; sort documents and payments early. No closure claims. Teal, type-only. QA: fixed (r1 tear-off calendar repeat, label headline, "one week" wrong for 26 Dec → type-only "next week"; r2 logo spacing, self-checked).
- Link posts (X, FB, LinkedIn): kebs-mark-verification-kenya (a mark on a carton is only a claim; check an S-Mark by SMS SM#PERMIT NUMBER to 20023, the KEBS app or website, or 1545; match product, brand, company, status and expiry; imported goods rely on a CoC for that consignment and, where it applies, the ISM).
Device note: new devices today: two icon-disc rule cards under a crane photo, a purchase-contract extract with signature lines on paper, a rotated MYTH stamp over a quote headline, ghost-numeral check slides, a type-only date line on teal.

## Scheduled this run (2026-12-17 20:51 catch-up)
Quality gate: 12 images + PDF + 2 Stories + 2 videos/covers + 29 captions; one fresh reviewer agent, 2 rounds (r1: B, Story B, B video pass / A, Story A, A video, C, D, E and 2 captions fix; r2: A, Story A, A video, D pass; C and E got final mechanical fixes, self-checked). Dropped: none.
Buffer 2:
- Instagram 18 Dec 07:30 A REEL (6b242420b39652c37ae4994f); 08:00 Story A (6b2424405a85e6ebc5a1f956); 10:00 C (6b242440d03bb74d1f14bc90); 13:00 D carousel (6) (6b242441937afc8f808f86ff); 18:00 B REEL (6b242442f37d72205bd715a9); 18:30 Story B (wa.me) (6b242442b39652c37ae4a4c6); 20:30 E (6b242443b39652c37ae4a4c7)
- TikTok 18 Dec 07:30 A VIDEO (6b2424735a85e6ebc5a205e1); 10:00 C (6b242474937afc8f808f9feb); 13:00 D carousel (6b24247532d659f7249f5c5b); 18:00 B VIDEO (6b2424755a85e6ebc5a209b5); 20:30 E (6b2424765a85e6ebc5a209c4)
- Threads 18 Dec 07:30 A (6b24247732d659f7249f5d63); 10:00 C (6b242478f37d72205bd73e29); 18:00 B (6b242479937afc8f808fa378)
Buffer:
- X 18 Dec 08:00 link KEBS mark (6b2424b732d659f7249f74c5); 10:30 A (6b2424b8937afc8f808fb622); 12:00 C (6b2424b9937afc8f808fb624); 17:00 B (6b2424b9b39652c37ae4eb2e); 20:00 D slides 1, 2, 3, 6 (6b2424ba937afc8f808fb625)
- Facebook 18 Dec 08:00 Story A (6b2424ba5a85e6ebc5a230a6); 10:00 link (6b2424bc5a85e6ebc5a230a7); 13:00 A (6b2424bcf37d72205bd75468); 17:00 C (6b2424bd32d659f7249f76fd); 18:30 Story B (6b2424bd5a85e6ebc5a230aa); 20:00 B (6b2424bdd03bb74d1f14e97b)
- LinkedIn 18 Dec 11:00 link (6b2424be937afc8f808fb8de); 13:00 A (6b2424bff37d72205bd75573); 17:00 D PDF document (6b2424bf5a85e6ebc5a230b5)
All 29 posts accepted, no errors.
Failures: no new error posts. The existing error (15 Dec IG Story A) was handled in an earlier run. None deleted.

### Summary (catch-up run 2026-12-17 20:51)
1. Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Assets pushed to main after the gate; all 17 raw URLs returned 200.
2. Quality gate: 12 images + PDF + 2 Stories + 2 videos + 29 captions; one fresh reviewer agent, 2 rounds. Passed first time: B, Story B, B video. Fixed: A (retitled), Story A, A video (re-rendered), C (stamp redesign), D (progress line, logo, wording), E (type-only redesign, "next week"), the E and D captions. Dropped: none.
3. Slots filled for Fri 18 Dec, all 29: A generators from China (China; sts-crane-portrait_01), IG Reel + TikTok video (wipe, maritime); B cables from India, contract CTA (India; ship-crane-bluehour_01), IG Reel + TikTok video (wipe_up, piano); C UK myth vs fact (UK; ship-aerial_01); D 6-slide carousel, phones from Dubai (Dubai; air-night-apron_01 hook; LinkedIn PDF); E holiday fill in the blank (seasonal; no photo). Link posts: KEBS mark verification.
4. New creative: contract-extract card, MYTH stamp, ghost-numeral check slides, a type-only date line. Photos added: none.
5. Failed posts: none new.
6. Seasonal: 18 E, the Christmas/Boxing Day "sort documents and payments early" reminder (no closure claims). Next: Chinese New Year 2027 (6 Feb) "order before the factories close" posts from late December; holiday greeting cards on 25 and 26 Dec.
7. Empty in the next 2 days: Sat 19 Dec, all slots, left for the 18 Dec 06:51 main run (one day ahead).
8. Owner action: the 17 Dec 06:51 main run did not fire, so check that the morning schedule is still running. Still open: photo search hosts unreachable (issue #1).

## Assets made in run 2026-12-18 06:51 (cloud scheduled task; Sat 19 Dec set)
Push check: OK (main = origin/main after fetch; dry-run "Everything up-to-date"). Metricool not used. Claude Docs not read (lane cycling per CLAUDE.md §5). No Buffer API keys: queues read and posts sent through the Buffer MCP connectors (plan.py --scheduled; publish.py schedule --via mcp).
Pages read this run: importing-footwear-from-china-to-kenya, importing-steel-products-from-india-to-kenya, exporting-honey-from-kenya, q1-2027-import-planning-checklist-kenya, importing-perfumes-from-dubai-to-kenya, importing-agricultural-machinery-from-india-to-kenya (also fetched, unused: exporting-cut-flowers-from-kenya, epr-import-certificate-kenya, sitemaps).
Lanes 19 Dec: China footwear/sector (A), India steel/sector (B), exports from Kenya, honey (C), China seasonal, Chinese New Year (D), Dubai perfume (E). Link posts: India agricultural machinery.
Chinese New Year 2027 = 6 Feb 2027, re-confirmed by web search this run (Farmers' Almanac, Office Holidays).
Photos (none used 12–18 Dec, checked against LOG prose): terminal-aerial_01 (A, Story A, A video), containers-dark-sky_01 (B rail, Story B, B video), container-stack-texture_01 (C), yard-night-aerial_01 (D slide 1). E and D slides 2–7 have no photo. No new photos added (search hosts still unreachable, issue #1; not retried). Reviewer note: containers-dark-sky_01 comes from the same orange low-angle shoot as containers-teal-sky_01 (14 Dec E), so don't use the two within a week of each other.
Tool note: plan.py's "photos free" list wrongly included photos used 17–18 Dec (sts-crane-portrait_01, ship-aerial_01, air-night-apron_01, container-trailer-sky_01). It only matches photo names on lines that carry an ISO date, so the "Photos (…)" prose lines are missed. Check the photos by hand until this is fixed.
- 19 A `posters/2026-12-19_a_shoe-brands.jpg`: EDUCATIONAL "Branded shoes from China? Declare the brand." Woven brand label (™ ®, stitched border) on the photo: footwear, HS chapter 64, brand rights checked at import, on the ACA's Phase II list since 1 May 2023. Two icon points: declare the trademarks on KenTrade's single window when the IDF is applied for, and the ACA import permit is processed there; buy only genuine stock from authorised suppliers, since counterfeits face seizure, forfeiture or prosecution. Plus "Own-brand or unbranded stock? Declare it clearly too." Source: importing-footwear-from-china-to-kenya/. QA: fixed (r1 hang tag repeated 14 Dec C → woven label; scrim seam feathered).
- Story A `posters/stories/2026-12-19_a_shoe-brands_story.jpg` (cue "Tap the link for all 7 footwear checks" above the sticker zone). QA: fixed (r1 tag + scrim; r2 logo scrim, self-checked). Not scheduled this run (Instagram/Facebook cap; Stories are skipped first per INSIGHTS).
- 19 A video `posters/videos/2026-12-19_a_shoe-brands.mp4` (+ _cover.jpg): seed 20261220; wipe; pluck; 7 s; 13.6 s; offset 5100; headline "Branded shoes? Declare it"; tagline "FROM CHINA · CLEARED AND DELIVERED". QA: fixed (re-rendered from the fixed A).
- 19 B `posters/2026-12-19_b_steel-lines.jpg`: CTA "'MS pipes' is not a description" (steel from India). Light paper layout with an orange container photo rail, a struck-through "MS pipes, assorted / 1 lot" invoice line, and chips for what each line needs: product type, steel grade, coated or galvanised, size and wall thickness, length, pieces and bundles, weight, value. Ask: send your supplier's draft invoice before the order is fixed, WhatsApp button. Source: importing-steel-products-from-india-to-kenya/. QA: pass.
- Story B `posters/stories/2026-12-19_b_steel-lines_story.jpg` (WhatsApp ask and number on the image). QA: pass. Not scheduled yet (cap).
- 19 B video `posters/videos/2026-12-19_b_steel-lines.mp4` (+ _cover.jpg): seed 20261221; wipe_up; ambient; 7 s; 13.6 s; offset 5100; headline "Steel from India? Read this". QA: pass.
- 19 C `posters/2026-12-19_c_honey-lab.jpg`: DID YOU KNOW "Exporting honey? The lab report checks 4 things": four honeycomb hexagons (moisture, HMF, diastase, antibiotic and pesticide residues); some destination markets ask for extra tests. Source: exporting-honey-from-kenya/. QA: pass.
- 19 D CAROUSEL, 7 slides `posters/2026-12-19_d_cny-dates_01..07.jpg`, PDF `posters/docs/2026-12-19_d_cny-dates.pdf`, SEASONAL (Chinese New Year): "Ask every supplier for 4 dates". 02 last day to place orders; 03 last production day; 04 last cargo-ready day; 05 first production day after the holiday, with each date confirmed per factory since closures vary; 06 running late: bring production forward, or move part of the order by air (air costs more per kg but can save a selling window; sea stays economical for planned volume); 07 WhatsApp CTA. Device: a blank date field plus a 4-dot track to a "6 Feb 2027" marker. Source: q1-2027-import-planning-checklist-kenya/. No closure lengths or transit times. QA: fixed (r1 pre-printed 2027 on slides 2–4 → blank year; slide 6 cards sized to content).
- 19 E `posters/2026-12-19_e_perfume-kebs-ppb.jpg`: THIS OR THAT "Your perfume stock: KEBS or PPB?", as stacked A/B answer strips on paper: A KEBS (everyday cosmetics; a plain fragrance sits on the cosmetic side); B PPB (medicinal claims or pharmacologically active ingredients can cross into Pharmacy and Poisons Board territory); read every box. Source: importing-perfumes-from-dubai-to-kenya/. QA: fixed (r1 OR-seam split repeated 15 Dec C → stacked strips).
- Link posts (X, FB, LinkedIn): importing-agricultural-machinery-from-india-to-kenya (no single published age-limit standard for used farm equipment, unlike vehicles; valuation draws closer examination; have a condition report and valuation support ready).
Device note: new devices today: a woven brand label with ™ ®, a struck-through invoice line with spec chips beside a photo rail, a honeycomb hexagon cluster, a blank date field with a 4-dot countdown track, stacked A/B answer strips.

## Scheduled this run (2026-12-18 06:51)
Quality gate: 12 images + PDF + 2 Stories + 2 videos/covers + 23 captions. One fresh reviewer agent, 2 rounds. r1: B, Story B, C, B video and captions B/D/E/link passed; A, Story A, D, E, the A video and captions A/C were sent back for fixes. r2: A, A video, D, E and caption C passed; Story A's logo scrim and the A alt text got final mechanical fixes, self-checked. Dropped: none.
Buffer 2:
- Instagram 19 Dec 07:30 A REEL (6b24b140fe56bf747ce87841); 10:00 C (6b24b161fe56bf747ce88017); 13:00 D carousel (7) (6b24b18ac0c7ba1de1768b0b)
- TikTok 19 Dec 07:30 A VIDEO (6b24b1409ad967ec1eee1046); 10:00 C (6b24b1619ad967ec1eee216a); 13:00 D carousel (6b24b18b51188606e6119967); 18:00 B VIDEO (6b24b15f1944729d88aa0c3a); 20:30 E (6b24b1a19ad967ec1eee3380)
- Threads 19 Dec 07:30 A (6b24b14151188606e6117ec1); 10:00 C (6b24b189fe56bf747ce8a1cd); 18:00 B (6b24b15f4487d8c9691f1418)
Buffer:
- X 19 Dec 08:00 link agri machinery (6b24b1a24487d8c9691f2aa2); 10:30 A (6b24b14151188606e6117ec2); 12:00 C (6b24b189c0c7ba1de1768af6); 17:00 B (6b24b16051188606e6118510); 20:00 D slides 1, 2, 6, 7 (6b24b18cfe56bf747ce8a1e1)
- Facebook 19 Dec 10:00 link (6b24b1a31944729d88aa2be0); 13:00 A (6b24b1421944729d88aa0410); 17:00 C (6b24b18ac0c7ba1de1768af8); 20:00 B (6b24b16051188606e6118511)
- LinkedIn 19 Dec 11:00 link (6b24b1a41944729d88aa2be1); 13:00 A (6b24b14251188606e6117ee6); 17:00 D PDF document (6b24b1a151188606e6119dd1)
All 23 posts accepted, no errors.
Held for the 20:51 evening check (10-post caps reached; they free up as today's posts publish): Instagram 19 Dec 08:00 Story A, 18:00 B Reel (posters/videos/2026-12-19_b_steel-lines.mp4), 18:30 Story B (wa.me), 20:30 E; Facebook 19 Dec 08:00 Story A, 18:30 Story B. All assets and captions for these are ready in this entry (captions: reuse the TikTok/Facebook wording with "link in bio" on Instagram).
Failures: no new error posts. All existing error posts (newest 15 Dec IG Story A) are older than 48 h and were handled in earlier runs. None deleted.

### Summary (main run 2026-12-18 06:51)
1. Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Assets pushed to main after the gate (commit fe089b0); all 16 raw URLs returned 200.
2. Quality gate: 12 images + PDF + 2 Stories + 2 videos + 23 captions; one fresh reviewer agent, 2 rounds. Passed first time: B, Story B, C, B video, captions B/D/E/link. Fixed: A (hang tag → woven label, scrim), Story A (scrim, logo scrim), A video (re-rendered), D (blank year on slides 2–4, slide 6 cards), E (OR split → stacked strips), captions A (Threads/X ask, WhatsApp marker, alt text) and C (Threads WhatsApp marker). Dropped: none.
3. Slots filled for Sat 19 Dec, 23 posts. A: branded shoes from China, declare the brand (China; terminal-aerial_01), IG Reel + TikTok video (wipe, pluck). B: steel from India, "MS pipes" is not a description (India; containers-dark-sky_01), TikTok video (wipe_up, ambient); the IG Reel is held for the evening run. C: honey export lab report, did you know (exports; container-stack-texture_01). D: 7-slide carousel, Chinese New Year, 4 dates to get from your supplier (China, seasonal; yard-night-aerial_01 hook; LinkedIn PDF). E: perfume from Dubai, KEBS or PPB, this or that (Dubai; no photo; TikTok only so far). Link posts: India agricultural machinery. Today (18 Dec) was already full.
4. New creative: woven brand label, struck-through invoice line with spec chips, honeycomb hexagons, a date field with a 4-dot countdown track, stacked A/B answer strips. Photos added: none.
5. Failed posts: none new.
6. Seasonal: 19 D, the Chinese New Year (6 Feb 2027) "get 4 dates from every supplier" carousel. Next: greeting cards on 25 and 26 Dec.
7. Empty in the next 2 days: Sat 19 Dec IG 08:00 Story A, 18:00 B Reel, 18:30 Story B, 20:30 E, and FB 08:00 Story A, 18:30 Story B. These are blocked by the 10-post caps until today's posts publish, so the 20:51 evening check should fill them from the assets above. Sun 20 Dec (recap carousel) is left for the 19 Dec main run.
8. Owner action: none new. Still open: the photo search hosts are unreachable (issue #1).

### Scheduled by publish.py (2026-12-18 09:11 EAT)
- instagram 2026-12-19T18:00 19 B reel: 6b24ce96b91efb231718f571
- instagram 2026-12-19T20:30 19 E: 6b24ce9653ff05cb29067dac
- facebook 2026-12-19T08:00 19 Story A (MCP): 6b24cea4081fd37b14a77def
Held posts from the 18 Dec main run: 3 of 6 scheduled now (IG 18:00 B Reel and 20:30 E via the Buffer API, the first real API posts; FB 08:00 Story A via MCP). IG Story A 08:00, IG Story B 18:30 and FB Story B 18:30 are in held.json for the 20:51 evening check (no room under the 10-post cap until today's posts publish). Captions reused from the reviewed 19 Dec set.

### Scheduled by publish.py (2026-12-18 20:52 EAT)
- instagram 2026-12-19T08:00 19 Story A: 6b2572dc81f4f96425dc7aa2
- instagram 2026-12-19T18:30 19 Story B: 6b2572dde7c97fdf6b25bdc2
- Evening check 18 Dec: scheduled 3 held 19 Dec Stories (IG A, IG B, FB B); nothing still held.

### Scheduled by publish.py (2026-12-19 07:07 EAT)
- instagram 2026-12-20T07:30 20 A: 6b260300d0c4ec9f2a36155f
- threads 2026-12-20T07:30 20 A: 6b260301d0c4ec9f2a361560
- tiktok 2026-12-20T07:30 20 A: 6b2603014d1fecd24a854d72
- instagram 2026-12-20T10:00 20 C: 6b26030287352906befbc954
- threads 2026-12-20T10:00 20 C: 6b260302a35e6e409d9c82f8
- tiktok 2026-12-20T10:00 20 C: 6b260302d0c4ec9f2a361565
- instagram 2026-12-20T13:00 20 D: 6b260303d0c4ec9f2a361566
- tiktok 2026-12-20T13:00 20 D: 6b26030326775268ff264e88
- threads 2026-12-20T18:00 20 B: 6b260304d0c4ec9f2a361567
- tiktok 2026-12-20T18:00 20 B: 6b2603054d1fecd24a854db1
- tiktok 2026-12-20T20:30 20 E: 6b260305d0c4ec9f2a36156b
- x 2026-12-20T08:00 20 link (MCP): 6b26032d4d1fecd24a855c98
- facebook 2026-12-20T10:00 20 link (MCP): 6b26032fa35e6e409d9c89dd
- x 2026-12-20T10:30 20 A (MCP): 6b260330d0c4ec9f2a361b28
- linkedin 2026-12-20T11:00 20 link (MCP): 6b26033126775268ff265a9a
- x 2026-12-20T12:00 20 C (MCP): 6b26033187352906befbd40d
- facebook 2026-12-20T13:00 20 A (MCP): 6b2603324d1fecd24a855ca2
- linkedin 2026-12-20T13:00 20 A PDF (MCP): 6b2603504d1fecd24a85629d
- facebook 2026-12-20T17:00 20 C (MCP): 6b260350d0c4ec9f2a36250b
- linkedin 2026-12-20T17:00 20 B (MCP): 6b260351b69b913abb9e6424
- x 2026-12-20T17:00 20 B (MCP): 6b26035126775268ff2664dd
- facebook 2026-12-20T20:00 20 B (MCP): 6b260352b69b913abb9e6427
- x 2026-12-20T20:00 20 D (MCP): 6b260352a35e6e409d9c8c43
Held for the 20:51 evening check (10-post caps): IG 18:00 B Reel, IG 20:30 E, IG 08:00 Story A, IG 18:30 Story B, FB 08:00 Story A, FB 18:30 Story B (held.json).

## 2026-12-20 (Sun) set, built in the 19 Dec main run
- 20 A SUNDAY RECAP CAROUSEL, 7 slides `posters/2026-12-20_a_week-tips_01..07.jpg`, PDF `posters/docs/2026-12-20_a_week-tips.pdf`. Hook: full-bleed port-aerial-berth_01 under navy, day-tab list panel (MON machinery from China / TUE tiles from India / THU furniture from China / FRI goods from the UK / SAT steel from India). Tip slides: navy, Mon–Sat day-tab strip with the source day lit, headline, white icon card, teal NEXT STEP arrow line, source line. Slide 7 teal-to-navy WhatsApp CTA. Tips as first posted: 14 A machine-incentive, 15 A tile-certificate, 17 A furniture-packing, 18 C uk-myth, 19 B steel-lines (same sources). Tracked link: importing-furniture-from-china-to-kenya. QA: fixed (r1 hook too close to 13 Dec + DO THIS box repeat + dead space → new hook and NEXT STEP line; r2 headline contrast → navy band behind headline, r3 self-checked).
- Story A `posters/stories/2026-12-20_a_week-tips_story.jpg` (native 9:16 hook; IG sticker → furniture page UTM instagram 2026-12-20_a). QA: fixed (r1 sticker zone, r2 contrast + scrim seam; r3 self-checked).
- 20 A video `posters/videos/2026-12-20_a_week-tips.mp4` (+ _cover.jpg): Story A hook + chrome-free tip slides 2–6; seed 20261221; wipe; maritime; 7 s; 48.6 s; offset 5100; headline "5 tips from this week". QA: fixed (carousel UI removed; re-rendered).
- 20 B `posters/2026-12-20_b_italy-mode.jpg`: CTA "From Italy: one part or a full container?": machine-shop_01 photo top, two radio tiles on navy (AIR: one spare part needed now, min 45 kg, chargeable weight / FCL: container-load, sale date weeks away, 20ft or 40ft), ask: cargo description, Incoterm (EXW, FCA or FOB), weight and dimensions. Lane: Europe/Italy. Source: italy-to-kenya-freight-guide-air-fcl/. QA: fixed (r1 logo seam, dead space, template too close to 18/19 B → new layout).
- Story B `posters/stories/2026-12-20_b_italy-mode_story.jpg` (IG sticker → wa.me). QA: fixed (r1 sticker zone, one background).
- 20 B video `posters/videos/2026-12-20_b_italy-mode.mp4` (+ _cover.jpg): seed 20261222; wipe_up; piano; 7 s; 13.6 s; offset 5100; headline "Shipping from Italy?". QA: fixed (re-rendered from B r1).
- 20 C `posters/2026-12-20_c_bag-ban.jpg`: QUICK TIP "Check every plastic bag before you order" (packaging from India): plastic carrier bags and flat bags for household and commercial packaging banned since 28 Aug 2017; industrial primary-packaging flat bags exempt only on conditions, NEMA clearance. Device: red no-entry roundel over warehouse-cartons_01. Source: importing-packaging-materials-from-india-to-kenya/. Lane: India. QA: pass.
- 20 D `posters/2026-12-20_d_sealed-route.jpg`: DID YOU KNOW "The inspector seals the container" (sanitary ware from China): PVoC Route A, tested and physically inspected; containerised cargo from China sealed by the PVoC contractor, seal and container numbers on the certificate. Device: sanitary-ware_01 left rail, CoC card with container/seal number rows. Source: importing-sanitary-ware-from-china-to-kenya/. Lane: China. QA: fixed (r1 eyebrow wrap, spacing).
- 20 E `posters/2026-12-20_e_cold-chain.jpg`: QUESTION OF THE DAY "Where could your cold chain break?" (flower exports): four chain links greenhouse / packhouse / road to JKIA / aircraft hold; Rose FCMSA: cold chain cannot break at any point. flower-greenhouse_01. Source: exporting-cut-flowers-from-kenya/. Lane: exports. QA: pass.
- 20 link: shipping-from-china-to-uganda-via-mombasa (transit lane): two legs, KRA customs transit with bond, we handle both; Uganda clearance on the Uganda side. X 08:00, FB 10:00, LinkedIn 11:00.
- New devices today: day-tab list panel and Mon–Sat strip with NEXT STEP arrow line, side-by-side radio option tiles on navy, red no-entry roundel, CoC card with container/seal rows, four-link cold-chain row.

### Summary (main run 2026-12-19 06:51)
1. Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Assets pushed to main after the gate (commit a704372); all 18 raw URLs returned 200.
2. Quality gate: 11 feed images + PDF + 2 Stories + 2 videos + 29 captions; one fresh reviewer agent, 2 rounds plus a self-checked r3 on the recap hook/Story A contrast. Passed first time: C, E, slide 7, captions B/C/D/E/link. Fixed: A hook, tip slides, Story A, A video, B, Story B, B video, D, A captions (see per-asset lines). Dropped: none.
3. Slots for Sun 20 Dec: 23 scheduled (IG 3, TikTok 5, Threads 3, X 5, FB 4, LinkedIn 3); 6 held for the 20:51 check (IG B Reel, IG E, IG/FB Stories A and B). Sat 19 Dec was already full.
4. New creative: see device line above. Photos added: none. First Reel and TikTok videos sent through the Buffer API (IG 07:30 A Reel, TikTok A and B): accepted.
5. Failed posts: none new (7 Dec X and 14 Dec FB Story errors were handled earlier).
6. Seasonal: none today (Christmas reminder ran 18 Dec; greeting cards due 25 and 26 Dec).
7. Empty in the next 2 days: Sun 20 Dec only the 6 held posts (cap; the evening check schedules them). Mon 21 Dec is left for the 20 Dec main run (one day ahead only).
8. Owner action: none new. Still open: photo search hosts unreachable (issue #1).

### Scheduled by publish.py (2026-12-19 20:51 EAT)
- instagram 2026-12-20T18:00 20 B: 6b26c434544619e160afebd1
- instagram 2026-12-20T20:30 20 E: 6b26c434c7a6e541bddbf592
- instagram 2026-12-20T08:00 20 A Story: 6b26c435425e7504c44c78bf
- instagram 2026-12-20T18:30 20 B Story: 6b26c435425e7504c44c79b4
- Evening check 19 Dec: scheduled 6 held posts for 20 Dec (IG 18:00 B, 20:30 E, Stories A/B on IG and FB); none still held.

### Scheduled by publish.py (2026-12-20 07:07 EAT)
- instagram 2026-12-21T07:30 21 A: 6b275494ba690c34a11bb46c
- threads 2026-12-21T07:30 21 A: 6b275494c7a6e541bd0bd342
- tiktok 2026-12-21T07:30 21 A: 6b275495544619e160df78f3
- instagram 2026-12-21T10:00 21 C: 6b275495425e7504c47ccb83
- threads 2026-12-21T10:00 21 C: 6b275495425e7504c47ccb84
- tiktok 2026-12-21T10:00 21 C: 6b2754968853afb10b072b63
- instagram 2026-12-21T13:00 21 D: 6b275496c7a6e541bd0bd346
- tiktok 2026-12-21T13:00 21 D: 6b275497cdca2b4c2a5adb27
- threads 2026-12-21T18:00 21 B: 6b275497ba690c34a11bb4f5
- tiktok 2026-12-21T18:00 21 B: 6b275498544619e160df795a
- tiktok 2026-12-21T20:30 21 E: 6b2754998853afb10b072b6c
- x 2026-12-21T08:00 21 link (MCP): 6b2754b6cdca2b4c2a5ae4fd
- facebook 2026-12-21T10:00 21 link (MCP): 6b2754b7ba690c34a11bba2c
- x 2026-12-21T10:30 21 A (MCP): 6b2754b88853afb10b072cf4
- linkedin 2026-12-21T11:00 21 link (MCP): 6b2754b9c7a6e541bd0bd82b
- x 2026-12-21T12:00 21 C (MCP): 6b2754b9ba690c34a11bba2f
- facebook 2026-12-21T13:00 21 A (MCP): 6b2754ba8853afb10b072cf7
- linkedin 2026-12-21T13:00 21 D PDF (MCP): 6b2754da425e7504c47cdd8a
- facebook 2026-12-21T17:00 21 C (MCP): 6b2754dac7a6e541bd0be8c4
- linkedin 2026-12-21T17:00 21 B (MCP): 6b2754da8853afb10b073d29
- x 2026-12-21T17:00 21 B (MCP): 6b2754db425e7504c47ce0de
- facebook 2026-12-21T20:00 21 B (MCP): 6b2754dbcdca2b4c2a5aea06
- x 2026-12-21T20:00 21 D slides 1, 2, 4, 6 (MCP): 6b2754dc8853afb10b073f2f
Held for the 20:51 evening check (10-post caps): IG 18:00 B Reel, IG 20:30 E, IG 08:00 Story A, IG 18:30 Story B, FB 08:00 Story A, FB 18:30 Story B (held.json).

## 2026-12-21 (Mon) set, built in the 20 Dec main run
- 21 A `posters/2026-12-21_a_pipe-standards.jpg`: EDUCATIONAL "PVC pipes from China? One standard per pipe type": light paper layout, four printed pipe-marking strips (KS ISO 1452 PVC-U pressure / KS ISO 4427 PE pressure / KS ISO 3633 PVC-U soil & waste inside buildings / KS ISO 4435 PVC-U non-pressure underground drainage), get standards from KEBS before production; containers-msc-stack_01 strip. Lane: China. Source: importing-pvc-pipes-from-china-to-kenya/. QA: fixed (r1 layout too close to 18/19 A + crane photo → rebuilt on paper; r2 pass).
- Story A `posters/stories/2026-12-21_a_pipe-standards_story.jpg` (native 9:16 paper layout; IG sticker → PVC page UTM instagram 2026-12-21_a). QA: fixed (rebuilt from new A).
- 21 A video `posters/videos/2026-12-21_a_pipe-standards.mp4` (+ _cover.jpg): seed 20261222; wipe; maritime; 8 s; 14.6 s; offset 5600; headline "PVC pipes from China?". QA: fixed (re-rendered from new A).
- 21 B `posters/2026-12-21_b_bike-questions.jpg`: CTA "Bicycles from India? Tell us 2 things first": photo top (port-kochi-india_01), teal panel with two white question cards and pill options (new or used: used goods only certified under Route A, full consignment inspection and testing; pedal or electric: e-bikes carry extra battery rules), WhatsApp button. Lane: India. Source: importing-bicycles-from-india-to-kenya/. QA: fixed (r1 logo scrim).
- Story B `posters/stories/2026-12-21_b_bike-questions_story.jpg` (IG sticker → wa.me). QA: fixed (r1 panel gap, logo scrim).
- 21 B video `posters/videos/2026-12-21_b_bike-questions.mp4` (+ _cover.jpg): seed 20261223; wipe_up; pluck; 8 s; 14.6 s; offset 5600; headline "Bicycles from India?". QA: pass (re-rendered after B scrim fix).
- 21 C `posters/2026-12-21_c_eei-filing.jpg`: QUICK TIP "Buying from the USA? Agree who files the EEI": navy header, JAL cargo jet band (plane-jal-cargo-sky_01), US$2,500 threshold bar, standard vs routed export cards. EEI in AES when a single Schedule B/HTS code line is over US$2,500. Lane: USA. Source: air-freight-usa-to-kenya/. QA: fixed (r1 scrim/look-alike, r2 scrim edge → redone simpler with navy header; r3 pass).
- 21 D carousel 6 slides `posters/2026-12-21_d_mango-papers_01..06.jpg`, PDF `posters/docs/2026-12-21_d_mango-papers.pdf`: EXAMPLE SCENARIO "Picture this: a buyer in the EU wants your mangoes": hook mangoes-crates_01 (crates only) + 1→4 sequence strip; paper-document cards with "Issued by" rows: AFA export licence (reg 28, Form 19; farm/pack house/vehicle inspection; 1 Jul–30 Jun; offence without licence), KEPHIS registration (two weeks service charter), phyto certificate with EU fruit-fly official statement (one of four options; confirm with KEPHIS), AFA export certificate per consignment (reg 29, Form 21; KEPHIS-certified invoice; maturity report); slide 6 WhatsApp CTA. Lane: exports. Source: exporting-mangoes-from-kenya/. QA: fixed (r1 person at photo edge, seal-like stamps, slide 4 wording, chip-row repeat; r2 pass).
- 21 E `posters/2026-12-21_e_holiday-poll.jpg`: A/B/C POLL + SEASONAL "Christmas week: what's still open on your next shipment?" (A supplier documents / B payments / C all sorted), navy with truck-road-motion_01, three white poll cards. Caption: 25 and 26 Dec public holidays. QA: fixed (r1 crane photo + date tiles echo 18 E, r2 teal clone of 18 E → redone simpler; r3 pass).
- 21 link: dubai-to-kenya-freight-guide-fcl-lcl-air (Dubai lane): air from DXB/DWC, LCL pay only for the space you use, FCL 20ft/40ft, talk before you pay. X 08:00, FB 10:00, LinkedIn 11:00.
- New devices today: printed pipe-marking strips on paper, two-question card with pill options on teal, US$2,500 threshold bar, paper-document cards with "Issued by" rows + 1→4 sequence strip, three white A/B/C poll cards over a road photo.

### Failures
- TikTok 19 Dec 10:00 C (6b24b1619ad967ec1eee216a), 13:00 D (6b24b18b51188606e6119967), 20:30 E (6b24b1a19ad967ec1eee3380): "TikTok is currently experiencing issues with publishing photo posts" (Buffer/TikTok-side outage, not a file problem). Not retried: TikTok is at its 10-post cap with 20 and 21 Dec content, and the honey/CNY/perfume posts ran on every other platform. Handled; watch 20–21 Dec TikTok photo posts.

### Summary (main run 2026-12-20 06:51)
1. Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Assets pushed after the gate (commit 4ba1679); all 17 raw URLs returned 200.
2. Quality gate: 12 feed images + PDF + 2 Stories + 2 videos + 29 captions; one fresh reviewer agent, 3 rounds. Passed first time: B video, link, A/B/E captions, D slide 6. Fixed: A (rebuilt), Story A, A video, B, Story B, D slides 1–5, C/D X captions. C and E hit the 2-round limit and were redone in simpler formats, then passed. Dropped: none.
3. Slots for Mon 21 Dec: 23 scheduled (IG 3, TikTok 5, Threads 3, X 5, FB 4, LinkedIn 3); 6 held for the 20:51 check (IG B Reel, IG E, IG/FB Stories A and B). Sun 20 Dec was already full.
4. New creative: see the device line above. Photos added: none.
5. Failed posts: 3 TikTok photo posts on 19 Dec (TikTok-side outage); not retried, see Failures.
6. Seasonal: 21 E Christmas-week poll (25/26 Dec holidays). Greeting cards are due on 25 and 26 Dec.
7. Empty in the next 2 days: Mon 21 Dec only the 6 held posts (cap; the evening check schedules them). Tue 22 Dec is left for the 21 Dec main run (one day ahead only).
8. Owner action: none new. Still open: photo search hosts unreachable (issue #1).

### Scheduled by publish.py (2026-12-20 20:52 EAT)
- instagram 2026-12-21T18:00 21 B: 6b2815c0c7a6e541bd52708e
- instagram 2026-12-21T20:30 21 E: 6b2815c11ade8fa540b12786
- instagram 2026-12-21T08:00 21 A Story: 6b2815c10a2e7b2b42863030
- instagram 2026-12-21T18:30 21 B Story: 6b2815c2c7a6e541bd527091
- Evening check 20 Dec: scheduled 6 held posts for 21 Dec (4 Instagram incl. Stories via API, 2 Facebook Stories via MCP); nothing held now.

### Scheduled by publish.py (2026-12-21 07:06 EAT)
- instagram 2026-12-22T07:30 22 A: 6b28a5b4e5e3a1422b4a22b2
- threads 2026-12-22T07:30 22 A: 6b28a5b5544619e1605be4f9
- tiktok 2026-12-22T07:30 22 A: 6b28a5b6f2c012c1b7a1700b
- instagram 2026-12-22T10:00 22 C: 6b28a5b669ca630ae27035cc
- threads 2026-12-22T10:00 22 C: 6b28a5b61ade8fa540e3ccba
- tiktok 2026-12-22T10:00 22 C: 6b28a5b769ca630ae27038a5
- instagram 2026-12-22T13:00 22 D: 6b28a5b7544619e1605be72f
- tiktok 2026-12-22T13:00 22 D: 6b28a5b81ade8fa540e3cd46
- threads 2026-12-22T18:00 22 B: 6b28a5b8f2c012c1b7a17024
- tiktok 2026-12-22T18:00 22 B: 6b28a5b9544619e1605be8b0
- tiktok 2026-12-22T20:30 22 E: 6b28a5b9f2c012c1b7a17182
- x 2026-12-22T08:00 22 link (MCP): 6b28a5dde5e3a1422b4a3046
- facebook 2026-12-22T10:00 22 link (MCP): 6b28a5e0f2c012c1b7a17946
- x 2026-12-22T10:30 22 A slides 1, 2, 3, 5 (MCP): 6b28a5e0544619e1605bff20
- linkedin 2026-12-22T11:00 22 link (MCP): 6b28a5e1f2c012c1b7a17948
- x 2026-12-22T12:00 22 C (MCP): 6b28a5e2e5e3a1422b4a326b
- facebook 2026-12-22T13:00 22 A (MCP): 6b28a5e2e5e3a1422b4a326c
- linkedin 2026-12-22T13:00 22 A PDF (MCP): 6b28a600e5e3a1422b4a46b0
- facebook 2026-12-22T17:00 22 C (MCP): 6b28a600e5e3a1422b4a46b1
- linkedin 2026-12-22T17:00 22 B (MCP): 6b28a601544619e1605c15ce
- x 2026-12-22T17:00 22 B (MCP): 6b28a601e5e3a1422b4a46c2
- facebook 2026-12-22T20:00 22 B (MCP): 6b28a602f2c012c1b7a18771
- x 2026-12-22T20:00 22 D (MCP): 6b28a602f2c012c1b7a18775
Held for the 20:51 evening check (10-post caps): IG 18:00 B Reel, IG 20:30 E, IG 08:00 Story A, IG 18:30 Story B, FB 08:00 Story A, FB 18:30 Story B (held.json).

## 2026-12-22 (Tue) set, built in the 21 Dec main run
- 22 A carousel 5 slides `posters/2026-12-22_a_parts-checks_01..05.jpg`, PDF `posters/docs/2026-12-22_a_parts-checks.pdf`: EDUCATIONAL "Spare parts: sort these in China": hook alloy-wheels_01 + 3 white chips; paper slides with a hanging parts tag per check: QISJ also KEBS's contractor for motor vehicles, spare parts and mobile equipment (Zone 1, eight contractors); manufacturer's own lab reports accepted only if IATF 16949 certified; Annex 1 exemption route for new parts from the vehicle manufacturer or its authorised representative (authorisation, warranty, KEBS importer registration, conformity evidence); slide 5 teal WhatsApp CTA. Lane: China. Source: importing-vehicle-spare-parts-from-china-to-kenya/. QA: fixed (r1 EPR slide repeated 16 Dec fact → Annex 1; hook retitled; slide 2 wording; r2 pass).
- Story A `posters/stories/2026-12-22_a_parts-checks_story.jpg` (native 9:16, paper panel; IG sticker → spare-parts page UTM instagram 2026-12-22_a). QA: fixed (r1 scrim edge, cue in sticker zone, EPR line; r2 pass).
- 22 A video `posters/videos/2026-12-22_a_parts-checks.mp4` (+ _cover.jpg): chrome-free Story hook + slides 2–4; seed 20261223; wipe; ambient; 7 s; 34.6 s; offset 5100; headline "Spare parts from China?". QA: pass (re-rendered after A fixes).
- 22 B `posters/2026-12-22_b_pvoc-plan.jpg`: CTA "Kitchenware from India: the inspection happens before it ships": navy, white production-plan bar chart (production → complete request → inspection, sea normally ≤4 working days, air 1 working day), India contractors SGS, Intertek, TÜV Rheinland, Bureau Veritas; ship-deck-containers_01 bottom strip; "send your proforma invoice and production end date". Lane: India. Source: importing-kitchenware-from-india-to-kenya/. QA: fixed (r1 carton-size ask repeated 17 Dec + look-alike with D → replaced by PVoC topic; r2 "normally", CTA panel, bar order; r3 pass).
- Story B `posters/stories/2026-12-22_b_pvoc-plan_story.jpg` (IG sticker → wa.me). QA: fixed (rebuilt with new B; r2 pass).
- 22 B video `posters/videos/2026-12-22_b_pvoc-plan.mp4` (+ _cover.jpg): seed 20261224; wipe_up; piano; 8 s; 14.6 s; offset 5600; headline "Kitchenware from India?". QA: pass.
- 22 C `posters/2026-12-22_c_rwanda-bl.jpg`: MYTH VS FACT "the B/L can just say Mombasa": port-trucks-aerial_01 top, navy myth box, B/L detail card with final destination Mombasa struck → Rwanda. Fact: B/L should show Rwanda as destination and line up with the transit declaration in Mombasa. Lane: transit (China→Rwanda). Source: shipping-from-china-to-rwanda-via-mombasa/. QA: fixed (r1 logo scrim, dead space; r2 pass).
- 22 D `posters/2026-12-22_d_swiss-part.jpg`: EXAMPLE SCENARIO "Picture this: one Swiss machine part is holding your line": full-bleed plane-klm-runway_01, white status ticket (line stopped / option air freight), air freight most useful when a delay costs more than the freight; quote needs location, cargo, packages, gross weight, dimensions. Lane: Switzerland air. Source: air-freight-switzerland-to-kenya-guide/. QA: fixed (r1 look-alike with B, scrim → relaid; r2 pass).
- 22 E `posters/2026-12-22_e_first-call.jpg`: QUESTION OF THE DAY "First call: did they ask these?": paper + docs-calculator_01 right rail, five question cards (what exactly, where from/Incoterm, timeline, first import, intended use). Lane: origin-neutral process. Source: your-first-conversation-with-a-clearing-agent-what-it-should-cover/. QA: pass (headline shortened in r1).
- 22 link: shipping-from-uk-to-kenya-guide (UK lane): air from major UK airports such as Heathrow or Manchester; sea more economical for bulk/heavy; FCL dedicated container; talk before you pay. X 08:00, FB 10:00, LinkedIn 11:00.
- New devices today: hanging parts tags with string on paper, production-plan bar chart (Gantt-style), B/L detail card with struck destination, single status ticket on full-bleed photo.

### Failures
- TikTok 20 Dec 10:00 C (6b260302d0c4ec9f2a361565), 13:00 D (6b26030326775268ff264e88), 20:30 E (6b260305d0c4ec9f2a36156b): "TikTok is currently experiencing issues with publishing photo posts" again (Buffer/TikTok-side, second day running). Not retried: TikTok is at its 10-post cap with 21–22 Dec content. Handled; watch 21–22 Dec TikTok photo posts (C/D/E).
- X 20 Dec 10:30 A recap carousel (6b260330d0c4ec9f2a361b28): Buffer "An unknown error has occurred". Not retried: X is at its 10-post cap with 21–22 Dec posts, and the Sunday recap is stale by now; it ran on every other platform. Handled.

### Summary (main run 2026-12-21 06:51)
1. Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Assets pushed after the gate; all 16 raw URLs returned 200.
2. Quality gate: 9 feed images + PDF + 2 Stories + 2 videos + 29 captions; one fresh reviewer agent, 2 rounds plus a B confirmation. Passed first time: E, both videos, all photos. Fixed: A (EPR repeat → Annex 1, hook), Story A, B (replaced: carton-size ask repeated 17 Dec → PVoC timing), Story B, C, D (relaid), link caption (1 CBM repeat), A/C/D captions. Dropped: none.
3. Slots for Tue 22 Dec: 23 scheduled (IG 3, TikTok 5, Threads 3, X 5, FB 4, LinkedIn 3); 6 held for the 20:51 check (IG B Reel, IG E, IG/FB Stories A and B). Mon 21 Dec was already full.
4. New creative: see the device line above. Photos added: none.
5. Failed posts: 3 TikTok photo posts on 20 Dec (TikTok-side outage, second day) and the X 20 Dec recap (unknown error); not retried (caps), see Failures.
6. Seasonal: none today (21 E covered Christmas week; greeting cards due 25 and 26 Dec).
7. Empty in the next 2 days: Tue 22 Dec only the 6 held posts (cap; the evening check schedules them). Wed 23 Dec is left for the 22 Dec main run (one day ahead only).
8. Owner action: none new. Still open: photo search hosts unreachable (issue #1).

### Scheduled by publish.py (2026-12-21 20:51 EAT)
- instagram 2026-12-22T18:00 22 B: 6b296739e64b62e1bd1314a8
- instagram 2026-12-22T20:30 22 E: 6b296739a56bea5a802e6b01
- instagram 2026-12-22T08:00 22 A Story: 6b2967397a792a6c599d2080
- instagram 2026-12-22T18:30 22 B Story: 6b29673a7b445fa261067842
- Evening check 21 Dec: held posts scheduled for 22 Dec (Instagram 4 via API; Facebook Stories A/B via MCP). Nothing held now.

### Scheduled by publish.py (2026-12-22 07:01 EAT)
- instagram 2026-12-23T07:30 23 A: 6b29f62d63db521ce11ef1e7
- threads 2026-12-23T07:30 23 A: 6b29f62db3b57be55d186351
- tiktok 2026-12-23T07:30 23 A: 6b29f62e8ce2727aa11c21f0
- instagram 2026-12-23T10:00 23 C: 6b29f62eb73269c5661cd3f5
- threads 2026-12-23T10:00 23 C: 6b29f62f63db521ce11ef1ee
- tiktok 2026-12-23T10:00 23 C: 6b29f62fb3fbd43a63b05c51
- instagram 2026-12-23T13:00 23 D: 6b29f62fb3b57be55d186358
- tiktok 2026-12-23T13:00 23 D: 6b29f63063db521ce11ef319
- threads 2026-12-23T18:00 23 B: 6b29f631b3b57be55d18635c
- tiktok 2026-12-23T18:00 23 B: 6b29f631b3b57be55d186372
- tiktok 2026-12-23T20:30 23 E: 6b29f632b3fbd43a63b05d72
- x 2026-12-23T08:00 23 link (MCP): 6b29f697b73269c5661cfd26
- facebook 2026-12-23T10:00 23 link (MCP): 6b29f6988ce2727aa11c4bbb
- x 2026-12-23T10:30 23 A (MCP): 6b29f699b3b57be55d188eeb
- linkedin 2026-12-23T11:00 23 link (MCP): 6b29f69a57f52dcb11f8d5c5
- x 2026-12-23T12:00 23 C (MCP): 6b29f69ab73269c5661cfd38
- facebook 2026-12-23T13:00 23 A (MCP): 6b29f69bb73269c5661cfd39
- linkedin 2026-12-23T13:00 23 A (MCP): 6b29f69b63db521ce11f2767
- facebook 2026-12-23T17:00 23 C (MCP): 6b29f69c57f52dcb11f8d5fe
- linkedin 2026-12-23T17:00 23 D PDF (MCP): 6b29f69c57f52dcb11f8d60e
- x 2026-12-23T17:00 23 B (MCP): 6b29f69db73269c5661d0410
- facebook 2026-12-23T20:00 23 B (MCP): 6b29f69db3fbd43a63b082ed
- x 2026-12-23T20:00 23 D slides 1, 2, 3, 5 (MCP): 6b29f69e57f52dcb11f8d610
Held for the 20:51 evening check (10-post caps): IG 18:00 B Reel, IG 20:30 E, IG 08:00 Story A, IG 18:30 Story B, FB 08:00 Story A, FB 18:30 Story B (held.json).

## 2026-12-23 (Wed) set, built in the 22 Dec main run
- 23 A `posters/2026-12-23_a_farm-machinery.jpg`: EDUCATIONAL "Not every farm machine is zero-rated": tractor-field_01 band (cab cropped out), white duty table: tractors/ploughs/harvesters largely zero-rated; pumps depend on product; mills/dryers/sorters may be general machinery; IDF and RDL still apply. Lane: India. Source: importing-agricultural-machinery-from-india-to-kenya/. QA: pass (spacing polished).
- Story A `posters/stories/2026-12-23_a_farm-machinery_story.jpg` (IG sticker → farm machinery page, UTM instagram 2026-12-23_a). QA: fixed (r1 "tap the link" cue replaced by a WhatsApp ask that also works on Facebook).
- 23 A video `posters/videos/2026-12-23_a_farm-machinery.mp4` (+ _cover.jpg): seed 20261224; wipe_up; pluck; 8 s; 14.6 s; offset 5600; headline "Farm machinery from India?". QA: pass.
- 23 B `posters/2026-12-23_b_gym-equipment.jpg`: CTA "Heavy or bulky? Send weight and size": diagonal gym-equipment_01 photo over paper, drawn weight plate vs carton; strength machines/plates heavy, treadmills/bikes bulky; send invoice and packing list. Lane: China. Source: clearing-agent-for-gym-fitness-equipment-kenya/. QA: fixed (r1 headline, pill contrast; r2 pass).
- Story B `posters/stories/2026-12-23_b_gym-equipment_story.jpg` (IG sticker → wa.me). QA: fixed (as B).
- 23 B video `posters/videos/2026-12-23_b_gym-equipment.mp4` (+ _cover.jpg): seed 20261225; wipe; ambient; 8 s; 14.6 s; offset 5600; headline "Gym equipment from China?". QA: fixed (re-rendered from new B).
- 23 C `posters/2026-12-23_c_craft-blank.jpg`: FILL IN THE BLANK "Exporting crafts? The ____ decides the paperwork" (answer: material): handicraft-baskets_01 over a teal panel; basket = plant product, carved bowl = wood product, beads may be imported. Lane: exports. Source: exporting-handicrafts-from-kenya/. QA: pass (caption fixed: no answer given away).
- 23 D carousel 5 slides `posters/2026-12-23_d_stuck-cargo_01..05.jpg`, PDF `posters/docs/2026-12-23_d_stuck-cargo.pdf`: CHECKLIST "Cargo stuck at the port?": yard-lane-evergreen_01 hook; file to hand over (B/L or AWB, invoice + packing list, COO, KRA PIN); what the agent does first; written cost estimate before you commit; WhatsApp CTA. Lane: origin-neutral. Source: cargo-stuck-at-the-port-kenya/. QA: pass (LinkedIn caption opening fixed).
- 23 E `posters/2026-12-23_e_korea-parts.jpg`: QUESTION OF THE DAY "Which parts are you buying from Korea?" (engines / filters / bearings; tell us the vehicle make and model each part fits): white, type-led, ship-open-sea_01 base strip. Lane: South Korea. Source: importing-spare-parts-from-south-korea-to-kenya/. QA: fixed (r1 EXW/FCA/FOB question repeated 25 Nov; r2 trademark fact repeated 19 Dec; redone simpler, final wording set by the reviewer and applied as written).
- 23 link: air-freight-dubai-to-kenya (Dubai lane): batteries, power banks and perfumes need airline acceptance; DXB/DWC; tell us what is in the cartons before you book. X 08:00, FB 10:00, LinkedIn 11:00. QA: fixed (r1 chargeable-weight repeat).
- New devices today: duty-status table with coloured tags, diagonal photo cut with plate-vs-carton icons, inline blank in a headline on teal, blue-band checklist slides with a blank cost estimate, three-colour type row over a ship strip.

### Failures
- TikTok 21 Dec 10:00 C (6b2754968853afb10b072b63), 13:00 D (6b275497cdca2b4c2a5adb27), 20:30 E (6b2754998853afb10b072b6c): "TikTok is currently experiencing issues with publishing photo posts" for the third day running (9 photo posts lost since 19 Dec; no A/B video errors). Not retried: TikTok is at its 10-post cap. Handled. If 22 Dec C/D/E fail too, make the TikTok C/D/E posts short videos until photo posts work again.

### Summary (main run 2026-12-22 06:51)
1. Push check: OK (main = origin/main; dry-run "Everything up-to-date"). Assets pushed after the gate; all 16 raw URLs returned 200.
2. Quality gate: 9 feed images + PDF + 2 Stories + 2 videos + 29 captions; one fresh reviewer agent, 2 rounds plus an E confirmation. Passed first time: A, A video, C, D slides 1-5, A caption. Fixed: Story A, B, Story B, B video, E (redone), captions B/C/D (LinkedIn)/E/link. Dropped: none.
3. Slots for Wed 23 Dec: 23 scheduled (IG 3, TikTok 5, Threads 3, X 5, FB 4, LinkedIn 3); 6 held for the 20:51 check (IG B Reel, IG E, IG/FB Stories A and B). Tue 22 Dec was already full.
4. New creative: see the device line above. Photos added: none. tractor-field_01 shows two people (one a child) in the cab: cropped out here and noted in CREDITS.md.
5. Failed posts: 3 TikTok photo posts on 21 Dec, see Failures. No new failures on LinkedIn, Facebook or X.
6. Seasonal: none today (greeting cards due 25 and 26 Dec).
7. Empty in the next 2 days: Wed 23 Dec only the 6 held posts (cap). Thu 24 Dec is left for the 23 Dec main run (one day ahead only).
8. Owner action: none new. Still open: issue #1.

### Owner feedback session, 22 Dec 2026 (16:00-16:30 EAT)
- Owner: teal backgrounds look bad; videos too monotonous (audio, transitions). Audit of 124 images, 12-23 Dec: 16 were 12% teal or more, 8 of them about half; hard scrim edge on 21 B; smudge behind the logo on 22 D and 23 D slide 1. Last 24 videos: only wipe/wipe_up, one drum pattern, 104-116 bpm, frozen posters.
- Remade for 23 Dec and swapped into 12 scheduled posts (held.json updated for IG B): `posters/2026-12-23_c_craft-blank_v2.jpg` (off-white panel), `posters/2026-12-23_d_stuck-cargo_v2_01..05.jpg` + PDF v2 (full-width top fade; 2-5 unchanged), `posters/videos/2026-12-23_a_farm-machinery_v2.mp4` (highlife, light opening, cut/stack, navy end; offset 6500), `posters/videos/2026-12-23_b_gym-equipment_v2.mp4` (funk, photo opening, doors/slide, paper end; offset 6500). QA: reviewer passed C, D, Stories and covers; both videos fixed after r1 (pale first frame, logo over photo detail, music dropout) and re-checked by the author + qa_check, not re-reviewed.
- Tools: music.py (9 styles), make_video.py (animated layers, new transitions/openings/end cards, least-recently-used look), render_kit.py (scrim_top, render_layers, scrim-edge check), qa_check.py (12% teal limit, music dropout, repeated look), build.py (skips superseded _vN files). Rules in CLAUDE.md section 9, QA_RUBRIC.md and INSIGHTS.md.

### Scheduled by publish.py (2026-12-22 17:37 EAT)
- instagram 2026-12-23T18:00 23 B: 6b2a8b23a250282f1de7df41
- instagram 2026-12-23T20:30 23 E: 6b2a8b24a250282f1de7df4c
- instagram 2026-12-23T08:00 23 A Story: 6b2a8b24f3df2518881ad948
- instagram 2026-12-23T18:30 23 B Story: 6b2a8b25ecd38c6af9794c92
- facebook 2026-12-23T08:00 23 A Story and 18:30 23 B Story (MCP): scheduled 22 Dec 17:50. Nothing held now; 23 Dec is full, so the 20:51 check has nothing to do.

### Owner feedback session 2, 22 Dec 2026 (16:40-17:55 EAT)
- Owner: full creative freedom (posters, videos, music); audience = commercial importers/exporters with large shipments; some videos blurry; no photos with clearly visible people who aren't Clearon's. All now standing rules (CLAUDE.md §1, §5, §9; INSIGHTS; QA_RUBRIC).
- Blur cause: the files were sharp and Buffer sends them unchanged; small text (24-28 px) and enlarged 1600 px photos went soft after platform compression, and colour was untagged. Fixed in make_video.py / render_kit.py: 34 px minimum, no enlarged photos, one higher-bitrate export, bt709 tag.
- 23 A and B videos rebuilt as short scenes and swapped in (IG, TikTok): `posters/videos/2026-12-23_a_farm-machinery_v3.mp4` (tabla; photo opening; pan, iris, stack, cut; paper end; photos tractor-aerial-field_01, tractors-field-harvest_01, port-cranes-sunset_01), `posters/videos/2026-12-23_b_gym-equipment_v3.mp4` (industrial; dark opening; doors, slide, cut, iris; navy end; photos gym-commercial-rows_01, treadmills-row_01, ship-cranes-dusk_01). Both 20.8 s, offset 4300. QA: fixed after r1 (timing, commas, grainy photo, snow); r2 pass by the independent reviewer (both videos, covers and new photos).
- Music: 6 new styles (15 in all): coastal, tabla, guzheng, industrial, afrobeat, synthwave. New transition: pan.
- Photos added: 9 (last table in CREDITS.md). Blocked for showing people: tractor-field_01, mangoes-crates_01, air-night-apron_01, water-pumps_01, caliper-measuring_01.
- TikTok photo posts published again on 22 Dec (10:00, 13:00): the outage looks over.
- The weekly usage limit reset early (22 Dec evening): the 23 Dec main run builds 24 Dec as normal.

### Trend review 2026-12-22 (trial, not yet used in posts; verify at the original source before using)
- KRA consolidated cargo: details of every individual importer in a consolidated shipment must be declared (announced 28 Oct 2026, reported effective 13 Sep 2026). Source: research.hktdc.com/en/article/MjQ4NTc1MDk3NQ. Strong topic for LCL and forwarders; find the KRA notice first.
- Digital marine cargo insurance mandatory from 1 Nov 2026: matches our page marine-cargo-insurance-kenya-mandatory (page used in the last 28 days).
- Shipping lines returning to the Red Sea/Suez in phases, Dec 2026 to Jan 2027 (zedthree.io, inonafrica.com 15 Dec). Little on East Africa: only usable with a shipping-line notice for our lanes; no transit times.
- KRA auctions of uncollected cargo, 30 days to clear after notice (EACCMA s.42): dates conflict between outlets, so use only the rule, from KRA's own notice.
- Mombasa: Nation (3 Dec) reports at least 8 vessels waiting, The Standard (late Nov) none. Conflicting: rejected.

### Owner feedback session 3, 22 Dec 2026 (17:50-18:40 EAT)
- Owner approves the videos and music; wants more creativity, long-form videos, a weekly trend review and more Kenyan sound. Now in CLAUDE.md §5 (Monday trend review), §7 (Thursday long-form B), §9 (Kenyan sound at least every second video) and INSIGHTS.md.
- Tools: music.py +6 Kenyan styles (21 in all; 104 test tracks, no dropouts); make_video.py picks a Kenyan style at least every second video and allows long videos up to 60 MB (74 s test: 45 MB, sharp at 62 s); captions.py/publish.py send a long_video to Facebook and LinkedIn (format accepted in Buffer drafts, since deleted).
- Reviewer checklist extended (owner, 22 Dec 2026): audience, no people, teal, blur, variety and Kenyan sound on every asset; source checks for trend posts; story checks for long-form (CLAUDE.md §10, QA_RUBRIC.md).
