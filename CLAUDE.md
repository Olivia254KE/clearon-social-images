# Clearon Logistics social autopilot: handover to Claude Code

This is the complete brief for the daily social media run. It replaces the scheduled-task prompt, the standing rules in INSIGHTS.md "OWNER FEEDBACK", and what earlier runs learned. It is the repository's `CLAUDE.md`, so every run loads it automatically.

---

## 1. What the run does
Clearon Logistics is a Kenyan clearing and forwarding company. It sells air and sea freight (FCL and LCL) from any country, customs clearing at Mombasa Port and JKIA, and transit to Uganda, Rwanda and the DRC. Its customers are commercial importers and exporters, not retail.

**Audience (owner, 22 Dec 2026): commercial importers and exporters with large shipments.** Speak to the people who ship by the container or the tonne: manufacturers, distributors, wholesalers, dealers, contractors and developers, large farms and agribusinesses, processors, hotels and institutions fitting out sites, exporters with regular volumes, and freight forwarders with transit cargo.
- Lead with full containers, several containers, heavy, oversized and breakbulk cargo, production lines, project cargo and repeat orders; then planned LCL and commercial air freight. Pick goods and photos at that scale: a yard of tractors, not one; a stack of steel, not a pipe.
- Speak to a business: stock, projects, tenders, plant downtime, landed cost, cash tied up in cargo. Ask for business inputs: invoice and packing list, tonnage or CBM, number of containers, delivery site, order schedule.
- Skip small-buyer topics: single parcels, personal effects, one used car, small online orders, "your first small order", hobby or gift goods.

Run once a day at **06:51 Africa/Nairobi** (main run), plus a light **20:51 Africa/Nairobi** check (see below). Each main run keeps every Buffer channel filled with designed posts, cards, carousels, videos and Stories. Everything is fully automatic: never ask the owner a question, never wait for approval, and never leave a step for the owner to do (one exception, by the owner's choice: YouTube goes out by phone reminder, §6). If something fails, use the fallbacks and keep going. Fewer, better posts are preferred to full slots with weak content.

- **Main run (06:51):** build and schedule tomorrow's full set, plus any of today's slots that are still at least 2 hours away. Don't build further ahead: Instagram carries 7 a day (with 2 Stories) against Buffer's 10-per-channel cap, so one day ahead keeps room for retries.
- **Evening check (20:51):** do only this until it says more work is needed. Run `git fetch origin main && git checkout -B main origin/main`, then `python3 tools/plan.py --evening` (without API keys, pass `--scheduled FILE` holding only `{"channel","dueAt"}` per post from `list_posts`; don't keep the full post bodies).
  - "Evening check: tomorrow full": stop. Build nothing, write nothing, push nothing, and end with that one line.
  - Held posts waiting: `python3 tools/publish.py schedule --held` (with `--via mcp`, send the calls in `mcp_calls.json`), commit `held.json` and a one-line LOG.md note, push, and stop. No rebuilding, no review: these assets already passed the gate.
  - A channel has no posts tomorrow (the morning run failed or was partial): run this brief in full for tomorrow's empty slots only, then log it as a catch-up run.
- **Don't wait in the session for the cap to free up.** When a channel is at 10 posts, `publish.py schedule` saves the extra posts to `held.json`; the evening check schedules them.

## 2. Running it in Claude Code
- **Setup** (schedule, Buffer API keys, MCP servers, permissions, one-time installs): `docs/SETUP.md`. Read it only when setting something up or when it is broken.
- **Notifications:** headless Claude Code has no phone push. End every run by appending the summary (§15) to LOG.md. If something needs the owner, also open a GitHub issue in the repository titled `[ACTION NEEDED] …`, or send an email if you add an email MCP. That issue or email is the alert.

## 3. Scripts do the routine work; Claude does the judgement
The scripts in `tools/` cost almost no tokens. Never do their jobs by hand.

| Script | What it does |
|---|---|
| `plan.py [--days 3]` | Reads both Buffer queues and failed posts (last 48 h) via the API and lists every empty slot (45-minute rule, 2-hour lead, 10-per-channel cap, YouTube 1 a day, Instagram Stories counted). Also lists photos free to use (not in the last 7 days; same-photo twins handled) and pages used in the last 28 days. Writes `plan.json`. Without API keys: `--scheduled FILE`, a JSON list of `{"channel","dueAt"}` saved from the MCP `list_posts`. |
| `render_kit.py` | Design helpers: `page()`, `render()` (with the qa_dom layout check), `photo()`, `photo_crop()`, `icon()`, fonts, logo, footer. Claude writes only each asset's body HTML and CSS. |
| `build.py video <make_video args>` | Makes a video and records its thumbnail offset, cover and style in `videos.json`. It also adds the look to `posters/videos/styles.json`, which is committed. |
| `long_video.py` | Narrated long videos: a widescreen film and a vertical cut from a script file, with voice, music, chapters and cover (see §7). |
| `build.py check <dates>` | Makes or refreshes carousel PDFs, runs the file checks on images, Stories and videos, makes the review sheets, and runs the caption checks on `posts.json`. Prints ALL CHECKS PASSED. |
| `publish.py push` | Commits and pushes to main (retries once), then confirms every image and video link in `posts.json` returns 200. |
| `publish.py schedule` | Schedules the posts in `posts.json` that fit under each channel's 10-post cap (needs a `plan.json` under 3 h old) through the Buffer API and appends the results to LOG.md; saves the rest to `held.json` in the repo. `--held` schedules what `held.json` holds (evening check). `--dry-run` previews. Without keys (or with `--via mcp`) it writes `mcp_calls.json`: the exact create_post arguments for Claude to send through the Buffer MCP tools, unchanged. |
| `plan.py --evening` | The 20:51 check: prints "Evening check: tomorrow full", or the channels with no posts tomorrow and the held posts waiting. |
| `log_tools.py digest` | One line per asset of the last 8 weeks (date, letter, name, format and headline, source pages) plus the last 7 days' device notes, from LOG.md and LOG_ARCHIVE.md. Use it for every repeat check and for the Sunday recap instead of reading LOG.md. |
| `log_tools.py archive` | Moves LOG.md sections older than 14 days to LOG_ARCHIVE.md (nothing deleted). Run at the start of each main run. |
| `build.py recent <date>` | One small labelled contact sheet per earlier day (last 7 days), for the reviewer's no-repeat check. |
| `captions.py build <dates>` | Builds `posts.json` from `masters.json` and `plan.json` (see below). `captions.py show` prints every built caption. |
| `publish.py apitest` | One-off check of the API keys (saves a draft per account). |

**`masters.json`** (in the work folder) is what Claude writes for scheduling: one entry per asset with every sentence written once (`long` for Instagram/Facebook/LinkedIn, `short` for TikTok, `yt_title` for the YouTube title, `x`, the card `question`, `hashtags`, images with alt text, video, Story, PDF). `captions.py build <dates>` turns it into **`posts.json`**: it adds the plain links, "link in bio", contact lines and per-platform hashtags, and places each asset in the empty slots `plan.py` found, following §7 (videos on the A/B video slots, Stories, the LinkedIn PDF, X's 4-image limit). `captions.py`'s help text shows the format. To word one platform differently, add `"override": {"<platform>": "<full caption>"}`; for anything unusual (a failed-post retry), add entries to `posts.json` directly:
```
{"label":"5 A","channel":"instagram|tiktok|youtube|x|facebook|linkedin","due":"2026-12-05T07:30",
 "text":"…","images":[{"path":"posters/…jpg","alt":"…"}],"video":"posters/videos/…mp4","story":true,
 "link":"https://…(link preview, or Story sticker)","pdf":"posters/docs/…pdf","pdf_title":"…","thumb":"posters/…_01.jpg",
 "title":"TikTok title","card":true,"fact_source":"https://clearonlogistics.co.ke/<page>/"}
```
`publish.py` fills in channel IDs, metadata (Facebook type, Instagram post/reel/story, TikTok title, YouTube title and category, link previews), UTC times, raw URLs, video offsets and the scheduling type (YouTube: phone reminder).

**Other token-saving rules (quality stays the same):**
1. Read Clearon pages as text: fetch with curl, strip to text with BeautifulSoup (cut at "Connecting Kenya to the world"), save to scratch files and grep. Never paste whole pages into context.
2. Check images on contact sheets; open a full-size crop only where something looks wrong.
3. Run one reviewer agent for the whole run and send fixes back to the same agent.
4. Read the content plan doc only when the dated rotation changes (it is about 135k characters). The rotation is copied in §5.
5. Keep LOG.md entries to one line per asset, at most about 300 characters: file, format, headline, the fact, source page, photo, QA result.
6. Don't read LOG.md or LOG_ARCHIVE.md whole. Use `log_tools.py digest` and `plan.py`; grep LOG.md for one specific thing when needed.
7. Without Buffer API keys, call `list_posts` only as `plan.py --scheduled` needs, and keep only channel and dueAt from it.

**API note (18 Dec 2026):** the Instagram/TikTok/YouTube account (`ig`) has a Buffer API key, saved as a network secret for api.buffer.com, so no environment variable is needed: the scripts detect it with one probe query. `apitest` saved and read back a correct Instagram draft through it (image by URL, alt text, post type). The cloud proxy holds one key per host, so the LinkedIn/Facebook/X account (`main`) stays on the Buffer MCP connector: `plan.py` reads `ig` from the API and `main` from `--scheduled FILE`, and `publish.py schedule` sends `ig` posts through the API and writes only the `main` posts to `mcp_calls.json`. Reels, Stories, carousels and TikTok videos have not yet gone through the API: if it rejects a field, fix it in `publish.py` (https://developers.buffer.com/explorer.html) or use `--via mcp` for that run, and log it.

## 4. Run order
1. **Repo:**
   - `git fetch origin main && git checkout -B main origin/main` (the clone is often left on a detached HEAD);
   - `git push --dry-run origin main`; its result goes in the first line of the summary;
   - `python3 tools/log_tools.py archive`, then `python3 tools/log_tools.py digest > <work>/digest.txt` and read it;
   - read INSIGHTS.md and the last run's "### Summary" in LOG.md (grep for it; not the whole file).
2. **Plan:** `python3 tools/plan.py`.
   - Failed posts: skip any failure LOG.md already records as handled. For the rest, fix the cause and add a corrected copy to `posts.json` for the next matching empty slot (today if possible).
   - Common causes: a PNG image, an embedded ICC profile, a caption over the limit, a media rejection (re-save the file under a new name).
   - Retry each failure at most once and never delete the failed post. Log it under "Failures".
3. **Content:** pick the themes (§5), lanes and formats for the days with empty slots; soonest first. If time is short, cover today and tomorrow first.
4. **Facts:** read the Clearon pages you need; check the digest for repeats.
5. **Assets:** design with `render_kit.py`, make videos with `build.py video`, look at each asset (§8, §9).
6. **Captions:** write `masters.json` (one entry per asset: long, short and X texts, question, hashtags, images, video, Story, PDF), run `python3 tools/captions.py build <dates>`, then read the built captions with `captions.py show` and fix any that read badly with an `override`.
7. **Checks:** `build.py check <dates>` until ALL CHECKS PASSED, then the design review (§10).
8. **Publish:** `publish.py push`, then `publish.py schedule`, then add the per-asset LOG.md lines and the summary (§15), and commit and push LOG.md, LOG_ARCHIVE.md and `held.json` (or its removal).

## 5. Content plan, themes and lanes
- **Audience first:** every topic must matter to a large commercial shipper (§1). When choosing between two unused pages, take the one with bigger cargo: machinery, construction materials and equipment, industrial raw materials, agricultural equipment, breakbulk, FMCG and appliance distributors, hotel and hospital fit-outs, transit for forwarders, volume exports.
- **Source of truth:** the Claude Docs content plan "Clearon Logistics — Weekly Social Media Content Plan" (slug 52c63717-de65-4365-a3a0-16c7b179a21e).
- **Dated rotation:** Weeks 1–4 are done. Two plan items were never posted because they need the owner: an owner's year-end message video and a live "Importer Clinic: planning Q1 and Chinese New Year". Skip them unless the owner supplies material.
- **Lane cycling:** keep cycling through the lanes (China, India, worldwide origins, transit and exports, compliance, costs and process, sectors), using page URLs not used in the last 4 weeks. The site's sitemap is https://clearonlogistics.co.ke/sitemap_index.xml (it includes the clearing-agent-for-… sector guides and export guides).
- **Weekly trend review (owner, 22 Dec 2026):** every **Monday main run** (first one 28 Dec 2026), before choosing topics, spend about 6–10 web searches on what large importers and exporters in Kenya and East Africa are talking about this week. The results shape the week; the rest of the content plan continues as normal.
  1. **Search** (WebSearch, last 7–10 days): Mombasa port and JKIA cargo; KRA, KenTrade, KEBS, KEPHIS and NEMA notices; EAC tariff and transit news (Uganda, Rwanda, DRC); Red Sea/Suez and shipping-line changes on Asia–East Africa; factory holidays, trade fairs and tenders; sectors in the news (construction, energy, agriculture, manufacturing). Once a month, also look at which social formats and hooks are working for B2B and logistics.
  2. **Verify before using:** open the original notice from the authority (KRA, KPA, KEBS, KenTrade, Kenya Gazette, EAC, shipping line), or two independent major outlets that agree. Check its date. If sources conflict, or it is only a rumour, leave it out.
  3. **Choose 2–3 topics** for Tuesday–Sunday that a large shipper can act on, at most one a day. Lead with what it means for their cargo and what to do. Link the matching Clearon page. One of them becomes the weekly long-form video.
  4. **Write it safely:** say who announced it and when ("KRA notice, 28 October"). No freight-rate or price figures, no predictions, no politics, blame, tragedy or commentary on named companies. Put a date on anything that can change. If the news contradicts a Clearon page or an owner rule (e.g. CFS nomination, §8), don't post it: log it under "For the owner".
  5. **Log it** in LOG.md under "### Trend review <date>": topics found, sources, chosen or rejected and why, and any Clearon page that looks out of date. Compare with INSIGHTS.md: drop trend formats that perform below average two weeks running.
  - A big development on another day (port stoppage, new KRA rule) may replace a card the same day, under the same rules.
- **Lane balance:** China and India together are about half of all content. Rotate the rest through Dubai/UAE, the UK, the USA, Europe (Italy; Switzerland air), South Korea, other origins, transit to Uganda/Rwanda/DRC, exports from Kenya, sector clearing and origin-neutral compliance.
  - At least 2 non-China/India posts a week, including a transit or export post every fortnight.
  - Don't run the transit lane three days in a row.
  - Calls to action welcome any origin: "from China, India, Dubai, the UK, the US, Europe or anywhere else".
- **Lane pages** (all under https://clearonlogistics.co.ke/, each ending with "/"):
  - Freight and services: international-freight-air-sea, clearing-forwarding-services
  - Origins: shipping-from-dubai-to-kenya, -uk-, -usa-, -italy-, air-freight-from-switzerland-to-kenya, shipping-from-south-korea-to-kenya, -china-, -india-
  - Transit and exports: container-transit-to-uganda/rwanda/drc-through-mombasa, transit-cargo-through-kenya, exporting-from-kenya-documents-required-guide
  - India guides: indian-export-documents-kenya-importers, india-to-kenya-freight-guide-fcl-lcl-air, exw-vs-fob-india-to-kenya, india-vs-china-importing-to-kenya, air-freight-india-to-kenya, lcl-shipping-india-to-kenya, fcl-shipping-india-to-kenya-ports
  - China guides: china-to-kenya-freight-guide-fcl-lcl-air, exw-vs-fob-china-to-kenya, lcl-shipping-china-to-kenya, air-freight-china-to-kenya-guangzhou-hong-kong, supplier-documents-checklist-china-to-kenya, 40ft-container-china-to-kenya-landed-cost, pre-shipment-inspection-china-to-kenya, china-cargo-arrival-mombasa-to-delivery
  - Compliance and costs: advance-cargo-declaration-kenya, certificate-of-origin-kenya-imports, marine-cargo-insurance-kenya-mandatory, how-to-calculate-landed-cost-in-kenya, reading-a-clearing-agent-quote, customs-clearance-mistakes-kenya, peak-season-shipping-kenya
  - Process and gateways: clearing-agent-fcl-vs-lcl-kenya, air-freight-vs-sea-freight-kenya, incoterms-explained-kenya-import, clearing-agent-at-mombasa-port, clearing-agent-at-jkia
- **Already used:** don't repeat a fact within 8 weeks; `log_tools.py digest` lists every asset with its source page. The old "CFS nomination rule" is withdrawn (§8).

## 6. Accounts, channels and slots (Africa/Nairobi)
**Buffer** (tools `mcp__Buffer__*`), organisation 6950cc33552e44be216a8b21:

| Channel | Channel ID | Slots |
|---|---|---|
| LinkedIn | 6a643da9e2638b94d7cf91fd | 11:00, 13:00, 17:00 |
| Facebook | 6a643d7ce2638b94d7cf918e | 10:00, 13:00 (A, Reel), 17:00, 20:00 (B, Reel). No Facebook Stories |
| X | 6aa15a02cd8b9c702c37883d | 08:00, 10:30, 12:00, 17:00, 20:00 |

**Buffer 2** (tools `mcp__Buffer_2__*`), organisation 677a36b2d01115824d984204:

| Channel | Channel ID | Slots |
|---|---|---|
| Instagram | 6af1ae8d62b70b94b0ce6f76 | feed 07:30, 10:00, 13:00, 18:00, 20:30; Stories 08:00 (A) and 18:30 (B) |
| TikTok | 6af1b02e62b70b94b0ce7c97 | the 5 feed times |
| YouTube | 6b2b9d6101be4a856cc5279a | one Short a day at 07:30 (video A), **as a phone reminder** (below). Replaced Threads on 23 Dec 2026 (owner) |

**Rules for both accounts:**
- Never use a channel ID with the other connector. If a connector is missing or a channel is disconnected, skip those channels this run and report it in one line.
- Both accounts are on Buffer's free plan: at most 10 scheduled posts per channel. On Instagram, Stories and feed posts share the 10.
- A slot is filled if a post is already scheduled within 45 minutes of it. Leave existing posts alone and never add a second post beside them.
- Every post: mode customScheduled, schedulingType automatic (YouTube: notification), dueAt with +03:00.
- **YouTube goes out by phone reminder (owner, 31 Dec 2026).** Buffer's free plan no longer publishes to YouTube by itself. `publish.py` creates every YouTube post with `schedulingType: "notification"` on both routes; at 07:30 Buffer alerts the owner's phone and the owner publishes the video by hand.
  - Build and schedule the YouTube post every day as before. Never set it to automatic and never try to get round the plan limit. If Buffer refuses a reminder, log the exact message, leave the slot empty and note it on issue #5.
  - Scheduled, or even "sent" in Buffer, means only that the reminder was set or delivered. Say "reminder set" in the log, never "published". `plan.py` lists reminders the owner has not marked as published under "REMINDERS WAITING": they are not failures, so don't retry, repost, delete or chase them. The owner may post without marking it in Buffer.
  - The YouTube app's Shorts screen has a 100-character box for the title, so the reminder text starts with the title on its own line, then the description (`captions.py` does this; an `override` for YouTube must do the same).
  - The owner may publish hours or days late, so a YouTube title or description never says "today", "tomorrow", "this week" or "from Friday": write the date. If the shared text has such a word, give YouTube its own wording with an `override`.
- Never use shareNow. Never set firstComment (it needs a paid plan).
- Do not use Metricool at all.
- Don't add new slots on any platform (INSIGHTS).
- Never edit or delete posts someone else scheduled.

## 7. Each day's content set
Five pieces, each on a different topic:
- **Poster A:** educational, on the day's theme.
- **Poster B:** a clear call to action (itemised quote, send your supplier's documents, talk to us before you ship, chat on WhatsApp). A and B must make clearly different points.
- **Cards C, D, E:** lighter engagement cards. No format twice in a day. Every card gives its answer or its tip in full, on the image or in the caption.
  - **No post on any channel asks for votes or comments (owner, 23 Dec 2026):** no A/B/C polls, "vote", "tell us in the comments", "comment below", "which one are you?" or 👇, on the image, in the caption, in a video or in a Story. The last 200 posts had 1 comment between them, and an unanswered poll looks empty. A question may still open a post or be the headline, if the same post answers it.
  - **Every card caption closes with one useful next step** (`question` in masters.json, the closing line): an offer on WhatsApp that names what to send and what the reader gets back ("Not sure which papers your goods need? Send us the supplier's invoice on WhatsApp and we'll list them."), or "Save this for your next order", or "Send this to whoever handles your shipping". Never use the same closing line twice within a week. Offer only what section 8 confirms.
  - Formats: did you know, quote card (original line, unattributed or credited to "Clearon Logistics", never a real person), myth vs fact, this or that (say which suits which cargo), quick tip, term of the day, spot the mistake, fill in the blank (answer in the caption), question of the day (a question importers ask, with the answer), example scenario.
- **Example scenario,** 2–3 times a week, best as a carousel:
  - an "EXAMPLE" badge on every slide, and "Picture this", "Example" or "Scenario" in the opening line and the caption;
  - no disclaimer line, no names, results, savings or quotes, never presented as a real Clearon client;
  - facts only from Clearon pages or the allowed stable facts.
- **Carousels:** about 1 a day, at most 2, only where a sequence reads better than one image (steps, checklists, comparisons, "5 mistakes", myth-vs-fact series, scenarios).
- **Sunday:** Poster A is a carousel, "This week's 5 import tips". It restates the 5 most useful tips from Mon–Sat exactly as first posted, with the same sources, plus a hook slide and a WhatsApp CTA slide. Its caption asks people to save it. The repeat rule does not apply to it.
- **Videos:** A and B become videos every day. On Instagram and TikTok, the 07:30 slot (A) and the 18:00 slot (B) carry the video (Instagram Reel, TikTok video). **Since 23 Dec 2026 (owner):** Facebook carries both as Reels (A at 13:00, B at 20:00) and LinkedIn carries video B at 17:00; Facebook Stories are stopped. X keeps the still or carousel. This is a two-week test, see INSIGHTS.md "OWNER FEEDBACK, 23 Dec 2026: video test". If a video fails or is rejected, post the still.
- **Weekly long-form video (owner, 22 Dec 2026):** the **Thursday B** video is a 60–100 second story in 10–16 scenes instead of a short one. Pick a subject with a real narrative for a large shipper: a container's journey from factory to site, what happens between vessel arrival and delivery, how to plan a project shipment, one mistake and its consequences, the week's big industry change. Open with the strongest line, change photo or layout every scene, and give it chapters. In `masters.json` set `"long_video": true`: on Facebook it then goes out as an ordinary video post instead of a Reel (X keeps the still). First one: Thursday 31 Dec 2026. If a week's isn't ready or doesn't pass the gate, post a normal short one.
- **Narrated long video (owner approved the format 23 Dec 2026): every second Thursday from 31 Dec 2026 (then 14 and 28 Jan …), it is that Thursday's B.** Made with `tools/long_video.py` (its help text explains the script file); a computer voice speaks and the pictures follow it. Two versions from one topic:
  - a **widescreen film of 3–4 minutes** (`…_b_<name>_wide.mp4`) for YouTube, Facebook and LinkedIn. It takes that day's one YouTube slot;
  - a **vertical cut of 60–90 seconds** with its own script on the most useful part (a checklist, the one mistake) for Instagram and TikTok.
  - **Take the content from one Clearon article (owner, 23 Dec 2026)**: its steps, order and advice, retold in spoken language. Don't mention the article in the video. If the article is older than a rule change, add the newer rule from Clearon's other pages.
  - **Fact-check before recording:** re-read the article and the page of every document, rate and date it names, and confirm rules that changed in the last 12 months with the authority's own notice or two major outlets. Put the month and year on every screen that shows a rule or rate, plus "get your own goods checked" on rates.
  - **When a video lists import documents, list them all:** Import Declaration Form (before shipping), Advance Cargo Declaration (containers by sea, before loading), commercial invoice, packing list, bill of lading, certificate of origin, **export declaration** (required since 1 Sep 2026; not the same as the certificate of origin; keep five years), marine insurance from a Kenya-licensed insurer (enforced since 1 Nov 2026); certificate of conformity and permits only for goods that need them. Re-check the list each time.
  - Order of work: `long_video.py setup`, `voice` (read what was heard: fix clipped or misheard words by rewording), `stills` (look at the sheet), `render` in the background, `qa_check.py`, then the reviewer. In masters.json: `"video"` = vertical, `"video_wide"` = film, `"long_video": true`, `"chapters"` = the chapter times it prints, `"override": {"instagram": …}` for the caption of the cut. X keeps a still.
  - Start this work first in the Wednesday run: it needs the longest. If it isn't ready or fails the gate, post a normal long-form or short B.
  - Topics, in order (skip one if its page changed too much): what happens after arrival (31 Dec, done); importing machinery from China; how the total landed cost is worked out (series rules for rates apply); why cargo gets stuck and what to do; exporting from Kenya: the documents; oversized and heavy cargo; transit through Mombasa for Uganda, Rwanda and the DRC.

**Clients stay private (owner, 23 Dec 2026).** Never tell or hint at a real shipment, and never use a photo or video of client cargo, even without a name: product, route and timing together can identify it, and the client may be buying for someone else. This includes the shipment articles and photos on Clearon's own website: don't link, retell or reuse them. Teach the lesson in general terms instead ("Urgent cargo? Start the papers before it flies"): no "a client", "we recently", dates, release times or crate photos. Use library photos. Photos of cargo may be used only if the owner supplies them for posting and says so.

**Weekly series (owner approved 23 Dec 2026; starts Friday 8 Jan 2027):** four named series. Each one **replaces card C, D or E that day**, on every platform that card goes to. Never add a post: the owner wants the volume on every channel left as it is. Layouts to copy: `docs/series/` (samples and `design.py`); keep the series name in the top-right tag, vary photo and colours.

| Day | Series | Format |
|---|---|---|
| Monday (from 11 Jan) | **Follow the Container** | Carousel. One example 40ft container from China, six weekly episodes: Order, Factory, Loading, At sea, Mombasa, Your site. Each shows one decision, what the importer chose and why, then names the next episode. After episode 6 start a new container on another lane. |
| Tuesday (from 12 Jan) | **Ask a Clearing Agent** | One image, numbered. One question, one plain answer, what to have ready. Start with the owner's list of what customers usually don't know in INSIGHTS.md; after that, use a question from a Clearon page's FAQ. Never say a customer asked it. |
| Wednesday (from 13 Jan), answer Thursday | **Spot the Mistake** | Wednesday: an example document with one fault. Thursday: the same document, fault marked, with the fix. The Thursday answer is not a repeat. Never schedule the first without the second. |
| Friday (from 8 Jan) | **What Will It Really Cost?** | Carousel. Duty, VAT, IDF and RDL worked out on an example order. |

- **Always name the goods, the HS code and the duty rate (owner, 23 Dec 2026).** Never show a bare "25% import duty", and never one rate for a whole category: not all furniture pays the furniture rate. Every tax example, in any post, names the exact product and its HS code, and says that other goods, even in the same category, can pay a different rate. Say it on the image and in the caption.
- **Date, source and disclaimer on every slide that shows a rate or a tax sum (owner: posts may still be seen in two or three years).** Use this line, updated: "General guide only. Duty rate from the EAC Gazette of 30 June 2026, checked December 2026. Rates change, so your goods need their own check." Put the same in the caption, and close by offering to check the HS code and current rate for the reader's exact goods. In any other post, a rate, fee or rule that can change carries its month and year too.
- **Check every duty rate against the official source in the same run:** the latest EAC Gazette of duty measures (eac.int or kra.go.ke; Kenya's one-year rates change every 1 July or so) and, for codes the Gazette does not list, the current EAC Common External Tariff on kra.go.ke. This is the one exception to "no outside rates" in section 8. Open the document itself and find the exact HS code and "Kenya"; a search snippet, news article or memory is not enough, and neither is a Clearon page alone (one said furniture was usually 35% when the Gazette said 45%; corrected 23 Dec 2026). If a Clearon page or the owner's list disagrees with the official document, or the document can't be opened, don't post the rate: choose another product and log the difference under "For the owner". If no product can be confirmed, use a cost question without a rate (EXW against FOB, what a clearing quote includes). Give the reviewer the Gazette page. The formula may repeat weekly; the product may not within 8 weeks. Check the sums with code.
- **No votes or comment requests, as in every post (see cards C, D, E above).** Every series post must be complete with no replies: give the answer, or say when it comes ("The answer is here tomorrow"). Never let the next episode depend on a vote. "Take a guess, then swipe" is fine. The caption's closing line (`question` in masters.json) is a private, useful ask, e.g. "Not sure of your duty rate? Send us your invoice and packing list on WhatsApp." or "Want the next episode? Follow us."
- "EXAMPLE" on every slide of Container and Cost and on every sample document. They count towards the 2-3 example scenarios a week and the limit of 2 carousels a day. CFS nomination (section 8) stays out of the Mombasa episode, even where the source page mentions it.
- If a holiday greeting, a TikTok retry or a failed review takes the slot, move the series to another card slot that day, or skip that week.

**Who gets what:**

| Platform | Posts, in slot order |
|---|---|
| Instagram, TikTok | A, C, B, D, E; Instagram Stories: A at 08:00, B at 18:30 |
| YouTube (phone reminder, §6) | One Short a day: video A; on Thursdays the long-form B (the widescreen film in narrated weeks); or B when it is the better search topic (`"youtube": true` on B in masters.json). No video that day: leave the slot empty. |
| X | article link (no image, URL in the text), A, C, B, D |
| Facebook | article link (link preview only), video A (Reel), C, video B (Reel). No Stories. |
| LinkedIn | article link (link preview only), A, video B. When the day has a carousel, it replaces A on LinkedIn as a PDF document (set `"linkedin_slot": "b"` only if the still of A matters more than video B). |

If LOG.md already records a day's set, reuse those images and captions (newest _vN version), adapted per platform.

**Seasonal timing:**
- Fixed Kenyan holidays: 1 Jan, 1 May, 1 Jun, 10 Oct, 20 Oct, 12 Dec, 25 Dec, 26 Dec.
  - On the day, make a warm branded greeting card as **card C** with `"greeting": true` in `masters.json`. **It is the first post of the day (owner, 23 Dec 2026), never an evening one:** `captions.py` puts it at 07:30 on Instagram and TikTok, 08:00 on X, 10:00 on Facebook and 11:00 on LinkedIn (there it replaces the article link). Video A and the article links move to the slots C would have had. Its caption is a short greeting that closes with a warm wish: no question, no sales pitch.
  - In the week before, a reminder to sort documents and payments early. Don't claim specific port or KRA closures unless an official source read in that run says so.
- Moving dates (Good Friday, Easter Monday, Eid al-Fitr, Chinese New Year, Golden Week 1–7 Oct, Diwali): confirm this year's date by web search in the same run, from an official or major source.
  - Chinese New Year 2027 = 6 Feb 2027 (confirmed in earlier runs). Run "order and ship before the factories close" posts from about 6 weeks before, i.e. from late December. Same idea before Golden Week and Diwali.
  - No closure lengths or freight-rate claims.
- At most 1 seasonal post a day, practical. Peak season: use peak-season-shipping-kenya as written.
- **Next up:** Christmas Day 25 Dec and Boxing Day 26 Dec, then New Year's Day 1 Jan 2027 (greeting cards on the day; a documents-and-payments-early reminder in the days before). Chinese New Year posts are already running (§7 above).

## 8. Facts, contact details and links
- **Facts:**
  - Clearon's own pages are confirmed factual and are the preferred source. Read the page in the same run and state the fact exactly as written (same figure, date and condition). Link it where the platform allows.
  - Outside Clearon's pages, only stable, checkable facts: Incoterm definitions, what FCL, LCL, TEU, B/L, demurrage and similar terms mean, container types, how a process works, holiday dates confirmed as above.
  - News from the weekly trend review (§5) may be used when verified and attributed as described there.
  - No outside statistics, prices, rates, transit times or rankings. Never quote from memory or an earlier run. If unsure, leave it out.
- **Confirmed claims about Clearon:**
  - clearing and forwarding for cargo from any country; air and sea freight (FCL/LCL) from China, India, Dubai/UAE, the UK, the USA, Europe (incl. Italy; Switzerland air), South Korea and other origins;
  - air freight through major cargo airlines and sea freight through major shipping lines;
  - China FCL/LCL from Shanghai, Qingdao, Nansha and Tianjin; China air via Guangzhou Baiyun and Hong Kong; EXW and FOB;
  - advice before shipping; itemised costs; clearance at Mombasa and JKIA with final delivery or pickup coordinated ("cleared and delivered" is allowed);
  - transit to Uganda, Rwanda and the DRC; export clearing; anything else stated on Clearon's website.
  - Never: years in business, client counts, prices, transit times, sailing days, testimonials, results or statistics.
  - Never call a carrier a "partner".
- **Never market containers for sale (owner, 23 Dec 2026).** Clearon supplies containers only on order, and advertising them attracts buyers who are not serious. No post may offer or promote containers for sale (new, used or converted), even if a Clearon page mentions it. Shipping cargo in containers and photos of containers stay fine.
- **Clearon does not offer warehousing (owner, 23 Dec 2026).** Never list or imply warehousing or storage as a Clearon service. Delivery to a client's warehouse and warehouse photos stay fine.
- **LCL is not group consolidation (owner, 1 Jan 2027).** These are two different services, and Clearon offers only the first:
  - **What Clearon does: direct importation, FCL or LCL.** LCL means only that the goods travel in a shared container. At Mombasa the container goes to a CFS, where the cargo is separated, and each importer's goods are then cleared normally, with the same documents and the same customs process as a full container. Documents are always required. "Shared container" in a post means this and nothing else.
  - **What Clearon does not do: group (groupage) consolidation.** There, a company gives out an address in China, receives cargo without documents, fills a container, clears it under KRA's special consolidated-cargo arrangement at a minimum value per container, and customers collect in Nairobi. Never offer, advertise, explain or give tips on it, and never tell readers to deal with "your consolidator".
  - KRA's rules for consolidated cargo (notices 2406 and 2411: importer name, PIN and ID lists, the minimum value per container) belong to that service. Never use them in a post, and never present them as LCL rules.
  - **No "combine your suppliers" posts either (owner, 1 Jan 2027):** don't advertise receiving goods from several suppliers at a warehouse in China and combining them into one shipment, even for one importer. It attracts group-consolidation customers. Skip that part of any source page, and avoid the words "consolidation", "consolidate" and "consolidator" in posts, images and hashtags. Withdrawn for good: `2026-12-15_b_one-shipment` (still, Story, video).
  - The 1 Jan 2027 A set (`2027-01-01_a_shared-list`: still, Story, video) is withdrawn. Never reuse, repost or restate it, including in the Sunday recap of 3 January and as a fallback image.
- **What the owner states is fact (owner, 23 Dec 2026)** until the owner changes it. A reviewer, a news report or a website never overrules it. If something new seems to contradict it, use the owner's version and report the source to the owner; don't drop or soften the statement on your own.
- **Marine insurance (owner, 23 Dec 2026): the requirement is in place.** Imports need marine cargo insurance from a Kenya-licensed insurer, enforced since 1 November 2026. A news report of 18 Dec about a court order on the digital insurance platform does not change this.
- **CFS nomination (owner, 12 and 13 Dec 2026):** the KPA/KRA directive to clear domestic containers at nominated CFSs (announced for 10 Dec 2025) was SUSPENDED; containers are still cleared at the port in Mombasa. Never say CFS nomination is required, mandatory or automatic, and never reuse the 3 Dec or 9 Dec 2026 CFS posts or their facts. Shipping-line notices online that call it in force do not override the owner.
- **Words that need a source** (the caption check flags them): guarantee, cheapest, fastest and similar.
- **Contact details on every post:**
  - Phone and WhatsApp +254 115007849 (https://wa.me/254115007849); email info@clearonlogistics.co.ke.
  - Standard caption line: `📞 +254 115007849 · 💬 WhatsApp: wa.me/254115007849 · ✉️ info@clearonlogistics.co.ke`. On X: `📞/💬 WhatsApp +254 115007849`.
  - Prefer "Chat with us on WhatsApp" as the main ask, and make each ask specific about what to send.
  - Image footers: the phone number with a WhatsApp chat-bubble icon, plus the email.
- **Plain links only (owner, 31 Dec 2026):** every clearonlogistics.co.ke link (text, link preview, Story sticker) is the page address and nothing else, ending in `/`. No `?utm_...` tracking tags: the owner finds them untidy. `qa_check.py` fails any link that has them.
  - Keep the trailing "/" before the "?". No parameters on wa.me links.
  - Instagram and TikTok captions carry no URL: write "link in bio".

## 9. Design and production standards
- **Creative freedom (owner, 22 Dec 2026):** you have full creative control of posters, videos and music. Try new layouts, story shapes, camera moves, type treatments and sounds, and aim to surprise. Only these limits stay: true facts, the brand, real photos, the photo content rule, contact details, no teal backgrounds, and sharp, readable results.
- **Tools:** HTML rendered with Playwright through `tools/render_kit.py`.
  - Fonts: @fontsource Anton (headlines, uppercase) and Poppins (body). Icons: lucide-static.
  - Never use AI images, fake-realistic drawn scenes, grid or blueprint textures, or a blurred poster copy as a background.
- **Brand:** navy #002244, deep navy #001a35, teal #00b9ab, blue #3079ff, white, off-white #f5f1ea.
  - **Teal is an accent only (owner, 22 Dec 2026):** never a background, panel or large box. Use it for a thin line, an icon, a tag or one phrase on navy. On light backgrounds use the deeper teal #00857b for text. Backgrounds are navy, white, off-white or a real photo. `qa_check.py` fails an image that is more than 12% teal.
  - Logo: brand/logo_white.png (on dark) or brand/logo_color.png (on light), about 120 px wide in a top corner, class `logo`. Over a photo, shade it with `scrim_top()` (a full-width fade from the top), never a dark patch in the corner: on open sky that looks like a smudge. `render()` reports any see-through gradient that stops at the edge of its box. No boxes around the logo.
  - Footer: class `footer`. Body text 20 px or more. 40 px safe margin.
- **Photos first:**
  - Use real photos from brand/backgrounds/ as the main visual of Posters A and B and most cards. Text sits on a brand panel, gradient or dark overlay; check contrast (eyebrows and teal headlines over photos failed several times).
  - Embed photos as data URIs, about 1600 px wide. Never upscale a small photo. `photo_crop()` crops at native resolution.
  - Don't reuse a photo within 7 days: check LOG.md and the actual images. Same photo, different filename counts too:
    - container-doors_01 and container-doors_03 are one photo;
    - container-doors_02 and container-doors-lowangle_01 are one photo;
    - ship-tugs_01 and ship-tugs-wide_01 are one photo;
    - port-sea-banner_01 and port-sea-panorama_01 are one photo.
  - Don't repeat a photo within one day's set either.
  - Air photos: air-cargo-hold-view_01, plane-klm-runway_01, plane-jal-cargo-sky_01. 61 photos were imported on 18 Dec 2026 from the article library (see CREDITS.md), including sector and export subjects (textiles, tyres, fruit, nuts, steel, generators, gym kit, handicrafts) for the sector and export lanes.
- **New photos:**
  - Look in the library first; search only when nothing there fits and wasn't used in the last 7 days.
  - How to search (owner approval 18 Dec 2026; the Pexels API key is invalid and Pexels has paused new keys, so don't use the API):
    - read the public search pages with the web-fetch agent: https://unsplash.com/s/photos/<topic> and https://www.pexels.com/search/<topic>/. Skip Unsplash+, Getty, iStock and sponsored results. Download the chosen file from images.unsplash.com or images.pexels.com;
    - or Wikimedia Commons through its API (commons.wikimedia.org/w/api.php, `prop=imageinfo&iiprop=url|size|extmetadata`): only Public domain or CC0 files, never CC BY or CC BY-SA;
    - if a site refuses automated access or a host is blocked, don't work around it: use another source or the library.
  - Licences: Unsplash License, Pexels License, or Public domain/CC0 (never Unsplash+, Getty or any paid image).
  - **No people (owner, 22 Dec 2026):** don't use photos where people who aren't part of Clearon are clearly visible, even without a face showing. Choose ships, containers, cranes, trucks, machines, warehouses and goods, mainly from Pexels and Unsplash. A vehicle whose driver is only an indistinct shape behind glass is acceptable. `plan.py` leaves out library photos that show people (`HAS_PEOPLE`); add to that list when you find another.
  - Check at full resolution: no people, no recognisable faces, and no other logistics, clearing, forwarding, courier or ground-handling brands (DHL, UPS, FedEx, Kuehne+Nagel, DSV, DB Schenker, Bolloré/AGL, Expeditors, Menzies, Swissport, Siginon…). Crop the brand out or reject the photo.
  - Shipping lines, airlines, terminals and equipment brands are fine.
  - Reject anything soft, noisy or under 1600 px on the long side. Save new photos 2200 px tall when the original allows, so they work full screen in videos.
  - Name it `<subject>_NN.jpg`, save as JPEG without an ICC profile at native resolution, and add a line to brand/backgrounds/CREDITS.md (file, source page URL, photographer, licence, notes).
  - Wanted: large-scale commercial cargo (machinery and transformers on low-loaders, breakbulk, steel, rows of new equipment, big warehouses), a container truck on the road, a cargo plane being loaded, a Mombasa-like port, an East African road or border scene for transit posts.
  - If a host is blocked, don't work around it.
- **Variety:**
  - A and B differ in layout, photo and central graphic from each other and from the last 7 days.
  - Cards differ in background, text position and graphic; never two look-alikes in a row. Don't reuse a device from yesterday (e.g. a three-card icon row twice).
  - Already used: numbered document cards, journey line, split air/sea, iceberg, route arcs, A/B/C poll on a container, three-stage timeline, magnifier over a carton, boarding pass, five-step progress line, balance scale, tear-off calendar, receipt slip, forked route, measuring tape, phone chat mock-up, split-flap board, aerial ship with 2×2 cards, tilted quote-request form, CFS fork, giant number, DRC route fork, white-paper three-card tip, LCL/FCL VS cards, checklist panel, drawn India–Kenya air route.
  - Keep the feed mostly photo-led; vary colour (off-white and white layouts break up the navy; no teal backgrounds). Show the product named in the headline when the library has a photo of it.
- **Single images:**
  - 1080×1350, baseline JPEG, quality 93, saved with Pillow without an ICC profile.
  - Name: `posters/YYYY-MM-DD_<a-e>_<short-name>.jpg`.
  - To change an image already scheduled, save it as `_v2` and update those posts; never overwrite a file a scheduled post uses.
- **Carousels:**
  - 3–8 slides of 1080×1350 named `…_01.jpg`, `…_02.jpg`.
  - Slide 1 is a hook with "Swipe →". Middle slides carry one point each. The last slide is the WhatsApp CTA with the number large and the email.
  - Same visual system on every slide: counter "2/7", progress line, logo and footer. Keep elements at the same y on every slide.
  - LinkedIn PDF: `posters/docs/<name>.pdf`, made with Pillow `save_all=True, resolution=150`.
- **Stories:** `posters/stories/<poster name>_story.jpg`, 1080×1920, quality 93, no ICC profile.
  - Native 9:16 layout: header at y≥260, footer ending at y≤1670, with about 180 px clear above the footer for the link sticker. Keep any "tap the link" cue above that zone.
  - Fallback: the poster at 1:1 on a navy gradient or darkened photo.
  - Story A links to the tracked page; Story B links to wa.me. For a carousel, use the hook slide.
  - Stories go to Instagram only (Facebook Stories stopped 23 Dec 2026).
- **Videos:** with `tools/make_video.py`. Owner, 22 Dec 2026: earlier videos were monotonous and some looked blurry. Every video must look and sound different from the ones before it, and stay sharp after the platforms compress it.
  ```
  python3 tools/build.py video --out posters/videos/YYYY-MM-DD_<letter>_<name>.mp4 --seed <YYYYMMDD + letter position> --headline "<2–5 words>" --ask "<what to send>" --slide-seconds 4.6 --layers <dir>,<dir>,<dir> [--hook-photo <photo>[:x0,y0,x1,y1]] --node-modules <path> <one 1080×1920 image per scene>
  ```
  - **Tell it in 3–5 short scenes, one bold message each (about 12 words at most), not a poster on screen.** Example: 23 Dec B: "Fitting out a whole gym?" → HEAVY → BULKY → "A full gym may fill its own container" → WhatsApp. Details belong in the caption.
  - **Build each scene** with `vpage(body, css)` from render_kit.py. Give the photo class `kb` (the camera glides over it) and the parts that appear in turn classes `b1`, `b2`…; then `render_layers(html, dir)` makes the `--layers` folder. Put words where the photo is plain and keep the product visible; put a caption over busy detail in a white or navy box.
  - **Why videos looked blurry, and the rules that prevent it** (the tools stop with an error if broken):
    - platforms shrink and recompress videos, so small text turns fuzzy: 34 px or more in scenes, headlines 118 px or more;
    - enlarged photos are soft: a photo must have at least as many pixels as the area it fills. Full screen needs 1080×1920 after cropping. The 22 Dec 2026 photos (2200 px tall) qualify; most older ones are 1600 px tall, so use them in a shorter area or download the full-size original from its source page in CREDITS.md;
    - export once (no second compression), at the highest bitrate that fits 15 MB (60 MB for videos over 40 s), tagged bt709. A long video takes several minutes to export: run it in the background.
  - **Leave `--mood`, `--transition`, `--intro` and `--end` out:** auto takes the option used longest ago (history in `posters/videos/styles.json`; `qa_check.py` fails music repeated within 3 videos). Set `--mood` by hand when another style suits the topic better and wasn't used in the last 3 videos.
    - **Kenyan sound (owner, 22 Dec 2026):** at least every second video uses a Kenyan style; auto does this. Styles: benga, zilizopendwa, chakacha, nyatiti, isukuti, gengetone, coastal. They are original tunes on traditional grooves: never copy a real song, melody or lyric.
    - Other styles (`tools/music.py`, 21 in all): amapiano, highlife, lofi, kalimba, cinematic, house, acoustic, funk, marimba, tabla (India), guzheng (China), industrial (machinery, heavy cargo), afrobeat (exports, East Africa), synthwave (air freight, technology). Add new ones when you have an idea. Tracks the owner adds to `brand/music/` join the rotation by themselves. If the check reports a dropout, change the seed.
    - Transitions: slide, stack, doors (container doors), iris, cut, pan. Openings: photo, dark, light. End cards: navy, paper, photo.
  - Note the THUMBNAIL_OFFSET_MS, COVER_JPG and STYLE lines it prints; push the `_cover.jpg` too.
  - Carousels: retell them as scenes; don't show carousel slides in a video.
  - Don't use the older transitions (wipe, wipe_up, split, zoom) or moods (piano, pluck, ambient, maritime).
  - Avoid backdrops with flat pale sky (port-sea-banner_01, port-sea-panorama_01, terminal-aerial-overcast_01 give a grey band). Use a dark backdrop or none.
  - The music must suit the topic: nyatiti, coastal, cinematic or lofi for serious ones; benga, isukuti, zilizopendwa or highlife for lively ones; gengetone for younger, punchy ones; chakacha or coastal for Mombasa and port stories.
  - Fixed rules: branded first frame; each scene's words readable for at least 2.5 s after the last one appears; no overlapping text in transitions; WhatsApp end card; under 15 MB (60 MB for long-form); audio true peak below −1 dBTP; a mid-slide frame at 1:1 as sharp as the still.
  - Text stays still and pixel-sharp once it has appeared; only the photo moves. Never bring back blurred fills, grids or lower encoder settings.
  - Music and sound must be generated in code, or from tracks the owner adds to brand/music/.
  - You may extend the template (new transitions, animated graphics, sound design) if you test on a sample first, never break existing options, and never lower quality.
- **Make every asset viewable:** after rendering, look at it yourself (on a contact sheet) and fix crowding, clipping and contrast before the gate.

## 10. Quality gate (nothing is pushed or scheduled until it passes)
1. **Layout check:** `render()` in render_kit.py runs `tools/qa_dom.js` automatically. Fix until it prints OK.
   - It misses some overlaps (e.g. a centred cue over a wrapped tag row), so also look at the image.
2. **File and caption checks:** `python3 tools/build.py check <dates>` runs qa_check.py on images, Stories and videos, and the caption checks on `posts.json`. It must print ALL CHECKS PASSED.
3. **Review sheets:** `build.py check` also writes them to the work folder (`sheet_<date>_N.jpg`), along with the video frame sheets.
4. **Design review by one fresh agent** (general-purpose, did not make the content).
   - Give it:
     - `tools/QA_RUBRIC.md`, to follow exactly;
     - the review sheets (`qa_check.py sheet --out …`), full-size paths, video frame sheets and covers;
     - the captions JSON;
     - every fact with its source page (scratch text files);
     - the confirmed claims (§8);
     - the previous 7 days' contact sheets from `build.py recent <date>` (not the full-size images; it may open one full-size file only to settle a suspected repeat);
     - the owner rules of 22 Dec 2026, to check on every asset: large commercial shippers only (§1); no clearly visible people; no teal backgrounds; nothing blurry; each video different in look and music from the two before it (`posters/videos/styles.json`), with a Kenyan sound at least every second video;
     - for trend posts (§5): the source links and dates. The reviewer opens them itself and fails any claim that isn't in the original notice or in two major outlets that agree;
     - for the Thursday long-form video: ask whether it holds attention, i.e. a strong first 3 seconds, a clear story, a new picture every scene and no repeated points;
     - the owner direction (real photos, nothing AI-looking, no grids or blurred fills, videos as sharp as the stills, and the photo content rule; ask it to check every photo).
   - Tell it to be strict, not to edit files, and to return one PASS or FIX line per asset. Don't tell it your opinion.
   - Passing means every rubric item scores 4 or 5 and no hard fail applies.
   - At most 2 fix rounds per asset, sent back to the same agent. After that:
     - a card is redone from scratch in a simpler format;
     - a poster, carousel or video falls back to the still or a simpler single image, which must also pass;
     - otherwise leave the slot for the next run.
   - Never skip the gate: when time is short, schedule fewer posts.
   - If agents aren't available, review yourself against the rubric and log "self-reviewed".
5. **Publish:** `publish.py push` (straight to `main`, no branches, no pull requests; it confirms each `https://raw.githubusercontent.com/Olivia254KE/clearon-social-images/main/<path>` returns 200), then `publish.py schedule`.
   - Log each asset as "QA: pass", "QA: fixed (…)" or "QA: dropped (…)".

## 11. Platform details
| Platform | Rules |
|---|---|
| LinkedIn | Link posts: `metadata.linkedin.linkAttachment.url`, no assets. Image: one asset with alt text, plus "Guide: <url>" near the end of the text. Carousel: `assets:[{document:{url:<pdf>, title, thumbnailUrl:<slide 1>}}]`. Video: one video asset. Fuller, professional tone; can open "Swipe through N pages 👉". |
| Facebook | `metadata.facebook.type:"post"`; videos `"reel"` (one video, no thumbnailOffset; accepted by Buffer 23 Dec 2026), long-form videos `"post"`. Link posts: linkAttachment, no assets. Image or carousel: assets with alt text, plus "📖 <url>" in the text. Friendly tone. |
| X | Under 280 characters (a URL counts as 23). At most 4 images: for longer carousels, attach slides 1–3 plus the CTA slide. Link posts: URL in the text. |
| Instagram feed | Image or carousel assets (up to 10), `{type:"post",shouldShareToFeed:true}`. Reel: `{video:{url, metadata:{thumbnailOffset}}}` with `{type:"reel",shouldShareToFeed:true}`. Up to 6 hashtags; "link in bio". |
| Instagram Story | One 9:16 image, no text, `{type:"story",shouldShareToFeed:false, link:<url>}`. |
| TikTok | JPG image(s) or a video with thumbnailOffset; `metadata.tiktok.title` under 90 characters; hashtags; "link in bio". |
| YouTube | Always a phone reminder (`schedulingType:"notification"`, §6). One vertical video as a Short, or the widescreen film (`_wide.mp4`, `type:"regularVideo"`, chapters in the description): `metadata.youtube` with `type:"short"`, `title` (under 100 characters, the words a buyer would search for, no < or >), `categoryId:"27"`, public, not made for kids. Description = the long text, tracked URL, contact line, 3 hashtags. Buffer refuses a second post on the same day ("maximum number of posts YouTube allows in a day (1)"). |

- **Video covers:** every Instagram and TikTok video sets thumbnailOffset (Facebook and LinkedIn don't take one) (the middle of the first slide, as printed by the template). If Buffer rejects it, schedule the still instead.
- **Rejections:** if a platform rejects a multi-image post, post slide 1 only and say the full version is on Instagram. If it rejects a video, post the still. Record every error and keep scheduling the other channels.
- **Follow line (owner, 23 Dec 2026):** one post per channel per day asks people to follow (YouTube: subscribe). `captions.py build` adds it above the contact line; don't write it yourself, and don't add a second one. If it reports a channel without one (usually X, when the text is too long), shorten that day's `x` text for A or B and build again. The correct X account is **@ClearonKenya** (owner, 23 Dec 2026).
- **Captions:** the first line hooks; emoji are sparing; there is one specific ask (the follow line does not count as one); carousel captions invite swiping and saving.

## 12. Repository (memory and image host)
- **Repo:** `Olivia254KE/clearon-social-images` (public); commit and push straight to main.
- **Allowed in the repo, nothing else:**
  - posters/ (and its videos/, stories/ and docs/ folders), brand/ (logos, backgrounds/ with CREDITS.md, music/ if the owner adds it);
  - tools/: make_video.py, long_video.py, music.py, qa_check.py, qa_dom.js, QA_RUBRIC.md, render_kit.py, autopilot_common.py, plan.py, build.py, publish.py, log_tools.py, captions.py;
  - docs/ready/ (work built ahead: scripts of narrated videos and masters of prebuilt days), LOG.md, LOG_ARCHIVE.md (sections over 14 days old), held.json (posts waiting for room under the cap), docs/SETUP.md, INSIGHTS.md, and this file as CLAUDE.md.
- **LOG.md:** per date, the day's set (file names, formats, photo used, carousel slide count, video names with style and mood, topic, lane, each fact with its source page, QA result), the channels each post was scheduled on, and a "Failures" list.
  - Reuse earlier images for that day's remaining slots.
  - Don't repeat a fact, quote, question or scenario used in the last 8 weeks (except in the Sunday recap).
- **INSIGHTS.md:** rewritten weekly by a separate evaluation task (check it still runs after the move). Follow it unless it conflicts with this file. Its OWNER FEEDBACK section holds standing rules.
- **Tools:** you may make the checks in `tools/` stricter but never weaker. Test any change on a known-good and a deliberately broken sample before committing.

## 13. Fallbacks
- **Push fails after one retry:** reuse images in posters/ not posted in the last 3 weeks (their URLs are already live), with fresh captions, after they pass gate checks 2–4. If none qualify, schedule only the no-image link posts.
- **Connector down:** skip those channels and report it.
- **Video problems:** post the still.
- **Short on time:** today's and tomorrow's slots first; carousels and videos become stills.
- **Buffer API fails** (expired key, error): schedule with `publish.py schedule --via mcp` and the Buffer MCP tools. Open an `[ACTION NEEDED]` issue if a key needs renewing.

## 14. State at handover
See `docs/SETUP.md`.

## 15. End of every run
Append to LOG.md and print, briefly (the per-asset lines and the "Scheduled this run" list already hold the detail; point to them rather than repeating them):
1. The push check result.
2. The quality gate result: assets reviewed, how many passed first time, what was changed, anything dropped.
3. Slots filled: a count per platform and day, plus held posts. Don't repeat the post list or the asset descriptions.
4. New creative tried, and photos added.
5. Failed posts and how each was fixed.
6. Any seasonal post.
7. Empty slots in the next 2 days, and why.
8. Anything only the owner can fix (connector reconnect, blocked host). Raise this as an `[ACTION NEEDED]` issue too; otherwise stay silent.
9. **Mondays only: follower count (owner, 23 Dec 2026).** Read the public pages once each with the web-fetch agent: LinkedIn (linkedin.com/company/clearon-logistics), TikTok (@clearonlogistics), Instagram (@clearonlogistics), Facebook (facebook.com/391910561420006), X (@ClearonKenya) and the YouTube channel. Give each count and date in the **final message only**, never in LOG.md, INSIGHTS.md or an issue: this repository is public. If the Claude Docs tools are available, also add the counts with the date to the content plan doc's "Weekly performance reviews" section and state the change since the last count there. A page that needs a login or fails is "not visible": don't retry, work around it, estimate or reuse an old number.
