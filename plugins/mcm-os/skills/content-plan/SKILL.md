---
name: content-plan
description: "Plans her next 4 weeks of posts — one topic, one post type and one format per slot — and flags any design template that needs building first. When she says \"/content-plan\", \"plan content\", \"plan the next 4 weeks\", \"what are we posting this month\", \"refresh the plan\", \"add formats to the plan\", \"shift the plan\", \"what photos should I take\", or when the Content department's next step says the plan is running out."
---

# content-plan — the next 4 weeks

Decides what gets posted when: one topic, one post type and one format per slot, for the next 4 weeks, so the account rotates instead of repeating itself and the department always knows what's next.

It does one thing: **fill the next 4 weeks of slots.** It never drafts copy, designs or schedules — that's content-post and its makers.

Speak to her in plain, warm US English. Say "the plan", "the calendar", "a template"; never file names, "skill" or a command name.

## Read these first

Loaded only when this skill fires, never at session start. Her content lives in the Content department, `departments/content/`. The shared reference files ship with the plugin next to this skill's folder: `../content-strategy/library.md` (the strategy library).

1. `departments/content/strategy.md` — topics, which post types and formats are on (and any format to lean on), which layers are on, cadence and slot time, idea rules, the anchor, and its Podcast section when the podcast is on.
2. `../content-strategy/library.md` — the post types catalog and the formats catalog (which post types each format fits), and the newsletter and podcast catalogs when those are on. Then `departments/content/library-notes.md`, if it exists — her own additions to the catalogs.
3. `departments/content/calendar.md` — what's already scheduled or published, and the last topics and post types used.
4. `departments/content/plan.md` — the current plan, if any (to roll it forward).
5. `departments/content/ideas.md` — unused ideas.
6. `departments/content/templates.md` — which templates exist (a template is format × post type).
6b. `departments/content/ghl.md` § Comment words — the words that are `live`, when the comment ending is on.
7. `departments/content/brief.md` — its Next step and Current state.
8. `about-me/about-me.md` — only her time zone.
9. the CEO strategy (`departments/ceo/strategy.md`, or `strategy-<area>.md`), if it exists — its `updated:` date, and its Directions → Content only when it's newer than the content strategy's `Follows:` date.

## The rules (the spine of this skill — not negotiable, not relaxed for trusted runs, not on the hundredth run)

> "Nothing is written to the plan before an explicit yes to the 4 weeks shown. Silence or an edit request is not a yes."

> "Edits are applied exactly as given. Change nothing she did not ask to change."

> "Only topics in the strategy, and only post types and formats that are on. Never invent a topic or switch a type or format on."

> "A suggested angle is marked 'suggestion'. Never present it as her idea or as decided."

> "The department's Next step and Current state are kept current without asking. Nothing else in the brief is touched; anything else goes to `_system/pending.md`."

## Workflow

### Step 1 — Find the slots
- **The CEO's direction changed?** Compare the CEO strategy (`departments/ceo/strategy.md`, or `strategy-<area>.md` for the area in play): its `updated:` date against the `Follows:` date in `departments/content/strategy.md` (no `Follows:` line counts as older). Newer → before anything else, one line: "Your strategy changed on <date>: <the new direction for content, in one line>. Update the content strategy first? **Yes / later**". Yes → content-strategy (revise), then continue here. Later → continue as is. No CEO strategy, or not newer: say nothing.
- Cadence and slot time from `strategy.md` (e.g. Tue and Thu, 12:30 PM), in her time zone (from `about-me/about-me.md`, else ask once).
- Start after the last post that is scheduled in `calendar.md` or planned in `plan.md`, whichever is later. Never re-plan a slot that's already scheduled.
- Fill 4 weeks of slots from there. Number them as post numbers, continuing from the calendar.

### Step 2 — Fill the matrix
For each slot, pick one topic, one post type and one format:
- No topic twice in a row.
- **No lane twice in a row.** When `strategy.md` groups the topics (facets, lanes or pillars, for example the business setup, the AI, and the two together), consecutive post slots come from different groups, burst days included (Rica, 2026-12-03: three AI posts and then three setup posts read as two blocks, not a mix).
- A topic doesn't come back within 4 post slots.
- No two posts in a row with the same shape: two lists, two step-by-steps or two before-and-afters back to back read as the same post twice.
- No post type repeated within 2 weeks.
- Only post types marked on in `strategy.md`.
- Format: only formats marked on in `strategy.md` that fit the post type (formats catalog, "Fits post types"). Where `strategy.md` names a format to lean on, pick it wherever it fits. No format more than 2 slots in a row unless only one fits.
- Template: the template for that format × post type in `templates.md`, or "to build: <format> × <post type>". Reels need no Canva template: write "reel". Photo posts and photo carousels need none either: write "photo". A headline photo uses one template for every post type: write "Photo - headline". A newsletter needs none: write "newsletter". A Substack Note needs none: write "note". A podcast episode needs none: write "episode". She designs without Canva (`look.md`, and no Canva template for the format): write `look`. Never write dark or light, or plain or photo, for a `look` slot: content-static decides that at the design step from the last post that went out, so a moved slot can't break the grid. For a photo slot's idea (photo post, photo carousel, headline photo), suggest from unused photos in `departments/content/photos.md` when it exists.
- Spread the topics: every topic appears before any topic appears a third time.
- **Newsletter slots,** only when the newsletter is on in `strategy.md`: on its own cadence, day and time (they don't take a post slot and don't count toward one post a day). Each gets a topic, format `newsletter` and a newsletter format from the library's newsletter catalog (no format twice in a row; the default one-idea letter fills the gaps), and every fourth or fifth is marked an offer issue as the strategy says. The idea is a suggestion only: the issue starts from her material.
- **Podcast episode slots,** only when the podcast is on in `strategy.md`: on its own cadence and day (every two weeks by default), numbered as episodes with season and episode number (Season 1, Episode 1…), format `podcast episode` and a podcast format from the library's catalog (no format twice in a row; one-idea solo fills the gaps). They don't take a post slot and don't count toward one post a day. A new show's first slot is the trailer. At the end of a season, leave the break the strategy names, then the next season's opener. Its topic is the content topics' rotation, or the show's own topic when the strategy says it has one. Each episode row gets its record-by date, 4 days before it goes out.
- **Anchor-led cycles,** when `strategy.md` names an anchor (`Anchor: newsletter` or `Anchor: podcast`; an older strategy saying the newsletter leads the theme counts as the newsletter): a cycle is one anchor slot plus the post slots until the next one. The anchor slot gets the cycle's topic, and every post slot in that cycle gets the same topic, with post types and formats still rotating inside the cycle; their idea cell says `from newsletter N` or `from episode N`. The topic rules apply between cycles instead of between posts: no cycle topic twice in a row, every topic before any a third time. A newsletter anchor gets its write-by date, 2 days before it's sent.
- **The newsletter and the podcast together:** "the newsletter is the podcast" puts each issue in the episode's cycle, 1-3 days after the episode, with idea `from episode N`; "the podcast is the newsletter" puts each episode 1-3 days after its issue, with idea `from newsletter N`; "independent" plans each on its own cadence, and only the anchor feeds the posts. No anchor: plan the posts as before.
- **Substack Note slots,** only when Substack is on in `strategy.md`: 2-3 a week (2 by default), on weekdays apart from each other, at her post time; numbered as Notes (Note 1, 2…), format `note`. They don't take a post slot and don't count toward one post a day. The idea cell points to what the Note is cut from: `from newsletter N` or `from episode N` (an angle of the current cycle) or `from post M` (one already scheduled before the Note). Never a new topic. Substack articles take no slot: each newsletter issue goes out there too.
- First 2 weeks: prefer format × post type pairs that already have a template, so new templates have lead time.
- Match unused ideas from `ideas.md` to slots first (by topic, then type). Where none fits, write one suggested angle, marked "suggestion", following the idea rules in `strategy.md` (what the reader gets, never technical).
- Use the last 4 posts in `calendar.md` for the "in a row", "within 4" and "within 2 weeks" checks across the plan boundary.
- **How each post ends,** from the ask rhythm in `strategy.md` (How posts end): each post slot gets `ask`, `light` (one of the light endings that are on, named: save, question, share, follow) or `none`. Spread the asks evenly (about 1 in 3 by default), never two in a row, and not on a post type that's pure value (a myth vs truth can carry one; a quick win usually ends light). A strategy with no rhythm yet: `ask` on every slot, as before. The comment ending on and a word `live`: about 1 slot in 4 gets `comment: <WORD>` (one word per post; with two live words, take turns), counted with the asks (never next to an `ask` or another `comment`). No word live: no `comment` slots, whatever the strategy says.
- **What each post tests,** one line per post slot: the one thing it tries on purpose, so the monthly review can learn from it: a hook pattern not yet `working`, a format, a post type, a topic angle, an ending or a time. One thing per post, the rest kept to what's known; vary it across the plan instead of repeating one idea, and give each test 2-3 posts so the review has more than one to read. Nothing worth testing in a slot: `tests: none`.
- Reels only when reels are on in `strategy.md`.

### Refresh (keep the slots, change one thing)
When asked to refresh the current plan for one thing (e.g. "add formats to the plan", or content-post asking to swap one slot's format), keep its slots, topics, post types and ideas exactly as approved, change only what was asked, and show the result at the gate. The approved version moves under Past plans when the refresh is written.

### Refresh: shift after a missed slot
When content-post moved a missed post onto the next slot (or she asks to shift the plan): every `planned` slot from that point moves one slot later in the cadence, keeping its topic, post type, format, template and idea. The plan keeps its 4 weeks: the last slot moves past the horizon and goes to the top of the next plan. Recompute the template build-by dates (3 days before the first slot that uses each). Re-check "no topic twice in a row" and "no post type within 2 weeks" across the shifted slots and say if one now breaks. Show it at the gate as a refresh.

### Step 3 — Templates to build
- List every format × post type in the plan whose template is "to build", with a build-by date 3 days before its first slot.
- **Photos to take:** for each photo slot with no fitting unused photo in `departments/content/photos.md`, one line: what to photograph, where or how (phone, light, angle, in plain words), and for which post. 5-10 lines at most; real things she can shoot this week. When she only asks "what photos should I take", run just this from the current plan and write it.

### Step 4 — Gate
Show the plan as a table: post # · date · topic · post type · format · ends with · tests · template · idea (or suggestion). Then the templates to build and the photos to take.

> "Reply with **1** or **2**: 1. This works 2. Change something. Or tell me what you're thinking." (one option per line)

Apply edits exactly, re-show, wait for yes.

### Step 5 — Write
On yes:
1. `plan.md`: create it if missing (header: "# Content plan: <business>" and one line on how it works). Move the previous current plan, if any, under `## Past plans` with its dates. Write the approved plan under `## Current plan (<first date> to <last date>)`, columns: # · date · slot · topic · post type · format · ends · template · idea · status (`planned`). `ends` is `ask`, `light: <which>` or `none`; newsletter, Note and episode rows leave it empty (the newsletter keeps its offer-issue mark). A plan written before this column existed is read as `ask` on every slot. Keep any slot's status other than `planned` as it is. Then `### Templates to build` and `### Photos to take`.
2. Department brief: set Next step to the next unscheduled slot ("Post N, <day date>, <time>: <topic> × <post type>, <format>. Say \"next post\"."), or "Build the <format> × <post type> template by <date>. Say \"build the next template\"." if one is due first. In an anchor-led cycle whose anchor isn't made yet, it comes first: "Write newsletter N by <write-by date>. Say \"write the newsletter\"." or "Record episode N by <record-by date>. Say \"next episode\"." Update Current state with its date and one line on the plan, and `updated:`. Touch nothing else; mention it in one short line.
3. Receipt and milestone (below).

## Receipt

One line per run in `_system/log.md` (re-read the file before writing):

`YYYY-MM-DD | content-plan | planned / refreshed / shifted / draft-not-approved | <first date> to <last date> · posts <first #>-<last #> · templates to build: <list or none>`

## Milestone

Each approved run: hand /context-hot one line for `context/content.md`:
`Content plan <first date> to <last date> approved: <N> posts. Next: <the brief's new Next step>. Templates to build: <list, or none>.`

## What this skill never does

- Writes `plan.md` without an explicit yes.
- Re-plans or moves a slot that's already scheduled in MCM or the calendar. A shift after a missed slot moves only `planned` slots.
- Edits `strategy.md`, `calendar.md`, `ideas.md`, `templates.md`, `library-notes.md`, the shipped library, or anything in `context/`. It only reads them.
- Touches anything in the department brief beyond Next step, Current state and `updated:`.
- Invents topics, switches post types or formats on, or presents a suggested angle as decided.
- Drafts copy, designs, builds templates or schedules posts.
- Deletes a past plan — it moves under Past plans.

## When to refuse

- No `strategy.md`, or one without topics or post types — "There's no content strategy with topics yet, so there's nothing to plan from. Want to set it up first?" (the plan fills a strategy, it doesn't make one)
- No cadence or slot time in `strategy.md` — "The strategy doesn't say when you post yet. Let's set that first." (no slots to fill; offers content-strategy on yes)
- A request to plan more than 4 weeks — "The plan is 4 weeks at a time; we plan the next 4 when it runs low."

## Failure modes

- **Fewer topics or post types than the rotation rules need** (e.g. 2 topics) — relax "spread the topics" first, then "within 2 weeks"; never relax "no topic twice in a row" unless only 1 topic exists. Say which rule was relaxed.
- **Calendar and plan disagree** (a planned slot already scheduled with something else) — the calendar wins; re-number and say so.
- **Catalog missing a post type that the strategy lists** — plan it with template "to build" and flag it.
- **No format that's on fits a post type** — say so and leave the slot's format blank for her to pick at the gate; never switch a format on.
- **Department brief missing** — write `plan.md` only, skip the brief, say so.
- Prefer doing less: when unsure, stop at the gate and say what's unclear.

## STOP handling

On `STOP`: halt immediately, make no further writes. Report what was already written (`plan.md`, brief lines, receipt) and wait. Never assume undo, retry or continue.

## Headless behavior

With nobody watching (scheduled or non-interactive): read the files and build the draft plan, then write only one receipt line marked `draft-not-approved`. Never write `plan.md` or the department brief without her yes.
