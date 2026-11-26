# Série 10 — Entreviste-me (24/11/2026)

> **HISTÓRICO — cópia pública limpa.** Fonte: `versao_3_0_0/docs/exuvia-v4/hbn/entrevistas/serie-010.md`, documento completo. O histórico anterior é privado e arquivado; o registro bruto citado abaixo não está publicado. Esta cópia recebeu nota, rodapé e limpeza editorial. As respostas mantêm o sentido das escolhas; valores privados foram substituídos por `[retirado]`. O estado vigente está na [decisão 0012](../decisoes/0012-serie-10-lancamento-da-v4.md).

> Limpeza específica: e-mails, nomes civis no campo de identidade, nomes de máquinas, máquinas virtuais, contas e projetos de cliente retirados. Impressão digital do original: [PROVENIENCIA.tsv](../PROVENIENCIA.tsv).

Perguntas com cinco alternativas (A recomendada, B–D viáveis, E livre). Respostas exatas do titular; originais em `originais/serie-010-original.json`.

## Bloco 1

**Série 10, pergunta 1 — O site da V4 sai no design 5 (tonalidade do Credenciamento, linhas curvas) com a marca aprovada (kit v1.3: logo vitruviano, favicon, imagem de compartilhamento e frases)?**
- A Design 5 + kit v1.3 (Recomendado): Aplico o logo, o favicon, a imagem de compartilhamento e as frases no site do design 5, com revisão das duas famílias depois. Motivo: é o que você aprovou em cada passo.
- B Design 4 + kit v1.3: Site mais claro e calmo (estilo [retirado]) com a marca aprovada.
- C Design 5 com a ilustração no topo: Igual a A, mas a primeira tela do site usa a faixa grande com a ilustração homem-IA no lugar dos anéis.
- D Ver antes de decidir: Aplico A e C numa prévia local para você escolher vendo.
- E: livre

**Série 10, pergunta 2 — Quando publicar a V4, já que o dia 23 passou?**
- A Ao aprovar cada ato (Recomendado): Assim que você aprovar cada ato público, valendo a mesma exceção da decisão 0011. Motivo: o lançamento importa; a data é só o registro.
- B Quarta, 25/11: Volta à regra da quarta-feira.
- C Repositório agora, site na quarta: Repositório e release quando prontos; site e LinkedIn na quarta.
- D Depois de nova revisão: Só depois de mais uma rodada de revisão com tudo montado.
- E: livre

**Série 10, pergunta 3 — Com uma conta só no GitHub, por onde as mudanças entram no main? (Hoje: revisão sua obrigatória + nenhum ramo = nada entra sem desligar a proteção.)**
- A Ramos quarta/* (Recomendado): Ramos com prefixo fixo, mesclados só por PR com o Shield do main exigido e zero aprovações; a sua assinatura faz o papel da revisão. Motivo: o Shield do PR roda com o código do main.
- B Só envio direto ao main: Você envia direto; a conferência no envio só detecta, não impede.
- C Segunda conta revisora: Uma segunda conta ou organização só para aprovar PRs.
- D Desligar a cada mudança: Manter as regras e desligar a proteção a cada mudança, com registro.
- E: livre

**Série 10, pergunta 4 — A licença sai como AGPL 'só versão 3' ou 'versão 3 ou posterior'?**
- A Só versão 3 (Recomendado): AGPL-3.0-only, como está e como diz o seu aviso de 06fd36c. Motivo: dá para abrir depois; não dá para desfazer um 'ou posterior' publicado.
- B Versão 3 ou posterior: AGPL-3.0-or-later em tudo.
- C Misto: Only no código; or-later nos textos e no site.
- D Only agora, revisar na Quarta: Only agora, com nota para reavaliar na primeira Quarta.
- E: livre

**Respostas (texto original com valores privados retirados):** Your questions have been answered: "Série 10, pergunta 1 — O site da V4 sai no design 5 (tonalidade do Credenciamento, linhas curvas) com a marca aprovada (kit v1.3: logo vitruviano, favicon, imagem de compartilhamento e frases)?"="A Design 5 + kit v1.3 (Recomendado)", "Série 10, pergunta 2 — Quando publicar a V4, já que o dia 23 passou?"="A Ao aprovar cada ato (Recomendado)", "Série 10, pergunta 3 — Com uma conta só no GitHub, por onde as mudanças entram no main? (Hoje: revisão sua obrigatória + nenhum ramo = nada entra sem desligar a proteção.)"="A Ramos quarta/* (Recomendado)", "Série 10, pergunta 4 — A licença sai como AGPL 'só versão 3' ou 'versão 3 ou posterior'?"="A Só versão 3 (Recomendado)". You can now continue with these answers in mind.

## Bloco 2

**Série 10, pergunta 5 — Como o guard barra nomes de máquina e de conta sem publicá-los no código? (O código já foi corrigido para não trazer nomes; falta escolher a forma.)**
- A Impressões + lista local (Recomendado): Impressões sha256 assinadas por você no repositório + uma lista legível só na sua máquina. Motivo: o CI confere sem segredo; quem já adivinhou um nome pode confirmá-lo pelo hash, e o termo sensível demais vai só para a lista local.
- B Só a lista local: Nada sobre os nomes no repositório; o CI confere só padrões genéricos (caminhos pessoais, e-mail etc.).
- C Chave secreta no GitHub: Exige exceção à regra 'sem segredos em PR de fork'.
- D Só impressões: Sem lista local; mais simples, perde a busca de nome dentro de palavra maior.
- E: livre

**Série 10, pergunta 6 — Quais nomes entram na lista barrada?**
- A Todas as máquinas e contas (Recomendado): Todas as máquinas, todas as máquinas virtuais, o usuário local e a conta pessoal. Motivo: o padrão antigo cobria só uma máquina.
- B Só os que estavam no código: Os quatro ou cinco nomes que apareciam no guard antigo.
- C Os de A, conta só local: Os de A, mas a conta pessoal só na lista local (sem impressão pública).
- D Os de A, todos só locais: Nenhuma impressão pública.
- E: livre

**Série 10, pergunta 7 — Algum nome de projeto de cliente pode aparecer no índice público do legado? (nomes de projetos [retirado])**
- A Nenhum, todos retidos (Recomendado): Só o Credenciamento é citado (série 9, resposta 14). Motivo: o histórico vai ficar privado.
- B Liberar os seus já públicos: Por exemplo projetos [retirado]; o resto retido.
- C Nomes de pasta sim, títulos não: Libera os nomes de pasta e retém os títulos de arquivo.
- D Reter e barrar no guard: Reter todos e acrescentar os nomes à lista barrada.
- E: livre

**Série 10, pergunta 8 — 'Já faça com que a primeira árvore RUST seja a árvore estável do sistema' quis dizer o quê?**
- A Rust em estável, EM CONSTRUÇÃO (Recomendado): O código Rust mora em 06-arvores/estavel/ desde já, marcado EM CONSTRUÇÃO, e só vira ESTÁVEL com testes, duas famílias e o seu aprovado. Motivo: é o que foi construído (71 testes, ok das duas famílias).
- B Nasce em desenvolvimento: Como na série 2, resposta 8: entra na Estável só depois da prova.
- C Em estável, sem chamar de árvore: Fica em estável, mas o site não o chama de árvore até o primeiro ESTÁVEL.
- D Instalador em estável, núcleo em desenvolvimento: Separa o instalador (estável) do núcleo do Entreviste-me (desenvolvimento).
- E: livre

**Respostas (texto original com valores privados retirados):** Your questions have been answered: "Série 10, pergunta 5 — Como o guard barra nomes de máquina e de conta sem publicá-los no código? (O código já foi corrigido para não trazer nomes; falta escolher a forma.)"="A Impressões + lista local (Recomendado)", "Série 10, pergunta 6 — Quais nomes entram na lista barrada?"="A Todas as máquinas e contas (Recomendado)", "Série 10, pergunta 7 — Algum nome de projeto de cliente pode aparecer no índice público do legado? (nomes de projetos [retirado])"="A Nenhum, todos retidos (Recomendado)", "Série 10, pergunta 8 — 'Já faça com que a primeira árvore RUST seja a árvore estável do sistema' quis dizer o quê?"="A Rust em estável, EM CONSTRUÇÃO (Recomendado)". You can now continue with these answers in mind.

## Bloco 3

**Série 10, pergunta 9 — Por onde as pessoas de fora vão mandar propostas na V4?**
- A Issues com modelo (Recomendado): Issues abertas no repositório com um modelo de 'proposta'. Motivo: o caminho mais simples para um leigo, sem ramo, e deixa rastro público revisável.
- B PR por fork: Pull request a partir de cópia própria, com revisão e assinatura suas antes de entrar.
- C Discussions + issues: GitHub Discussions para ideias; issues só para defeitos.
- D Só o link, por enquanto: Link para o repositório e 'apresente ao titular', sem canal aberto.
- E: livre

**Série 10, pergunta 10 — Quais binários do instalador saem no lançamento? (Prontos: Mac Apple Silicon e Linux ARM; Windows ARM falhou por falta do compilador clang; Linux x86 e Mac Intel podem sair pelo GitHub.)**
- A Mac + Linux ARM + .zip (Recomendado): Lança com os dois binários prontos e o .zip (que serve a qualquer sistema sem instalador); os demais na primeira Quarta. Motivo: nada mais a baixar ou instalar.
- B Mais Linux x86 pelo GitHub: Além de A, gera Linux x86 e Mac Intel pelo release.yml no GitHub, no lançamento.
- C Autorizar clang no Windows: Instalar o compilador clang (download oficial) só na minha pasta temporária da máquina Windows, para ter Windows ARM já.
- D Só o .zip: Sem binários até todos ficarem prontos.
- E: livre

**Série 10, pergunta 11 — Como o nome se escreve?**
- A useHbn no logo, useHBN no texto (Recomendado): O logo aprovado usa 'useHbn'; os documentos e o protocolo seguem 'useHBN' (Human Brain Net). Motivo: preserva o que existe e o que você aprovou.
- B useHbn em tudo: Troca 'useHBN' por 'useHbn' nos textos da V4.
- C useHBN em tudo: Refaz o logo com 'useHBN'.
- D usehbn em minúsculas no texto: Texto e comando em minúsculas ('usehbn'), logo 'useHbn'.
- E: livre

**Respostas (texto original com valores privados retirados):** Your questions have been answered: "Série 10, pergunta 9 — Por onde as pessoas de fora vão mandar propostas na V4?"="A Issues com modelo (Recomendado)", "Série 10, pergunta 10 — Quais binários do instalador saem no lançamento? (Prontos: Mac Apple Silicon e Linux ARM; Windows ARM falhou por falta do compilador clang; Linux x86 e Mac Intel podem sair pelo GitHub.)"="A Mac + Linux ARM + .zip (Recomendado)", "Série 10, pergunta 11 — Como o nome se escreve?"="A useHbn no logo, useHBN no texto (Recomendado)". You can now continue with these answers in mind.

## Complemento da pergunta 6 (lista barrada)

A pergunta listava os nomes; a lista legível fica só na máquina do titular. **Resposta (texto original com valores privados retirados):** Your questions have been answered: "Série 10, complemento da pergunta 6 — A lista barrada fica assim? (identificadores [retirado])"="A Assim mesmo (Recomendado)". You can now continue with these answers in mind.

## Pergunta 12 — autor dos registros públicos (depois da revisão final 1, achado A1)

**Qual nome e e-mail vão gravados como autor nos registros públicos do repositório novo? (Fica para sempre no histórico; o desenho proíbe reescrevê-lo.)**
- A Nome + e-mail noreply (Recomendado): Nome '[retirado]' (já público como autor no NOTICE) + o e-mail anônimo do GitHub [retirado]). Motivo: o e-mail pessoal nunca entra; o GitHub liga os registros à conta.
- B Conta pública + noreply: Nome = a conta pública do GitHub, e-mail noreply. Não aparece o nome civil nos registros.
- C Nome + e-mail pessoal: Grava o seu e-mail pessoal no histórico público, para sempre.
- D E-mail do projeto: Um e-mail novo do projeto (ex.: [retirado]) — exige criar o e-mail antes.
- E: livre

**Resposta (texto original com valores privados retirados):** The user answered: "Qual nome e e-mail vão gravados como autor nos registros públicos do repositório novo? (Fica para sempre no histórico; o desenho proíbe reescrevê-lo.)"="[retirado].  Nome [retirado]". Read the answers carefully — they may request clarification, changes, or that you not proceed — and follow what they actually say.


---
*AGPLv3 a partir da v4; o histórico mantém a licença de sua publicação.*
