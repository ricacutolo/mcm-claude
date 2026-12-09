---
name: content-video
description: "Beta: makes one talking-head reel from plan slot to scheduled — the script with her, her clips from her computer, her best takes picked, the cut with branded captions and diagrams, review rounds, then the schedule in MCM — with her yes at each step. Usually started from the next post in the plan when it's a reel; also when she says \"/content-video\", \"next reel\", \"make the reel\", \"I recorded the clips\", \"cut my clips\", \"edit the reel\", \"the clips are in\"."
---

# content-video — one reel, plan slot to scheduled (beta)

She speaks to camera in her own words; this skill writes the script with her, picks her best takes, and turns them into a branded reel. She never opens an editor. It never posts on its own.

It does one thing: **take one talking-head reel from plan slot to scheduled.** It is the reel counterpart of content-static: same post folders, same calendar, same receipt. It is usually started by content-post with a slot from the plan. Started directly by name, it first runs content-post's Steps 1-2 (find the slot, the connection warning, the missed-slot rule) and shows its "This post" table (Step 3), then continues here.

**Beta.** Rendering in her Claude workspace is untested outside MCM. On the first run this skill checks that it can install HyperFrames and a browser there (Step 0), and says plainly if it can't, before she records anything.

Speak to her in plain, warm US English. Say "the script", "your clips", "the cut", "the calendar"; never file names, "skill", "API", "render pipeline" or a command name.

## Read these first

Loaded only when this skill fires, never at session start. Her content lives in the Content department, `departments/content/`. The shared files ship with the plugin: the reel kit in `kit/` inside this skill's folder; next to this skill's folder, `../content-strategy/playbook.md` (the copy playbook), `../content-strategy/library.md` (the strategy library) and `../content-install/scripts/` (the scripts that run on her computer).

1. The slot content-post passed: post number, date and time (and the original slot if it was missed), topic, post type, format, ends.
2. `departments/content/brief.md` — its Next step and Current state.
3. `departments/content/strategy.md` — which reel formats are on, platforms, how posts end (the ask, the light endings). Then `../content-strategy/platforms/<platform>.md` for each platform on: a reel goes only to platforms whose file takes reels.
4. `departments/content/plan.md` — the slot's row and the next `planned` slot.
5. `departments/content/calendar.md` — what's scheduled and published.
6. `departments/content/brand-style.md` — color and font roles, logo files; `about-me/brand.md` when it exists, for the logo files.
7. `departments/content/ghl.md` — location, user and account IDs, token expiry dates; § Comment words when the slot ends with `comment: <WORD>`.
8. The post's own `departments/content/posts/<folder>/post.md`, if it exists — to resume.
9. `../content-static/kit/README.md` — the slide kit, for the reel's cover (Step 6).
9b. `kit/README.md` — where each step runs, the cloud setup, the rules learned so far. The kit's other files (`template.html`, `build.py`, `pack.py`, `plan_segments.py`, `encode.sh`, `diagrams/`) are run, not read.
10. `about-me/about-me.md` — only her time zone.
11. Only when drafting the script or caption (Step 2, Step 7):
    - the business file of the area in play (`about-me/business-brain.md`, or `business-brain-<area>.md` per /system's **Areas**) — the offer, who it's for, the wedge.
    - `../content-strategy/playbook.md` — rules, hooks (three, one recommended), the 5-point check, how posts end (§ 7).
    - `departments/content/house-rules.md` — her house rules, if it exists (copy and look); they win over the playbook's defaults (playbook § 15).
    - `../content-strategy/library.md` — the reel format definitions.
    - `about-me/writing.md` — her voice.
12. `posts/<folder>/raw/` on her computer — the reel's clips (Step 3).

Never read or print `departments/content/.env`. The scripts load `ELEVENLABS_API_KEY` and `GHL_PIT` themselves and never print them.


## The rules (the spine of this skill — not negotiable, not relaxed for trusted runs, not on the hundredth run)

> "Four gates, in order: script, take plan, cut, schedule. Each waits for an explicit yes (yes, approve, go, approved). Silence, 'looks good so far', or an edit request is not a yes. A yes to the cut is not a yes to schedule."

> "Nothing is uploaded to MCM, scheduled or published without an explicit yes at the schedule gate."

> "Her words are never changed. Takes are cut between phrases, never stitched mid-sentence, and captions say exactly what was said."

> "Real things only: no timeframe, number or result she hasn't stated, and no call to action that needs a workflow that isn't built."

> "Every reel gets a custom cover, always (Rica, 2026-12-02). It is made with the cut, shown with the review copy, and a reel is never scheduled without it."

> "Every edit round is a new version (v2, v3). A rendered file is never overwritten."

> "The ElevenLabs and MCM keys stay on her computer. Transcription and uploads run there; the keys are never read, printed or asked for in chat."

> "Edits are applied exactly as given. Change nothing she did not ask to change; if something else looks wrong, ask first."

> "An edit becomes a house rule only with her yes. Claude spots it and offers it; she decides (Rica, 2026-12-02)."

> "The department's Next step and Current state are kept current without asking. Nothing else in the brief is touched; anything else goes to `_system/pending.md`."

## Workflow

### Step 0 — Can video run here? (first run only)
Skip this step when `_system/log.md` already has a `content-video | video-check | pass` line.
- Say once: "Video is new in the system, so first I'll check I can make it on your setup. Give me a minute."
- In Claude's cloud workspace: install HyperFrames and the browser as `kit/README.md` says (`npm install --prefix <dir> hyperframes@0.9.6`, Playwright's Chromium as `HYPERFRAMES_BROWSER_PATH`), then run `hyperframes check --json` on a one-second test comp built from `kit/template.html`.
- On her computer: `ffmpeg`, `ffprobe` and `python3` answer; `departments/content/.env` has `ELEVENLABS_API_KEY` and `GHL_PIT` set (the check prints only "set" or "not set", never the value); `api.elevenlabs.io` is reachable (any answer from the site counts, even an error code; a refusal from the computer's network filter, `X-Proxy-Error: blocked-by-allowlist`, does not).
- **No ElevenLabs key yet** (the usual case on a first reel): video uses her own ElevenLabs account to turn her clips into words; it's set up here, the first time she makes a reel, never at install. Walk her through it one step at a time and wait for "done":
  1. "Go to elevenlabs.io and sign up. The free plan is enough to try it; for posts for your business, their Starter plan (about $6 a month) is the one that allows commercial use."
  2. "In ElevenLabs, open your profile → **API Keys** → **Create**. Give it access to **Speech to Text** only and copy the key. It's shown once."
  3. Add an `ELEVENLABS_API_KEY=` line to `departments/content/.env` if it's missing, then give her a clickable link to the file (its full path on her computer); Claude never says it will open the file itself. Only if the link doesn't open: in Finder, her content folder, Shift + Cmd + . shows hidden files, and she right-clicks `.env` → Open With → TextEdit: "Paste the key right after the = sign, save, and tell me when it's done." Never ask for the key in chat.
  Then re-run the check: it prints only "set" or "not set".
- **Pass:** receipt line `video-check | pass`, then carry on.
- **Anything fails:** say it plainly and stop. "I can't make videos on your setup yet: <what's missing, in plain words>. Your reel can wait, or we can make this slot a carousel instead." Swapping the format is content-plan's refresh, run on yes. A missing key: "Add your ElevenLabs key to the settings file in your content folder, by hand, and tell me when it's done." Receipt line `video-check | fail · <what>`. Never work around a failed check.

### Step 1 — The reel and where it stands
- Use the slot content-post passed. This skill makes **talking-head reels** only. Another video format (voiceover reel, text-on-video reel, animated diagram): "I can only make talking-head reels for now. Want to make this slot a talking-head reel or a carousel instead?" and stop.
- If `posts/<folder>/post.md` exists, resume at the first step not done: "Post N, <topic> × <post type> reel, picking up at <step>."
- New reel: create `departments/content/posts/post-NN-<slug>/` with `post.md` (Step/Status table: Script, Recording, Takes, Cut, Schedule, Results; plus slot, topic, post type, format), `raw/` and `edit/`.

### Step 2 — Script (gate 1)
- **Her material and a suggestion, in one message,** before drafting: "What do you want to say on <topic> in this one — a story, something you tell clients all the time? If you'd rather, here's what I'd do: <the angle tagged `for post N` in `ideas.md` when an anchor (the newsletter or an episode) leads this cycle, else the slot's idea, as one line>." Her words win; the script is built from what she says, in her phrasing.
- Shape: hook · the turn (path, leak, or problem) · the fix · the ending, 30-45 s spoken (about 80-110 words). One short line per thought, so each can be its own take. Screen text in [brackets] (hook title, diagram labels, end card).
- The hook goes on screen from frame 0. The ending is the slot's `ends` (playbook § 7): the ask for the layer ("Book a call. Link in bio." while credibility is on), the named light ending, `comment: <WORD>` (only while the word is `live` in `ghl.md`; said once, the word on the end card in caps, with what they get), or none, when the fix is the last line.
- Three hooks from different patterns, each with its reason, one recommended (playbook § 3); the script uses the recommended one, and she can swap it before recording.
- Run the playbook's 5-point check (hook, what they get, plain, ending, worth saving or sending) and the real-things rule; fix what fails before showing.
- Add the recording notes: phone vertical at eye level, light in front, quiet room; 1080p at 30 fps, not 4K (the reel comes out at 1080x1920, 30 fps; 4K only makes the files huge); look at the lens; say each part 2-3 times with a breath between; stumbled, pause and say the line again; a take you know is the good one, say "keeper" right after it; your own words are fine. And one photo with the clips, in the same folder: face to the camera, same outfit and light. "It becomes the reel's cover."
- **Gate:** "Does the script work? Say **yes**, or tell me what to change." Apply edits exactly; re-show; wait. Save the approved script to `posts/<folder>/script.md` in the shape below.
- Then tell her where to put the clips: "Record when you're ready, then put the clips and the photo straight on your computer, in your Claude folder: **departments/content/posts/post-NN-<slug>/raw**. From an iPhone, AirDrop them to your Mac and drag them in; from another phone, plug it in or copy them over, then drag them in." Never Google Drive (Step 3).

**`script.md` shape:**

```markdown
# Reel script: <short title> (<post type>)

Status: approved YYYY-MM-DD
Post: N (<topic> × <post type>, <day date>)
Length: about <N> seconds spoken (~<N> words)
Shape: hook · <the turn> · the fix · call to action

## The script
Plain lines are what you say. Lines in [brackets] show on screen; they're added in the edit.

**1. Hook (0-3 s)**
[On screen from frame 0: "<hook title>"]
<line>

**2. <The turn> (3-12 s)**
[Graphic: <labels>]
<lines>

**3. The fix (…)**
**4. The ending (…, or none)**
[On screen: "<the ending>", or no end card when the slot says none]

## Recording notes
- Phone vertical, at eye level, light in front of you, quiet room.
- Record in 1080p at 30 fps, not 4K: the reel comes out in 1080p, and 4K only makes the files huge (iPhone: Settings → Camera → Record Video).
- Look at the lens, not the screen.
- Say each part 2-3 times, with a breath between. Those pauses become the clean cut points.
- Stumbled? Pause and say the line again. The edit keeps the last good take.
- Know a take was the good one? Say "keeper" right after it. The edit uses that one.
- Your own words are fine. The captions follow what you say.
- Put the clips (and the photo) in your Claude folder: departments/content/posts/post-NN-<slug>/raw. iPhone: AirDrop to your Mac, then drag them in.

## Copy checks
- Hook · What they get · Plain · Ending · Real things only — pass, or what was fixed.
```

### Step 3 — Intake (no gate: files)
- **Straight on her computer:** the clips (and the photo) are in `posts/<folder>/raw/`. Nothing there yet: say once where they go (Step 2) and wait.
- **Never through Google Drive** (Rica's test, 2026-12-02): Claude's Drive connection only downloads files under 10 MB, so a phone clip never comes through, and reading Drive for desktop's folder needs access Claude may not get. Clips she already put in Drive: ask her to download them on the computer and drag them into `raw/`.
- Check each clip with `ffprobe`: vertical, length, HDR or not. Say in one line: "<N> clips, <total> min of takes, <HDR/SDR>."
- The cover photo: an image in `raw/` goes to `posts/<folder>/cover/photo.jpg`. None: after the take plan, take the sharpest frame from a kept take where she looks at the lens, smiling, mouth closed (`ffmpeg`), and say so in one line; next time, ask for the photo with the clips.

### Step 4 — Transcribe and take plan (gate 2)
- On her computer, from `departments/content/`: `bash scripts/transcribe-scribe.sh posts/<folder>`. Copy the script from `../content-install/scripts/` into `departments/content/scripts/` first if it's missing. Every clip should print 200.
- Bring the transcripts to the cloud workspace and run `kit/pack.py` for `edit/takes.md`.
- Her spoken notes first: search the transcripts for "keeper" or a note like "that was the best one" (Rica, 2026-12-04). The take it points to wins, after the same check for every word.
- For each script line, pick the cleanest complete take: every word said, no restart, no stumble, natural ending. Prefer later takes when equal. Never join two takes inside one sentence.
- Skip, and say why, any take that breaks the real-things rule (e.g. a timeframe she hasn't committed to, a "comment X" CTA with no workflow behind it).
- Show the take plan: line · clip · time · the words · skipped takes and why · estimated length. Plan the cutaways: which lines get the post type's diagram, from which word to which word, and the diagram labels.
- If the kit has no diagram for this post type (`kit/diagrams/`), say so here; the reel is made without cutaways. A new diagram skeleton is a kit change, made in the plugin, not here.
- **Gate:** "Does the take plan work? Say **yes**, or tell me what to change." On yes, write `edit/takeplan.json` and run `kit/plan_segments.py` for `edit/edl.json`.

### Step 5 — Cut and compose
- On her computer, from `departments/content/`: `bash scripts/encode.sh posts/<folder>` (copy `kit/encode.sh` into `departments/content/scripts/` first if it's missing). It writes `edit/aroll.mp4` and `edit/durations.json` (HDR footage is tone-mapped).
- In the cloud workspace, set up HyperFrames as `kit/README.md` says. Make a comp folder with `kit/gsap.min.js`, `kit/hyperframes.json`, `assets/aroll.mp4` and the light logo (from `brand-style.md`, or `about-me/brand.md`) as `assets/logo.png`.
- Write `posts/<folder>/reel.json`: brand roles (dark, light, accent, fonts from `brand-style.md`, with the font files in the comp's `assets/fonts/`), hook, hook segment, diagram, labels, windows, events, emphasis words (about one key phrase per caption, in the accent color), callouts (the key phrases she says, as brand cards on the word, every few seconds; the one line that matters most as the big center card), the ending (empty when the slot says none). Run `kit/build.py`. The kit's README has what reels 2 and 11 taught: tight cuts, speed 1.1, captions all the time, callouts that move, a split hook, a list block.
- **Start from the last approved reel, without being asked** (Rica, 2026-12-04): copy the newest `posts/*/reel.json` whose `post.md` shows a cut approved, keep its brand, styles and settings (`hook_bottom`, callout styles and sizes, speed), and change only this reel's content (hook, emphasis, callouts, ending). The first reel starts from the kit's example.
- `hyperframes check --json`: fix errors. Ignore caption read-speed warnings, which come from speech pace. Then `snapshot` at every cut, every diagram event and the end card. Look at each frame: nothing in Instagram's UI zones (kit README), captions off the mouth, no lone word on a caption line, nothing clipped, callouts not covering each other (except the big center card), diagram readable, every window held at least 1.5 s after its last box lands.
- Render `edit/reel-v1.mp4`.

### Step 6 — Review (gate 3)
- Make a review copy (`ffmpeg -crf 23 -movflags +faststart`, about 25 MB). Send it in chat; full-quality files don't preview. Save both to `posts/<folder>/edit/` on her computer.
- The cover, with the slide kit: `reel_cover_split` for a talking-head reel (her photo, or the sharpest frame from a kept take; the hook's first part on top, its turn in the accent color below her face; Rica, 2026-12-04), `reel_cover_photo` when the hook is one short line, `reel_cover` when she isn't on camera. The reel's opening matches it: `hook` + `hook_bottom` in `reel.json`, with the same words she says. Run its check, save it to `posts/<folder>/cover/cover.png` and send it with the review copy. Her yes at this gate covers the cover too; a change to it is its own round.
- Say what's in it in 3-4 lines and any call made without asking.
- **Gate:** "Does the reel work? Say **yes**, or tell me what to change (a time and the change helps: '0:06, hold the graphic longer')."
- Each edit round changes only what was asked: `reel.json`, the take plan, or a kit setting for this reel. Then re-render as the next version (v2, v3), with a new review copy. Never overwrite a version.
- Hands-on edits: she can also open the comp in HyperFrames Studio (`hyperframes preview`). Re-read the comp before the next render if she did.
- Every edit she asks for, here and at the script gate: if it would hold for every reel or post (captions, callouts, pace, cover, the script's shape), note it in `post.md` § Run notes as `rule candidate: <one line, in general words>` (playbook § 15).

### Step 7 — Schedule (gate 4)
- The date and time content-post passed (the slot, or the new time for a missed slot), at least 1 hour out; times in her time zone (from `about-me/about-me.md`, else ask once). If the time has slipped to under 1 hour away, recompute with content-post's missed-slot rule (`../content-post/SKILL.md`, Step 2) and say the new time in one line. Never two posts on the same day.
- Platforms from `strategy.md`, only those whose platform file takes reels (Instagram; Facebook when on; not LinkedIn for now). Caption drafted from the script in her voice: hook line, one line of what they get, the slot's ending, then 3-5 hashtags (playbook § 6; reels too).
- If a connection in `ghl.md` has expired: stop here. "Your <platform> connection has expired. Reconnect it in MCM's Social Planner and tell me when it's done."
- A comment word: read `ghl.md` § Comment words again. No longer `live`: the reel already says it, so ask: "<WORD> isn't live right now, so nobody would get the DM. Hold this reel until it's back, or post it now with the caption ending in 'save it for later'?" **1** Hold it · **2** Post it now. Hold → leave the slot for content-post's missed-slot rule.
- **Gate:** show date and time (her time zone), platforms, caption, length. "Ready to schedule? Say **yes** and I'll schedule it." Wait for an explicit yes.
- On yes:
  0. **Guard against a double schedule** (Rica, 2026-12-09: a client's carousel went out twice because two runs of this step started 7 seconds apart). Before any export or upload:
     - Read `posts/<folder>/post.md` again. Its Schedule row says `scheduling <time>` from under 30 minutes ago, or `scheduled`: stop. "This post is already being scheduled, or already was. I won't schedule it again." A `scheduling` mark older than 30 minutes with no MCM post ID is a run that stopped halfway: "Scheduling this post stopped halfway at <time>. Want me to start it again?" Go on only on her **yes**.
     - Otherwise write `scheduling <date and time>` in the Schedule row now, then go on.
  1. On her computer, from `departments/content/`, one command at a time:
     - **Refresh the upload script.** If `scripts/media-to-ghl.sh` is missing or differs from `../content-install/scripts/media-to-ghl.sh`, copy the plugin's over it (an older copy goes to `_review/` first). The install copies scripts once, so a fixed script only reaches her this way.
     - **Make the upload copy:** `ffmpeg -i posts/<folder>/edit/reel-vN.mp4 -c:v libx264 -preset medium -crf 18 -profile:v high -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart posts/<folder>/edit/reel-vN-upload.mp4`. About 12 Mbps and close to the full-quality file (Rica checked it at 100%, 2026-12-09); Instagram re-encodes every reel anyway, so the full-quality file only makes the upload slower. If the full-quality file is the smaller of the two, upload it instead. Never upload the review copy, and never lower the quality to make an upload fit.
     - **Upload** with the shell's full time (`timeout_ms` 180000): `bash scripts/media-to-ghl.sh posts/<folder>/edit/reel-vN-upload.mp4 post-NN-<slug>.mp4`. It prints the permanent URL, or stops on its own before the shell's limit and says why (Failure modes: upload too slow, MCM rejects the file, MCM can't be reached). Then the cover the same way: `bash scripts/media-to-ghl.sh posts/<folder>/cover/cover.png post-NN-<slug>-cover.png`.
  2. **Check MCM first:** `get-posts` (body: `type: all`, `accounts` = this post's account IDs as a comma-separated string, `skip`/`limit` as strings, dates bracketing the slot). A post that isn't deleted, for the same account, at this exact `scheduleDate`: don't create another. "There's already a post in MCM for <platform> at <day time>. I didn't create another one." Record its post ID in `post.md` and skip to the verify step. Posts for other accounts at the same time are fine (a platform with its own caption gets its own post). Otherwise: MCM `create-post`: `accountIds` and `userId` from `ghl.md`, `type: reel`, `status: scheduled`, `scheduleDate` in UTC (at least 10 minutes from now), `instagramPostDetails: {type: reel, showOnFeed: true}`, `facebookPostDetails: {type: reel}` when Facebook is in, `summary` = approved caption, `media` = one `video/mp4` with the URL and `thumbnail` = the cover's URL. Idempotency key: `<location ID>-post-NN-<slug>-reel`.
  3. Verify with `get-posts` that the post is scheduled and shows the cover as its `thumbnail`. No cover there: fix it with `edit-post` before the publish time.

### Step 8 — Close
- `post.md`: Script, Recording, Takes, Cut and Schedule rows (the Schedule row's `scheduling` mark becomes `scheduled <time>`); takes used; versions; MCM media URL and post ID; slot.
- `calendar.md`: the post's row (date, `<topic> × <post type>`, format, idea, `Scheduled <time>`); add it if missing (create the file with `# Content calendar` and the columns `# · date · post · format · idea · status` if needed, as content-static does). For a missed slot, the actual date and time, plus "(moved from <slot>, missed)".
- `plan.md`: this slot's Status cell to `scheduled` (or `scheduled (moved to <day time>)`). That cell only.
- Department brief: Next step to the next `planned` slot ("Post N+1, <day date>, <time>: <topic> × <post type>. Say \"next post\"."), or "Plan the next 4 weeks. Say \"plan content\"." when fewer than 2 weeks of planned slots remain. Current state with today's date and one line, and `updated:`. No approval needed; mention it in one short line.
- House rules: offer the run's rule candidates as playbook § 15 says; save only the ones she says yes to, in `departments/content/house-rules.md`.
- Receipt and milestone (below).
- Hand back to content-post's Step 4 (stay one post ahead, and how she'll hear it went live) — also when she started this skill directly.

## Receipt

One line per run in `_system/log.md` (re-read the file before writing):

`YYYY-MM-DD | content-video | video-check / script-approved / waiting-on-clips / takes-approved / cut-vN / scheduled / stopped-at-<gate> | post N · <topic> × <post type> · <versions> · GHL post <ID> · missed: yes/no · rules: <N saved>`

## Milestone

Runs that changed something: hand /context-hot one line for `context/content.md`:
`Reel post N <script approved / waiting on clips / cut vN in review / scheduled for <slot>>: <topic> × <post type>. Still open: <next step, or none>.`

## What this skill never does

- Uploads, schedules or publishes without an explicit yes at the schedule gate. Never sets `status: published` directly.
- Schedules a reel without its custom cover.
- Changes, reorders or stitches her words inside a sentence, or captions anything she didn't say.
- Overwrites a rendered version or deletes raw clips, transcripts or versions.
- Reads, prints, copies or asks for `.env`, the ElevenLabs key or the MCM key.
- Edits `strategy.md`, `brand-style.md`, `templates.md`, `ghl.md`, `about-me/`, the shipped library, playbook, reel kit or scripts, or anything in `context/` (milestones go through /context-hot).
- Changes `plan.md` beyond the Status cell of the slot it scheduled.
- Touches anything in the department brief beyond Next step, Current state and `updated:`.
- Adds music, B-roll or AI-generated footage. Those come with their own decision.
- Works around a failed setup check, or claims a render it didn't check.
- Runs more than one reel per run.

## When to refuse

- No reel format on in `strategy.md` — "Reels aren't switched on in your content strategy yet. Want to switch them on first?" (offers content-strategy on yes; only what's on)
- No `strategy.md` — "There's no content strategy yet. Want to set it up first?" (posts come from a strategy)
- A request to publish now and skip the gates — "Every reel goes through script, takes, cut and schedule approval."
- A request to put words in her mouth (change a line in the edit, caption something unsaid) — "I can only use what you said. Want to record that line again?" (her words are never changed)
- A CTA or claim that isn't real yet ("comment LEAD" with no workflow, a timeframe nobody committed to) — "That needs <thing> first; I'll keep the call to action we can back." (real things only)
- A request to paste a key in chat — "Put it in the settings file in your content folder instead; I never see the key." (keys stay on her computer)

## Failure modes

- **Setup check fails** (HyperFrames, the browser, ffmpeg, a key) — Step 0: say what's missing in plain words and stop. Nothing is recorded for nothing.
- **No clips in `raw/`** — say where they go again (Step 2); carry on when she says they're in.
- **A clip won't open** (`ffprobe` fails) — name it and ask her to copy it in again. Never re-encode or trim a raw file to make it fit.
- **Transcription returns non-200** (key missing, site blocked, quota) — stop at Step 4: "Transcription didn't work (<code>). Check that your ElevenLabs key is in the settings file and that api.elevenlabs.io is on Claude's allowed sites." Never ask for the key.
- **No clean take for a line** — say which line; offer to cut without it or to re-record just that line. Never stitch.
- **Her computer offline** (encode, transcribe and upload run there) — stop at the last step that can run in the cloud workspace; say what's waiting.
- **HyperFrames check errors, or a render fails** — fix the composition once; if it still fails, stop and report. Never ship an unchecked render.
- **Logo file missing** — end card without the logo; say so at the cut gate.
- **Upload too slow** (`media-to-ghl.sh` stops with `TOO_SLOW`, exit 2) — her connection couldn't send the file before the shell's limit. It isn't the video and it isn't MCM, so never switch to a smaller or lower-quality file. Say: "Your connection is too slow to upload this video right now (it sent <X> of <Y> MB). **1** Try again: later, or from somewhere with a stronger connection · **2** Upload it by hand: I open MCM for you and you drag the file in." **1** → when she says so, run the same upload again; nothing else changes. **2** → open MCM's Media Storage in the Claude browser and tell her which file to drag: the full-quality `reel-vN.mp4` in `posts/<folder>/edit/` (a hand upload has no time limit). Then get its link: from MCM's media list if the MCM connection has one, otherwise ask her to copy the file's link in MCM and paste it here. Go on with `create-post`.
- **MCM rejects the file** (`REJECTED`, exit 3) — on 401/403: "The MCM key in your content folder's settings file is missing or doesn't allow uploads." Anything else: MCM's message in one plain line, and stop at the gate.
- **MCM can't be reached** (`NETWORK`, exit 4) — "I couldn't reach MCM just now (<the error in plain words>)." When the error says the proxy refused it: "services.leadconnectorhq.com needs to be on Claude's allowed sites." Otherwise offer the same **1** Try again · **2** Upload it by hand.
- **`create-post` 4xx** — report the message once. If the schedule date expired while waiting for approval, pick a new time 10+ minutes out (still never two posts on one day) and confirm it in one line before retrying. Otherwise stop; never retry blindly, since a duplicate post is worse than a late one.
- **Department brief missing** — skip the brief update; say so.
- Prefer doing less: when unsure, stop at the current gate and say what's left.

## STOP handling

On `STOP`: halt immediately, make no further writes, upload nothing, schedule nothing. Report what was already done (post folder, clips copied, transcripts, versions rendered, MCM media URL or post ID if any) and wait. Never assume undo, retry or continue.

## Headless behavior

This skill needs her at four gates and her computer for transcription, encoding and upload, so it does not run unattended. With nobody watching (scheduled or non-interactive): read the files, write one receipt line naming the reel slot (`draft, not approved`), and execute nothing else — no setup check, no folders, no renders.
