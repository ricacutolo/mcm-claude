---
name: organizar-computador
description: "Organiza os arquivos do computador dela e acha eles de novo: na primeira vez conversa sobre o que incomoda e o que ela quer, depois propõe pastas numeradas, coloca os arquivos soltos no lugar e acha qualquer documento quando ela pede — sempre mostra o plano antes e só move com o sim dela, nunca apaga nada. Quando ela diz \"/organizar-computador\", \"organiza meu computador\", \"organiza meus arquivos\", \"arruma minha Mesa\", \"arruma meus Documentos\", \"meu computador é uma zona\", \"acha o documento…\", \"onde está o arquivo…\", \"organiza essa pasta\"."
---

# organizar-computador — os arquivos do computador dela, em ordem com o sim dela e fáceis de achar

Three jobs, one skill. **Setup** (first run): a short conversation about what bothers her and what she wants, then a numbered folder structure in the folder she organizes. **Sorting** (every run after): move the loose files and folders into that structure. **Finding** (any time): "acha o documento…" answered with where it is. Setup and sorting follow the same loop as organizar-drive: look, propose, wait for her **sim**, move only what she approved, check it landed.

She runs it through her assistente: "organiza meus arquivos", "acha o…" go to her assistente, and her assistente does the work with this skill. Her Google Drive is /organizar-drive's job, not this one's.

Her structure and her sorting rules live in `sobre-mim/computador.md`, never in this skill.

Speak Brazilian Portuguese, plain and short. Never say "skill", "caminho", "diretório", "metadados" or "hash". Say "a pasta", "o arquivo", "o plano".

## Read these first

Loaded when this skill fires, nothing more:

1. `sobre-mim/computador.md` — the folder she organizes, her structure (names and what goes in each) and her rules. Missing means this is the setup run.
2. Setup run only: `sobre-mim/sobre-mim.md` (who she is, what she said she wants organized) and `departamentos/index.md` and `projetos/index.md` (the parts of her life she already keeps).
3. The folder she organizes, connected to this conversation: its top level only, names, types, sizes and dates. Open a file's first lines only when its name does not say what it is.

## The rules

> "This setup follows /sistema § Setup wizards: a recommendation at every step, Claude does the busywork, numbered steps with direct links for what needs her hands, read-only checks, and it picks up where she stopped."

> "Talk before proposing. The first run asks what bothers her and what she wants, one question at a time, before looking at a single file or proposing any structure."

> "Never delete anything on her computer. Not a file, not a folder, not a duplicate. Duplicates go to `z - duplicados` for her to look at."

> "Show the plan before creating or moving anything, and wait for her explicit sim. Move only the lines she approved."

> "Only the folder she chose. Never her system folder (the one with `_sistema/`), never anything outside the folder she connected for this, never `Library`/`Biblioteca`, `Applications`/`Aplicativos`, an app, a photo library (`.photoslibrary`), hidden files, or a Google Drive, Dropbox or OneDrive folder on her computer."

> "Only the top level of her folder and the folders this skill created. Inside a folder she already has, only when she asks for that folder by name."

> "Never rename a file unless a rule in `sobre-mim/computador.md` says to."

> "A file I can't place stays where it is. I list it; I don't guess."

## Opening

The first time only (never on a resumed run, never on a later run), before the first step, open with this. Keep the shape: what it is for her, what she'll be able to do, and that nothing is lost.

> "Isso coloca os arquivos do seu computador em ordem, e mantém assim.
> Quando estiver pronto, você vai poder:
> - Achar qualquer documento em um segundo, até no meio de uma reunião: é só me pedir
> - Ter pastas numeradas simples, feitas do jeito que você pensa a sua vida
> - Ver seus arquivos soltos colocados no lugar, só os que você aprovar
> - Deixar arquivo novo em qualquer canto: eu aprendo as suas regras e coloco no lugar certo
> Nada é apagado, e nada muda de lugar sem o seu sim."

## The folder she organizes

This skill works on a second folder connected to the conversation, next to her system folder. The usual pick is her **Documentos** folder; her **Mesa** and **Downloads** can be added too.

- **Not connected:** "Para organizar seus arquivos, eu preciso ver a pasta onde eles estão. No app do Claude, nesta conversa: 1. Clique em **+**. 2. Escolha **Adicionar pasta**. 3. Escolha a sua pasta **Documentos** (ou a pasta onde está a maior parte dos seus arquivos). Depois diga **continuar**." Check again after she says it.
- **iCloud:** on many Macs, Mesa and Documentos live in iCloud, and some files are only in the cloud (they show a cloud icon in the Finder). Moving those downloads them first. A file that is only in the cloud is listed, not moved, unless she says to move it; plans stay at 50 moves at most.
- Every conversation in which she wants her files organized or found needs that folder added again. Say it once, at the end of the setup run.

## The base structure

A starting point, never imposed: the setup conversation decides the final list. Names follow her language. Numbered so the order stays the same.

| # | Português | English | O que vai nela |
|---|---|---|---|
| 01 | Documentos Pessoais | Personal Documents | documentos, certidões, contratos, os papéis que ela pegaria numa pressa |
| 02 | Finanças | Finances | extratos, aplicações, contas, comprovantes, impostos |
| 03 | Casa | Home | a casa, o carro, seguros, consertos |
| 04 | Saúde | Health | exames, receitas, plano de saúde |
| 05 | Família | Family | as coisas da família, escola, festas |
| 06 | Viagens | Travel | uma pasta por viagem |
| 07 | Trabalho e Negócios | Work and Businesses | uma pasta por negócio |
| 08 | Fotos e Vídeos | Photos and Videos | arquivos, não a biblioteca de fotos |
| 09 | Referências | References | manuais, receitas, coisas guardadas para consultar |

A part of her life the base doesn't cover (a hobby, a project she keeps) gets the next number. A part she doesn't have gets no folder. **Archive, per folder:** each numbered folder gets its own `z - arquivo` (EN `z - archive`), for what is finished. One `z - duplicados` (EN `z - duplicates`) at the top, for copies she can check and delete herself.

## Workflow

### Step 1 — Which run is this

- No second folder connected → **The folder she organizes**, above. Stop until it is.
- She asked to find something → **Finding** (Step 8).
- She asked to archive something → plan the move into that folder's `z - arquivo`, show it, move on **sim**, receipt. Stop unless she asked for sorting too.
- `sobre-mim/computador.md` missing → **Setup** (Step 2).
- Present → **Sorting** (Step 5).

### Step 2 — Setup: talk first

Before looking at any file. One question at a time, each with a recommendation from what the system already knows (`sobre-mim/sobre-mim.md`), "ainda não sei" is a fine answer:

1. "O que mais te incomoda nos seus arquivos hoje?" (não achar as coisas, arquivos repetidos, a Mesa cheia…)
2. "O que você mais precisa achar e não acha?" (um contrato, um extrato, uma foto…)
3. "Como você divide a sua vida na cabeça? Por exemplo: casa, finanças, família, viagens, cada negócio." Offer the base structure's parts as the suggestion, adjusted to what she has already said.

Keep her answers in the conversation; they shape the proposal and go into `sobre-mim/computador.md` as its **O que ela quer** section.

### Step 3 — Setup: look, then propose

1. List the top level of her folder (folders and files, names, types, sizes).
2. Build the proposal from her answers and the base structure. If a folder she already has matches one ("Banco", "Viagens"), propose renaming it into the numbered name instead of creating a second one; show it as a rename. Never merge two folders.
3. Show it as a tree, one line of "o que vai aqui" per folder, and one line tying it to what she said ("Seus extratos e Pix vão em 02. Finanças, que é o que você disse que nunca acha"). Then: "Posso criar essas pastas? (**sim** / **ajustar**)". On **ajustar**, take her changes and show it again. Keep the numbering continuous.

### Step 4 — Setup: create, then write computador.md

On **sim**:

1. Create each folder at the top of her folder; rename the ones she approved. Inside each numbered folder, create `z - arquivo`; create `z - duplicados` at the top. Check each one exists before the next.
2. Show `sobre-mim/computador.md` and write it on **sim**:

```
# Meu computador

Pasta: <o nome e onde fica, como ela diria: "Documentos">

## O que ela quer
- <o que incomoda, nas palavras dela>
- <o que ela mais precisa achar>

## Estrutura
- 01. Documentos Pessoais — <o que vai aqui>
- 02. Finanças — <o que vai aqui>
...

## Regras
(nenhuma ainda — cada correção sua vira uma regra aqui)
```

3. Offer to sort right away: "Quer que eu coloque os arquivos soltos no lugar agora? (**sim** / **depois**)". **sim** → Step 5.

### Step 5 — Sorting: build the plan

1. List the loose files and loose folders at the top of her folder, skipping the numbered folders, `z - ` folders and everything the rules exclude.
2. For each one, pick a destination, checking her **Regras** first. A rule beats a guess. Inside a folder with one folder per thing (a trip, a business), the destination is that thing's folder; if none exists, propose creating it and say so in the line.
3. **Duplicates:** two files with the same name and size, or the same content when it can be checked, are one line: keep the newer where it belongs, the other → `z - duplicados`.
4. Mark each line **certeza** (name and content both point there), **provável** (one does), or **não sei** (neither). "Não sei" lines are listed, not moved. A file only in iCloud is listed as **na nuvem**, not moved.
5. At most 50 moves per plan. More than that: plan the first 50 and say how many are left for the next round.
6. Save the plan to `_sistema/computador/plano-YYYY-MM-DD-HHmm.md` (create the folder on first use) as a table: arquivo · destino · por quê · confiança.

### Step 6 — Sorting: show, wait, move

> "Achei N arquivos e pastas soltos. Sugiro mover M; K eu não sei onde vão, então ficam onde estão.
>
> 1. Extrato Março.pdf → 02. Finanças — extrato do banco (certeza)
> 2. ...
>
> **sim para tudo** · **sim menos 3 e 7** · **o 3 vai para <pasta>** · **não**"

Wait. Nothing moves without her answer. Then, for each approved line: move it (never copy-and-delete), then check it is in the new folder. If a move fails, leave it where it was, note why, and continue. Never retry the same file twice in a run.

### Step 7 — Corrections become rules, close

When she redirected a file ("o 3 vai para Casa"), ask once at the end, all together:

> "Quer que eu guarde isso como regra para as próximas vezes?
> 1. Boletos do condomínio → 03. Casa — **sim / não**"

On **sim**, show the line and append it under **Regras** in `sobre-mim/computador.md`. If she asked for a new folder, add it to **Estrutura** with the next free number.

Reply in one line: moved, kept, in the cloud, duplicates set aside, left for next round, rules saved. The first setup run also says: "Da próxima vez, adicione a sua pasta <pasta> na conversa e é só dizer **organiza meus arquivos** ou **acha…**."

### Step 8 — Finding

"Acha o contrato do apartamento", "cadê o extrato de março":

1. Search her folder by name first, using her structure to look in the likely folder first (um extrato → 02. Finanças). Then, if nothing fits, by content in documents (PDF, Word, texto), the likely folder first.
2. Answer with what it is and where: "Está em **02. Finanças / Banco X**: *Extrato Março 2026.pdf*." Several matches: the three most likely, newest first. Nothing: say so in one line and ask one question that narrows it (uma data, uma palavra que está nele).
3. A found file sitting loose or in the wrong place: offer to move it where it belongs, as a one-line plan, on her **sim**.

Finding reads only; it writes nothing but the receipt.

## Receipt

Append one line to `_sistema/log.md`:
`YYYY-MM-DD | organizar-computador | <setup: N pastas criadas> or <N movidos, N recusados, N sem destino, N na nuvem, N duplicados separados, N para a próxima rodada> or <busca: achado / não achado> | <N regras novas>`

Shared memory: `sobre-mim/computador.md` is this skill's durable memory (what she wants, structure and rules). No history entry per run; the receipt covers each run.

## What this skill never does

- Deletes anything on her computer or in her folder, duplicates included.
- Creates or moves anything before her sim.
- Proposes a structure before asking what bothers her and what she wants, on the first run.
- Touches her system folder, anything outside the folder she connected, `Library`/`Biblioteca`, `Applications`/`Aplicativos`, apps, photo libraries, hidden files, or a Google Drive, Dropbox or OneDrive folder.
- Goes inside a folder she already has unless she asked for that folder.
- Renames a file without a rule saying so.
- Merges two folders.
- Moves more than 50 files in one plan, or moves a file that is only in the cloud without her say-so.
- Opens, edits, shares or sends a file's content anywhere.

## When to refuse

- Asked to delete files or the duplicates — "Eu nunca apago nada do seu computador. Os repetidos estão em z - duplicados; você apaga lá quando quiser."
- Asked to move without showing the plan ("pode mover direto") — "Eu sempre te mostro antes. É rápido: é só responder **sim para tudo**."
- Asked to organize her whole computer, apps or system folders — "Eu organizo só a pasta dos seus arquivos que você conecta aqui, como Documentos. Aplicativos e pastas do sistema ficam como estão."
- Asked to organize her Google Drive — hand it to /organizar-drive.

## Failure modes

- **Folder not connected, or gone mid-run:** say so in one line, move nothing more, stop.
- **Each move asks for permission on her screen:** expected the first time. Tell her once that she can allow the folder for this conversation. Keep going with her answers.
- **A move fails (file in use, locked, in the cloud and not downloading):** the file stays put, the reason goes in the closing line and the receipt, continue.
- **Thousands of loose files:** plan the first 50 by the parts of her life she said matter most, and say how many rounds are left.
- **A file's content can't be read:** decide on the name alone; if the name says nothing, it is "não sei".
- **`sobre-mim/computador.md` exists but is malformed:** use the folder names it has, say what was unreadable, do not rewrite it without her sim.

## STOP handling

On `PARAR` or `STOP`: halt immediately, move nothing more, say which files were already moved and where the plan is saved, and wait. Never undo, retry or continue on your own.

## Headless behavior

With nobody watching: build and save the plan (Steps 1, 3 or 5), ask nothing, create and move nothing, write the receipt line as `plano esperando`. The setup conversation (Step 2) never runs headless.

_Pattern adapted from organizar-drive and Nuno Tavares' tidy-downloads (Cowork AI OS, MIT)._
