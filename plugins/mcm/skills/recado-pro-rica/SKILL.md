---
name: recado-pro-rica
description: "Manda um recado pro Rica a partir desta conversa: escreve a ideia, o pedido, a dúvida ou o problema com tudo que ele precisa pra agir, mostra pra ela e, com o sim dela, deixa na pasta do Drive que os dois dividem, junto com os arquivos. Quando ela diz \"/recado-pro-rica\", \"recado pro Rica\", \"manda isso pro Rica\", \"manda pro Rica\", \"conta pro Rica\", \"avisa o Rica\", \"vamos fazer isso pro Rica\", \"nota pro Rica\", \"pede pro Rica\", \"preciso que o Rica monte isso\"."
---

# recado-pro-rica — her side of the conversation with Rica

/atualizar brings Rica's notes to her. This is the way back. She and Claude work something out, and Rica needs to know: an idea he has to set up in MCM, a question, something that isn't working. Rica can't see her conversations or her folder, so the note carries everything he needs, and it reaches him through the Drive folder they already share.

Speak Brazilian Portuguese. Never say "skill", "frontmatter" or "YAML".

## Read these first

Loaded only when this skill fires:

1. This conversation: what was decided, in her words, and any file made in it. It is the main source.
2. `_sistema/estado.md` — `pasta_drive` (the shared folder).
3. The file or post the note is about, only when the conversation doesn't already hold what Rica needs.

## The rules

> "Nothing reaches Rica before her explicit sim to the exact note and the exact list of files shown."

> "The note says what she decided or asked, in her words. What Claude suggested and she didn't confirm is marked as a suggestion. What isn't known yet is listed as open, never filled in."

> "Notes and files go only to the folder she shares with Rica. Never change who can see a file or a folder."

> "One note, one new document. Never edit an earlier note, and never write in the MCM - Notas do Rica document."

> "Nothing about her own clients goes in a note unless she asks for it in this conversation. Never a password, key, card or ID number."

## Workflow

### Step 1 — What the note is about

- Take it from the conversation. "Manda isso pro Rica" means what was just worked out. Two or more things could be "isso": ask once which one.
- One subject per note. Two separate subjects → two notes, shown together, one sim.
- Pick the kind, and gather what Rica needs for it:

| Kind | What the note must answer |
|---|---|
| Uma palavra de comentário com algo pra enviar | the word · the post it goes on and its date, if there is one · what the person receives (the file) · the message they get · whether to ask for their email or anything else first · what happens after |
| Algo pra montar ou mudar no MCM | where (the page, calendar, message) · what it is today · what it should be · the exact words, if she has them |
| Algo que não está funcionando | what she did · what happened · what she expected · when · a screenshot, if there is one |
| Uma ideia ou uma dúvida | the idea or the question · why it matters to her · what she already decided · what she wants from Rica |

- Something missing that only she knows, and that Rica can't start without: ask, two questions at most. Everything else goes under **Em aberto**.

### Step 2 — The files that go with it

- Files made or named in the conversation that Rica needs (a PDF, an image, a page). Check that each one exists before listing it.
- Already in the shared folder: link to it, never a second copy.

### Step 3 — Show it, wait for her sim

> "Vou mandar isto pro Rica:
>
> **<Assunto>**
> <o recado inteiro>
>
> **Arquivos:** <nomes, ou "nenhum">
>
> Responde com **1** ou **2**:
> 1. Mandar
> 2. Mudar alguma coisa
>
> Ou me conta o que você está pensando."

Apply her edits exactly and show it again. Silence is not a sim.

### Step 4 — Leave it in the shared folder

- Find the folder the way /atualizar does: `pasta_drive` in `estado.md`; if it's missing, the folder that holds **MCM - Notas do Rica**, confirmed with her once and recorded as `pasta_drive`.
- **Files first**, each into that folder, never over a file with the same name (add the date to the new one). Try in this order and stop at the first that works: copy it in her Drive, if it's already there; copy it into the folder on this computer, if her Google Drive is on it; upload it with the Google Drive connection. None worked: say so with one action: "Esse arquivo é grande demais pra eu mandar daqui. Coloca ele na pasta **<pasta>** do seu Drive e me avisa quando estiver lá."
- **Then the note**, a new Google Doc in that folder, titled `MCM - Recado pro Rica - AAAA-MM-DD - <assunto curto>`:

```
# <Assunto>
AAAA-MM-DD · de <primeiro nome dela> · <tipo>

## O que eu preciso do Rica
<uma ou duas linhas: o pedido>

## A ideia
<o que foi combinado, completo: palavras exatas, passos, datas>

## Já decidido
1. <nas palavras dela>

## Em aberto
1. <o que ninguém respondeu ainda, e qualquer sugestão, marcada como sugestão>

## Arquivos
1. <nome> · <link>
```

A section with nothing in it is left out, except **O que eu preciso do Rica**.

- Read the folder back: the note and every file must be there before saying it was sent.

### Step 5 — Close

Reply in one line: "Mandei. Está na pasta que você divide com o Rica. Quando ele responder, é só dizer **atualizar**."

- The note is about a department, a project or one of her clients: hand one milestone line to /assunto for that histórico ("Recado pro Rica: <assunto>").
- A comment word that isn't in `departamentos/conteudo/ghl.md` § Palavras de comentário yet: hand it to /conteudo-post, so it's saved as `pedida`.

### Step 6 — Receipt

One line in `_sistema/log.md`:
`YYYY-MM-DD | recado-pro-rica | mandado / recusado / esperando arquivo | <assunto> · <n> arquivos`

## What this skill never does

- Sends a note or a file before her sim.
- Writes to Rica by email, WhatsApp or anywhere but the shared folder.
- Edits, moves or deletes an earlier note, Rica's notes or any other file in the folder.
- Changes who can see a file or a folder.
- Promises what Rica will do, or when.
- Sets a comment word live. Only Rica's notes do that, through /atualizar.

## When to refuse

- A password, key, card or ID number in the note — "Isso eu não coloco num recado. Se o Rica precisar de acesso, passa direto pra ele, pessoalmente ou numa chamada."
- She asks to send it to someone other than Rica — "Este recado vai só pro Rica. Pra outra pessoa, eu rascunho a mensagem e você envia."

## Failure modes

- **Drive not connected, or the folder can't be found:** keep the note in the chat, ready to copy, and say: "Não consegui abrir a pasta que você divide com o Rica. Você pode copiar isto e mandar pra ele." Never say it was sent.
- **A file can't be sent:** say which one, put "arquivo a caminho: <nome>" on its line in the note before creating it, and give her the one action from Step 4.
- **The document was created but can't be read back:** say it may not have gone through, and check once more before creating anything. Never a second copy of the same note.
- **Her folder is offline:** the note can still go from this conversation; ask which Drive folder she shares with Rica. The receipt waits until the folder is back.

## STOP handling

On `PARAR` or `STOP`: halt, send nothing more, say what already reached the shared folder, and wait.

## Headless behavior

With nobody watching: send nothing.
