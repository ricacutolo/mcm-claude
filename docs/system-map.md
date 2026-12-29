---
last-verified: 2026-12-23
version: 0.35.0
owner: Rica (maintainer). Every skill change updates this file in the same commit.
---

# system-map.md — how the MCM plugin is wired

For the maintainer, not the user. This is convention #8's replacement in the client version:
every skill in the plugin has a row here. If this file and a SKILL.md disagree, the SKILL.md
is what runs, and this file is stale. Each skill row names both editions (PT · EN, as in `docs/glossary.md`); paths are the PT edition's.

## The machines (as of 0.35.0)

| Machine | What it does for her | Skills (PT · EN) | Since |
|---|---|---|---|
| The system | Rules for every conversation, routing, write-back, upkeep; does the work itself, uses the browser when a connection can't, asks like a guide, not a form | sistema · system, instalar · install, contexto · context-hot, atualizar · update, recado-pro-rica · note-to-rica | 0.1.0; browser fallback 0.10.0; guide-not-form 0.11.0; notes to Rica 0.35.0 |
| Departments and projects | Ongoing areas and finite work, each with a brief and a log, grouped by área | novo-/abrir-departamento, novo-/abrir-projeto | 0.1.0; áreas 0.3.1 |
| CEO | The business strategy at the top: research, then a conversation; departments carry it out | estrategia-do-negocio · business-strategy | 0.11.0 (playbook researched 0.11.1) |
| Course machine | Builds what she sells: program design, one lesson at a time, closes each live lesson from its transcript, reviews per module and round; a progress file per program | curso-instalar, curso-desenho, curso-aula, curso-fechar-aula, curso-revisao | 0.13.0 |
| Content machine | Strategy, 4-week plan, designs made by Claude from her look (Canva only if she asks, from 0.32.0), static posts (incl. photo and headline photo), reels (beta), newsletter, Substack, podcast, the anchor that leads each cycle, monthly review | conteudo-* | 0.4.0 (PT) · MCM OS 0.1.0 (EN); newsletter 0.8.0; Substack 0.10.0; headline photo 0.12.0; podcast and the anchor 0.19.0 |
| Client Book | One sheet, history and Drive folder per client of hers; meetings filed into them | novo-cliente, abrir-cliente, guardar-no-cliente, resumo-da-reuniao | 0.2.0; meetings 0.3.0; existing history linked 0.7.1; Zoom 0.14.0 |
| Voice | Writing in her voice | minha-voz · my-voice | 0.1.0 |
| The assistant (inside CEO) | Her day: the morning brief (needs the assistant), her to-dos (Próximos · Esperando · Algum dia · Feito), capture routing, "e agora?", the daily triage, the weekly review, planning the week, an optional name, its own email address (her Gmail `+<name>`, picked up in the daily triage, from 0.27.0) and morning run; read-only on Calendar, Gmail and MCM; never sends, accepts, books, pays or deletes | assistente-instalar · assistant-install, assistente · assistant, morning-brief | brief 0.1.0; the assistant 0.25.0 |
| Drive and brand | Numbered Drive folders and sorting; logo and brand kit | organizar-drive · organize-drive, brand-kit-designer | 0.1.7; brand kit 0.1.9 |
| Her computer's files | Talks about what bothers her first, then numbered folders in the folder she connects (usually Documentos), sorts loose files, sets duplicates aside, finds any document; run by her assistente | organizar-computador · organize-computer | 0.34.0 |

Planned, in order (see the office vision in Rica's workspace): the CEO layer grows (strategy cascade, reporting up, state of the business, cross-department plan, handoffs, scoreboard, decision log, quarterly review); Marketing (launch, sell before you build); the GHL machine (puts everything into MCM); Community.

## The shape

```
Settings > General > Instructions for Claude   (pasted once, never changes)
        │  "folder connected + _sistema/ exists → load /mcm:sistema once"
        ▼
   sistema  ── always-on rules for the conversation: folder map, routing map,
        │      write-back, index rule, 7-day upkeep, health file,
        │      the browser as fallback (never "I can't"), questions as a guide, not a form
        │
        ├── abrir-departamento / abrir-projeto ── load a brief + its log (via assunto)
        ├── MCM Client Book: novo-cliente · abrir-cliente · guardar-no-cliente · resumo-da-reuniao ── one sheet, histórico and Drive folder per client of hers; meetings filed into them
        ├── novo-departamento / novo-projeto  ── interview → brief (APPROVE)
        ├── assunto ── the only writer of contexto/*.md (logs for topics, projects, departments, clients); captures a whole conversation on her ask
        ├── minha-voz
        ├── the assistente (in CEO): assistente-instalar (6-step setup) → assistente (the desk: capture, afazeres, "e agora?", triage, weekly review) · morning-brief (needs the assistente; optional morning run writes hoje.md)
        ├── content machine: conteudo-post (front door) → conteudo-estatico · conteudo-video (beta); conteudo-plano · conteudo-estrategia · conteudo-modelo · conteudo-revisao · conteudo-instalar (20-step setup) · conteudo-newsletter · conteudo-substack · conteudo-podcast
        ├── CEO (above the departments): estrategia-do-negocio (research → conversation → estrategia.md, settled facts to the business brain)
        ├── course machine: curso-instalar → curso-desenho → curso-aula → curso-fechar-aula → curso-revisao
        ├── atualizar ── reads Rica's shared Google Doc, her sim per item
        ├── recado-pro-rica ── the way back: a note to Rica, with its files, in the shared Drive folder; her sim
        ├── brand-kit-designer ── MCM Brand Kit: original logos, feedback rounds, final kit + files; her sim to save
        ├── organizar-drive ── numbered folders in her Google Drive, then sorts loose files; her sim per plan
        ├── organizar-computador ── talk first, then numbered folders in the folder of her files she connects; sorts, sets duplicates aside, finds documents; her sim per plan
        └── instalar ── first-run wizard; reads _semente/ if present, or brings it from her Drive (MCM - Deliverables/Semente) on her sim
```

No folder connected → none of this applies. Plain Claude.

## The user's folder

All names are Portuguese; skills refer to them exactly as written here.

```
<pasta do Claude>/
  claude.md                     backup of the text pasted into Instructions for Claude
  sobre-mim/
    sobre-mim.md                who she is            (Nuno: about-me.md)
    cerebro-do-negocio.md       the business brain    (Nuno: business-brain.md; was negocio.md before 0.11.0)
    cerebro-do-negocio-<area>.md  each other business, one per área (v0.3.1)
    escrita.md                  voice and writing     (Nuno: writing-rules.md)
    drive.md                    her Drive structure and sorting rules (written by organizar-drive)
    computador.md               her computer's folder, what she wants, structure and sorting rules (written by organizar-computador)
    marca.md                    her brand: logo files, colors, fonts (written by brand-kit-designer)
  departamentos/
    index.md                    one line per department
    <slug>/brief.md             ongoing, never closes
    <slug>/pesquisa/            created on first use, with index.md
    <slug>/entregas/<tipo>/     created on first use, one folder per type, each with index.md
    <slug>/entregas/planos/     plan files (3+ steps), kept current in place — rule in sistema
    ceo/                        the CEO department (v0.11.0): brief.md · estrategia.md (+ estrategia-<area>.md) · pesquisa/ · relatorios.md · assistente/ (v0.25.0: brief.md · afazeres.md · em-mente.md · entrada/ · wiki/ · feitos/ · configuracao.md · hoje.md — the assistente's desk) — the business strategy; departments carry it out
    cursos/                     the Cursos department (v0.13.0): brief.md · index.md · <programa>/ (index.md = its progress file · programa.md · aulas/ · perguntas.md · retorno.md · depoimentos.md) — builds what she sells, one lesson at a time
    conteudo/                   the Conteúdo department (content machine): brief.md · configuracao.md · estrategia.md · plano.md · calendario.md · ideias.md · modelos.md · estilo-da-marca.md · visual.md (her look, without Canva) · referencias.md (her references, ongoing) · ghl.md (incl. § Newsletter, § Substack) · fotos.md · regras-da-casa.md (her house rules, from 0.32.6) · desempenho.md · notas-da-biblioteca.md · swipe.md · posts/ · newsletters/ · notas/ (Substack) · scripts/ · .env · rodadas-anteriores/
    clientes/                   the Clientes department (MCM Client Book): brief.md = how she serves any client
      index.md                  one line per client
      <slug>/ficha.md           one sheet per client: who, preferences, what's open, files (knowledge only)
      reacoes.md                what clients say about her service, from meetings (resumo-da-reuniao)
  projetos/
    index.md                    one line per project
    <slug>/brief.md             has a done state
    <slug>/pesquisa/ · entregas/<tipo>/   same as departments, on first use
  contexto/
    <slug>.md                   every running log: loose topics, projects, departments
  entregas/                     deliverables that belong to no department or project
  referencia/                   reference material she adds; read-only for skills
  _sistema/
    estado.md                   plugin version, mode (pessoal / negocio / os_dois), install progress, last upkeep date, questions left for later
    pendentes.md                hard-tier decisions waiting for her yes
    saude.md                    health summary (numbers only, never content)
    log.md                      one line per skill run (the receipt for every skill)
    drive/                      organizar-drive's saved plans, created on first use
    computador/                 organizar-computador's saved plans, created on first use
  _revisao/                     anything that would otherwise be deleted
  _semente/                     optional; Rica delivers it in her Drive (MCM - Deliverables/Semente, plain .md files,
                                departamento-<slug>.md per department) and instalar copies it here on her sim; a zip still works
```

## Three tiers, one log engine

| Tier | Where the brief lives | Where the log lives | Created by | Opened by |
|---|---|---|---|---|
| Loose topic | — | `contexto/<slug>.md` | assunto (APPROVE) | assunto |
| Project | `projetos/<slug>/brief.md` | `contexto/<slug>.md` | novo-projeto | abrir-projeto |
| Department | `departamentos/<slug>/brief.md` | `contexto/<slug>.md` | novo-departamento | abrir-departamento |
| Client (hers) | `departamentos/clientes/<slug>/ficha.md` | `contexto/<slug>.md` | novo-cliente | abrir-cliente |

Each log's frontmatter carries `tier: tema | projeto | departamento | cliente`. A topic that changes
tier changes that one word; nothing moves. A closed project's log gets `status: encerrado`.

## Áreas (v0.3.1)

An área groups departments and projects by the part of her life they belong to: Pessoal, and one per business. A label (`area:` in the brief frontmatter), never a folder, so paths, histories and the Client Book are untouched. Indexes group under `## <Área>` headers, Pessoal last. Each extra business has `sobre-mim/cerebro-do-negocio-<area>.md` (and its own `ceo/estrategia-<area>.md`); readers of "the business file" use the área in play (rule in sistema's **Áreas**). The system (sistema) sits above every área and routes; the CEO department holds the strategy every department follows.

## Write-back — how the system keeps its files current

Owned by **sistema**. Two tiers. The user-facing word for a brief is **brief** ("o brief do departamento"); for a log, **histórico**.

| Tier | Files / sections | Rule |
|---|---|---|
| Soft — written without asking | `contexto/*.md` milestones (via assunto) · a brief's **Estado atual** (refreshing its date and `atualizado:`) and **Próximo passo** · `index.md` lines (written by the skill that saved the file) | Write, mention in one short line |
| Hard — asks first | `sobre-mim/*` · a brief's **Propósito**, **Padrões**, **Rotinas**, **Decisões** · prices, offers · closing a project (brief, index line and log status, confirmed together) | Append to `_sistema/pendentes.md` silently; show the batch when she changes topic or wraps up; write approved items, drop declined ones, keep unanswered ones |

Routing map (what goes where) lives in the sistema skill, so it updates with the plugin.

## How the system acts and asks

- **You make the moves** (sistema): the system does the work itself; a step is "manual" only when it truly can't be done from here, named with one action.
- **The browser is the fallback, not "I can't"** (0.10.0): connections first; when one can't do a step, the browser in the Claude app (or Claude in Chrome). She signs in, never Claude; it stops before publish, send, delete, pay; scheduling something she approved is fine. "Can't" only when the browser is unreachable.
- **A guide, not a form** (0.11.0): every question is what we need and why · what I'd recommend · "do you already know it, or want to work it out together?" Not knowing is the point.
- **How every reply looks** (0.15.0): short; points in order, never paragraphs; one bold next step at the end; no homework; the why only when it matters. Wins over longer wording in any skill.
- **White label** (0.7.2): she hears "MCM", never GoHighLevel, HighLevel or GHL.

## Upkeep and health

No scheduled tasks. Upkeep rides on use: sistema checks `_sistema/estado.md` → `ultima_manutencao`.
If more than 7 days, it writes `_sistema/saude.md` right away (local, numbers only), then proposes
upkeep: leftover pending items, index drift, logs past ~150 lines (condense on APPROVE). If she
approved it once, the health file is mirrored as a Google Doc `MCM - System Health Report` in the shared
Drive folder recorded as `pasta_drive`. A stale `saude.md` (10+ days) means she stopped using the system.

## Skill table

| Skill (PT · EN) | Source | Writes | Receipt |
|---|---|---|---|
| sistema · system | new (§ Modo, 0.33.0: personal installs are never offered a business machine unasked; includes "How every reply looks": numbered choices always open for discussion, steps by hand with direct links; "You make the moves", the browser fallback, "Asking her things", the white-label rule) | `_sistema/estado.md` (after install; `versao_plugin` kept in step with the installed plugin), `pendentes.md`, `saude.md`, soft sections of briefs, hard items on her yes, index repairs at upkeep; the update tidy-up proposes renames (`negocio.md` → `cerebro-do-negocio.md`, 0.11.0); `saude.md`'s Configuração block (each setup's progress, step names only), refreshed when a setup step finishes and mirrored to Drive with `espelho_drive: sim` | `_sistema/log.md` (upkeep runs only) |
| instalar · install | Nuno onboard, cut down | `claude.md`, `sobre-mim/*`, scaffolding, first departments. No seed yet: after Step 1 it offers to do the connections and pause until Rica's seed arrives (Steps 2-4 `aguardando semente`). Step 5 always records `pasta_drive` (the folder she shares with Rica) and checks Rica's notes doc is there, and records `reunioes:` (her meetings tool). Writes the installed version (0.7.2); takes old seed names (`negocio.md`); Step 8 offers the strategy session, then the content setup (0.11.0); hands /sistema "atualizar o bloco Configuração" when a step finishes; questions she leaves for later go under Para depois in `estado.md` and "terminar minha instalação" asks only those; the tour is two demos (0.19.4); asks the mode first (`modo: pessoal | negocio | os_dois`): personal mode skips the business step, makes no default Conteúdo and offers the assistente in Step 8, who takes on her files (0.33.0, 0.34.0) | `_sistema/log.md` per phase |
| assunto · context-hot | Rica's context-hot | `contexto/*.md`; capture mode (Step 4b) summarizes a whole conversation into the right log on her sim, and seeds logs for /novo-* created mid-conversation | `_sistema/log.md` on load/create/condense |
| novo-departamento · new-department | Rica's new-department; always asks the área | `departamentos/<slug>/brief.md` (with `area:`), `departamentos/index.md` (grouped by área) | `_sistema/log.md` |
| abrir-departamento · open-department | Rica's open-department | nothing but the receipt | `_sistema/log.md` |
| novo-projeto · new-project | new (markdown, no database); always asks the área | `projetos/<slug>/brief.md` (with `area:`), `projetos/index.md` (grouped by área) | `_sistema/log.md` |
| abrir-projeto · open-project | mirror of abrir-departamento | nothing but the receipt | `_sistema/log.md` |
| minha-voz · my-voice | Nuno voice-writer | `entregas/` or the department's `entregas/`; an approved text that asks someone for something is offered for Esperando (a client's: O que está aberto on the sheet), from 0.26.0 | `_sistema/log.md` |
| morning-brief | Nuno morning-brief; v2 belongs to the assistente (0.25.0) | the reply; `estado.md` → `ultimo_resumo` (and `ultima_triagem` / `ultima_revisao` through /assistente); the morning run writes only `departamentos/ceo/assistente/hoje.md`; without the assistente it offers /assistente-instalar | `_sistema/log.md` |
| assistente-instalar · assistant-install | new (Setup wizard, convention 9) | `departamentos/ceo/assistente/` (brief.md, afazeres.md, em-mente.md, entrada/, wiki/, feitos/, configuracao.md), `estado.md` → `assistente`, `nome_assistente`, `dia_revisao`, `inicio_trabalho`, `resumo_cedo`; a scheduled task for the morning run on her sim; hands /sistema "atualizar o bloco Configuração" | `_sistema/log.md` |
| assistente · assistant | new (the desk; pieces from Rica's /day) | `afazeres.md` (also the lines resumo-da-reuniao, minha-voz and atualizar offer, on her sim, from 0.26.0), `entrada/` (+ index), `wiki/`, `em-mente.md`, `feitos/YYYY-MM.md`, things not to keep to `_revisao/`; capture routed to the right history through assunto; `estado.md` → `ultima_triagem`, `ultima_revisao`; never deletes, never sends | `_sistema/log.md` |
| conteudo-post · content-post | Rica's /content-post, router part (translated from mcm-os content-post) | `departamentos/conteudo/ideias.md` (idea capture; "transforma isso em post" saves the idea and offers the next slot), `ghl.md` § Palavras de comentário (a `pedida` row only, from 0.21.0), opens every post with the "Este post" table, `calendario.md` and `desempenho.md` (publish check), brief Próximo passo / Estado atual; hands the post to a maker on her sim; never makes or schedules | `_sistema/log.md` |
| conteudo-estatico · content-static | Rica's /content-post, maker part | `posts/post-NN-<slug>/post.md`, a Canva copy of a TEMPLATE, or slides Claude renders from her look into `slides/` when she designs without Canva (with the slide kit it ships in `kit/`: approved layouts, design rules and a render check, from 0.28.0) (or, for photo posts, her own photos prepared in `photos/`, or a free Adobe Stock photo through her own Adobe connection when none of hers fit, from 0.29.0, a headline photo: the photo in a copy of TEMPLATE - Photo - headline), permanent GoHighLevel media, the scheduled GoHighLevel post, `calendario.md`, `plano.md` Status cell, `ideias.md`, brief; three gates (texto, design, agendamento) | `_sistema/log.md` |
| conteudo-video · content-video (beta) | Rica's /content-video | `posts/post-NN-<slug>/` (script.md, raw/, edit/, reel versions), the scheduled GoHighLevel reel, `calendario.md`, `plano.md` Status cell, brief; four gates; ElevenLabs set up on the first reel; ships the reel kit in `kit/`; the reel's cover (`cover/`, her photo, from the slide kit) set as the post's thumbnail from 0.28.0 | `_sistema/log.md` |
| conteudo-plano · content-plan | Rica's /content-plan | `departamentos/conteudo/plano.md` (4 weeks, episode slots and anchor-led cycles from 0.19.0, Modelos a criar; each slot's `final`: pedido / leve / nenhum, from the strategy's rhythm; `comentar: <PALAVRA>` while a word is `no ar`, from 0.21.0), brief | `_sistema/log.md` |
| conteudo-estrategia · content-strategy | Rica's /content-strategy | `estrategia.md` (with its Âncora line and, when on, its Podcast section), `rodadas-anteriores/`, business-file suggestions to `pendentes.md`, brief; reads the CEO strategy's Direções → Conteúdo and records which version it follows (`Segue:`); ships `library.md`, `playbook.md` and `platforms/` (one file per platform; the strategy's platforms line is the switch every content skill reads; English rules, Portuguese output; read-only) | `_sistema/log.md` |
| conteudo-newsletter · content-newsletter | new (content machine, newsletter) | `newsletters/edicao-NN-<slug>.md`, a plain-text MCM email campaign scheduled to her list, `calendario.md`, `plano.md` Status cell, `ideias.md`, brief; starts from her material with a suggestion in the same message; two gates (rascunho, agendamento); reads `platforms/newsletter.md` | `_sistema/log.md` |
| conteudo-substack · content-substack | new (content machine, Substack) | through the browser: each newsletter issue as a Substack article (on the newsletter's schedule sim), and 2-3 Notes a week cut from the newsletter and posts (own gate); `notas/nota-NN.md`, `calendario.md`, `plano.md` Status cell, `ghl.md` § Substack tags; schedules, never posts on the spot; reads `platforms/substack.md` | `_sistema/log.md` |
| conteudo-podcast · content-podcast | new (content machine, podcast v1) | `podcast/episodio-NN-<slug>/` (episodio.md, raw/, edit/ with the audio to spec and the .srt), `podcast.md` (her show), `calendario.md`, `plano.md` Status cell, `ideias.md` (the cycle's post angles), brief; starts from her material with a suggestion; two gates (pauta, kit); transcription and audio on her computer (ElevenLabs key, ffmpeg); she publishes in her host with Claude's steps, never Claude; reads `platforms/podcast.md` | `_sistema/log.md` |
| estrategia-do-negocio · business-strategy | new (CEO department, business strategy) | `departamentos/ceo/brief.md` (first run), `ceo/pesquisa/` research file with its index, `ceo/estrategia.md`, settled lines in `sobre-mim/cerebro-do-negocio.md` (copy to `_revisao/` first), CEO brief Estado atual/Próximo passo; research first, then the conversation in the sistema's guide-not-form shape; offers adjustments to other departments, never makes them; writes a Direções section per department (Conteúdo first) that the department reads; opens with the Abertos in `ceo/relatorios.md` (what the departments reported up) and moves the settled ones to Resolvidos; reads `playbook.md`; hands /sistema "atualizar o bloco Configuração" when a step finishes | `_sistema/log.md` |
| curso-instalar · course-install, curso-desenho · course-design, curso-aula · course-lesson, curso-fechar-aula · course-close-lesson, curso-revisao · course-review | new (course machine) | Cursos department and program folder; `programa.md` (module map); one lesson file per lesson (plan, materials, run-sheet or video script), into MCM through the browser as a draft on her sim; after a live lesson the Meet transcript against the plan → O que aconteceu, `perguntas.md`, `retorno.md`, `depoimentos.md` (precisa de permissão), post ideas to Conteúdo, recap draft; review after a module or round, max 5 changes, routed to the right skill; strategy questions reported up to `ceo/relatorios.md`; curso-instalar hands /sistema "atualizar o bloco Configuração" when a program's setup closes | `_sistema/log.md` |
| conteudo-modelo · content-template | Rica's /content-template | a Canva TEMPLATE, or her look `visual.md` (when she designs without Canva, from 0.20.0), `referencias.md` (one row per reference she saves, from 0.20.0), `modelos.md` (fill guide), `plano.md` Modelo cells, brief | `_sistema/log.md` |
| conteudo-revisao · content-review | Rica's /content-review | `desempenho.md`, `notas-da-biblioteca.md`, `swipe.md`, `pendentes.md` items, reports up to `ceo/relatorios.md` (Abertos, add only), brief; recommends, never edits strategy or plan | `_sistema/log.md` |
| conteudo-instalar · content-install | Rica's content-machine-onboarding | `configuracao.md`, `estilo-da-marca.md`, `modelos.md` (her own templates and MCM's) and `ghl.md` written without asking (newsletter details confirmed first), `.env` (empty key line only), `scripts/`, brief; copies MCM's shared templates into her Canva and rebrands them on her sim, places her logo; Canva optional from 0.20.0 (skip it and Claude designs from her look); templates quickest first (hers, one from Canva's library, one built together, MCM's five); the first post offered right away and the rest under "polish later"; no Canva Brand Kit step; MCM connection shipped with the plugin (`.mcp.json`); ships `guides.md` (PT) and `scripts/`; hands /sistema "atualizar o bloco Configuração" when a step finishes | `_sistema/log.md` |
| atualizar · update | new | `sobre-mim/*`, brief sections, `ghl.md` § Palavras de comentário (the only place a word goes `no ar`, from 0.21.0), `pendentes.md`, `estado.md` → `notas_rica_lidas`; histórico via contexto; reads the Drive doc "MCM - Notas do Rica" (read-only); no `pasta_drive` → finds the folder through that doc and records it on her sim; each Para fazer item offered to start now or, with the assistente, to add to `afazeres.md` (0.26.0) | `_sistema/log.md` |
| recado-pro-rica · note-to-rica | new (the way back of atualizar) | one new Google Doc per note in `pasta_drive`, "MCM - Recado pro Rica - AAAA-MM-DD - <assunto>", plus any file that goes with it, on her sim; `estado.md` → `pasta_drive` only when missing; histórico via assunto; a new comment word handed to conteudo-post as `pedida` | `_sistema/log.md` |
| organizar-drive · organize-drive | new (pattern: Nuno tidy-downloads) | folders and moves in her Google Drive (top level only, her sim per plan, never deletes); `sobre-mim/drive.md`; `_sistema/drive/` plans. Base: 01 Documentos da Empresa · 02 Clientes · 03 Vendas e Marketing · 04 Brand · 05 Processos (SOPs) · 06 Financeiro e Impostos · 07 Referências · 08+ uncovered departments | `_sistema/log.md` |
| organizar-computador · organize-computer | new (pattern: organizar-drive) | folders and moves in the folder of her files she connects (top level only, never her system folder, apps, Library or photo libraries; her sim per plan; never deletes; duplicates to `z - duplicados`); `sobre-mim/computador.md`; `_sistema/computador/` plans; finding is read-only | `_sistema/log.md` |
| brand-kit-designer | new ("MCM Brand Kit Designer") | from scratch or from her own logo and colors (never redesigned); `entregas/marca/` (round pages, logos, brand page, PNG pack), `04. Brand` in her Drive (Logos/ + brand page, versioned names), `sobre-mim/marca.md`; all on her sim. Logos drawn as original SVG by Claude, PNGs rendered by her Claude; no Illustrator, no Design canvas | `_sistema/log.md` |
| novo-cliente · new-client | new (MCM Client Book; reference: Rica's /new-client + client-brain) | `departamentos/clientes/<slug>/ficha.md`, `departamentos/clientes/index.md`, the client's Drive folder in `02. Clientes/`; first client ever: offers to adopt a clients department she already made (renamed to `clientes`, histórico kept; clients listed in it become one sheet each on her sim), else the Clientes department via the novo-departamento flow; seeds from the conversation when created mid-chat, or from a file about the client found elsewhere in `departamentos/clientes/` (old file to `_revisao/` on her sim); a histórico she already has about the client (`contexto/*.md`) is linked as the client's histórico, never duplicated | `_sistema/log.md` |
| abrir-cliente · open-client | new (MCM Client Book; mirror of abrir-projeto) | nothing but the receipt; a client found outside the sheets is offered to /novo-cliente | `_sistema/log.md` |
| guardar-no-cliente · save-to-client | new (MCM Client Book) | the file into the client's Drive folder (local Drive folder copy → Drive connection → her one manual save), a line in the sheet's Arquivos or the right section; never a document number | `_sistema/log.md` (records which path worked and the size) |
| resumo-da-reuniao · save-meeting | new (client version of Rica's /meeting-recap, same rules: transcript only, timestamps, owner and date, próximo passo, receipt always) | a client's `ficha.md` (Preferências, O que está aberto, Histórico, Arquivos link), histórico via contexto, `departamentos/clientes/reacoes.md` (what clients say about her service; lines extend on repeats), a Zoom or pasted transcript into the client's Drive folder; first conversations: her stated outcome, /novo-cliente offered; on her sim. Source per `estado.md` → `reunioes:` (`meet`: Google Meet folder in her Drive; `zoom`: her cloud recordings through the Zoom connection, transcript only; pasted text always works). Never uses Gemini or Zoom AI notes, never moves a Meet transcript, never sends; with the assistente, her promises that belong to no sheet or brief are offered for `afazeres.md` (0.26.0) | `_sistema/log.md` |

**The split for every client of hers (MCM Client Book):** GoHighLevel = contact data, payments, campaigns · Google Drive = the files · Claude = the knowledge.

## Conventions (from Rica's skill-conventions.md, adapted)

1. Frontmatter description = triggers, in Portuguese, the way she talks.
2. `## Read these first`, on demand only. Never pre-load `sobre-mim/`.
3. Plan-then-approve for anything that creates, moves, shares or sends — quoted rules.
4. Receipt: one line per run in `_sistema/log.md` (shared, append-only): `YYYY-MM-DD | <skill> | <ação> | <detalhes>`.
   Index lines everywhere: `- [<título>](<arquivo>) · YYYY-MM-DD · <uma frase>`.
5. Shared memory: instead of `about-me/memory.md`, a milestone in the `contexto/` log of the topic touched.
6. Audit log: none (no audit in the client version).
7. Four safety blocks + headless behavior.
8. A row in this file.

Skill bodies are English (precise for Claude, maintainable for Rica). Descriptions, triggers and
everything said to the user are Brazilian Portuguese.

Skills never carry a client's themes, names, stories or examples. They read them from the client's own
files (`sobre-mim/`), so the same plugin serves every client.

## Not in v0.1.0 (historic; see The machines for what has shipped since)

Schedules · audit/level-up/tune-up/optimize · add-skill · Blotato · GHL connector · podcast
repurposer · mentoring recap · Google Docs for drafts (parked: drafts she edits by hand should
probably live in Drive).
