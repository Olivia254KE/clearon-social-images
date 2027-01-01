## OWNER FEEDBACK, 28 Nov 2026 (standing rules: keep this section in every weekly rewrite)
- Real photography first: the owner wants hyper-realistic, REAL images of port and shipping work (ships, containers,
  cranes, container trucks, yards, air cargo, clearance paperwork), not text-heavy designs with drawn illustrations.
  Use photos from brand/backgrounds/ as the main visual of Posters A/B and most cards (text on a brand panel or dark
  overlay; vary the photo; log which photo each asset used).
- Photo rule (owner, 28 Nov): shipping lines (Maersk, MSC, CMA CGM, ONE...), airlines, terminal operators and
  equipment brands MAY appear: they are the industry. NOT allowed: recognisable faces, and any other logistics,
  clearing, forwarding, courier or ground-handling company (DHL, UPS, FedEx, Kuehne+Nagel, DSV, Bollore, Menzies...).
- Never use AI-generated images or anything that imitates a photo. No grid/blueprint line textures. No blurred copy of
  the poster as a background (Stories: native 9:16 layout, or the poster 1:1 on a clean navy gradient).
- LANES (owner, 28 Nov): Clearon clears and forwards cargo from ANY country. China and India are the main lanes but
  should be about half the content, not all of it. Rotate in Dubai/UAE, UK, USA, Europe (Italy, Switzerland air),
  South Korea, transit to Uganda/Rwanda/DRC through Mombasa, exports from Kenya, and origin-neutral clearing posts.
  The content plan doc has a new "Owner direction, 28 Nov 2026" section with the website pages for each lane.
  CTAs: "from China, India, Dubai, the UK, the US, Europe or anywhere else". The website says Clearon coordinates
  final delivery or pickup after clearance, so "cleared and delivered" wording is allowed.
- Photo library: brand/backgrounds/ (37 vetted Unsplash photos, credits in brand/backgrounds/CREDITS.md). The owner
  has allowed images.unsplash.com and images.pexels.com, so runs may add more: free Unsplash/Pexels licence only
  (never Unsplash+ or Getty), check every photo at full resolution (crop it) for faces and the forbidden
  company types above, add a CREDITS.md line, and
  have the reviewer re-check it. Wanted next: container truck on a road, cargo plane loading, warehouse, Mombasa-like port.
  Never use other workarounds to reach blocked sites. First example in the new style: posters/2026-11-30_b_talk-first_v2.jpg.
- Videos must be as sharp as the stills: use tools/make_video.py as it is now (9:16 layers, high-quality encode).
  Text stays still once it has appeared; never re-add blur fills, grids or lower encoder quality.
- Everything must look premium on a phone: crisp text, nothing smeared, blurry or low-resolution.
- OWNER, 22 Dec 2026 (standing): (1) no teal backgrounds or large teal panels: teal is a small accent; use navy, white,
  off-white and real photos. (2) Videos were monotonous: vary the music, transitions, opening and end card every time and
  tell them in short, bold scenes (CLAUDE.md section 9). (3) No smudge or box behind the logo.
  (4) Audience: commercial importers and exporters with LARGE shipments (containers, heavy and project cargo), not small
  buyers. (5) Full creative freedom for posters, videos and music. (6) No blurry videos: big text, full-size photos.
  (7) No photos with clearly visible people who are not part of Clearon; use Pexels and Unsplash photos of cargo and equipment.
  (8) Owner likes the scene-style videos and the music: do more, be bolder. At least every second video has a Kenyan sound.
  (9) Weekly trend review every Monday and one long-form video a week, Thursday B (CLAUDE.md sections 5 and 7). In the
  weekly performance review, compare trend posts, long-form videos and Kenyan-music videos with the rest.

## OWNER FEEDBACK, 23 Dec 2026: failed posts to work into future runs (keep in every weekly rewrite until all are ticked)
Owner: "About the failed post, maybe we can integrate them in future runs." TikTok rejected these 8 photo posts on
19-21 Dec (a TikTok fault, fixed since 22 Dec), so they never appeared there. Use each ONCE, on TIKTOK ONLY.
How to do it (set up 23 Dec from that request):
- One a day, IN PLACE OF that day's TikTok card in the slot shown: still 5 TikTok posts a day, never an extra one. The
  day's new card still runs on the other platforms. How: after `captions.py build`, change that slot's TikTok entry in
  posts.json (text, images with alt text, title, fact_source; label "RETRY <name>"), then run the checks and review.
- They never appeared on TikTok, so there they do not count as repeats (8-week fact and 7-day photo rules) or as
  failures "already handled" in LOG.md. Tell the reviewer. Every other rule applies: re-read the source page in the run; if a fact changed or the page
  is gone, drop the post and tick it "dropped (reason)".
- Before using one, check that it is still unticked. When it is scheduled or held, change [ ] to [x] with the date and
  commit INSIGHTS.md with LOG.md. If a day is missed or its slot is taken, use the next day's free TikTok card slot,
  still one a day. If TikTok rejects one again, do not retry it.
- Caption = the text below + " Guide: link in bio." + the standard contact line + the closing line + the hashtags. (Closing lines rewritten 23 Dec: no vote or comment requests.)
- Left out for good: 21 Dec E Christmas poll (date passed) and the X 20 Dec Sunday recap (tied to that week).

- [x] (24 Dec 2026: scheduled for 25 Dec 13:00, slide 06 remade as _v2) Fri 25 Dec, 13:00 D: `posters/2026-12-19_d_cny-dates_01..07.jpg (7 slides)`. Source: q1-2027-import-planning-checklist-kenya/
  FIX FIRST: slide 06 has a large teal card and fails qa_check; remake it with a navy or white card as `_v2`. Do not post after 15 Jan 2027.
  Title: Chinese New Year is 6 Feb 2027: 4 dates to ask every supplier
  Text: Chinese New Year is 6 Feb 2027 📅 Ask every supplier for 4 dates: last order day, last production day, last cargo-ready day, first production day after. Swipe and save.
  Closing: Save this and send it to your supplier today. Hashtags: #ChinaToKenya #ChineseNewYear #ClearonLogistics
- [x] (25 Dec 2026: scheduled for 26 Dec 20:30) Sat 26 Dec, 20:30 E (moved from 10:00: greeting day): `posters/2026-12-21_c_eei-filing.jpg`. Source: air-freight-usa-to-kenya/
  Title: Buying from the USA? Agree who files the EEI
  Text: Buying from the USA? EEI must be filed in AES when the value under a single Schedule B or HTS code is over US$2,500. Agree with your supplier who files it before the goods leave.
  Closing: Not sure who files it? Send us your supplier's invoice on WhatsApp before the goods leave. Hashtags: #USAToKenya #AirFreight #ImportKenya #ExportCompliance
- [x] (26 Dec 2026: scheduled for 27 Dec 20:30, image remade as _v2 without "Tell us below") Sun 27 Dec, 20:30 E: `posters/2026-12-20_e_cold-chain.jpg`. Source: exporting-cut-flowers-from-kenya/
  Title: Exporting flowers: where could your cold chain break?
  Text: Exporting flowers: from greenhouse to aircraft hold, the cold chain cannot break at any point. A break is a quality failure and a compliance failure at once.
  Closing: Planning a flower shipment? Send us the packing list and destination on WhatsApp. Hashtags: #KenyaExports #CutFlowers #ColdChain #JKIA
- [x] (27 Dec 2026: scheduled for 28 Dec 13:00) Mon 28 Dec, 13:00 D: `posters/2026-12-20_d_sealed-route.jpg`. Source: importing-sanitary-ware-from-china-to-kenya/
  Title: Sanitary ware from China: the inspector seals the container
  Text: Did you know? Under PVoC Route A, containerised cargo from China must be sealed by the PVoC contractor, with the seal and container numbers on the certificate.
  Closing: Ask your supplier which PVoC route they use before you pay, and send us their answer on WhatsApp. Hashtags: #ChinaToKenya #SanitaryWare #PVoC #KEBS
- [x] (28 Dec 2026: scheduled for 29 Dec 13:00, slide 06 remade on navy as _v2) Tue 29 Dec, 13:00 D: `posters/2026-12-21_d_mango-papers_01..06.jpg (6 slides)`. Source: exporting-mangoes-from-kenya/
  FIX FIRST: slide 06 has a teal background; remake it on navy as `_v2`.
  Title: Picture this: an EU buyer wants your mangoes. Four papers come first
  Text: Picture this: an EU buyer wants your mangoes. Four papers come first: AFA export licence, KEPHIS registration, a phytosanitary certificate with the EU fruit-fly statement, and an AFA export certificate per consignment.
  Closing: Save this list for your next export order. Hashtags: #KenyaExports #Mangoes #Horticulture #KEPHIS
- [x] (29 Dec 2026: scheduled for 30 Dec 20:30, block B remade in blue as _v2) Wed 30 Dec, 20:30 E: `posters/2026-12-19_e_perfume-kebs-ppb.jpg`. Source: importing-perfumes-from-dubai-to-kenya/
  Title: Perfume stock from Dubai: KEBS or PPB?
  Text: Perfume from Dubai: KEBS or PPB? 🧴 Plain fragrances sit on the cosmetic side (KEBS). Medicinal claims or active ingredients can cross into Pharmacy and Poisons Board territory. Read every box.
  Closing: Not sure which side your stock falls on? Send us the product list on WhatsApp. Hashtags: #DubaiToKenya #Perfume #ClearonLogistics
- [x] (30 Dec 2026: scheduled for 31 Dec 10:00) Thu 31 Dec, 10:00 C: `posters/2026-12-20_c_bag-ban.jpg`. Source: importing-packaging-materials-from-india-to-kenya/
  Title: Packaging from India? Check every plastic bag before you order
  Text: Packaging from India? Plastic carrier bags, and flat bags for household and commercial packaging, have been banned in Kenya since 28 August 2017. Check every bag first.
  Closing: Send this to whoever orders your packaging. Hashtags: #IndiaToKenya #Packaging #NEMA #KenyaImports
- [x] (31 Dec 2026: scheduled for 1 Jan 20:30, image rebuilt as _v3: no teal blocks, new photo) Fri 1 Jan, 20:30 E (moved from 10:00: greeting day): `posters/2026-12-19_c_honey-lab.jpg`. Source: exporting-honey-from-kenya/
  Title: Exporting honey? The lab report checks 4 things
  Text: Did you know? A honey export lab report checks 4 things 🍯 Moisture, HMF, diastase activity, and antibiotic residues and pesticides. Some markets want extra tests.
  Closing: Exporting honey soon? Send us the quantity and destination on WhatsApp. Hashtags: #ExportFromKenya #Honey #ClearonLogistics

## OWNER FEEDBACK, 23 Dec 2026: weekly series and volume (keep in every weekly rewrite)
- Volume: the owner says it is too early to judge. Keep the number of posts on every channel as it is. Do not recommend or make cuts
  until the owner reopens it.
- Four weekly series start 8 Jan 2027, in place of existing cards: CLAUDE.md section 7, samples in docs/series/.
- Tax examples always name the goods and their duty rate, and say that the rate changes with the product.
- Voting and "tell us in the comments": the owner doubted they work. Checked in Buffer: the last 200 posts (14-23 Dec, 100 per
  account) had 1 comment in total, although more than half ended in a question or a choice. Owner, 23 Dec: "Change all posts". No post on any channel asks for votes or comments;
  cards close with a useful next step (CLAUDE.md section 7). Do not bring polls back in a weekly review without asking the owner.
- Judge the series after four weeks (first review after 5 Feb 2027) on views, saves, shares, follows and WhatsApp chats if known,
  against the other cards of the same weeks. Do not judge them on comments.
- Owner, 23 Dec: one rate never covers a whole category, rates change, and posts stay online for years. So: exact product and HS code,
  date and source on the image, and an offer to check the reader's own goods (rules in CLAUDE.md section 7).
- Duty rates checked in EAC Gazette Vol. AT 1 No. 16 of 30 June 2026, for Kenya, one year (re-check each time; new Gazette expected mid-2027):
  - 9403.10.00 to 9403.70.00, furniture: 45% instead of the standard EAC 35% (item 219, page 30). Also 45% in the 2025 Gazette, so never say it rose this year. Seats (94.01) are not in that item.
  - 8304.00.00, desktop filing cabinets and desk trays of base metal: 35% or US$350 a tonne, whichever is higher (item 177).
  - 9619.00.90, baby diapers: 35% instead of 25% (item 220).
  - 7318.15.00, steel bolts and screws: 35% or US$350 a tonne, whichever is higher, instead of 25% (item 171, page 26; checked 25 Dec 2026, used 26 Dec A).
  - Say nothing about furniture from China: the policy position is unclear.
- Farm tractors, ploughs, harvesters: Clearon's page says largely 0%, not yet checked in the tariff. Road tractors for semi-trailers are different.
- Product topics from the owner (23 Dec): lifts, truck weighbridges, musical boxes, ice cream baking machines, laser cutting and bending machines.
  Use them only as general topics for cost, question and document posts.
- **No client shipment stories and no photos of client cargo (owner, 23 Dec: "take a reserved view").** A client may be buying for someone else.
  Rule in CLAUDE.md section 7.
- [ ] General advice carousel made from this request: docs/series/5_urgent-air-cargo_01..04.jpg. Use it once as a card carousel in the week of 4 Jan
  2027, in place of a card, after the usual checks and review (page: air-freight-india-to-kenya or exw-vs-fob-india-to-kenya). Tick when scheduled.
- Wording (owner, 23 Dec): EPR is a **permit**, not a certificate. Write "NEMA EPR permit" in every post, even where a source page says certificate. It does **not** apply to all
  cargo: mention it only in a post about goods that need it (check the list on epr-import-certificate-kenya), never as a standard step in general posts.
- Rates for these goods in the EAC tariff (CET 2022, June 2023 version, kra.go.ke/images/publications/CET-2022-version-June-2023.pdf), with no
  Kenyan change in the June 2024, 2025 and 2026 Gazettes (checked 23 Dec 2026):
  lifts 8428.10.00, 0%; weighing machines over 30 kg 8423.82.00 and 8423.89.00, 0%; bakery machinery 8438.10.00 and bakery ovens 8417.20.00, 0%;
  laser cutting 8456.11.00, 0%; numerically controlled bending 8462.22 to 8462.26, 0%; musical boxes 9208.10.00, 10%.
  The exact code of the ice cream baking machine is not confirmed. 0% duty is not tax-free: IDF and RDL still apply. Lifts also pay 16% VAT (owner,
  23 Dec): on an example KSh 3,400,000 of lifts, duty 0, VAT 544,000, IDF 85,000, RDL 68,000, total 697,000. For other 0% goods confirm VAT first.
- Lifts also needed a NEMA EPR permit and a Certificate of Conformity (owner, 23 Dec).
- **What customers usually don't know (owner, 23 Dec 2026).** The owner says there is a big information gap about customs. Use these first for "Ask a Clearing Agent",
  and as topics for other posts. The owner gave themes, not customers' own words: don't put them in quotation marks or say a customer asked them.
  "Many importers think tax is one fee" is fine.
  1. They don't know which taxes apply, and may think tax is a single fee. (Duty, VAT, IDF and RDL, each explained; rate rules in CLAUDE.md section 7.)
  2. They don't know that some goods need permits. (Name the goods and the agency; never imply every cargo needs one.)
  3. They don't know that some goods need PVoC inspection before shipping.
  4. They are surprised by destination inspection at a penalty when PVoC was missed. (Page: what-happens-if-you-ship-goods-to-kenya-without-a-certificate-of-conformity-...)
  Customers are inquisitive: explain plainly, one idea per post, never as if the reader should have known.

## OWNER FEEDBACK, 1 Jan 2027: LCL is not group consolidation (keep in every weekly rewrite)
- The 1 Jan A video "Sharing a container? KRA wants your name" was wrong: it applied KRA's consolidated-cargo rules to LCL. Clearon does direct
  importation only (FCL and LCL, full documents, normal clearance) and does not want group consolidation advertised. Rule: CLAUDE.md section 8.
- The 15 Dec B post "Buying from 3 Alibaba suppliers? Make it one shipment" is withdrawn too: it attracts the same customers. No multi-supplier
  consolidation posts.
- [ ] **Corrected LCL set, approved by the owner on 1 Jan 2027: use it as Monday 4 January's A** (54 s video, still, Story; already reviewed). The Sunday
  3 January main run copies docs/ready/2027-01-04_a_lcl-explained.json into masters.json as letter "a" and schedules it in the normal A slots, YouTube
  reminder included. It has no page link on purpose (the website's LCL page talks about consolidation): keep it so, and set the Story link in posts.json to
  https://wa.me/254115007849. Don't make another A that day, and don't use its photos on 3 January. Tick when scheduled.
- Owner, 1 Jan: the first version "used too little information" and left out the origin side. Educational videos may run 45-60 s with 8-9 scenes when the
  subject is a process, and should cover the whole journey: origin, sea, Mombasa, clearance, delivery.
- Leave that video out of performance comparisons and out of the Sunday recap.

## OWNER FEEDBACK, 23 Dec 2026: video test (keep in every weekly rewrite until decided)
- Owner approved: videos A and B on Facebook as Reels in place of the stills, video B on LinkedIn, no Facebook Stories.
- Two-week test: Facebook from 24 Dec 2026, LinkedIn from 25 Dec 2026, to 7 Jan 2027. In the weekly review, compare reach
  and interactions per post with the A and B stills of 10-23 Dec on the same platform; allow for the holiday weeks.
  In the first review after 7 Jan, recommend to the owner which format to keep on each platform.
- YouTube Shorts (owner, 23 Dec 2026): Threads disconnected (94 posts, 153 views, 25 Nov-22 Dec) and YouTube connected in
  its place. One Short a day from 24 Dec. Judge it after four weeks (new channel). X videos: maybe later.
- YouTube by phone reminder (owner, 31 Dec 2026): Buffer's free plan stopped posting to YouTube by itself, so the owner
  publishes each video by hand from a Buffer reminder. Nothing went out 29 and 30 Dec. Count only videos really on the
  channel, and stay at one a day: don't test a second.

## OWNER FEEDBACK, 23 Dec 2026: narrated long videos (keep in every weekly rewrite)
- Owner approved the narrated format after a sample: likes the output and the transitions, wants it improved each time, checked for
  facts (documents above all; name the export declaration) and posted on YouTube, TikTok, Facebook, Instagram and LinkedIn.
  Every second Thursday from 31 Dec 2026, each based on the content of one Clearon article (CLAUDE.md section 7).
- **31 Dec 2026 B was scheduled on 30 Dec (LinkedIn, Facebook, TikTok; Instagram held for the evening check; YouTube refused).** Earlier note: 31 Dec 2026 B is NOT scheduled yet (corrected 24 Dec: an earlier note said it was, but only the scripts existed). Its captions are in
  docs/ready/long/captions.json under "2026-12-31"; both videos were made, reviewed (pass) and pushed on 24 Dec. The 30 Dec main run
  schedules it: copy that entry into masters.json (chapters and `video_offset` are already in it), make the still for X at 17:00 and the Instagram Story
  at 18:30 (topic "8 papers to ship a container to Kenya"), and re-check the facts. If a video is missing, render it from the two scripts.
- captions.json holds the captions for all seven narrated weeks (31 Dec to 25 Mar). The films for 14 Jan onwards are scripts only: each is
  fact-checked and made in the Wednesday run before it.
- Judge after three films: YouTube views and average time watched, against Shorts; the vertical cut against the other B videos.
- Ideas to improve: phone clips from the Clearon team (owner may supply), an East African road photo, a Kenyan voice.

# Posting insights (written weekly by the performance review)
Last review: week of 14-20 Dec 2026 (fifth review). Anything not listed as a change means "keep current mix".

## Change
- Did you know: below average three weeks running. Use it at most twice a week, and only with a named product or
  a concrete consequence in the first line (not a general rule).
- Poster hooks: lead with the product and the money or delay risk, then name the regulator in the body. Posts that
  opened with a regulator (EPRA, KEBS standards) or a contract clause reached the fewest people this week.
- Facebook Stories: stopped on 23 Dec 2026 (owner) after three weeks with no reach shown in Buffer.

## Keep doing
- Lanes: China and India together at about half, as now; do not push above half. Dubai/UAE and transit posts
  reached above average two weeks running, so keep a Dubai post most weeks and the transit post every fortnight.
- Concrete, product-led posts with one clear trap or rule (Dubai papers, tyres from India, "MS pipes" invoice line)
  and simple CTAs that ask for one thing ("send us the invoice before you pay").
- Checklist carousels and example scenarios in the D slot: both reached above average. Keep at most two carousels a day.
- Fill in the blank: the most reliable card for interactions; keep it in rotation weekly.
- Holiday greeting cards on the day reached furthest two weeks running: keep Christmas, Boxing Day and New Year cards.
- TikTok: keep the A and B videos in the 07:30 and 18:00 slots (most interactions) and image cards in the others
  (most reach). Put the hook on the first frame.
- Term of the day at most once a week (still weak). A direct question must be answered in the same post.
- LinkedIn: keep the daily article link and the PDF carousel (most impressions, even with few interactions).
- X: keep the 08:00 article link with the tracked URL in the text; it is X's best-reaching slot.
- Do not add slots on any platform. (Threads was replaced by YouTube on 23 Dec 2026, owner.)
- Keep contact details on every post, JPG images only, confirmed claims about Clearon only, no invented statistics,
  no AI images, and stay within 10 scheduled posts per channel.

## Watch (not enough evidence yet; no change)
- Instagram: views per post have fallen several weeks at steady volume, and Reels reach least there while carousels
  reach most. If it continues next week, the review may suggest fewer Instagram feed posts or stills instead of Reels.
- TikTok photo posts failed on 19-20 Dec in a TikTok-side outage. If photo posts keep failing, put the still on the
  next free slot only after the outage clears; do not re-render files for it.
- Link clicks remain rare (Facebook only). Keep tracked links early in the caption.

## Habits
- Put the plain page link (no UTM tags; owner, 31 Dec 2026) in the main caption text: first comments need a paid plan on both Buffer accounts.
- Make every call to action specific about what to send (documents, product, origin) and how to reach us.
- If Instagram rejects an image, re-encode it as a baseline JPG without an ICC profile and retry once.
