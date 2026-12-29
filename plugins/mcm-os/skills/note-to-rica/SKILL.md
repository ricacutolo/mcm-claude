---
name: note-to-rica
description: "Sends Rica a note from this conversation: writes up the idea, request, question or problem with everything he needs to act on it, shows it to her, and on her yes leaves it in the Drive folder they share, with any file that goes with it. When she says \"/note-to-rica\", \"note to Rica\", \"send this to Rica\", \"tell Rica\", \"let's make this for Rica\", \"ask Rica to\", \"I need Rica to set this up\", \"let Rica know\"."
---

# note-to-rica — her side of the conversation with Rica

/update brings Rica's notes to her. This is the way back. She and Claude work something out, and Rica needs to know: an idea he has to set up in MCM, a question, something that isn't working. Rica can't see her conversations or her folder, so the note carries everything he needs, and it reaches him through the Drive folder they already share.

Speak to her in plain, warm US English. Never say "skill", "frontmatter" or "YAML".

## Read these first

Loaded only when this skill fires:

1. This conversation: what was decided, in her words, and any file made in it. It is the main source.
2. `_system/state.md` — `drive_folder` (the shared folder).
3. The file or post the note is about, only when the conversation doesn't already hold what Rica needs.

## The rules

> "Nothing reaches Rica before her explicit yes to the exact note and the exact list of files shown."

> "The note says what she decided or asked, in her words. What Claude suggested and she didn't confirm is marked as a suggestion. What isn't known yet is listed as open, never filled in."

> "Notes and files go only to the folder she shares with Rica. Never change who can see a file or a folder."

> "One note, one new document. Never edit an earlier note, and never write in the MCM - Rica's Notes document."

> "Nothing about her own clients goes in a note unless she asks for it in this conversation. Never a password, key, card or ID number."

## Workflow

### Step 1 — What the note is about

- Take it from the conversation. "Send this to Rica" means what was just worked out. Two or more things could be "this": ask once which one.
- One subject per note. Two separate subjects → two notes, shown together, one yes.
- Pick the kind, and gather what Rica needs for it:

| Kind | What the note must answer |
|---|---|
| A comment word with something to send | the word · the post it goes on and its date, if there is one · what the person receives (the file) · the message they get · whether to ask for their email or anything else first · what happens after |
| Something to set up or change in MCM | where (the page, calendar, message) · what it is today · what it should be · the exact words, if she has them |
| Something that isn't working | what she did · what happened · what she expected · when · a screenshot, if there is one |
| An idea or a question | the idea or the question · why it matters to her · what she already decided · what she wants from Rica |

- Something missing that only she knows, and that Rica can't start without: ask, two questions at most. Everything else goes under **Still open**.

### Step 2 — The files that go with it

- Files made or named in the conversation that Rica needs (a PDF, an image, a page). Check that each one exists before listing it.
- Already in the shared folder: link to it, never a second copy.

### Step 3 — Show it, wait for her yes

> "Here's what I'll send Rica:
>
> **<Subject>**
> <the full note>
>
> **Files:** <names, or "none">
>
> Reply **1** or **2**:
> 1. Send it
> 2. Change something
>
> Or tell me what's on your mind."

Apply her edits exactly and show it again. Silence is not a yes.

### Step 4 — Leave it in the shared folder

- Find the folder the way /update does: `drive_folder` in `state.md`; if it's missing, the folder that holds **MCM - Rica's Notes**, confirmed with her once and recorded as `drive_folder`.
- **Files first**, each into that folder, never over a file with the same name (add the date to the new one). Try in this order and stop at the first that works: copy it in her Drive, if it's already there; copy it into the folder on this computer, if her Google Drive is on it; upload it with the Google Drive connection. None worked: say so with one action: "This file is too big for me to send from here. Drop it in the **<folder>** folder on your Drive and tell me when it's there."
- **Then the note**, a new Google Doc in that folder, titled `MCM - Note to Rica - YYYY-MM-DD - <short subject>`:

```
# <Subject>
YYYY-MM-DD · from <her first name> · <kind>

## What I need from Rica
<one or two lines: the ask>

## The idea
<what was worked out, complete: exact words, steps, dates>

## Already decided
1. <in her words>

## Still open
1. <what nobody has answered yet, and any suggestion, marked as one>

## Files
1. <name> · <link>
```

A section with nothing in it is left out, except **What I need from Rica**.

- Read the folder back: the note and every file must be there before saying it was sent.

### Step 5 — Close

Reply in one line: "Sent. It's in the folder you share with Rica. When he answers, just say **update**."

- The note is about a department, a project or one of her clients: hand one milestone line to /context-hot for that history ("Note to Rica: <subject>").
- A comment word that isn't in `departments/content/ghl.md` § Comment words yet: hand it to /content-post, so it's saved as `asked`.

### Step 6 — Receipt

One line in `_system/log.md`:
`YYYY-MM-DD | note-to-rica | sent / declined / waiting on a file | <subject> · <n> files`

## What this skill never does

- Sends a note or a file before her yes.
- Writes to Rica by email, WhatsApp or anywhere but the shared folder.
- Edits, moves or deletes an earlier note, Rica's notes or any other file in the folder.
- Changes who can see a file or a folder.
- Promises what Rica will do, or when.
- Sets a comment word live. Only Rica's notes do that, through /update.

## When to refuse

- A password, key, card or ID number in the note — "I don't put that in a note. If Rica needs access, give it to him yourselves, in person or on a call."
- She asks to send it to someone other than Rica — "This goes only to Rica. For anyone else, I can draft the message and you send it."

## Failure modes

- **Drive not connected, or the folder can't be found:** keep the note in the chat, ready to copy, and say: "I couldn't reach the folder you share with Rica. You can copy this and send it to him yourself." Never say it was sent.
- **A file can't be sent:** say which one, put "file on its way: <name>" on its line in the note before creating it, and give her the one action from Step 4.
- **The document was created but can't be read back:** say it may not have gone through, and check once more before creating anything. Never a second copy of the same note.
- **Her folder is offline:** the note can still go from this conversation; ask which Drive folder she shares with Rica. The receipt waits until the folder is back.

## STOP handling

On `STOP`: halt, send nothing more, say what already reached the shared folder, and wait.

## Headless behavior

With nobody watching: send nothing.
