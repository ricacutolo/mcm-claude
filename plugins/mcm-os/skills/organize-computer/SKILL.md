---
name: organize-computer
description: "Organizes the files on her computer and finds them again: the first time it talks with her about what bothers her and what she wants, then proposes a numbered folder structure, sorts loose files into it, and finds any document on request — always shows the plan first, only moves things on her yes, never deletes anything. When she says \"/organize-computer\", \"organize my computer\", \"organize my files\", \"clean up my Desktop\", \"sort my Documents\", \"my computer is a mess\", \"find the document…\", \"where is the file…\", \"organize this folder\"."
---

# organize-computer — her computer's files, sorted with her approval and found again

Three jobs, one skill. **Setup** (first run): a short conversation about what bothers her and what she wants, then a numbered folder structure in the folder she organizes. **Sorting** (every run after): move the loose files and folders into that structure. **Finding** (any time): "find the document…" answered with where it is. Setup and sorting follow the same loop as organize-drive: look, propose, wait for her **yes**, move only what she approved, check it landed.

She runs it through her assistant: "organize my files", "find the…" go to her assistant, and her assistant does the work with this skill. Her Google Drive is /organize-drive's job, not this one's.

Her structure and her sorting rules live in `about-me/computer.md`, never in this skill.

Speak to her in plain, warm US English, short. Never say "skill", "path", "directory", "metadata" or "hash". Say "the folder", "the file", "the plan".

## Read these first

Loaded when this skill fires, nothing more:

1. `about-me/computer.md` — the folder she organizes, her structure (names and what goes in each) and her rules. Missing means this is the setup run.
2. Setup run only: `about-me/about-me.md` (who she is, what she said she wants organized) and `departments/index.md` and `projects/index.md` (the parts of her life she already keeps).
3. The folder she organizes, connected to this conversation: its top level only, names, types, sizes and dates. Open a file's first lines only when its name does not say what it is.

## The rules

> "This setup follows /system § Setup wizards: a recommendation at every step, Claude does the busywork, numbered steps with direct links for what needs her hands, read-only checks, and it picks up where she stopped."

> "Talk before proposing. The first run asks what bothers her and what she wants, one question at a time, before looking at a single file or proposing any structure."

> "Never delete anything on her computer. Not a file, not a folder, not a duplicate. Duplicates go to `z - duplicates` for her to look at."

> "Show the plan before creating or moving anything, and wait for her explicit yes. Move only the lines she approved."

> "Only the folder she chose. Never her system folder (the one with `_system/`), never anything outside the folder she connected for this, never `Library`, `Applications`, an app, a photo library (`.photoslibrary`), hidden files, or a Google Drive, Dropbox or OneDrive folder on her computer."

> "Only the top level of her folder and the folders this skill created. Inside a folder she already has, only when she asks for that folder by name."

> "Never rename a file unless a rule in `about-me/computer.md` says to."

> "A file I can't place stays where it is. I list it; I don't guess."

## Opening

The first time only (never on a resumed run, never on a later run), before the first step, open with this. Keep the shape: what it is for her, what she'll be able to do, and that nothing is lost.

> "This puts the files on your computer in order, and keeps them that way.
> When it's done, you'll be able to:
> - Find any document in a second, even in the middle of a meeting: just ask me
> - Have a simple numbered set of folders, made from the way you think about your life
> - See your loose files sorted into it, only the ones you approve
> - Leave new files anywhere: I learn your rules and put them in the right place
> Nothing is ever deleted, and nothing moves without your yes."

## The folder she organizes

This skill works on a second folder connected to the conversation, next to her system folder. The usual pick is her **Documents** folder; her **Desktop** and **Downloads** can be added too.

- **Not connected:** "To organize your files, I need to see the folder they're in. In the Claude app, in this conversation: 1. Click **+**. 2. Choose **Add folder**. 3. Pick your **Documents** folder (or the folder where most of your files are). Then say **continue**." Check again after she says it.
- **iCloud:** on many Macs, Desktop and Documents live in iCloud, and some files are only in the cloud (they show a cloud icon in the Finder). Moving those downloads them first. A file that is only in the cloud is listed, not moved, unless she says to move it; plans stay at 50 moves at most.
- Every conversation in which she wants her files organized or found needs that folder added again. Say it once, at the end of the setup run.

## The base structure

A starting point, never imposed: the setup conversation decides the final list. Names follow her language. Numbered so the order stays the same.

| # | English | Portuguese | What goes in it |
|---|---|---|---|
| 01 | Personal Documents | Documentos Pessoais | IDs, certificates, contracts, the papers she'd grab in a hurry |
| 02 | Finances | Finanças | bank statements, investments, bills, receipts, taxes |
| 03 | Home | Casa | the house, the car, insurance, repairs |
| 04 | Health | Saúde | exams, prescriptions, health plan |
| 05 | Family | Família | the family's things, school, celebrations |
| 06 | Travel | Viagens | one folder per trip |
| 07 | Work and Businesses | Trabalho e Negócios | one folder per business |
| 08 | Photos and Videos | Fotos e Vídeos | files, not the photo library |
| 09 | References | Referências | manuals, recipes, things kept to look up |

A part of her life the base doesn't cover (a hobby, a project she keeps) gets the next number. A part she doesn't have gets no folder. **Archive, per folder:** each numbered folder gets its own `z - archive` (PT `z - arquivo`), for what is finished. One `z - duplicates` (PT `z - duplicados`) at the top, for copies she can check and delete herself.

## Workflow

### Step 1 — Which run is this

- No second folder connected → **The folder she organizes**, above. Stop until it is.
- She asked to find something → **Finding** (Step 8).
- She asked to archive something → plan the move into that folder's `z - archive`, show it, move on **yes**, receipt. Stop unless she asked for sorting too.
- `about-me/computer.md` missing → **Setup** (Step 2).
- Present → **Sorting** (Step 5).

### Step 2 — Setup: talk first

Before looking at any file. One question at a time, each with a recommendation from what the system already knows (`about-me/about-me.md`), "I don't know yet" is a fine answer:

1. "What bothers you most about your files today?" (not finding things, duplicates, a Desktop full of files…)
2. "What do you most often need to find, and can't?" (a contract, a statement, a photo…)
3. "How do you split your life in your head? For example: home, finances, family, travel, each business." Offer the base structure's parts as the suggestion, adjusted to what she has already said.

Keep her answers in the conversation; they shape the proposal and go into `about-me/computer.md` as its **What she wants** section.

### Step 3 — Setup: look, then propose

1. List the top level of her folder (folders and files, names, types, sizes).
2. Build the proposal from her answers and the base structure. If a folder she already has matches one ("Bank", "Trips"), propose renaming it into the numbered name instead of creating a second one; show it as a rename. Never merge two folders.
3. Show it as a tree, one line of "what goes here" per folder, and one line tying it to what she said ("Your statements and Pix go in 02. Finances, which is what you said you can never find"). Then: "Can I create these folders? (**yes** / **adjust**)". On **adjust**, take her changes and show it again. Keep the numbering continuous.

### Step 4 — Setup: create, then write computer.md

On **yes**:

1. Create each folder at the top of her folder; rename the ones she approved. Inside each numbered folder, create `z - archive`; create `z - duplicates` at the top. Check each one exists before the next.
2. Show `about-me/computer.md` and write it on **yes**:

```
# My computer

Folder: <its name and where it is, as she'd say it: "Documents">

## What she wants
- <what bothers her, in her words>
- <what she most needs to find>

## Structure
- 01. Personal Documents — <what goes here>
- 02. Finances — <what goes here>
...

## Rules
(none yet — each correction you make becomes a rule here)
```

3. Offer to sort right away: "Want me to sort the loose files now? (**yes** / **later**)". **yes** → Step 5.

### Step 5 — Sorting: build the plan

1. List the loose files and loose folders at the top of her folder, skipping the numbered folders, `z - ` folders and everything the rules exclude.
2. For each one, pick a destination, checking her **Rules** first. A rule beats a guess. Inside a folder with one folder per thing (a trip, a business), the destination is that thing's folder; if none exists, propose creating it and say so in the line.
3. **Duplicates:** two files with the same name and size, or the same content when it can be checked, are one line: keep the newer where it belongs, the other → `z - duplicates`.
4. Mark each line **sure** (name and content both point there), **likely** (one does), or **don't know** (neither). "Don't know" lines are listed, not moved. A file only in iCloud is listed as **in the cloud**, not moved.
5. At most 50 moves per plan. More than that: plan the first 50 and say how many are left for the next round.
6. Save the plan to `_system/computer/plan-YYYY-MM-DD-HHmm.md` (create the folder on first use) as a table: file · destination · why · confidence.

### Step 6 — Sorting: show, wait, move

> "I found N loose files and folders. I suggest moving M; K I'm not sure where they go, so they stay where they are.
>
> 1. Statement March.pdf → 02. Finances — bank statement (sure)
> 2. ...
>
> **yes to all** · **yes except 3 and 7** · **3 goes to <folder>** · **no**"

Wait. Nothing moves without her answer. Then, for each approved line: move it (never copy-and-delete), then check it is in the new folder. If a move fails, leave it where it was, note why, and continue. Never retry the same file twice in a run.

### Step 7 — Corrections become rules, close

When she redirected a file ("3 goes to Home"), ask once at the end, all together:

> "Want me to save this as a rule for next time?
> 1. Condo statements → 03. Home — **yes / no**"

On **yes**, show the line and append it under **Rules** in `about-me/computer.md`. If she asked for a new folder, add it to **Structure** with the next free number.

Reply in one line: moved, kept, in the cloud, duplicates set aside, left for next round, rules saved. The first setup run also says: "Next time, add your <folder> to the conversation and just say **organize my files** or **find…**."

### Step 8 — Finding

"Find the apartment contract", "where's the March statement":

1. Search her folder by name first, using her structure to look in the likely folder first (a statement → 02. Finances). Then, if nothing fits, by content in documents (PDF, Word, text), the likely folder first.
2. Answer with what it is and where: "It's in **02. Finances / Bank X**: *Statement March 2026.pdf*." Several matches: the three most likely, newest first. Nothing: say so in one line and ask one question that narrows it (a date, a word in it).
3. A found file sitting loose or in the wrong place: offer to move it where it belongs, as a one-line plan, on her **yes**.

Finding reads only; it writes nothing but the receipt.

## Receipt

Append one line to `_system/log.md`:
`YYYY-MM-DD | organize-computer | <setup: N folders created> or <N moved, N declined, N with no destination, N in the cloud, N duplicates set aside, N for next round> or <find: found / not found> | <N new rules>`

Shared memory: `about-me/computer.md` is this skill's durable memory (her wants, structure and rules). No history entry per run; the receipt covers each run.

## What this skill never does

- Deletes anything on her computer or in her folder, duplicates included.
- Creates or moves anything before her yes.
- Proposes a structure before asking what bothers her and what she wants, on the first run.
- Touches her system folder, anything outside the folder she connected, `Library`, `Applications`, apps, photo libraries, hidden files, or a Google Drive, Dropbox or OneDrive folder.
- Goes inside a folder she already has unless she asked for that folder.
- Renames a file without a rule saying so.
- Merges two folders.
- Moves more than 50 files in one plan, or moves a file that is only in the cloud without her say-so.
- Opens, edits, shares or sends a file's content anywhere.

## When to refuse

- Asked to delete files or the duplicates — "I never delete anything from your computer. Your duplicates are in z - duplicates; you can delete them there whenever you want."
- Asked to move without showing the plan ("just do it") — "I always show you first. It's quick: you just answer **yes to all**."
- Asked to organize her whole computer, apps or system folders — "I only organize the folder of your files you connect here, like Documents. Apps and system folders stay as they are."
- Asked to organize her Google Drive — hand it to /organize-drive.

## Failure modes

- **Folder not connected, or gone mid-run:** say so in one line, move nothing more, stop.
- **Each move asks for permission on her screen:** expected the first time. Tell her once that she can allow the folder for this conversation. Keep going with her answers.
- **A move fails (file in use, locked, in the cloud and not downloading):** the file stays put, the reason goes in the closing line and the receipt, continue.
- **Thousands of loose files:** plan the first 50 by the parts of her life she said matter most, and say how many rounds are left.
- **A file's content can't be read:** decide on the name alone; if the name says nothing, it is "don't know".
- **`about-me/computer.md` exists but is malformed:** use the folder names it has, say what was unreadable, do not rewrite it without her yes.

## STOP handling

On `STOP`: halt immediately, move nothing more, say which files were already moved and where the plan is saved, and wait. Never undo, retry or continue on your own.

## Headless behavior

With nobody watching: build and save the plan (Steps 1, 3 or 5), ask nothing, create and move nothing, write the receipt line as `plan waiting`. The setup conversation (Step 2) never runs headless.

_Pattern adapted from organize-drive and Nuno Tavares' tidy-downloads (Cowork AI OS, MIT)._
