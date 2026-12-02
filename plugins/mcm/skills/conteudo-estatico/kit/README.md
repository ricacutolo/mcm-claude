# Slide kit: text carousels and reel covers, from her look

The approved layouts behind every slide Claude designs itself (template `look`). Approved by Rica on 2026-11-30, after seven rounds. content-static and content-video run from these files and never rewrite them. A change to a layout is its own task, made in the plugin and approved by Rica.

The layouts carry no colors, fonts or logo of their own. Each client's come from the spec's `look`, which Claude fills from `departments/content/look.md`, or from `about-me/brand.md` when there's no look yet.

## Run it (Claude's cloud workspace)
1. Fonts, once per session: `npm install --prefix <cache> @fontsource/<heading-font> @fontsource/<body-font>` (lowercase, spaces as hyphens: `@fontsource/playfair-display`). Then `export FONTS_DIR=<cache>/node_modules/@fontsource`. If npm can't reach them, stop and say so. Never fall back to another font without her yes.
2. Write `spec.json` in the post's folder (shape below and at the top of `slides.py`). Copy her light logo (and the cover photo) next to it.
3. `python3 <kit>/slides.py spec.json slides/` writes one HTML page per slide.
4. `node <kit>/check.js slides/*.html` renders each to PNG next to it and runs the hard rules. Playwright's Chromium is preinstalled; never install another. Any `FAIL` line: shorten the copy or split the slide, then run it again. Never shrink the type below the rules to make it fit.
5. Look at every PNG before showing her. The check catches sizes and overflow, not taste.

## The rules (hard, checked)
- **Sizes on a 1080×1350 slide:** titles at least 64px, body at least 36px, labels and kickers at least 28px. The layouts start well above this: cover title 116, slide titles 88-96, body 46, list 42.
- **Margins:** 72px on the sides, never closer, because the profile grid crops about 34px off each side of slide 1. The footer has its own band; text never runs into it.
- **Words:** 55 per slide at most (Rica, 2026-11-30, after a long-text test), and no block longer than 30 words: a longer explanation is broken into statements, never a solid paragraph. More than that is two slides.
- **Reel covers:** 1080×1920, all text inside y 300-1620, since the profile grid shows only the middle 3:4 (y 240-1680).

## The rules (design, approved)
- **One idea per slide.** Text is centered vertically in the content area, so no slide floats at the top.
- **Every sentence of a title is its own block.** On the cover, the space between the sentences is doubled, so the punch sentence sits near the middle.
- **Body statements get their own lines.** Write each short statement on a new line in the copy; the layout spaces them.
- **The punch line:** the body's last line can be the punch (`!` at the start of the line). It's bold and bigger, with only its key word in the accent color, and it gets extra space above it.
- **The accent color** goes on the key word or words only (`*word*`), and punctuation right after an accent word takes the accent too.
- **The cover title is the biggest** of the carousel. The titles inside are smaller.
- **Quotes** are bold italic in the title font, with the big opening mark sitting right on the first line and a matching closing mark. A short quote (60 characters or fewer) gets bigger type (100px).
- **Lists:** the title runs full width and big; the list sits below, slightly indented, smaller. Numbers are the same size as their text and sit on its first line.
- **Footer on every slide:** her light logo bottom left (or her name in the body font, never in capitals, when there's no logo file), page dots in the middle, the accent arrow on the right, no arrow on the last slide.
- **Never:** text smaller than the rules, a new layout invented for one post, another brand's design copied.

- **Logo:** 104 px high in the footer by default; a look can set `logo_size` (px) when her logo reads small or large.

## Layouts
| Layout | Fields | Use for |
|---|---|---|
| `cover` | `kicker`, `title`, `sub` | slide 1 of every carousel |
| `text` | `title`, `body` (statements on new lines; `!` for the punch) | one point, explained |
| `list` | `title`, `items` (3-4, short) | steps, signs, mistakes |
| `quote` | `quote`, `author` | a real quote, checked against its source |
| `closing` | `question`, `cta`, `save` | the last slide, with the slot's ending |
| `reel_cover` | `kicker`, `title` | a reel without her on camera |
| `reel_cover_photo` | `photo`, `title` | a talking-head reel: her photo, the title below her face |
| `photo_cover` | `photo`, `kicker`, `title` (optional `focus`, `lift`) | slide 1 with a real photo: the photo fills the slide, the hook over a fade into her background |
| `photo_text` | `photo`, `title`, `body` (30 words at most; optional `focus`) | a point with a real photo on top and the words under it; a whole carousel can be these |

## The face cover
- Her photo fills the top, her background color fades in from below, the title sits under her chin inside the grid's crop, the gold line under it, her logo bottom right.
- The photo: one still she takes with her clips, same outfit and light, face to the camera, at least 1080px wide. Without one, the sharpest frame from her clips where she looks at the camera.
- Uploaded like any image (`media-to-ghl.sh`), then set as the reel's cover: the video item's `thumbnail` in MCM `create-post` (a public PNG or JPEG, 2 MB or less, vertical).

## Photo slides (0.30.0, Rica 2026-12-01)
- Real photos only, from the same places as photo posts: her library, the chat, or free Adobe Stock (content-static § Stock photos), prepared the same way and listed in `post.md` § Slides with where each came from. A stock photo is never presented as her, her team, her customers, her place or her results.
- A photo that fits the topic, not only photos of her (a compass for finding direction, gears for a system).
- `photo_cover` opens a carousel that continues in `text`, `list`, `quote` and `closing` slides, or in `photo_text` slides for a photo on every page. The closing slide stays plain.
- `photo_text` holds 30 words at most (the check enforces it), since the photo takes the top.
- A headline photo is one slide: `photo_cover` when the subject sits high in the photo; `photo_text` (photo on top, hook under it, no body) when the whole scene has to show, as with most landscape photos.
- Look at the subject: if the fade covers a face, move the photo up with `lift` (px) or reframe it with `focus` (CSS object-position), never move the words.
- Mix on the grid: photo posts and plain text posts alternate, and plain ones alternate dark and light when she has both looks.

## Example
`example.json` is a made-up client ("Maria Silva"). Run it to see every layout.
