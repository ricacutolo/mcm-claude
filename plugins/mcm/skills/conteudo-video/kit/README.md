# Reel kit: talking-head reel, raw clips to MP4

The working build behind the conteudo-video skill, taken from MCM's test reel 1 (2026-11-04). It ships inside the plugin at `skills/conteudo-video/kit/`. conteudo-video runs from these files and never rewrites them; a change to the kit is its own task, made in the plugin.

The three scripts that run on her computer with a key ship in `skills/conteudo-instalar/scripts/` and are copied into `departamentos/conteudo/scripts/` (conteudo-instalar step 18 copies `canva-to-ghl.sh`; conteudo-video copies the others the first time it needs them). `encode.sh` from this kit is copied there too, because it runs next to the raw clips.

## Where each step runs
| Step | Runs on | Tool |
|---|---|---|
| Transcribe | her computer (key stays there) | `departamentos/conteudo/scripts/transcribe-scribe.sh <post>` |
| Takes list | either | `pack.py <post>` writes `edit/takes.md` |
| Cut list | either | `plan_segments.py <post>` reads `edit/takeplan.json`, writes `edit/edl.json` |
| Trim and join | her computer (raw clips are there) | `departamentos/conteudo/scripts/encode.sh <post> [speed]` (copied from this kit) writes `edit/aroll.mp4`, `edit/durations.json` and `edit/speed.json` |
| Compose | Claude's cloud workspace | `build.py <kit> <post> <comp>` writes `<comp>/index.html` from `reel.json` |
| Check, snapshot, render | Claude's cloud workspace | HyperFrames 0.9.6 (`check --json`, `snapshot --at`, `render -o`) |
| Upload to GHL | her computer (key stays there) | `departamentos/conteudo/scripts/media-to-ghl.sh <file> <name>` |

## Cloud workspace setup (each session)
- `npm install --prefix <dir> hyperframes@0.9.6`
- `export HYPERFRAMES_BROWSER_PATH=$(node -e "console.log(require('playwright').chromium.executablePath())")` (the HyperFrames browser download is blocked; Playwright's Chromium works)
- Comp folder: `index.html`, `gsap.min.js` (served locally, the CDN is blocked), `hyperframes.json`, `assets/aroll.mp4`, `assets/logo.png`

Tested only in MCM's own Claude workspace, on an English reel. Portuguese transcription is set in `transcribe-scribe.sh` (`SCRIBE_LANG`, default `pt`) and is untested until the first Portuguese reel. In a client's workspace this setup is **beta**: conteudo-video checks it on the first run and says plainly if it can't install HyperFrames or a browser.

## Files
- `template.html`: the composition (A-roll, hook, diagram panel, captions, callouts, end card with logo). Brand colors and fonts come from `reel.json`.
- `diagrams/<post-type>.html`: one diagram skeleton per post type, with CSS, HTML (label tokens like `[STEP 1]`) and the GSAP timeline. Today: `leak.html`.
- `build.py`: `reel.json` format and time references are documented at the top (the colors there are MCM's, as an example).

## Rules learned on MCM's reel 2 (2026-12-02, Rica's review rounds)
- **Tight cuts:** 0.05 s before the first word and 0.12 s after the last (`plan_segments.py` default). Takes run into each other; loosen one cut only when a syllable is clipped.
- **Speed 1.1** by default (`encode.sh <post> [speed]`, picture and voice, pitch kept; written to `edit/speed.json`, which `build.py` reads).
- **Captions all the time,** under the hook too: people watch with the sound off. Their own look, not a card: white, 86 px, a navy outline, balanced lines (no lone word), up to 8 words, split at a comma or a joining word. About one key phrase per caption in the accent color (`emphasis`).
- **Callouts:** the key phrases she says, as brand cards above her face (dark card, accent edge), popping on the word. Placement and motion rotate (left, right, center; in from the side, pop or drop; out with a swipe), so they don't sit in one place. Never tilted (it looked sloppy). Hold each one 1 s or more after its last line. A stacked callout ("I ask. / It drafts. / I approve.") grows one line per word.
- **The one line that matters most** gets the big center card (`"pos": "mc", "size": 150, "style": "accent"`): accent card, dark text, over her face, on two deliberate lines.
- Callouts and captions can show the same words: the callout is the punch, the caption is for sound off.
- **Instagram's safe area** (seen on a phone, 2026-12-02): its top bar and the account name cover the first ~300 px; taller phones crop ~50 px off each side; the like/comment column covers x > 900 from y 1230 down; the account name and caption start ~1700. So: hook and callouts start at 330 px, 100 px from the sides; captions are centered between x 100 and 980 with their bottom at 1450 (Rica, reel 11: off-center captions read as a mistake; a long caption line can touch the like column). Snapshot check: nothing we draw in those zones.
- The brand fonts are embedded from `assets/fonts/` (`brand.font_files`, the woff2 files from `npm install @fontsource/<font>`), so the render never falls back to a generic font (`hyperframes check` errors without them).

## Rules learned on MCM's reel 11 (2026-12-04, 7 review rounds)
- **Start from the last approved reel** (content-video Step 5): its `reel.json` carries the styles and settings; only the content changes. She shouldn't have to ask for the same look twice.
- **Split hook, like the cover:** `hook` on the top card (white), `hook_bottom` on a second card below her face (accent color). Both are the words she says, so no captions under them. The cover (`reel_cover_split` in the slide kit) uses the same two lines.
- **A list she says gets a list block** (`"style": "list"`, `"pos": "mc"`, size about 70): a see-through dark block over her face, accent bullets, one line in on each item's word, building to the full block. Captions step aside while it's up (the block says the same words).
- **Set one callout apart** with `"style": "light"` (light card, dark text): "The heart." against the dark engine and brain cards. Inside a card, `^words^` turn a line light (the white "You bring the heart." in the accent card).
- **The big center card over her face** only for one beat; a three-line card goes above her head (`"pos": "tc"`), size about 72 so each phrase stays on one line.
- **Spoken take notes:** she says "keeper" after a take she knows is good; the take plan searches the transcripts for it.
- **The hook take is picked by ear:** when timings look alike, send her the candidate takes back to back (a short clip with a black gap before each) and let her choose.

## Rules learned on reel 1
- Hook title on screen from frame 0, over the hook take (captions under it since reel 2).
- Captions: bottom at 1450 px (below the mouth, above the app's bottom UI).
- Diagram cutaways are hard cuts. Hold each one until the next caption change, so the last box is up for 1.5 s or more.
- iPhone footage is HDR (HLG); encode.sh tone-maps it with hable. Without it the video looks flat and gray.
- Full-quality renders are around 100 MB and don't preview in chat. Send a review copy (`ffmpeg -crf 23`, around 25 MB).
- Schedule the GHL post 10+ minutes out; a closer slot can expire while waiting for approval.
- GHL reel: `create-post` with `type: reel`, exactly one `video/mp4`, `instagramPostDetails: {type: reel, showOnFeed: true}`.
