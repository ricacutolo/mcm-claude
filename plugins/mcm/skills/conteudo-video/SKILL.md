---
name: conteudo-video
description: "Beta: faz um reel falando para a câmera, do horário no plano ao agendamento — o roteiro com ela, os vídeos dela do computador, os melhores takes escolhidos, o corte com legendas e diagramas da marca, rodadas de revisão, e o agendamento no MCM — com o sim dela em cada etapa. Normalmente começa pelo próximo post do plano quando é um reel; também quando ela diz \"/conteudo-video\", \"próximo reel\", \"faz o reel\", \"gravei os vídeos\", \"corta os meus vídeos\", \"edita o reel\", \"os vídeos estão na pasta\"."
---

# conteudo-video — one reel, plan slot to scheduled (beta)

She speaks to camera in her own words; this skill writes the script with her, picks her best takes, and turns them into a branded reel. She never opens an editor. It never posts on its own.

It does one thing: **take one talking-head reel from plan slot to scheduled.** It is the reel counterpart of conteudo-estatico: same post folders, same calendar, same receipt. It is usually started by conteudo-post with a slot from the plan. Started directly by name, it first runs conteudo-post's Steps 1-2 (find the slot, the connection warning, the missed-slot rule) and shows its "This post" table (Step 3), then continues here.

**Beta.** Rendering in her Claude workspace is untested outside MCM. On the first run this skill checks that it can install HyperFrames and a browser there (Step 0), and says plainly if it can't, before she records anything.

Speak to her in plain, warm Brazilian Portuguese. Say "o roteiro", "os seus vídeos", "o corte", "o calendário"; never file names, "skill", "API", "render pipeline" or a command name.

## Read these first

Loaded only when this skill fires, never at session start. Her content lives in the Conteúdo department, `departamentos/conteudo/`. The shared files ship with the plugin: the reel kit in `kit/` inside this skill's folder; next to this skill's folder, `../conteudo-estrategia/playbook.md` (the copy playbook), `../conteudo-estrategia/library.md` (the strategy library) and `../conteudo-instalar/scripts/` (the scripts that run on her computer).

1. The slot conteudo-post passed: post number, date and time (and the original slot if it was missed), topic, post type, format, final.
2. `departamentos/conteudo/brief.md` — its Próximo passo and Estado atual.
3. `departamentos/conteudo/estrategia.md` — which reel formats are on, platforms, how posts end (the ask, the light endings). Then `../conteudo-estrategia/platforms/<platform>.md` for each platform on: a reel goes only to platforms whose file takes reels.
4. `departamentos/conteudo/plano.md` — the slot's row and the next `planejado` slot.
5. `departamentos/conteudo/calendario.md` — what's scheduled and published.
6. `departamentos/conteudo/estilo-da-marca.md` — color and font roles, logo files; `sobre-mim/marca.md` when it exists, for the logo files.
7. `departamentos/conteudo/ghl.md` — location, user and account IDs, token expiry dates; § Palavras de comentário when the slot ends with `comentar: <PALAVRA>`.
8. The post's own `departamentos/conteudo/posts/<folder>/post.md`, if it exists — to resume.
9. `../conteudo-estatico/kit/README.md` — the slide kit, for the reel's cover (Step 6).
9b. `kit/README.md` — where each step runs, the cloud setup, the rules learned so far. The kit's other files (`template.html`, `build.py`, `pack.py`, `plan_segments.py`, `encode.sh`, `diagrams/`) are run, not read.
10. `sobre-mim/sobre-mim.md` — only her time zone.
11. Only when drafting the script or caption (Step 2, Step 7):
    - the business file of the area in play (`sobre-mim/cerebro-do-negocio.md`, or `cerebro-do-negocio-<area>.md` per /sistema's **Areas**) — the offer, who it's for, the wedge.
    - `../conteudo-estrategia/playbook.md` — rules, hooks (three, one recommended), the 5-point check, how posts end (§ 7).
    - `departamentos/conteudo/regras-da-casa.md` — her house rules, if it exists (copy and look); they win over the playbook's defaults (playbook § 15).
    - `../conteudo-estrategia/library.md` — the reel format definitions.
    - `sobre-mim/escrita.md` — her voice.
12. `posts/<folder>/raw/` on her computer — the reel's clips (Step 3).

Never read or print `departamentos/conteudo/.env`. The scripts load `ELEVENLABS_API_KEY` and `GHL_PIT` themselves and never print them.


## The rules (the spine of this skill — not negotiable, not relaxed for trusted runs, not on the hundredth run)

> "Four gates, in order: script, take plan, cut, schedule. Each waits for an explicit sim (yes, approve, go, approved). Silence, 'looks good so far', or an edit request is not a sim. A yes to the cut is not a sim to schedule."

> "Nothing is uploaded to MCM, scheduled or published without an explicit sim at the schedule gate."

> "Her words are never changed. Takes are cut between phrases, never stitched mid-sentence, and captions say exactly what was said."

> "Real things only: no timeframe, number or result she hasn't stated, and no call to action that needs a workflow that isn't built."

> "Every reel gets a custom cover, always (Rica, 2026-12-02). It is made with the cut, shown with the review copy, and a reel is never scheduled without it."

> "Every edit round is a new version (v2, v3). A rendered file is never overwritten."

> "The ElevenLabs and MCM keys stay on her computer. Transcription and uploads run there; the keys are never read, printed or asked for in chat."

> "Edits are applied exactly as given. Change nothing she did not ask to change; if something else looks wrong, ask first."

> "An edit becomes a house rule only with her sim. Claude spots it and offers it; she decides (Rica, 2026-12-02)."

> "The department's Próximo passo and Estado atual are kept current without asking. Nothing else in the brief is touched; anything else goes to `_sistema/pendentes.md`."

## Workflow

### Step 0 — Can video run here? (first run only)
Skip this step when `_sistema/log.md` already has a `conteudo-video | video-check | pass` line.
- Say once: "Vídeo é novo no sistema, então primeiro eu confiro se consigo fazer na sua configuração. Me dá um minuto."
- In Claude's cloud workspace: install HyperFrames and the browser as `kit/README.md` says (`npm install --prefix <dir> hyperframes@0.9.6`, Playwright's Chromium as `HYPERFRAMES_BROWSER_PATH`), then run `hyperframes check --json` on a one-second test comp built from `kit/template.html`.
- On her computer: `ffmpeg`, `ffprobe` and `python3` answer; `departamentos/conteudo/.env` has `ELEVENLABS_API_KEY` and `GHL_PIT` set (the check prints only "set" or "not set", never the value); `api.elevenlabs.io` is reachable (any answer from the site counts, even an error code; a refusal from the computer's network filter, `X-Proxy-Error: blocked-by-allowlist`, does not).
- **No ElevenLabs key yet** (the usual case on a first reel): video uses her own ElevenLabs account to turn her clips into words; it's set up here, the first time she makes a reel, never at install. Walk her through it one step at a time and wait for "done":
  1. "Entra em elevenlabs.io e cria uma conta. O plano grátis dá pra testar; para posts do seu negócio, o plano Starter (cerca de US$ 6 por mês) é o que permite uso comercial."
  2. "No ElevenLabs, abre o seu perfil → **API Keys** → **Create**. Dá acesso só a **Speech to Text** e copia a chave. Ela aparece uma vez só."
  3. Add an `ELEVENLABS_API_KEY=` line to `departamentos/conteudo/.env` if it's missing, then give her a clickable link to the file (its full path on her computer); Claude never says it will open the file itself. Only if the link doesn't open: in Finder, her content folder, Shift + Cmd + . shows hidden files, and she right-clicks `.env` → Open With → TextEdit: "Cola a chave logo depois do sinal de =, salva e me avisa quando terminar." Never ask for the key in chat.
  Then re-run the check: it prints only "set" or "not set".
- **Pass:** receipt line `video-check | pass`, then carry on.
- **Anything fails:** say it plainly and stop. "Ainda não consigo fazer vídeos na sua configuração: <what's missing, in plain words>. O reel pode esperar, ou a gente faz um carrossel nesse horário." Swapping the format is conteudo-plano's refresh, run on sim. A missing key: "Coloca a sua chave do ElevenLabs no arquivo de configurações da sua pasta de conteúdo, à mão, e me avisa quando terminar." Receipt line `video-check | fail · <what>`. Never work around a failed check.

### Step 1 — The reel and where it stands
- Use the slot conteudo-post passed. This skill makes **talking-head reels** only. Another video format (voiceover reel, text-on-video reel, animated diagram): "Por enquanto eu só faço reels falando para a câmera. Quer que esse horário seja um reel assim, ou um carrossel?" and stop.
- If `posts/<folder>/post.md` exists, resume at the first step not done: "Post N, reel de <topic> × <post type>, retomando em <step>."
- New reel: create `departamentos/conteudo/posts/post-NN-<slug>/` with `post.md` (Etapa/Status table: Roteiro, Gravação, Takes, Corte, Agendamento, Resultados; plus slot, topic, post type, format), `raw/` and `edit/`.

### Step 2 — Script (gate 1)
- **Her material and a suggestion, in one message,** before drafting: "O que você quer falar sobre <topic> nesse reel — uma história, algo que você sempre diz pros clientes? Se preferir, eu faria assim: <the angle tagged `para o post N` in `ideias.md` when an anchor (the newsletter or an episode) leads this cycle, else the slot's idea, as one line>." Her words win; the script is built from what she says, in her phrasing.
- Shape: hook · the turn (path, leak, or problem) · the fix · the ending, 30-45 s spoken (about 80-110 words). One short line per thought, so each can be its own take. Screen text in [brackets] (hook title, diagram labels, end card).
- The hook goes on screen from frame 0. The ending is the slot's `final` (playbook § 7): the ask for the layer ("Agende uma conversa. Link na bio." while credibility is on), the named light ending, `comentar: <PALAVRA>` (only while the word is `no ar` in `ghl.md`; said once, the word on the end card in caps, with what they get), or none, when the fix is the last line.
- Three hooks from different patterns, each with its reason, one recommended (playbook § 3); the script uses the recommended one, and she can swap it before recording.
- Run the playbook's 5-point check (hook, what they get, plain, ending, worth saving or sending) and the real-things rule; fix what fails before showing.
- Add the recording notes: phone vertical at eye level, light in front, quiet room; 1080p at 30 fps, not 4K (the reel comes out at 1080x1920, 30 fps; 4K only makes the files huge); look at the lens; say each part 2-3 times with a breath between; stumbled, pause and say the line again; a take you know is the good one, say "fica esse" right after it; your own words are fine. And one photo with the clips, in the same folder: face to the camera, same outfit and light. "Ela vira a capa do reel."
- **Gate:** "O roteiro está bom? Diga **sim**, ou me diz o que mudar." Apply edits exactly; re-show; wait. Save the approved script to `posts/<folder>/script.md` in the shape below.
- Then tell her where to put the clips: "Grava quando estiver pronta, depois coloca os vídeos e a foto direto no computador, na sua pasta do Claude: **departamentos/conteudo/posts/post-NN-<slug>/raw**. Do iPhone, manda por AirDrop pro Mac e arrasta pra lá; de outro celular, conecta no computador ou copia os vídeos, e arrasta pra pasta." Never Google Drive (Step 3).

**`script.md` shape:**

```markdown
# Roteiro do reel: <short title> (<post type>)

Status: aprovado YYYY-MM-DD
Post: N (<topic> × <post type>, <day date>)
Duração: cerca de <N> segundos falados (~<N> palavras)
Forma: gancho · <a virada> · a solução · chamada para ação

## O roteiro
As linhas simples são o que você fala. As linhas entre [colchetes] aparecem na tela; entram na edição.

**1. Gancho (0-3 s)**
[Na tela desde o primeiro quadro: "<hook title>"]
<line>

**2. <A virada> (3-12 s)**
[Gráfico: <labels>]
<lines>

**3. A solução (…)**
**4. O final (…, ou nenhum)**
[Na tela: "<o final>", ou sem cartão final quando o horário diz nenhum]

## Dicas para gravar
- Celular na vertical, na altura dos olhos, luz na sua frente, lugar silencioso.
- Grava em 1080p a 30 fps, não em 4K: o reel sai em 1080p, e o 4K só deixa os arquivos enormes (iPhone: Ajustes → Câmera → Gravar Vídeo).
- Olha para a lente, não para a tela.
- Fala cada parte 2-3 vezes, com uma respirada entre elas. Essas pausas viram os pontos de corte.
- Errou? Pausa e fala a frase de novo. A edição fica com o último take bom.
- Sabe que um take ficou bom? Fala "fica esse" logo depois. A edição usa esse.
- Pode usar as suas palavras. As legendas seguem o que você fala.
- Coloca os vídeos (e a foto) na sua pasta do Claude: departamentos/conteudo/posts/post-NN-<slug>/raw. iPhone: AirDrop pro Mac, depois arrasta pra lá.

## Checagem do texto
- Gancho · O que a pessoa ganha · Simples · Final · Só coisas reais — ok, ou o que foi corrigido.
```

### Step 3 — Intake (no gate: files)
- **Straight on her computer:** the clips (and the photo) are in `posts/<folder>/raw/`. Nothing there yet: say once where they go (Step 2) and wait.
- **Never through Google Drive** (Rica's test, 2026-12-02): Claude's Drive connection only downloads files under 10 MB, so a phone clip never comes through, and reading Drive for desktop's folder needs access Claude may not get. Clips she already put in Drive: ask her to download them on the computer and drag them into `raw/`.
- Check each clip with `ffprobe`: vertical, length, HDR or not. Say in one line: "<N> vídeos, <total> min de takes, <HDR/SDR>."
- The cover photo: an image in `raw/` goes to `posts/<folder>/cover/photo.jpg`. None: after the take plan, take the sharpest frame from a kept take where she looks at the lens, smiling, mouth closed (`ffmpeg`), and say so in one line; next time, ask for the photo with the clips.

### Step 4 — Transcribe and take plan (gate 2)
- On her computer, from `departamentos/conteudo/`: `bash scripts/transcribe-scribe.sh posts/<folder>`. Copy the script from `../conteudo-instalar/scripts/` into `departamentos/conteudo/scripts/` first if it's missing. Every clip should print 200.
- Bring the transcripts to the cloud workspace and run `kit/pack.py` for `edit/takes.md`.
- Her spoken notes first: search the transcripts for "fica esse" or a note like "esse foi o melhor" (Rica, 2026-12-04). The take it points to wins, after the same check for every word.
- For each script line, pick the cleanest complete take: every word said, no restart, no stumble, natural ending. Prefer later takes when equal. Never join two takes inside one sentence.
- Skip, and say why, any take that breaks the real-things rule (e.g. a timeframe she hasn't committed to, a "comment X" CTA with no workflow behind it).
- Show the take plan: line · clip · time · the words · skipped takes and why · estimated length. Plan the cutaways: which lines get the post type's diagram, from which word to which word, and the diagram labels.
- If the kit has no diagram for this post type (`kit/diagrams/`), say so here; the reel is made without cutaways. A new diagram skeleton is a kit change, made in the plugin, not here.
- **Gate:** "A escolha dos takes está boa? Diga **sim**, ou me diz o que mudar." On sim, write `edit/takeplan.json` and run `kit/plan_segments.py` for `edit/edl.json`.

### Step 5 — Cut and compose
- On her computer, from `departamentos/conteudo/`: `bash scripts/encode.sh posts/<folder>` (copy `kit/encode.sh` into `departamentos/conteudo/scripts/` first if it's missing). It writes `edit/aroll.mp4` and `edit/durations.json` (HDR footage is tone-mapped).
- In the cloud workspace, set up HyperFrames as `kit/README.md` says. Make a comp folder with `kit/gsap.min.js`, `kit/hyperframes.json`, `assets/aroll.mp4` and the light logo (from `estilo-da-marca.md`, or `sobre-mim/marca.md`) as `assets/logo.png`.
- Write `posts/<folder>/reel.json`: brand roles (dark, light, accent, fonts from `estilo-da-marca.md`, with the font files in the comp's `assets/fonts/`), hook, hook segment, diagram, labels, windows, events, emphasis words (about one key phrase per caption, in the accent color), callouts (the key phrases she says, as brand cards on the word, every few seconds; the one line that matters most as the big center card), the ending (empty when the slot says none). Run `kit/build.py`. The kit's README has what reels 2 and 11 taught: tight cuts, speed 1.1, captions all the time, callouts that move, a split hook, a list block.
- **Start from the last approved reel, without being asked** (Rica, 2026-12-04): copy the newest `posts/*/reel.json` whose `post.md` shows a cut approved, keep its brand, styles and settings (`hook_bottom`, callout styles and sizes, speed), and change only this reel's content (hook, emphasis, callouts, ending). The first reel starts from the kit's example.
- `hyperframes check --json`: fix errors. Ignore caption read-speed warnings, which come from speech pace. Then `snapshot` at every cut, every diagram event and the end card. Look at each frame: nothing in Instagram's UI zones (kit README), captions off the mouth, no lone word on a caption line, nothing clipped, callouts not covering each other (except the big center card), diagram readable, every window held at least 1.5 s after its last box lands.
- Render `edit/reel-v1.mp4`.

### Step 6 — Review (gate 3)
- Make a review copy (`ffmpeg -crf 23 -movflags +faststart`, about 25 MB). Send it in chat; full-quality files don't preview. Save both to `posts/<folder>/edit/` on her computer.
- The cover, with the slide kit: `reel_cover_split` for a talking-head reel (her photo, or the sharpest frame from a kept take; the hook's first part on top, its turn in the accent color below her face; Rica, 2026-12-04), `reel_cover_photo` when the hook is one short line, `reel_cover` when she isn't on camera. The reel's opening matches it: `hook` + `hook_bottom` in `reel.json`, with the same words she says. Run its check, save it to `posts/<folder>/cover/cover.png` and send it with the review copy. Her yes at this gate covers the cover too; a change to it is its own round.
- Say what's in it in 3-4 lines and any call made without asking.
- **Gate:** "O reel está bom? Diga **sim**, ou me diz o que mudar (o tempo e a mudança ajudam: '0:06, segura o gráfico mais tempo')."
- Each edit round changes only what was asked: `reel.json`, the take plan, or a kit setting for this reel. Then re-render as the next version (v2, v3), with a new review copy. Never overwrite a version.
- Hands-on edits: she can also open the comp in HyperFrames Studio (`hyperframes preview`). Re-read the comp before the next render if she did.
- Every edit she asks for, here and at the script gate: if it would hold for every reel or post (captions, callouts, pace, cover, the script's shape), note it in `post.md` § Notas da execução as `rule candidate: <one line, in general words>` (playbook § 15).

### Step 7 — Schedule (gate 4)
- The date and time conteudo-post passed (the slot, or the new time for a missed slot), at least 1 hour out; times in her time zone (from `sobre-mim/sobre-mim.md`, else ask once). If the time has slipped to under 1 hour away, recompute with conteudo-post's missed-slot rule (`../conteudo-post/SKILL.md`, Step 2) and say the new time in one line. Never two posts on the same day.
- Platforms from `estrategia.md`, only those whose platform file takes reels (Instagram; Facebook when on; not LinkedIn for now). Caption drafted from the script in her voice: hook line, one line of what they get, the slot's ending, then 3-5 hashtags (playbook § 6; reels too).
- If a connection in `ghl.md` has expired: stop here. "A conexão do <platform> venceu. Reconecte no Social Planner do MCM e me avisa quando terminar."
- A comment word: read `ghl.md` § Palavras de comentário again. No longer `no ar`: the reel already says it, so ask: "A palavra <PALAVRA> não está no ar agora, então ninguém receberia a mensagem. Seguro este reel até ela voltar, ou posto agora com a legenda terminando em 'salve para depois'?" **1** Segurar · **2** Postar agora. Hold → leave the slot for conteudo-post's missed-slot rule.
- **Gate:** show date and time (her time zone), platforms, caption, length. "Pronto pra agendar? Diga **sim** que eu agendo." Wait for an explicit sim.
- On sim:
  0. **Guard against a double schedule** (Rica, 2026-12-09: a client's carousel went out twice because two runs of this step started 7 seconds apart). Before any export or upload:
     - Read `posts/<folder>/post.md` again. Its Agendamento row says `agendando <time>` from under 30 minutes ago, or `agendado`: stop. "Este post já está sendo agendado, ou já foi. Não vou agendar de novo." A `agendando` mark older than 30 minutes with no MCM post ID is a run that stopped halfway: "O agendamento deste post parou no meio às <hora>. Quer que eu comece de novo?" Go on only on her **sim**.
     - Otherwise write `agendando <date and time>` in the Agendamento row now, then go on.
  1. On her computer, from `departamentos/conteudo/`, one command at a time:
     - **Refresh the upload script.** If `scripts/media-to-ghl.sh` is missing or differs from `../conteudo-instalar/scripts/media-to-ghl.sh`, copy the plugin's over it (an older copy goes to `_revisao/` first). The install copies scripts once, so a fixed script only reaches her this way.
     - **Make the upload copy:** `ffmpeg -i posts/<folder>/edit/reel-vN.mp4 -c:v libx264 -preset medium -crf 18 -profile:v high -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart posts/<folder>/edit/reel-vN-upload.mp4`. About 12 Mbps and close to the full-quality file (Rica checked it at 100%, 2026-12-09); Instagram re-encodes every reel anyway, so the full-quality file only makes the upload slower. If the full-quality file is the smaller of the two, upload it instead. Never upload the review copy, and never lower the quality to make an upload fit.
     - **Upload** with the shell's full time (`timeout_ms` 180000): `bash scripts/media-to-ghl.sh posts/<folder>/edit/reel-vN-upload.mp4 post-NN-<slug>.mp4`. It prints the permanent URL, or stops on its own before the shell's limit and says why (Failure modes: upload too slow, MCM rejects the file, MCM can't be reached). Then the cover the same way: `bash scripts/media-to-ghl.sh posts/<folder>/cover/cover.png post-NN-<slug>-cover.png`.
  2. **Check MCM first:** `get-posts` (body: `type: all`, `accounts` = this post's account IDs as a comma-separated string, `skip`/`limit` as strings, dates bracketing the slot). A post that isn't deleted, for the same account, at this exact `scheduleDate`: don't create another. "Já existe um post no MCM para o <plataforma> em <dia hora>. Não criei outro." Record its post ID in `post.md` and skip to the verify step. Posts for other accounts at the same time are fine (a platform with its own caption gets its own post). Otherwise: MCM `create-post`: `accountIds` and `userId` from `ghl.md`, `type: reel`, `status: scheduled`, `scheduleDate` in UTC (at least 10 minutes from now), `instagramPostDetails: {type: reel, showOnFeed: true}`, `facebookPostDetails: {type: reel}` when Facebook is in, `summary` = approved caption, `media` = one `video/mp4` with the URL and `thumbnail` = the cover's URL. Idempotency key: `<location ID>-post-NN-<slug>-reel`.
  3. Verify with `get-posts` that the post is scheduled and shows the cover as its `thumbnail`. No cover there: fix it with `edit-post` before the publish time.

### Step 8 — Close
- `post.md`: Roteiro, Gravação, Takes, Corte and Agendamento rows (the Agendamento row's `agendando` mark becomes `agendado <time>`); takes used; versions; MCM media URL and post ID; slot.
- `calendario.md`: the post's row (date, `<topic> × <post type>`, format, idea, `Agendado <time>`); add it if missing (create the file with `# Calendário de conteúdo` and the columns `# · data · post · formato · ideia · status` if needed, as conteudo-estatico does). For a missed slot, the actual date and time, plus "(movido de <slot>, perdido)".
- `plano.md`: this slot's Status cell to `agendado` (or `agendado (movido para <day time>)`). That cell only.
- Department brief: Próximo passo to the next `planejado` slot ("Post N+1, <day date>, <time>: <topic> × <post type>. Diga \"próximo post\"."), or "Planejar as próximas 4 semanas. Diga \"planeja o conteúdo\"." when fewer than 2 weeks of planned slots remain. Estado atual with today's date and one line, and `atualizado:`. No approval needed; mention it in one short line.
- House rules: offer the run's rule candidates as playbook § 15 says; save only the ones she says sim to, in `departamentos/conteudo/regras-da-casa.md`.
- Receipt and milestone (below).
- Hand back to conteudo-post's Step 4 (stay one post ahead, and how she'll hear it went live) — also when she started this skill directly.

## Receipt

One line per run in `_sistema/log.md` (re-read the file before writing):

`YYYY-MM-DD | conteudo-video | video-check / script-approved / waiting-on-clips / takes-approved / cut-vN / scheduled / stopped-at-<gate> | post N · <topic> × <post type> · <versions> · GHL post <ID> · missed: yes/no · rules: <N saved>`

## Milestone

Runs that changed something: hand /assunto one line for `contexto/conteudo.md`:
`Reel post N <roteiro aprovado / esperando os vídeos / corte vN em revisão / agendado para <slot>>: <topic> × <post type>. Em aberto: <next step, ou nada>.`

## What this skill never does

- Uploads, schedules or publishes without an explicit sim at the schedule gate. Never sets `status: published` directly.
- Schedules a reel without its custom cover.
- Changes, reorders or stitches her words inside a sentence, or captions anything she didn't say.
- Overwrites a rendered version or deletes raw clips, transcripts or versions.
- Reads, prints, copies or asks for `.env`, the ElevenLabs key or the MCM key.
- Edits `estrategia.md`, `estilo-da-marca.md`, `modelos.md`, `ghl.md`, `sobre-mim/`, the shipped library, playbook, reel kit or scripts, or anything in `contexto/` (milestones go through /assunto).
- Changes `plano.md` beyond the Status cell of the slot it scheduled.
- Touches anything in the department brief beyond Próximo passo, Estado atual and `atualizado:`.
- Adds music, B-roll or AI-generated footage. Those come with their own decision.
- Works around a failed setup check, or claims a render it didn't check.
- Runs more than one reel per run.

## When to refuse

- No reel format on in `estrategia.md` — "Reels ainda não estão ligados na sua estratégia de conteúdo. Quer ligar primeiro?" (offers conteudo-estrategia on sim; only what's on)
- No `estrategia.md` — "Ainda não tem estratégia de conteúdo. Quer montar primeiro?" (posts come from a strategy)
- A request to publish now and skip the gates — "Todo reel passa pela aprovação do roteiro, dos takes, do corte e do agendamento."
- A request to put words in her mouth (change a line in the edit, caption something unsaid) — "Eu só posso usar o que você falou. Quer gravar essa frase de novo?" (her words are never changed)
- A CTA or claim that isn't real yet ("comment LEAD" with no workflow, a timeframe nobody committed to) — "Isso precisa de <thing> antes; vou manter a chamada para ação que a gente consegue cumprir." (real things only)
- A request to paste a key in chat — "Coloca no arquivo de configurações da sua pasta de conteúdo; eu nunca vejo a chave." (keys stay on her computer)

## Failure modes

- **Setup check fails** (HyperFrames, the browser, ffmpeg, a key) — Step 0: say what's missing in plain words and stop. Nothing is recorded for nothing.
- **No clips in `raw/`** — say where they go again (Step 2); carry on when she says they're in.
- **A clip won't open** (`ffprobe` fails) — name it and ask her to copy it in again. Never re-encode or trim a raw file to make it fit.
- **Transcription returns non-200** (key missing, site blocked, quota) — stop at Step 4: "A transcrição não funcionou (<code>). Confere se a sua chave do ElevenLabs está no arquivo de configurações e se api.elevenlabs.io está nos sites permitidos do Claude." Never ask for the key.
- **No clean take for a line** — say which line; offer to cut without it or to re-record just that line. Never stitch.
- **Her computer offline** (encode, transcribe and upload run there) — stop at the last step that can run in the cloud workspace; say what's waiting.
- **HyperFrames check errors, or a render fails** — fix the composition once; if it still fails, stop and report. Never ship an unchecked render.
- **Logo file missing** — end card without the logo; say so at the cut gate.
- **Upload too slow** (`media-to-ghl.sh` stops with `TOO_SLOW`, exit 2) — her connection couldn't send the file before the shell's limit. It isn't the video and it isn't MCM, so never switch to a smaller or lower-quality file. Say: "Sua conexão está lenta demais para subir este vídeo agora (enviou <X> de <Y> MB). **1** Tentar de novo: mais tarde, ou de um lugar com internet mais forte · **2** Subir manualmente: eu abro o MCM para você e você arrasta o arquivo." **1** → when she says so, run the same upload again; nothing else changes. **2** → open MCM's Media Storage in the Claude browser and tell her which file to drag: the full-quality `reel-vN.mp4` in `posts/<folder>/edit/` (a hand upload has no time limit). Then get its link: from MCM's media list if the MCM connection has one, otherwise ask her to copy the file's link in MCM and paste it here. Go on with `create-post`.
- **MCM rejects the file** (`REJECTED`, exit 3) — on 401/403: "A chave do MCM no arquivo de configurações da sua pasta de conteúdo está faltando ou não permite uploads." Anything else: MCM's message in one plain line, and stop at the gate.
- **MCM can't be reached** (`NETWORK`, exit 4) — "Não consegui falar com o MCM agora (<o erro em palavras simples>)." When the error says the proxy refused it: "O site services.leadconnectorhq.com precisa estar nos sites permitidos do Claude." Otherwise offer the same **1** Tentar de novo · **2** Subir manualmente.
- **`create-post` 4xx** — report the message once. If the schedule date expired while waiting for approval, pick a new time 10+ minutes out (still never two posts on one day) and confirm it in one line before retrying. Otherwise stop; never retry blindly, since a duplicate post is worse than a late one.
- **Department brief missing** — skip the brief update; say so.
- Prefer doing less: when unsure, stop at the current gate and say what's left.

## STOP handling

On `STOP`: halt immediately, make no further writes, upload nothing, schedule nothing. Report what was already done (post folder, clips copied, transcripts, versions rendered, MCM media URL or post ID if any) and wait. Never assume undo, retry or continue.

## Headless behavior

This skill needs her at four gates and her computer for transcription, encoding and upload, so it does not run unattended. With nobody watching (scheduled or non-interactive): read the files, write one receipt line naming the reel slot (`draft, not approved`), and execute nothing else — no setup check, no folders, no renders.
