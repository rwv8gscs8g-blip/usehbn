---
titulo: Módulo Marcadores — rascunho 7 (página lapidada)
tipo: especificacao-de-modulo
versao: rascunho 7
status: aguardando revisão do ciclo 014
data: 2026-11-23
autor: gpt-6-astra (família OpenAI), construtora
autores_anteriores: GPT-6 (família OpenAI), rascunhos 2 a 6; claude-opus-5-5 (família Anthropic), rascunho 1
original_intacto: origem/credenciamento-fcdcb5a/usehbn/modules/MARCADORES.md (09/05/2026; sha256 1281f16d2cfbdb00db5dcbeab09971e81c32426e2be55dcf54bb0b78dc2cb6a2)
fontes:
  - hbn/entrevistas/serie-005.md e hbn/entrevistas/originais/serie-005-original.json
  - hbn/decisoes/0001-respostas-e-falas-do-titular-20261122.md (fala "Esses marcadores não podem ser só cerimônia.  Devem representar segurança real"; série 1, resposta 9)
  - hbn/decisoes/0004-funcionamento-isolado-e-ias-locais.md
  - hbn/decisoes/0006-aprovado-do-titular-entreviste-me-e-marcadores.md
  - hbn/entregas/aprovado-ciclo-006/ (Entreviste-me e especificação de segurança aprovados)
  - hbn/revisoes/ciclo-007/openai-codex.md (B1, B2, B3, B4) e google-gemini.md (seções 2.1 e 3.1)
  - hbn/revisoes/ciclo-008/CONSOLIDACAO-PROPOSTA.md (B008-1 e baixos herdados do ciclo 007)
  - hbn/revisoes/ciclo-008/google-gemini.md (G3.3: modo isolado e integração com IAs locais ainda inexistentes)
  - hbn/revisoes/ciclo-009/CONSOLIDACAO-PROPOSTA.md (G9-1/A009-7, G9-5, A009-4, A009-8, A009-10, A009-11 e A009-23)
  - hbn/revisoes/ciclo-010/CONSOLIDACAO-PROPOSTA.md (G10-2/A010-2 e A010-7)
  - hbn/revisoes/ciclo-011/CONSOLIDACAO-PROPOSTA.md (G11-1, G11-2, A011-1, A011-4 e A011-6)
  - hbn/entrevistas/originais/serie-007-original.json (perguntas 1 e 7)
  - hbn/revisoes/ciclo-012/CONSOLIDACAO-PROPOSTA.md (G12-1, A012-2 e A012-3)
  - hbn/revisoes/ciclo-013/CONSOLIDACAO-PROPOSTA.md e pareceres Google/Anthropic (G13-2 e A013-3)
---

# Marcadores — o vocabulário de sinais do useHBN

**Forma de uso (série 2, resposta 2):** o texto original de 09/05 fica intacto, como fonte. Esta página diz como os marcadores funcionam na v4. Onde ela muda o original, diz o quê e por quê.

## 1. O que é

> "Marcadores e o modulo do useHBN que **define o vocabulario semantico compartilhado entre IAs e operador**." (original, `MARCADORES.md`, linhas 13 a 14; a quebra de linha do original foi juntada, o resto é literal; correção de referência: G9-5 do ciclo 009)

Um marcador é um sinal curto que diz a qualquer pessoa ou IA em que situação um trabalho está. Exemplo fora da programação: num trabalho de aluno, `🟡 HBN NEEDS HUMAN DECISION` quer dizer "o aluno precisa escolher o tema antes de seguir".

O titular pediu os marcadores de volta (série 1, resposta 9) "para que a pessoa percebesse que existia inteligência em validação. Não só ritual". E fixou a regra (22/11): **"Esses marcadores não podem ser só cerimônia.  Devem representar segurança real"** (decisão 0001, fala adicional; literalidade corrigida por A009-4 do ciclo 009).

## 2. As regras

1. **Marcador é prova.** Só a ferramenta de verificação emite um marcador, depois de conferir a condição dele no disco (Entreviste-me aprovado, seção 3.1; especificação de segurança, requisito E). Sem a ferramenta, os marcadores permitidos levam "(não verificado — só nesta conversa)" quando o registro fica só no chat; em disco, levam "(não verificado — sem a ferramenta hbn)". Os nove sem condição continuam proibidos pela regra 4. Nunca 🤝, 🟢 nem 🔵 sem a ferramenta; ✅ significa apenas HBN ACTIVE, e o antigo ✅ de aprovação da V1 continua substituído por 🤝. (Entreviste-me aprovado, seção 3.1, item 5; série 5, resposta 2; B008-1, que retoma B3, e G-baixo 2 do ciclo 007; A009-23 do ciclo 009; original, "Familia visual da auditoria cruzada".)
2. **Forma fixa** (original, regra "Label completo"; série 5, resposta 3): emoji + "HBN" + nome em inglês, sempre igual em qualquer país. Na primeira vez em cada conversa, vem a explicação curta no idioma da pessoa. Exemplo: `🟡 HBN NEEDS HUMAN DECISION (decisão sua esperando)`. Emoji sozinho não vale.
3. **Onde aparecem** (série 5, resposta 5): no chat, no livro-razão, na página gerada do projeto e no cabeçalho de cada entrega. Em todos esses lugares, com a linha ou o link da prova ao lado.
4. **Marcador sem condição escrita não pode ser usado** (série 5, resposta 2). Os 21 voltam, mas cada um só entra em uso quando a condição de prova dele estiver escrita, revisada e aprovada.
5. **Verificação local, sem site:** a fonte literal do titular é **"A solução deve se resolver localmente."** (série 5, resposta 6, `hbn/entrevistas/originais/serie-005-original.json`). No desenho da ferramenta, nenhuma conferência de marcador depende de site ou serviço externo; "ou serviço externo" é leitura da orquestradora apoiada nessa fala, não confirmação literal do item 1 da decisão 0004 (nota "Precisão"; ciclo 011, G11-2). A conferência é feita dentro do protocolo, pela ferramenta local, e serve para barrar decisões inseguras de uma IA de uma família. Quando a conferência falha, é o próprio protocolo que alerta (🟠, 🔴). Isso vale também em lugares isolados.
6. **Só acréscimo** (original): nenhum marcador é apagado. A substituição exige um adendo (acréscimo ao registro) com `supersedes: <marker antigo>`, apontando para o marcador antigo, e a justificativa; o registro anterior fica preservado. (Original, "Movimento — ciclo de vida de um marcador" e "Supersedes formal"; B1 do ciclo 007.)
7. **Marcador novo** (original + série 5, resposta 4): entra se (a) apareceu em pelo menos 2 projetos diferentes, (b) não repete o sentido de outro, (c) tem a condição de prova escrita e testada pela ferramenta, e (d) recebeu "ok" das duas famílias revisoras. A revisão é na quarta-feira.

## 3. Os 21 marcadores e a condição de cada um

**Os 12 com condição aprovada** (no módulo [Entreviste-me, seção 3.3](hbn/entregas/aprovado-ciclo-006/MODULO-ENTREVISTE-ME-aprovado.md#33-marcadores-do-entreviste-me-e-a-condição-conferida), aprovado no ciclo 006). Os ajustes às condições de ✅ e ⚖️ e a proposta separada de 🟣 abaixo ainda aguardam revisão e o "aprovado" do titular; não substituem as condições aprovadas (A009-8, A009-10 e A009-11; ciclo 010, G10-2/A010-2 e A010-7; ciclo 011, G11-1, A011-1 e A011-4; decisão 0006, limite 1):

**Termos da prova:** "hashes" são impressões digitais calculadas dos conteúdos; "corrente" é a sequência de registros do livro ligados por essas impressões; "âncora" é a assinatura do titular sobre a impressão digital completa do último elo, junto com a identidade do livro e o número do registro. São explicações curtas; as condições completas continuam no Entreviste-me, seções [3.3](hbn/entregas/aprovado-ciclo-006/MODULO-ENTREVISTE-ME-aprovado.md#33-marcadores-do-entreviste-me-e-a-condição-conferida) e [8.1](hbn/entregas/aprovado-ciclo-006/MODULO-ENTREVISTE-ME-aprovado.md#81-antes-da-primeira-âncora), inclusive o caso "ainda sem âncora". (B4 do ciclo 007; Entreviste-me aprovado, seções 7b.5, 8 e 8.1.)

| Marcador | Em português | Condição (resumo; texto completo no Entreviste-me aprovado) |
|---|---|---|
| ✅ HBN ACTIVE | protocolo ativo | pasta `hbn/` existe e a corrente do livro bate com a última âncora; **acréscimo proposto, depende de novo "aprovado":** os arquivos `.md` diretamente em `hbn/decisoes/` e `hbn/entrevistas/` admitem acréscimo pela ferramenta, conferindo o último hash e a preservação integral do prefixo anterior; todo outro arquivo sob `hbn/decisoes/`, inclusive em subpastas, é fixo; demais alvos fixos (originais, aprovados, revisados e todos os arquivos sob `hbn/revisoes/`) permanecem imutáveis e são conferidos contra todos os registros; arquivos de trabalho são conferidos contra o último registro. Se um arquivo de trabalho mudou depois, ✅ continua com o aviso "alteração ainda não registrada: [arquivos]", e o ato e a entrega ficam bloqueados. Atualização registrada não é divergência histórica; registrar não libera a entrega, que continua presa aos hashes revisados (Entreviste-me, 9.3; especificação, A.5; A012-2). A classificação fecha toda a pasta de decisões e declara a classe dos registros `.md` de entrevista; esse acréscimo para entrevistas é proposta de construção baseada em A013-3 (G13-2/A013-3; G12-1 e A012-3; ciclo 011, G11-1 e A011-1; [especificação, G.1 e E.2](hbn/entregas/ESPEC-SEGURANCA-FERRAMENTA-HBN.md)) |
| 🟡 HBN NEEDS HUMAN DECISION | decisão sua esperando | pergunta ou ato sem resposta do titular no livro |
| ⚪ HBN AUDIT-ONLY | IA só revisora, sem bastão | a IA é revisora do ciclo e não tem o bastão |
| 🟣 HBN PEER REVIEW REQUESTED | revisão pedida | pacote integral gravado, revisoras de famílias diferentes da construtora |
| 🔍 HBN CROSS-AUDIT IN PROGRESS | revisão em andamento | falta parecer válido de alguma revisora configurada |
| ⚖️ HBN CROSS-AUDIT ITERATION | revisão devolveu | **proposta, depende de novo "aprovado":** todos os pareceres chegaram e o resultado é "devolvido", pelo Entreviste-me rascunho 17, regra 9.3, item 3; ausência de 🤝 sozinha não basta (A009-10, A009-11 e A011-4) |
| 🤝 HBN CROSS-AUDIT APPROVED | revisão aprovou | todos os pareceres chegaram e a regra de resultado aprova, sobre os mesmos hashes |
| 🟠 HBN SOURCE DRIFT DETECTED | divergência encontrada | algo afirmado não bate com o disco |
| ❌ HBN SECURITY BLOCKED SUGGESTION | barrado por segurança | uma trava barrou a ação |
| 🔴 HBN RELEASE BLOCKER | entrega bloqueada | falta teste, revisão ou "aprovado" válido |
| 🔵 HBN HANDOFF READY | pronto para outra IA retomar | estado gerado do livro e sem escrita pela metade |
| 🟢 HBN CHECKPOINT CLEAN | ciclo fechado e limpo | ciclo completo, com 🤝 e, se irreversível, "aprovado" consumido e efeito concluído |

**Aplicação proposta da conferência de ✅:** a classe do arquivo vem do caminho, pelas regras de G.1 e E.2, e fica gravada pela ferramenta; a IA não escolhe a classe (A011-6). Sob `hbn/decisoes/`, só os arquivos `.md` diretamente na pasta recebem acréscimos com o trecho anterior preservado; todo outro arquivo sob essa pasta é fixo, incluindo `.json`, outros formatos e arquivos em subpastas (G13-2/A013-3). Para os arquivos `.md` diretamente em `hbn/entrevistas/`, propõe-se a classe de acréscimo com o trecho anterior preservado; é escolha de construção para fechar a lacuna de A013-3, compatível com o complemento da série 7, e depende de novo "aprovado". `hbn/entrevistas/originais/` permanece fixo (A013-3; série 7, complemento; decisão 0006). Todos os arquivos sob `hbn/revisoes/` são fixos, incluindo pareceres com nomes livres, pedidos, consolidações, verificações de canal e prompts (G12-1 e A012-3; especificação, G.1 e E.2). Na adoção de um livro anterior à ferramenta, um registro novo identifica os arquivos históricos de decisão e entrevista da classe de acréscimos e seu último hash anterior à adoção (A013-3); isso não declara que um prefixo antigo sem prova preservada foi conferido. A história anterior fica intacta e as conferências posteriores seguem G.1 e E.2 (G11-1; [especificação](hbn/entregas/ESPEC-SEGURANCA-FERRAMENTA-HBN.md)).

**Proposta de ajuste de 🟣 (A010-7 do ciclo 010):** pacote integral gravado com manifesto de hashes e pelo menos duas revisoras de famílias diferentes entre si e da construtora, com modelos e famílias cadastrados na tabela de G.4 e sessões independentes conforme A.1b da especificação. Esta proposta só substituirá a condição aprovada depois da revisão e de novo "aprovado" do titular (decisão 0006, limite 1; série 6, respostas 2, 19 e 20).

**Os 9 sem condição ainda (não podem ser usados até a lapidação do módulo de cada um)** (série 5, respostas 7 e 8):

| Marcador | Em português | Sentido no original | Quando ganha a condição |
|---|---|---|---|
| 🟦 HBN MINIMALIST GATE | decisão avaliada pelo princípio do minimalismo de cadeia (P11) | "decisao de adicao passou pelo Principio Minimalismo de Cadeia" | na lapidação dos Princípios; a prova será a **ficha de avaliação** no livro, com a pergunta do princípio respondida e revisada por outra família |
| 🟪 HBN SUBSTRATO GATE | decisão avaliada pelo princípio do substrato sólido (P12) | "artefato pertence a Arvore Estavel ou cumpre criterios de promocao" | idem |
| 🟧 HBN AI-ABSTRACTION GATE | decisão avaliada pelo princípio da abstração pela IA (P13) | "decisao tomada considerando IA como cliente prioritario" | idem |
| 🌱 HBN EXPLORATION SEED | na Árvore de Exploração e Estudo | "tecnologia/ideia em Arvore de Exploracao" | na lapidação do módulo Árvores |
| 🔧 HBN DEV BRANCH | na Árvore de Desenvolvimento | "artefato em Arvore de Desenvolvimento" | idem |
| 🪨 HBN STABLE TRUNK | na Árvore Estável | "artefato em Arvore Estavel" | idem |
| 🟫 HBN TREE TRANSITION | passando de uma árvore para outra | "artefato cruzando fronteira entre arvores" | idem |
| 🌳 HBN MODULE BOUNDARY | fronteira entre módulos | "fronteira entre modulos do useHBN" | na lapidação do índice de módulos |
| 🟤 HBN LICENSE SPLIT REQUIRED | o trabalho cruza licenças diferentes | "ciclo cruza repos/licencas distintas" | na lapidação das Cápsulas de Consentimento |

## 4. O que muda em relação ao original de 09/05

| No original | Na v4 | Por quê |
|---|---|---|
| A IA escreve o marcador em "delta cards", readbacks e mensagens | Só a ferramenta emite, com a prova ao lado | fala do titular de 22/11: "não podem ser só cerimônia" |
| Delta card de 7 linhas | Não faz parte desta versão; fica como histórico no original | série 5, resposta 5 (chat, livro, página e entregas); B2 do ciclo 007: o original não atribui marcadores a commits |
| Revisão semanal "quarta-feira 11:45" | Revisão na quarta, sem horário fixo, no ciclo da Quarta | Entreviste-me aprovado e proposta da exúvia, parte 6 |
| Promoção com "≥ 2 reproducoes em projetos distintos" | Mantido, mais a condição testada e o "ok" de duas famílias | série 5, resposta 4; B2 do ciclo 007 (grafia literal do original, "Promocao") |
| Família de auditoria cruzada antiga (🔄 ✅ 🟡) | Continua substituída por 🔍 🤝 ⚖️, como o próprio original já registrava | original, "Familia visual da auditoria cruzada" |
| Divisão V2 base (10) e adendo de 09/05/2026 (11), com referência a `.hbn/knowledge/0005-protocolo-markers-v2.md` | Permanece no original como histórico; a seção 3 organiza os mesmos 21 em 12 com condição aprovada e 9 pendentes | original, "Os dois conjuntos" e "Estado vivo"; série 5, resposta 2; G-baixo 1 do ciclo 007 |
| Estado "aposentado (raro; documentado)", distinto de substituição | Permanece no original como histórico; esta página não cria condição de aposentadoria | original, "Movimento — ciclo de vida de um marcador"; G-baixo 1 do ciclo 007 |
| Tabela de conexão com outros módulos | Permanece no original como histórico; não foi reproduzida nesta página | original, "Conexao com outros modulos"; G-baixo 1 do ciclo 007 |
| Roteiro manual de adoção em outro projeto | Permanece no original como histórico; não foi reproduzido nesta página | original, "Como adotar Marcadores em outro projeto"; G-baixo 1 do ciclo 007 |

## 5. Em lugar isolado

O desenho para um lugar sem internet prevê a ferramenta e as IAs construtora e revisoras no próprio computador, de três famílias diferentes (decisão 0004, confirmada na série 6, resposta 1). Esse modo isolado e a integração com IAs locais ainda não existem neste protocolo (G3.3 do ciclo 008). Sem a ferramenta local, vale a regra 1: os marcadores permitidos levam "(não verificado — só nesta conversa)" quando o registro fica só no chat, ou "(não verificado — sem a ferramenta hbn)" quando está em disco; nunca 🤝, 🟢 nem 🔵, e os nove sem condição continuam proibidos. ✅ significa apenas HBN ACTIVE, não aprovação. (B008-1/B3 e G-baixo 2 do ciclo 007; Entreviste-me aprovado, seção 3.1, item 5; série 5, resposta 2; A009-23 do ciclo 009.)

Em qualquer computador sem hbn, uma IA que tenha terminal pode usar o comando de impressão digital do sistema, inclusive sem internet. O parecer declara **"conferido pelo comando do sistema, não pela ferramenta hbn"**; isso não é prova forte, não permite 🤝 nem ato sem volta e não muda os rótulos acima. É a alternativa **escolhida pelo titular na série 7, pergunta 7**; a pergunta, a alternativa escolhida e seu texto literal estão nas [fontes da série 7](MODULO-ENTREVISTE-ME-RASCUNHO.md#13-fontes-literais-da-série-7) e no [original](hbn/entrevistas/originais/serie-007-original.json). A incorporação ainda depende da revisão do módulo e de novo "aprovado" (série 6, resposta 5; decisão 0006; série 7, pergunta 1).

## 6. O que não existe ainda
A ferramenta que emite e confere marcadores não existe (decisão 0006, limite 4). Até ela existir, vale a regra 1: "(não verificado — só nesta conversa)" para os marcadores permitidos com registro só no chat, e "(não verificado — sem a ferramenta hbn)" para os permitidos com registro em disco, inclusive neste dossiê. Nunca 🤝, 🟢 nem 🔵 sem a ferramenta, e os nove sem condição continuam proibidos; ✅ significa apenas HBN ACTIVE, não aprovação. (B008-1/B3 e G-baixo 2 do ciclo 007; Entreviste-me aprovado, seção 3.1, item 5; série 5, resposta 2; A009-23 do ciclo 009.)
