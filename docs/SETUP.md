# Clearon autopilot: one-time setup and handover notes

Moved out of CLAUDE.md (18 Dec 2026) so the daily runs do not load it. Read it only when setting up the schedule, keys, MCP servers or tools, or when one of them is broken.

## Running it in Claude Code
- **Schedule:** Claude Code has no built-in recurring timer. Use one of these:
  - cron on an always-on machine: `51 3 * * *` in UTC = 06:51 EAT (main run) and `51 17 * * *` = 20:51 EAT (evening check), running `cd <repo> && claude -p "Run the Clearon autopilot per CLAUDE.md" --permission-mode acceptEdits`;
  - a GitHub Actions schedule using `anthropics/claude-code-action`.
- **Environment variables** (keep them secret, never commit them):
  - `BUFFER_KEY_MAIN`: Buffer API key for info@clearonlogistics.co.ke (LinkedIn, Facebook, X);
  - `BUFFER_KEY_IG`: Buffer API key for olivia.grace.studynotes@gmail.com (Instagram, TikTok, YouTube);
  - `CLEARON_NODE_MODULES`: folder with the npm packages;
  - `CLEARON_WORK`: scratch folder, default `../clearon-work`.
  - Keys are made in Buffer at Settings → API → Personal Access → "+ New Key" (one per account; the free plan allows 1). Choose the 1-year expiry and renew it before it lapses.
  - Test both keys once with `python3 tools/publish.py apitest`: it saves one draft per account, which never publishes. Delete the drafts afterwards.
- **MCP servers** (`claude mcp add …`): Buffer and Buffer 2 are a fallback if the API keys are missing or failing; Claude Docs is optional (use §5 if it isn't there).
- **Permissions** (`.claude/settings.json`):
  - allow `Bash(git:*)`, `Bash(python3:*)`, `Bash(node:*)`, `Bash(npm:*)`, `Bash(curl:*)`, `Bash(ffmpeg:*)`, and the Buffer MCP tools;
  - allow web fetch for clearonlogistics.co.ke, images.unsplash.com and images.pexels.com.
- **One-time setup:**
  - `npm i @fontsource/anton @fontsource/poppins lucide-static` in a folder next to the repo, then set `CLEARON_NODE_MODULES` to it;
  - `pip install playwright pillow beautifulsoup4 && playwright install chromium`;
  - ffmpeg with x264 and AAC support.

## Historical: State at handover (4 Dec 2026)
- **Queues:**
  - Instagram 10/10, through 4 Dec 18:00;
  - TikTok 8, X 9, Facebook 8, LinkedIn 6, Threads 6, all through 4 Dec.
  - **Empty:** TikTok 4 Dec 20:30, and everything from Sat 5 Dec.
- **Sets:** the 3 Dec and 4 Dec sets are logged (4 Dec E was dropped). The next new set is Sat 5 Dec; Sun 6 Dec is the recap carousel, built from the LOG.md tips of 30 Nov–5 Dec.
- **Watch:**
  - runs between 30 Nov and 3 Dec did not happen; check that the new schedule really fires;
  - in this session, probes of the photo search sites were refused, so no new photos were added.

## Narrated long videos (added 23 Dec 2026)
`python3 tools/long_video.py setup` installs the voice into the work folder, about 700 MB, once per cloud session: the packages kokoro-onnx,
soundfile and faster-whisper from PyPI, and the Kokoro-82M model (Apache 2.0) from huggingface.co. If either host is blocked, make a normal Thursday video.
