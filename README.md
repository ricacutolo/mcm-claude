# MCM para o Claude

> **English:** this repository holds two plugins. **MCM OS** is the English edition: in the Claude desktop app, open **Settings → Plugins → Add marketplace → Add from a repository**, paste `ricacutolo/mcm-claude`, then turn on **MCM OS** and **Sync automatically**. Instructions in English: [plugins/mcm-os/README.md](plugins/mcm-os/README.md). The Portuguese edition, **MCM**, is described below.

O sistema de trabalho da MyClientMachine dentro do Claude: o Claude passa a saber quem você é, como é o seu negócio e como você escreve, organiza o trabalho em departamentos (o que é contínuo) e projetos (o que tem fim), e guarda o histórico de cada assunto para qualquer conversa continuar de onde a outra parou.

## Como instalar (uma vez só)

1. Use o app do Claude no computador, em um plano pago.
2. Crie uma pasta para o sistema na sua pasta pessoal (no Finder: **Shift + Command + H**, depois **Shift + Command + N**), por exemplo `Claude`. Evite Documentos e Mesa se eles estiverem no iCloud.
3. No Claude, abra **Configurações → Plugins → Adicionar marketplace → Adicionar de um repositório** e cole: `ricacutolo/mcm-claude`
4. Ative o plugin **MCM** e ligue **Sincronizar automaticamente**, para receber as atualizações sozinha.
5. Se o Rica preparou seus arquivos, eles chegam no seu Drive (pasta **MCM - Deliverables**) e a instalação traz para a sua pasta com o seu sim. Se ele te mandou uma pasta `_semente` por outro caminho, coloque ela dentro da pasta do sistema.
6. Abra uma conversa nova, adicione a pasta que você criou e diga: **começar a instalação**.

A instalação começa com uma pergunta: é para a sua vida, para o seu negócio, ou para os dois? Depois vai em etapas curtas. Dá para parar a qualquer momento e voltar dizendo **continuar a instalação**.

## No dia a dia

Converse com a pasta conectada. Alguns jeitos de começar:

- **abre o Conteúdo** — entra no departamento e diz onde parou e o próximo passo
- **o que eu posto agora** · **configura o meu conteúdo** — a máquina de conteúdo: estratégia, plano de 4 semanas, posts que o Claude desenha nas suas cores e fontes (ou no Canva, se você preferir), reels (beta), newsletter e podcast, agendados no MCM com o seu sim
- **escreve na minha voz…** — e-mails, mensagens, textos
- **bom dia** · **como está meu dia** — o resumo da manhã, da sua assistente: agenda, quem está esperando você, o próximo passo de cada parte do seu negócio
- **configura minha assistente** — a sua assistente, dentro do departamento CEO: a sua lista de afazeres, o que vem agora, a arrumação da semana, e um e-mail próprio pra você mandar coisas pra ela de qualquer lugar
- **coloca na minha lista** · **e agora?** · **feito** — a sua lista de afazeres, cuidada pela assistente
- **novo projeto** · **novo departamento**
- **novo cliente** · **abre a família…** · **o que eu sei sobre…** — uma ficha para cada cliente seu, com o histórico e uma pasta no Drive
- **guarda no cliente…** — manda um arquivo no chat e ele vai para a pasta do cliente no Drive, e a ficha anota o que importa
- **guarda a reunião com…** — lê a transcrição da reunião no Google Meet ou no Zoom, ou uma que você colar, e guarda decisões, combinados e preferências na ficha do cliente, e o que os clientes acham do seu serviço numa página só, com o seu sim
- **essa conversa é sobre…** — guarda a conversa inteira no assunto, projeto ou cliente certo
- **guarda isso** — a assistente guarda no lugar certo: o assunto em que vocês estão, a sua lista de afazeres ou a sua mesa
- **faz minha marca** — cria seu logo do zero com você, ou parte do que você já tem, e entrega o kit completo: versões do logo, cores, fontes e arquivos prontos
- **organiza meu Drive** — cria as pastas do negócio no seu Google Drive e coloca os arquivos soltos no lugar, sempre com o seu sim
- **organiza meu computador** · **acha o documento…** — pastas numeradas simples para os arquivos do seu computador, arquivos soltos no lugar com o seu sim, e qualquer documento achado quando você pede; nada é apagado
- **atualizar** — busca as novidades que o Rica deixou no documento compartilhado e te mostra para aprovar
- **manda isso pro Rica** — escreve o recado com tudo que ele precisa saber, te mostra e, com o seu sim, deixa na pasta que vocês dividem, junto com os arquivos

Sem a pasta conectada, o Claude funciona normal, sem o sistema.

## Segurança

O sistema nunca envia, publica ou apaga nada sozinho. Tudo vira rascunho para você aprovar, e o que seria apagado vai para `_revisao/`.

## Créditos

Criado por Ricardo Cutolo (MyClientMachine). Partes adaptadas do Cowork AI OS e do cowork-social de Nuno Tavares, sob licença MIT.
