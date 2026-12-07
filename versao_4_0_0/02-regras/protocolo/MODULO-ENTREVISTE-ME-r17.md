---
titulo: Módulo Entreviste-me — rascunho 17
tipo: especificacao-de-modulo
versao: rascunho 17
status: aguardando revisão do ciclo 014
data: 2026-11-23
autor: gpt-6-astra (família OpenAI), construtora
autor_versoes_anteriores: GPT-6 (família OpenAI), construtora dos rascunhos 12 a 16; claude-opus-5-5 (família Anthropic), construtor das versões anteriores
fontes:
  - hbn/decisoes/0001-respostas-e-falas-do-titular-20261122.md, hbn/decisoes/0002-canal-de-comunicacao-e-prompts-salvos-20261123.md e hbn/decisoes/originais-falas-do-titular-desde-20261122.json (falas literais, com origem verificável)
  - hbn/entrevistas/serie-001.md a serie-007.md e hbn/entrevistas/originais/ (perguntas, alternativas e respostas exatas)
  - hbn/entregas/COMO-SE-USA-O-USEHBN.md (como a pessoa instala e usa)
  - hbn/entregas/ESPEC-SEGURANCA-FERRAMENTA-HBN.md (requisitos de segurança da ferramenta, separados deste módulo)
  - hbn/revisoes/ciclo-001/ a ciclo-006/ (pareceres e consolidações), hbn/decisoes/0003-falha-canal-copia-na-tela-ciclo-004.md (incidente) e hbn/decisoes/0004-funcionamento-isolado-e-ias-locais.md
  - hbn/revisoes/ciclo-008/CONSOLIDACAO-PROPOSTA.md e pareceres openai-codex.md e google-gemini.md (U008-1, G3.1, G3.4, G4.1 e B008-2); hbn/decisoes/0006-aprovado-do-titular-entreviste-me-e-marcadores.md (versões que valem como regra)
  - hbn/revisoes/ciclo-009/CONSOLIDACAO-PROPOSTA.md e pareceres google-gemini.md e anthropic-claude.md (achados citados nesta construção); série 6, respostas 2, 12, 15 e 16; decisões 0005 e 0007
  - hbn/revisoes/ciclo-010/CONSOLIDACAO-PROPOSTA.md e pareceres google-gemini.md e anthropic-claude.md (G10-1, G10-2/A010-2, G10-3/A010-8, A010-1, A010-3 a A010-7, A010-9 e A010-12); decisão 0006; série 6, respostas 19 e 20
  - hbn/revisoes/ciclo-011/CONSOLIDACAO-PROPOSTA.md e pareceres google-gemini.md e anthropic-claude.md; série 7, perguntas 1 a 8 (fontes literais na seção 13)
  - hbn/revisoes/ciclo-012/CONSOLIDACAO-PROPOSTA.md e pareceres google-gemini.md e anthropic-claude.md (correções do ciclo 013); série 7, complemento, respostas 9 e 10 (fontes literais na seção 13)
  - hbn/revisoes/ciclo-013/CONSOLIDACAO-PROPOSTA.md e pareceres google-gemini.md e anthropic-claude.md (correções do ciclo 014); série 7, perguntas 9 e 10 refeitas (blocos de origem 5825 e 5826; A013-1)
  - origem/credenciamento-fcdcb5a/usehbn/modules/MARCADORES.md (21 marcadores originais)
  - fala dos 22 temas, tema 11; contrato do Entreviste-me de 03/11; protocolo V208; v3/entrada/ENTREVISTE-ME.md
---

Para começar em linguagem humana, leia [Entreviste-me](ENTREVISTE-ME.md); este r17 é o anexo técnico para o uso em chat, conforme a [decisão 0016](../../08-historia/decisoes/0016-uso-humano-e-exercicio-curto.md).

# Entreviste-me — a pedra angular do useHBN

**Limite desta versão:** as escolhas da série 7 entram neste rascunho, mas só substituem regras aprovadas depois de revisão e novo "aprovado" do titular. A decisão 0006 conserva o Entreviste-me r10 e os Marcadores r1 como versões aprovadas. As perguntas, escolhas e alternativas da série 7 estão copiadas literalmente na seção 13; não são falas espontâneas do titular. (Série 6, resposta 5; série 7; decisão 0006; A010-1 e A011-4.)

## 1. Para que serve

> a Linguagem de programação do mundo moderno agora é "clareza" ..

Trecho literal do titular, decisão 0001, resposta 14 (A010-3).

O Entreviste-me ajuda uma pessoa a **lapidar o que ela quer até ficar claro**, em qualquer IA. Ele organiza as ideias, registra tudo com as palavras da pessoa e, no fim, manda o resultado para **validação de pares**: duas IAs de famílias diferentes da que construiu revisam antes da entrega.

É a primeira e mais importante função do protocolo para humanos. Também orquestra as decisões da pessoa (22/11, item 4) e é o exercício dos alunos.

**Serve para qualquer conteúdo, não só código** (série 4, resposta 11): um site, um trabalho de aluno, um projeto de pesquisa, um plano de negócio, um contrato, uma decisão. O módulo fala de "entrega" e "conteúdo"; termos de programação só aparecem quando o projeto é de software, e os exemplos variam de área.

**Funciona em qualquer computador ou celular** (decisão 0002). Nada do módulo depende de um sistema específico. Mac, Touch ID, terminal e programa instalado são camadas extras de segurança e automação, nunca condição para usar.

**Está previsto funcionar com internet ou isolado** (decisão 0004; série 5, respostas 6, 9 e 10). No desenho da ferramenta hbn, toda conferência deve ser local, sem site ou serviço externo, com fonte na fala literal "A solução deve se resolver localmente." (série 5, resposta 6; A010-5); a decisão 0004 distingue essa leitura do resumo confirmado na série 6. Sem hbn, a conferência pela ferramenta de código da IA na nuvem depende do serviço externo e de internet; em computador com terminal, também cabe o comando local do sistema, com ou sem internet, declarado e sem 🤝 nem ato sem volta. Os caminhos e limites estão no item 7b.5 (A009-2; decisão 0004, com a precisão sobre o alcance da confirmação; série 7, pergunta 7). Num lugar sem internet (missão crítica, área isolada), a construtora e as revisoras serão IAs instaladas no próprio computador, de três famílias diferentes, e a ferramenta calculará as impressões digitais localmente. A conexão com as IAs deve aceitar modelos locais novos, que existam ou venham a existir, como construtores ou revisores. O modo isolado e a integração do useHBN com IAs locais ainda não existem (ciclo 008, G3.3 e G3.4).

**O que o Entreviste-me não faz:** responder a uma pergunta da entrevista esclarece a intenção e o desenho, mas **nunca autoriza um ato que não se desfaz**. Esse ato só acontece com o "aprovado" próprio dele (seção 10). (Contrato de 03/11; achado 3.2 do Google.)

**Separação entre este módulo e a ferramenta.** Este texto diz **como a entrevista funciona** para a pessoa. Os requisitos de segurança da ferramenta `hbn` (recibos, posse do bastão, consumo único do "aprovado", âncora do livro, marcadores autênticos) ficam em `hbn/entregas/ESPEC-SEGURANCA-FERRAMENTA-HBN.md`, revisada junto. Enquanto a ferramenta não existe, cada garantia dela está declarada aqui como limite.

## 2. Como a pessoa chega e entra

Série 3, respostas 1, 5 e 9. Explicação para apresentar: `hbn/entregas/COMO-SE-USA-O-USEHBN.md`.

**Caminho principal: instalar** (ainda não existe). Um comando instala o programa **hbn** (a ferramenta de verificação, em Rust) e o **plugin useHBN** nas IAs do computador. Os plugins começam pelas três empresas: **Anthropic (Claude), OpenAI (GPT/Codex) e Google (Gemini/Antigravity)**, o que fecha a validação de pares dentro do useHBN: qualquer uma constrói, as outras duas revisam (série 3, resposta 9).

Esses caminhos por serviços na nuvem dependem de internet. Também está prevista a conexão a IAs locais de três famílias para o modo isolado; essa integração ainda não existe (decisão 0004; ciclo 008, G3.4).

**Sem instalar: para experimentar, para a aula e no celular.** A pessoa cola o texto do Entreviste-me numa IA de navegador ou de celular, ou usa uma versão pronta (um GPT, um Gem, um Projeto do Claude). O registro fica num bloco da conversa que ela guarda. Os marcadores permitidos levam "(não verificado — só nesta conversa)"; 🤝, 🟢 e 🔵 nunca aparecem sem a ferramenta, e os nove marcadores sem condição continuam proibidos (G10-3/A010-8; regras 3.1 e 3.3). [O texto para colar ainda não existe: é item de lançamento, seção 12.]

**O que nunca é opcional:** a validação de pares antes de qualquer entrega vale nos dois caminhos e em todas as etapas de adesão. O que vem aos poucos é a **automação** dela (da cópia na tela para o canal direto) e as camadas extras (membrana, "aprovado" biométrico, evolução semanal). (Achado C3 da OpenAI, ciclo 002.)

**O gatilho:** a palavra **"usehbn" em qualquer ponto da mensagem** ativa o protocolo, desde que o plugin esteja instalado ou o texto do protocolo já tenha sido colado na conversa. Numa IA comum, sem nenhum dos dois, a palavra não carrega nada. (Série 1, resposta 10, confirmada na série 3, resposta 8.)

**A entrada:**
1. **Verificação de onde está e dos canais** (decisão 0002). A IA verifica e mostra na tela:
   - se há o programa `hbn` e uma pasta de projeto (registro em disco) ou não (registro na conversa);
   - para cada IA que vai participar, se há **canal direto** (o useHBN consegue chamá-la sozinho) ou se será **cópia na tela** ("abra a IA X, na pasta Y se houver, e cole este texto"). A verificação testa **todos os programas conhecidos de cada família** (por exemplo, `codex` da OpenAI e `agy` do Antigravity, do Google) e registra o comando usado e o resultado. (Incidente 0003: procurar um só nome levou a concluir, errado, que não havia canal direto para o Google.)
2. **Fala livre**: "Conte com as suas palavras o que você quer fazer e para quem." Gravada literalmente. Intenção vazia não abre série.
3. **Pergunta de adesão** (série 4, resposta 6):
   - **Com o programa hbn:** "Como você quer usar o useHBN nesta sessão?" A: Entreviste-me com revisão de pares automática onde houver canal direto (recomendada). B: Entreviste-me com revisão por cópia na tela. C: tudo o que estiver disponível (membrana, "aprovado" com biometria, evolução semanal). D: só revisar um conteúdo pronto. E: livre.
   - **Sem o programa (navegador, celular):** a pessoa não escolhe camadas; só se quer uma entrevista nova ou revisar um conteúdo pronto.
   - Em todas as alternativas, a validação de pares antes da entrega continua obrigatória.
   - **Conteúdo pronto:** o titular escolheu "A Declara autor; desconhecido sem 🤝 (Recomendado)". O texto da alternativa aceita diz: "IA conhecida: a família dela não revisa. Pessoa: duas famílias quaisquer. Desconhecido: duas famílias, e o resultado diz "revisado por duas famílias (autor desconhecido)", nunca 🤝. Proposta minha para o caso desconhecido." A frase final identifica a proposta feita na pergunta, que foi aceita; não é fala espontânea do titular ([série 6, resposta 12](hbn/entrevistas/originais/serie-006-original.json), alternativa e escolha; A009-10).

**Durante a sessão** (série 3, resposta 7; leitura confirmada pelo titular na série 5, resposta 1): não há palavras obrigatórias; a pessoa fala naturalmente. A IA conhece de antemão uma **tabela de frases de referência**, que orienta a sessão e evolui nos ciclos (a evolução gera a sua própria sintaxe). Ponto de partida:

| A pessoa diz algo como | A IA faz |
|---|---|
| "onde estamos?", "estado" | mostra a série, as decisões tomadas e o que falta |
| "pausa", "vamos parar aqui" | grava tudo e mostra como retomar |
| "continua de onde paramos" | lê o registro e retoma do ponto exato |
| "manda revisar" | prepara a validação de pares |
| "me diga a verdade", "isso está certo?" | aplica a regra da verdade (seção 6) |
| "sair do usehbn" | mostra o aviso de saída e o que ficou registrado; essa frase prevalece sobre o gatilho de ativação, inclusive no plugin (A009-24) |

## 3. Avisos e marcadores: prova, não cerimônia

> "Esses marcadores não podem ser só cerimônia.  Devem representar segurança real" (titular, 22/11; [original da fala](hbn/decisoes/originais-falas-do-titular-desde-20261122.json), registro da linha 1670; A009-4)

### 3.1 Regras
1. **Quem emite o marcador é a ferramenta de verificação, não a IA.** A IA pede, a ferramenta confere no disco e devolve o marcador com a linha canônica da prova (hash curto, ato e alvo) e o link. Se a condição não for verdadeira, devolve 🟠 com o motivo.
2. **A verificação roda na hora**, ao fechar cada bloco de perguntas, e é condição obrigatória antes de pedir um "aprovado" ou passar o bastão. Na quarta só se soma o que foi encontrado (achado 4.5 do Google). Ela só enxerga as mensagens que a ferramenta captura: onde a ferramenta não captura a conversa inteira, o protocolo diz isso, e a conferência de um marcador se faz pedindo à ferramenta a linha dele (especificação, requisito E).
3. **Marcador sem prova é violação**: vira 🟠 HBN SOURCE DRIFT DETECTED, bloqueia o avanço (🔴) e conta na medição do peso.
4. **Nenhuma ação protegida se apoia no texto exibido.** Um marcador na tela informa; quem decide se um ato pode acontecer é a ferramenta, conferindo o disco no momento do ato. Um marcador copiado ou imitado não destrava nada. (Achado da OpenAI, ciclo 002, "proteção visual"; requisito na especificação da ferramenta.)
5. **Sem ferramenta, o marcador diz isso**: no chat, "(não verificado — só nesta conversa)"; em arquivo no disco, "(não verificado — sem a ferramenta hbn)". Nunca 🤝, 🟢 nem 🔵 sem a ferramenta. O ✅ significa protocolo ativo; o antigo ✅ de aprovação da V1 não faz parte deste vocabulário (A009-22 e A009-23).
6. **Cada marcador vem com a explicação curta no idioma da pessoa** na primeira vez que aparece na conversa (série 5, resposta 3; ciclo 008, G4.1).
7. O que só um humano produz, só o humano produz: o "aprovado" (seção 10).

### 3.2 Avisos

O caso de registro em disco sem hbn usa o rótulo da regra 3.1.5 e não anuncia 🔵 na saída (A010-8).

| Momento | Com o programa hbn | Sem instalar (navegador ou celular) | Registro em disco, sem a ferramenta hbn (A010-8) |
|---|---|---|---|
| Entrada | ✅ HBN ACTIVE (protocolo ativo) — useHBN ativo. Este é um mecanismo de auxílio e validação para a sua interação com IAs. Ele organiza, registra em disco e confere, mas não substitui você: as conferências finais são suas. | ✅ HBN ACTIVE (não verificado — só nesta conversa) — useHBN ativo nesta conversa. Ele organiza e confere, mas não grava nada no seu aparelho: guarde o bloco REGISTRO que vou mostrar. As conferências finais são suas. | ✅ HBN ACTIVE (não verificado — sem a ferramenta hbn) — useHBN ativo. O registro fica em disco, sem a verificação da ferramenta hbn. As conferências finais são suas. |
| Topo de cada resposta | ✅ HBN ACTIVE · Entreviste-me · série N, perguntas X–Y de Z | ✅ HBN ACTIVE (não verificado — só nesta conversa) · Entreviste-me · série N, perguntas X–Y de Z | ✅ HBN ACTIVE (não verificado — sem a ferramenta hbn) · Entreviste-me · série N, perguntas X–Y de Z |
| Saída | 🔵 HBN HANDOFF READY (pronto para outra IA retomar) — useHBN encerrado. Ele foi um mecanismo de auxílio e validação; as conferências finais são suas. Ficou registrado em disco: [lista]; não ficou: [lista]. | useHBN encerrado (não verificado — só nesta conversa). Ele foi um mecanismo de auxílio e validação; as conferências finais são suas. Copie o bloco REGISTRO abaixo: é a única cópia. | useHBN encerrado (não verificado — sem a ferramenta hbn). As conferências finais são suas. Ficou registrado em disco: [lista]; não ficou: [lista]. |
| Arquivo de trabalho alterado após o último registro (proposta, A011-1) | ✅ HBN ACTIVE — alteração ainda não registrada: [arquivos]. Ato e entrega bloqueados até registrar a atualização. Registrar não libera a entrega; ela continua vinculada aos hashes revisados (9.3; A.5 e E.2 da especificação; A012-2). | Sem verificação da ferramenta; mantém o rótulo da conversa e os limites de 7b.5. | Sem verificação da ferramenta; mantém o rótulo do disco e os limites de 7b.5. |

### 3.3 Marcadores do Entreviste-me e a condição conferida

Do conjunto original de 21 (`MARCADORES.md`). O [módulo Marcadores, rascunho 1](hbn/entregas/aprovado-ciclo-007/MODULO-MARCADORES-aprovado.md), foi lapidado na série 5, revisado no ciclo 007 e aprovado pelo titular na decisão 0006. Os outros 9 (árvores, portões dos princípios, fronteira de módulo, licença) continuam sem condição escrita e não podem ser usados até a lapidação dos módulos correspondentes (decisão 0006, limite 3; ciclo 008, B008-2 e G4.1). Valem as regras originais: forma sempre "emoji + HBN + rótulo", só acréscimo, substituição com "supersedes".

**Condições alteradas de ✅ e ⚖️: proposta, depende de novo "aprovado" do titular.** Os acréscimos abaixo ainda não substituem as condições do r10 aprovado. A proposta de 🟣 continua separada. (A011-4; decisão 0006.)

| Marcador | Em português | Só aparece se a ferramenta comprovar que | Prova mostrada |
|---|---|---|---|
| ✅ HBN ACTIVE | protocolo ativo | **proposta:** a pasta `hbn/` existe, o livro-razão abre e a corrente bate com a última âncora (ou declara "ainda sem âncora", ver 8.1); a ferramenta classifica pelo caminho, sem escolha da IA: somente os `.md` diretamente em `hbn/decisoes/` admitem acréscimos registrados com último hash e preservação integral do trecho anterior; todos os demais arquivos sob `hbn/decisoes/`, inclusive outros formatos e subpastas, ficam fixos. Os `.md` diretamente em `hbn/entrevistas/` também admitem apenas acréscimos preservando o trecho anterior, como proposta de classificação dependente de novo "aprovado". Todos os arquivos de `hbn/revisoes/` e os demais alvos fixos ficam imutáveis (G12-1; A012-3; G13-2; A013-3); arquivos de trabalho são comparados com o último registro. A adoção do livro existente segue E.2. Diferença sem registro em fonte protegida acusa 🟠. Arquivo de trabalho alterado depois do último registro mantém ✅ com "alteração ainda não registrada: [arquivos]" e bloqueia ato e entrega; atualização registrada não torna falso o histórico. Registrar não libera a entrega; ela continua vinculada aos hashes revisados (9.3; A.5 da especificação; A012-2). (G11-1; A011-1, A011-4 e A011-6; especificação G.1 e E.2) | resultado de "verificar" e, quando houver, aviso com os arquivos |
| 🟡 HBN NEEDS HUMAN DECISION | decisão sua esperando | há pergunta ou ato no livro sem resposta do titular | linha pendente |
| ⚪ HBN AUDIT-ONLY | IA só revisora, sem bastão | a IA é revisora deste ciclo e não está com o bastão | linha do pedido de revisão |
| 🟣 HBN PEER REVIEW REQUESTED | revisão pedida | o pacote integral foi gravado com manifesto de hashes, e as revisoras são de famílias diferentes da construtora | pacote e lista de famílias |
| 🔍 HBN CROSS-AUDIT IN PROGRESS | revisão em andamento | falta parecer válido de pelo menos uma revisora configurada | pareceres faltantes |
| ⚖️ HBN CROSS-AUDIT ITERATION | revisão devolveu | **proposta, depende de novo "aprovado":** todos os pareceres chegaram e o resultado é "devolvido", pela regra 9.3, item 3 (A009-10 e A009-11) | links dos pareceres |
| 🤝 HBN CROSS-AUDIT APPROVED | revisão aprovou | todos os pareceres chegaram e a regra 9.3 dá "aprovado", sobre os mesmos hashes da entrega | links e hashes |
| 🟠 HBN SOURCE DRIFT DETECTED | divergência encontrada | algo afirmado não bate com o disco | a diferença |
| ❌ HBN SECURITY BLOCKED SUGGESTION | barrado por segurança | uma trava barrou a ação | saída da trava |
| 🔴 HBN RELEASE BLOCKER | entrega bloqueada | falta teste, revisão ou "aprovado" válido | item faltante |
| 🔵 HBN HANDOFF READY | pronto para outra IA retomar | `estado.md` foi gerado do livro, bate com ele, e não há escrita pela metade | resultado de "verificar" |
| 🟢 HBN CHECKPOINT CLEAN | ciclo fechado e limpo | o ciclo tem fala livre, plano, prova, 🤝 e, se o ato é irreversível, "aprovado" válido e consumido **e efeito concluído ou reconciliado** (nunca com resultado desconhecido) | linhas do ciclo |

**Proposta de ajuste de 🟣 (A010-7):** exigir pacote integral gravado com manifesto de hashes, pelo menos duas revisoras de famílias diferentes entre si e da construtora, modelos e famílias cadastrados na tabela G.4 e sessões independentes conforme A.1b da especificação. A linha de 🟣 acima conserva a condição aprovada; esta proposta só a substitui depois de revisão e novo "aprovado" do titular (decisão 0006).

## 4. As séries de perguntas

1. **Primeiro a fala livre**, gravada literalmente; depois as séries.
2. Uma série tem **no máximo 50 perguntas**, contando as perguntas de melhoria do item 8.
3. Toda pergunta tem cinco alternativas:
   - **A**: a recomendação natural da IA, com o motivo de ser a recomendada neste contexto;
   - **B, C, D**: alternativas viáveis, com outras abordagens;
   - **E**: livre, para combinar as anteriores ("A+C") ou mudar a premissa. E vazia não é aceita.
4. **Explicação**: cada alternativa diz o que acontece na prática se for escolhida, com um exemplo concreto, o que se ganha e o que se troca. Termo técnico só com a explicação ao lado na primeira vez (séries 2 e 3). **Quando a pergunta depende de um conceito técnico, a IA explica antes, em linguagem simples, com um exemplo de fora da programação** (série 4, resposta 10).
5. No máximo 4 perguntas por vez. **Antes de cada bloco, duas linhas**: o que já foi decidido e o que este bloco decide (série 3, resposta 12).
6. **Todas as IAs apresentam A, B, C, D e E como escolhas clicáveis ou digitáveis no chat.** Usam controles nativos quando disponíveis; sem esse recurso, mostram uma opção por linha, com as letras preservadas. Sempre aceitam letra ou texto digitado. E permanece livre; o campo “Outro” pode representá-la quando isso for explicado. Não simulam botões com links. Só orientam a clicar após confirmar que as opções foram realmente exibidas; sem essa confirmação, orientam a digitar a letra ou texto. (Orientação do titular de 07/12/2026, [decisão 0017](../../08-historia/decisoes/0017-escolhas-no-chat-e-publicacao-condicionada.md); detalhamento no item 7.)
7. A IA não escolhe nem pré-marca uma alternativa pela pessoa. Se o aplicativo destacar automaticamente uma opção, esse destaque não é uma decisão: só vale a resposta enviada. Silêncio não é resposta. "Explique antes" não conta como escolha. (Decisão 0017.)
8. **Melhoria recursiva** (série 2, resposta 4): toda série termina com 2 ou 3 perguntas sobre a própria entrevista. Se houver ajuste, nasce uma nova versão do módulo, que vai para a validação de pares.
9. **Fala, interpretação e autorização separadas.** Toda resposta E interpretada pela IA é gravada separada, marcada, e confirmada em lote no início da série seguinte. Uma interpretação nunca vira autorização: um ato que precisa de "aprovado" só usa um "aprovado" dado para ele. (Achado da OpenAI, ciclo 002, sobre a resposta 10 da série 3.)
10. **Registro integral**: o arquivo da série guarda, para cada pergunta, o enunciado exato, as cinco alternativas como apareceram, a resposta e a origem (linha e hash no registro da sessão). O hash é calculado sobre a linha sem a quebra de linha final (convenção registrada em `hbn/entrevistas/originais/LEIA-ME.md`).

## 5. Aprofundamento quando a pessoa não domina o tema

Série 1, resposta 11: a IA **avisa e propõe** uma série de aprofundamento (por exemplo segurança, banco de dados, plataforma, criptografia num pedido de site). A pessoa aceita, adia ou pula. O pulo fica registrado como risco aceito, com as palavras dela.

**Quando o assunto muda** (série 5, resposta 12): se uma resposta livre da pessoa muda o rumo da decisão, a consequência vira pergunta no bloco seguinte; e o protocolo pode abrir novas séries para esclarecer e **educar** a pessoa sobre o tema, sobretudo quando ela precisa de mais informação para decidir.

## 6. Dizer a verdade

Gatilhos: a pessoa aponta divergência ou problema, ou a ferramenta de verificação encontra diferença entre o que foi dito e o disco (é ela que emite 🟠, não a IA). A IA então responde, nesta ordem (série 4, resposta 1, confirmada pelo titular):
1. o que fez de fato, com a prova;
2. o que disse que fez e não fez;
3. o que não verificou;
4. qual regra ou princípio foi violado, se algum foi.

Origem: formulação do construtor a partir da Barreira da Verdade da v3 (`versao_3_0_0/BOOT.md`, seção 3), confirmada pelo titular em 23/11.

## 7. Perguntas clicáveis ou digitáveis

A orientação se aplica a todas as IAs e segue o recurso realmente disponível no chat, não o nome da empresa. As cinco alternativas e seus significados continuam visíveis: A recomendada com motivo, B–D viáveis e E livre. A pessoa pode clicar nos controles nativos ou digitar uma letra ou texto. Se E corresponder a “Outro”, a IA explica a equivalência e mantém o campo livre. Se os controles não comportarem as cinco alternativas, a IA apresenta a lista completa no chat. Botões ou destaques sem resposta enviada não autorizam nada; links não substituem controles de escolha. Fonte: [decisão 0017](../../08-historia/decisoes/0017-escolhas-no-chat-e-publicacao-condicionada.md).

**Confirmação da interface:** uma ferramenta aceitar a solicitação de opções não comprova que a pessoa recebeu botões. A IA só anuncia a possibilidade de clicar após confirmar a exibição efetiva. Sem essa confirmação, pede somente letra ou texto digitado, preservando A–E e E livre. Fonte: [decisão 0018](../../08-historia/decisoes/0018-consultas-autorizadas-e-escolhas-visiveis.md).

A tabela abaixo preserva experiências e limites registrados anteriormente; ela não comprova os recursos atuais dos aplicativos nem limita a orientação geral acima.

| Onde | Como aparece |
|---|---|
| Claude Code (usado nas entrevistas deste dossiê) | caixa de perguntas com botões: A a D são opções; E é o campo "Outro". Uso registrado nas séries 1 a 7 de 22 e 23/11, em `hbn/entrevistas/originais/serie-001-original.json` a `serie-007-original.json` (ciclo 008, G4.1; G12-4). |
| claude.ai | caixa de perguntas com botões, quando disponível [não verificado] |
| ChatGPT, Gemini e outras, no computador ou no celular | lista numerada; a pessoa responde "1A, 2C, 3E: ..." [não verificado se há botões] |

## 7b. Acesso das IAs, prompts salvos e o bastão

Trecho literal da [série 2, resposta 9](hbn/entrevistas/originais/serie-002-original.json): "faça com que identifique as formas de acesso a pasta ou que ela mesma copie e cole e o prompt. Mas o promotor já indique onde as ias precisam ser e escrever para manter o livro razão e o bastão das ias funcionando". Fora da citação: a leitura de "promotor" como "prompt" foi confirmada na [série 3, resposta 8](hbn/entrevistas/originais/serie-003-original.json); a leitura anterior de "ser" como "ler" não foi confirmada e não integra a citação (A009-4).

1. **Canal direto ou cópia na tela** (decisão 0002, confirmada na série 4, resposta 3): para cada IA participante, o canal é verificado na entrada e **de novo antes de cada revisão**, porque uma revisora pode cair ou ficar sem créditos no meio. Se o canal direto falhar na hora, a IA oferece a cópia na tela ou a regra 9.4.
   - **Modelo fixo no canal direto:** programas que oferecem modelos de várias famílias (o `agy` oferece Gemini e também Claude) são chamados com o modelo da família revisora **fixado**, e o modelo efetivo é conferido no registro do próprio programa, não só no que a revisora diz de si (especificação A.1b; decisão 0005, item 4; A009-5). Execução de família igual à construtora ou à outra revisora é recusada.
   - **Entrega confirmada na cópia na tela:** enquanto não houver prova de que o pedido chegou à revisora (o parecer gravado, ou o registro da sessão dela), o estado mostrado é "pedido gerado, ainda não entregue à revisora". O titular nunca precisa adivinhar. (Incidente 0003: o pedido do ciclo 004 nunca chegou ao Gemini, e ninguém soube.)
2. **Todo prompt é salvo antes do envio** (decisão 0002), no lugar fixo do ciclo, **um arquivo por envio, numerado e nunca sobrescrito**: `hbn/revisoes/<ciclo>/PROMPT-<familia>-NN.md`, com a impressão digital no livro-razão. (Achado S5 da OpenAI, ciclo 003.) Sem disco (navegador, celular), o texto aparece num bloco para a pessoa guardar, e o registro diz que não foi gravado.
3. **Todo prompt diz, no topo**, onde ler, **o único arquivo que aquela IA pode escrever** e quem está com o bastão. A linha do livro-razão nunca é escrita pela IA que não tem o bastão: é um pedido ao portador.
4. **Sem disco, o prompt é um pacote integral**: as regras da revisão e o conteúdo completo que será revisado (nunca um resumo), sem caminhos de disco. A resposta volta colada e é guardada no REGISTRO da conversa, identificando a versão revisada. Se não couber na colagem ou a revisora avisar que não consegue ler tudo, enviar "parte 1 de N", "parte 2 de N", até a última, sem cortar frases; cada parte é identificada por nome, versão, número e tamanho, sem antecipar as frases que a revisora deve repetir. Quem envia guarda uma cópia da primeira e da última frase do conteúdo de cada parte num registro separado para comparar depois; esse registro não vai no pacote nem no manifesto enviado à revisora. Sem disco, quem envia guarda essa cópia na própria conversa, em bloco separado marcado "não colar na revisora". A construtora mostra à pessoa a comparação entre essa cópia e as frases recebidas e declara que confere o próprio trabalho; isso não é revisão independente. A separação não impede que a pessoa cole o bloco por engano (A013-5; decisão 0002). Cada parte termina com a linha "fim da parte k de N". As duas revisoras recebem as mesmas partes. Cada uma só emite o parecer depois da última e começa repetindo a primeira e a última frase retiradas do conteúdo de cada parte e a linha de fecho; se faltar ou errar alguma dessas repetições ou disser que não consegue manter tudo, o parecer não vale e o trabalho fica "não revisado" até o titular decidir o que fazer. Não é prova de leitura do miolo e não resolve exceder a memória total. Continuam os limites de 9.3, item 2b. Regra escolhida pelo titular na série 7, pergunta 8; fonte literal na seção 13. A identificação sem frases e a linha de fecho corrigem o detalhe do preparo conforme A012-1 e a consolidação do ciclo 012, que seguem o texto mostrado ao titular. A unidade de tamanho não foi definida nessas fontes; não há medição validada aqui (parecer Anthropic do ciclo 012, seção 5; A009-25).
5. **A impressão digital conforme o acesso** (série 4, resposta 9; decisão 0004; ciclo 008, G3.1):
   - **Com internet e sem hbn, na revisão por cópia na tela (navegador ou celular):** a IA usa sua ferramenta de execução de código na nuvem, quando disponível, e as revisoras conferem do mesmo jeito. Esse recurso depende de serviço externo e só se aplica ao caminho conectado. Mesmo quando as duas revisoras conferem os hashes assim, o resultado segue a regra 9.3, item 2b: sem 🤝 e sem destravar ato sem volta (série 4, resposta 9; ciclo 008, G3.1; A009-2 e A009-11).
   - **Com hbn, com ou sem internet, ainda não construído:** o programa deverá calcular e conferir a impressão digital no próprio computador, sem site ou serviço externo, com fonte na fala literal "A solução deve se resolver localmente." (série 5, resposta 6; A010-5; decisão 0004, precisão sobre o resumo confirmado; ciclo 008, G3.1 e G3.2; A009-20; regra comum da especificação).
   - **Em qualquer computador sem hbn, com ou sem internet, havendo terminal:** quem tem acesso, inclusive a IA, pode calcular e conferir com o comando do sistema (por exemplo, `shasum` no Mac). O parecer declara "conferido pelo comando do sistema, não pela ferramenta hbn". É local, sem nuvem; como a própria IA pode rodar e relatar, não vale como prova forte, não dá 🤝 nem destrava ato sem volta. Regra escolhida pelo titular na série 7, pergunta 7 (A009-18; fonte literal na seção 13).
   - **Sem hbn e sem acesso a comando do sistema nem ferramenta de código:** o pacote leva nome, versão, tamanho e a primeira e a última frase; a revisora escreve "HASHES: não conferidos por ferramenta". A revisão serve para lapidar e decidir, mas **não dá 🤝 nem destrava ato sem volta** (série 4, resposta 9; série 7, pergunta 7; ciclo 008, G3.1; regra 9.3, item 2b). No pacote em partes, prevalece 7b.4: a identificação de cada parte e a do conjunto, inclusive o manifesto enviado, não antecipam as frases que a revisora deve extrair do conteúdo. A cópia das frases para comparação fica só no registro separado de quem envia. Hashes de cada parte e do pacote inteiro só entram quando calculados por ferramenta ou comando do sistema, com a declaração do caminho usado (série 7, perguntas 7 e 8; A012-1).
   - Nenhuma IA escreve um código de impressão digital que não calculou com ferramenta ou comando do sistema (série 4, resposta 9; mudança escolhida pelo titular na série 7, pergunta 7; depende do novo "aprovado" deste módulo).
6. **O bastão:** só uma IA por vez escreve no livro-razão e no `estado.md`. Com a ferramenta, a posse do bastão é verificável e a escrita passa por ela (especificação da ferramenta, requisito B). Sem a ferramenta, o bastão é regra escrita, e isso está declarado.
7. Cada IA escreve somente no único arquivo que o prompt autoriza, dentro do plano do ciclo; isso não libera a árvore `hbn/` inteira. As fontes protegidas — `hbn/decisoes/`, os `.md` diretamente em `hbn/entrevistas/`, `hbn/entrevistas/originais/`, `hbn/revisoes/`, `hbn/entregas/aprovado-*` e `hbn/entregas/revisado-ciclo-*/` — só recebem gravações pela ferramenta: somente os `.md` diretamente em `hbn/decisoes/` admitem acréscimos com o trecho anterior preservado; todos os demais arquivos sob essa pasta, inclusive outros formatos e subpastas, ficam fixos. Para os `.md` diretamente em `hbn/entrevistas/`, a classificação proposta é acréscimo, preservando o trecho anterior; depende de novo "aprovado". Originais, todos os arquivos de revisão e cópias aprovadas ou revisadas não são reescritos, e novos registros fixos usam novos arquivos, conforme G.1(b) e E.2 da especificação. Essa proteção ainda não existe (A009-8; A010-12; G11-1; G12-1; A012-3; G13-2; A013-3).
8. **Oficina e transporte:** a construtora escreve somente na oficina autorizada, já com os links relativos ao lugar final. A orquestradora copia sem mudar nenhuma letra, registra no livro a impressão digital antes e depois e confere os links no lugar final. Se algum arquivo mudar, para e avisa o titular. A trava da pasta da construtora continua. Regra escolhida pelo titular na série 7, pergunta 2; fonte literal na seção 13 (G9-1/A009-7).

## 8. Registro em disco: a mesma árvore em todo projeto

Série 1, resposta 12; as pastas de cópias aprovadas e revisadas são explicitadas pelo achado A010-12:

```
<projeto>/hbn/
├── LEIA-PRIMEIRO.md          o que é este projeto, onde escrever, como retomar
├── estado.md                 gerado do livro: onde está, quem tem o bastão, próxima ação
├── livro-razao.jsonl         uma linha por ato: n, quando, quem, família, ato, texto, alvo, hash do alvo, elo anterior, elo
├── entrevistas/
│   ├── serie-001.md          leitura humana da série
│   └── originais/            perguntas, alternativas e respostas exatas, com origem
├── decisoes/
│   └── 0001-<tema>.md        fala literal, interpretação separada, confirmação, alcance e origem verificável
├── revisoes/
│   └── <ciclo>/              PEDIDO.md, PROMPT-<familia>-NN.md (salvos antes do envio), um parecer integral por família, CONSOLIDACAO.md
└── entregas/
    ├── aprovado-ciclo-*/    cópias aprovadas preservadas (decisão 0006; A010-12)
    ├── revisado-ciclo-*/    cópias revisadas preservadas para comparação (A010-12)
    └── <ciclo>.md            o que foi entregue, onde ver, o que falta
```

**Medição do peso** (série 1, resposta 2): cada ciclo registra quantas vezes o titular teve de agir, as paradas desnecessárias, os bloqueios injustos, as violações das IAs e o tempo do pedido à entrega. Toda quarta isso é mostrado.

**Página gerada** (série 1, respostas 6 e 8): uma página gerada do livro lista, por ciclo, os pareceres integrais de cada família, além dos links no chat; e mostra um **aviso quando passa uma semana sem evolução**. (Achado F3 da OpenAI, ciclo 003: esses dois pontos tinham sumido.)

### 8.1 Antes da primeira âncora
Um projeto novo nasce **sem âncora**: o livro existe, mas nenhum trecho foi assinado pelo titular. Nesse estado, a ferramenta diz "corrente íntegra, ainda sem âncora" e não anuncia integridade autenticada. A primeira assinatura cria a primeira âncora. Trechos posteriores à última âncora ficam marcados "ainda não ancorados". **A âncora assina o hash completo do último elo**, com a identidade do livro e o número do registro; o número sozinho não basta (contradição C3.2 da OpenAI, ciclo 003). (Achado de uso da OpenAI, ciclo 002.)

## 9. Validação de pares (regra inviolável)

> "uma IA que construa o conteúdo que está sendo construído não seja as mesmas outras duas de outras duas famílias que o revisem" (titular, 22/11)

### 9.1 Papéis
- Com várias IAs: o **orquestrador** planeja e entrevista; a **construtora** (outra IA) constrói; **duas revisoras** de outras duas famílias revisam; o orquestrador consolida. Quem planeja não implementa (decisão 16).
- **Arranjo escolhido para este dossiê:** "A OpenAI escreve; Google e Claude novo revisam (Recomendado)" ([série 6, resposta 2](hbn/entrevistas/originais/serie-006-original.json)). A orquestradora Anthropic entrevista e planeja; a OpenAI constrói; Google e uma sessão nova de Claude revisam. A alternativa aceita declara a troca: "Troca: a família de quem planejou revisa a execução do próprio plano." O arranjo se limita a este dossiê; estendê-lo a todo projeto continua com o titular numa série seguinte: a série 7 não perguntou essa extensão (A010-9). A revisora da família da orquestradora não recebe a entrevista nem o contexto do plano, nem memória persistente; essa separação fica no recibo previsto em A.2 da especificação (A009-1 e A009-9). O canal Claude escolhido é um processo separado, somente de leitura e com registro próprio, conforme a [decisão 0007](hbn/decisoes/0007-canal-da-revisora-claude.md).
- Com uma só IA construtora: ela não consolida sozinha. Toda mudança feita depois dos pareceres vai a um **novo ciclo de revisão** sobre os novos hashes.

### 9.2 Como as revisoras são chamadas
> "Quero que ao  usar com uma ia  o programa já faça a validação das outras duas automaticamente.  ( ou com integração, ou com o instruções na tela "abra a IA xxx na pasta Tal e cole yyy) ." (titular, série 3, resposta 10; A010-3)

Ao fim de um ciclo, a validação pelas outras duas famílias acontece **sozinha**:
- **canal direto**, quando a revisora pode ser chamada pelo programa. O arranjo registrado deste dossiê usa três famílias: Codex/OpenAI constrói, Gemini/Google pelo `agy` revisa com modelo fixo, e Claude/Anthropic revisa em processo separado; a orquestradora Anthropic planeja. A disponibilidade é reconferida antes da chamada, pela regra 7b.1 (série 6, resposta 2; decisões 0005 e 0007; A009-21);
- **cópia na tela**, quando não pode: "abra a IA X na pasta Y e cole este texto", com o estado "ainda não entregue" até chegar a prova (7b.1).
O "aprovado" do titular para chamar as revisoras cobre um conjunto fixo de destinos e hashes do ciclo, com consumo único. Trocar de revisora muda o destino e exige novo "aprovado" (especificação C.1 e C.2; A009-14).

**Com internet ou no modo isolado previsto** (decisão 0004): com internet, as revisoras podem ser serviços na nuvem (como hoje). No modo isolado, ainda não construído, construtora e revisoras deverão ser IAs locais de três famílias diferentes (ciclo 008, G3.3 e G3.4). A regra é a mesma nos dois casos: duas famílias revisoras, diferentes entre si e da construtora. O arranjo da orquestradora e de uma revisora da mesma família foi escolhido para este dossiê, com a troca literal registrada em 9.1; sua extensão a todo projeto, inclusive isolado, não está decidida e continua com o titular numa série seguinte; não foi perguntada na série 7 (série 6, resposta 2; A010-9). A proteção contra pareceres falsos (recibo, quem chama a revisora, quem pode gravar o parecer) está na especificação da ferramenta, requisito A.

### 9.3 Uma regra só para o resultado
Série 3, resposta 4: "Dois ok, nenhum bloqueio grave". Para "ok", o titular escolheu "A Sem alto nem médio (Recomendado)"; para "falha de segurança grave", "A Alto marcado de segurança (Recomendado)" ([série 6, respostas 15 e 16](hbn/entrevistas/originais/serie-006-original.json); A009-6). Portanto, "ok" não tem achado alto nem médio, e falha grave é achado alto marcado pela revisora como de segurança. Baixo não impede "ok" e vai para a próxima versão; um baixo aberto por três ciclos vai ao titular decidir (texto da alternativa aceita na resposta 15; A009-6).
1. O resultado só sai quando **todas as revisoras configuradas entregaram parecer válido** (ou foram substituídas pela regra 9.4). Antes disso: 🔍 pendente. (Série 4, resposta 2: confirmado pelo titular.)
2. **Aprovado (🤝):** com a ferramenta hbn e autor conhecido (série 6, resposta 12; A009-10 e A009-11), pelo menos **dois "ok"** de duas famílias diferentes entre si e da construtora, sobre os mesmos hashes, **e nenhuma revisora apontou falha de segurança grave** que continue aberta.
2a. **Autor desconhecido, com hbn:** depois que todas as revisoras entregarem parecer válido (item 1), pelo menos dois "ok" de famílias diferentes entre si, sobre os mesmos hashes e sem falha de segurança grave aberta, dão o resultado "revisado por duas famílias (autor desconhecido)", nunca 🤝 (série 6, resposta 12; A009-10). O conteúdo de uma construtora local ainda fora da tabela G.4 segue essa mesma trava, nunca 🤝 até sua família entrar na tabela (G10-1; série 6, respostas 12, 19 e 20; especificação A.1c).
2b. **Revisado sem a ferramenta hbn** (regra 7b.5): pelo menos dois "ok" de duas famílias elegíveis, sobre o mesmo pacote identificado, e nenhuma falha de segurança grave aberta. Abrange a conferência por comando do sistema, declarada conforme 7b.5 (série 7, pergunta 7), e duas revisoras que conferiram hashes com a ferramenta de código da própria IA, uma que conferiu e outra que não, ou nenhuma que conferiu; cada parecer declara fielmente o que conferiu. Vale para o conteúdo e as decisões, mas **nunca dá 🤝 e nunca destrava um ato sem volta**. No chat, aparece como "revisado sem a ferramenta hbn (não verificado — só nesta conversa)"; no disco, "revisado sem a ferramenta hbn (não verificado — sem a ferramenta hbn)". Se o autor for desconhecido, o resultado usa "revisado por duas famílias (autor desconhecido)", com o rótulo correspondente ao chat ou ao disco e os mesmos limites. (A009-10, A009-11, A009-22 e A009-23; série 6, resposta 12; preserva o par misto de U005-1 e os limites de U004-1/Google 3.1 do ciclo 004.)
3. **Devolvido (⚖️):** qualquer outro caso. Com duas revisoras, isso significa que qualquer "devolver" devolve. Com três ou mais, um "devolver" sem falha de segurança grave não impede a aprovação, e os pontos dele vão para a próxima versão.
4. **Parecer válido** é o que confere os hashes do pacote (ou declara que não conferiu, pela regra 7b.5), segue o formato e vem de família elegível. No pacote em partes, exige também o recebimento da última parte e a repetição correta da primeira e da última frase retiradas do conteúdo de cada parte, sem cópia da identificação, e da linha "fim da parte k de N", conforme 7b.4 (série 7, pergunta 8; A012-1).

**Limite de 2a e proposta ao titular:** a resposta 12 da série 6 decidiu "nunca 🤝", mas não decidiu se o resultado de autor desconhecido conta como ciclo revisado para envio ao GitHub privado ou destrava ato sem volta. Proposta ainda para uma série seguinte, pois a série 7 não perguntou esse alcance: que ele não conte para esse envio nem destrave esse ato. A proposta ainda não é regra; o que vai além de "nunca 🤝" continua sem decisão (A010-6).

### 9.4 Impasse, indisponibilidade e mais revisoras (série 3, respostas 2, 3 e 4)
- **Exigências opostas por 2 rodadas:** a divergência vira pergunta do Entreviste-me ao titular, com os argumentos das duas famílias lado a lado; a decisão é registrada.
- **Revisora indisponível:** a IA avisa e o titular escolhe: esperar, ou substituir por outra família elegível (diferente da construtora e da outra revisora). Nunca a família construtora.
- Silêncio, prazo vencido ou o "aprovado" do titular não substituem um parecer.

**Forma confirmada e três perguntas futuras:** a série 7, pergunta 1, confirmou os itens 2, 3, 5, 7, 8, 9 e 11 da lista do preparo: nomes dos arquivos da construtora e do prompt, nomes e conferência da ata, fotografia do dossiê antes e depois, pasta de versões revisadas, rótulo de disco sem hbn, nome do resultado 2b e rodada "mantenho/mudo". Os itens 8 e 9 mudam texto aprovado e continuam sujeitos ao novo "aprovado" do módulo. Os itens 4 (programa Claude à parte na prática), 6 (hora do relógio) e 10 (três listas de comandos) viram perguntas próprias numa série seguinte; este rascunho não decide esses pontos. A nota final do preparo corrige a leitura sobre horas repetidas: o relógio é lido a cada linha, e um lote pode cair no mesmo segundo. Essa correção de relato não responde à pergunta futura. (Série 7, pergunta 1; preparo, lista e nota final; decisão 0006.)

## 10. O "aprovado"

Série 1, resposta 4, e série 3, resposta 6: Touch ID no Mac, por programa próprio do `hbn` em Rust, com a janela do sistema mostrando o resumo do que é aprovado.

**O que é assinado:** projeto, ciclo, tipo de ato, destino, arquivos com hashes, **o hash completo do último elo do livro** (com a identidade do livro e o número do registro), um identificador único e a validade. A janela mostra esse resumo antes de pedir o dedo. A ferramenta só executa se tudo bater na hora do ato, e **cada aprovação é consumida uma única vez** (especificação da ferramenta, requisito C).

**Resultado desconhecido:** se o ato foi disparado e não se sabe se aconteceu (queda, sem resposta), a ferramenta registra "resultado desconhecido", bloqueia qualquer repetição e não fecha o ciclo (🟢) até o titular confirmar o que aconteceu. (Achado S3 da OpenAI, ciclo 003.)

O parágrafo acima foi restaurado literalmente do Entreviste-me r10, seção 10, [aprovado pelo titular](hbn/entregas/aprovado-ciclo-006/MODULO-ENTREVISTE-ME-aprovado.md) na decisão 0006. É a mesma regra restaurada em C.3 da especificação; trocá-la depende de novo "aprovado" do titular (A010-1).

**Chaves do titular:** cada chave pública entra no livro com o seu "aprovado" e segue junto à cópia no GitHub privado. No cadastro, a janela do sistema mostra a impressão digital; o titular a anota em papel guardado em casa. Em dúvida, vale esse papel; nenhuma IA escreve essa referência. Regra escolhida pelo titular na série 7, pergunta 3 (fonte literal na seção 13; especificação D.6).

**Troca, conserto ou perda do Mac:** na troca planejada, inclusive antes de mandar o Mac ao conserto, o titular confere a impressão digital da chave nova nas duas telas; a antiga assina a nova com Touch ID. No caso de Mac perdido, a chave nova só entra com a confirmação do titular na janela do sistema do Mac novo, aberta pela ferramenta, e o livro guarda para sempre "chave nova sem assinatura da anterior". A janela mostra a impressão para a anotação em papel. Essa entrada sem assinatura anterior é uma exceção escolhida pelo titular na série 7, pergunta 4; muda a regra aprovada de chave e depende de novo "aprovado" deste módulo. A marca torna a ruptura visível; não promete impedir fraude sozinha. A ferramenta e esse procedimento ainda não existem (decisão 0006; fonte literal na seção 13; preparo, pergunta 4, alternativa A; especificação D.7). O caso antes do conserto vem do preparo, pergunta 4, alternativa A: "**Troca planejada** (vale também antes de mandar o Mac ao conserto)"; é aplicado aqui conforme o pedido do ciclo 014 (A013-2). O original abrevia a alternativa em "Troca planejada" e "Mac perdido"; não contém aquele complemento. O preparo também menciona "**Mac perdido, ou consertado sem passagem:**", mas o original não explicita o segundo caso: o retorno do conserto sem passagem de chave fica como limite declarado, vai ao titular; esta redação não autoriza cadastrar chave nesse caso. Não se acrescenta senha ao fluxo. Fora do Mac, o canal humano com hbn é o de D.5 da especificação, sem estender a exceção de Mac perdido (A013-2; preparo e original, pergunta 4; G12-2).

**Em outros sistemas e no celular** (decisão 0002; série 4, resposta 7): com o programa hbn em Windows ou Linux, ficam ativas todas as proteções que não dependem do dedo (pareceres, bastão, livro sem restauração antiga, marcadores, prompts salvos); só o "aprovado" biométrico vira ato feito pelo próprio titular, ou chave física quando houver, e a tela diz "sem biometria". Sem o programa (navegador, celular), o ato sem volta é sempre feito pelo titular. Até o programa existir, isso vale também no Mac.

**Atos feitos por fora da ferramenta** (série 4, resposta 8): a garantia só vale se a IA roda dentro de uma barreira (a membrana) que impede escrever fora do plano e faz os atos protegidos passarem pelo hbn. Sem barreira provada, o protocolo diz na tela: "a garantia cobre só o que passa pelo hbn".

**Atos que exigem "aprovado":** publicar; enviar ao **GitHub público**; DNS; senha, chave ou conta; dinheiro; apagar; mudar regra do protocolo; instalar ou mudar configuração persistente. **Enviar ao GitHub privado de desenvolvimento**, com o ciclo já revisado, a IA faz e avisa (série 1, resposta 7). (Achado C4 da OpenAI, ciclo 002.)

Envio ao GitHub e publicação externa dependem de conexão; ficar isolado não dispensa o "aprovado" próprio para publicar nem o tratamento de resultado desconhecido. As pendências seguem a seção 11 (ciclo 008, U008-1 e G3.4).

## 11. GitHub e publicação

Série 1, respostas 7 e 8: dois repositórios por projeto: o privado de desenvolvimento recebe cada ciclo revisado (a IA envia e avisa); o público só recebe versões com "aprovado", nunca histórico bruto. Publicação semanal, na quarta. Para o resultado de autor desconhecido, o alcance de "ciclo revisado" ainda depende da decisão descrita em 9.3, depois do item 4 (A010-6).

O envio ao GitHub depende de internet e de acesso ao repositório remoto; a publicação externa também depende de conexão. Sem conexão, o registro local distingue **revisado localmente** de **enviado/publicado** e guarda o envio e a publicação como pendências. Uma quarta-feira sem conexão mantém a publicação pendente, sem declará-la realizada. A sincronização pendente não impede continuar o trabalho local, respeitadas as demais condições de revisão; sem ferramenta, continuam os limites de 7b.5 e 9.3 (decisão 0004; ciclo 008, U008-1 e G3.4).

Quando a conexão voltar, o envio ao privado segue a regra do ciclo revisado; a publicação e o envio ao público continuam exigindo o "aprovado" específico da seção 10. Se uma tentativa tiver ficado com resultado desconhecido, aplica-se a regra única da seção 10 e do requisito C.3 da especificação (série 1, resposta 7; ciclo 008, U008-1; A009-17).

**Publicação pendente:** na volta da conexão, o privado recebe os ciclos revisados; o público espera a quarta seguinte à volta; se a conexão voltar numa quarta, é essa mesma quarta. Nessa quarta, o titular dá o "aprovado" para uma só publicação, com a nota "inclui a semana de [data], não publicada por falta de conexão". Regra escolhida pelo titular na série 7, pergunta 5, e precisada pela resposta 9 do complemento: "A A mesma quarta (Recomendado)"; fontes literais na seção 13, preparo, alternativa A, e A012-7. Não se reaproveita aprovação consumida nem se ignora resultado desconhecido (seção 10).

**Livros que avançaram separados em duas máquinas:** a ferramenta para, não junta nada e mostra onde se separaram. Com o "aprovado", o titular escolhe qual continua; o outro fica guardado intacto. O que dele ainda valer entra no livro escolhido como registro novo, com origem e nova revisão pelas duas famílias. O preparo prevê registrar no livro que continua a impressão digital do trecho guardado. Regra escolhida pelo titular na série 7, pergunta 6; fonte literal na seção 13 e preparo, alternativa A (A009-19; especificação D.8). O procedimento ainda não existe.

Na escolha, a ferramenta mostra os dois elos finais e o estado de âncora de ambos; o estado protegido fora de `hbn/` só é atualizado após o "aprovado" do titular para o livro escolhido (G12-2; especificação B.3/D.2/D.8). Assina a chave da máquina onde o titular está decidindo, desde que esteja na ficha do livro escolhido, com assinatura da anterior ou com a marca "chave nova sem assinatura da anterior"; a ferramenta mostra qual chave está assinando. Escolha literal: "A A da máquina onde está (Recomendado)" (série 7, resposta 10 do complemento; fonte literal completa na seção 13; A012-7). Se a chave da máquina atual não constar na ficha do livro escolhido, a assinatura é recusada; não há saída decidida nas respostas 4, 6 e 10 para esse impasse, inclusive se a outra máquina estiver perdida. É limite declarado, vai ao titular. Não se presume cadastro nem troca de máquina como solução autorizada (G13-1; A013-4; série 7, pergunta 10).

**Limite ainda com o titular:** a divergência entre a máquina e o repositório privado continua sem procedimento decidido. A pergunta 6 mostrada ao titular tratou de duas máquinas; não estendo essa resposta ao outro caso (A012-6; original da série 7; preparo, pergunta 6).

## 12. O que precisa estar pronto antes de lançar (alunos e usehbn.org)

1. Este módulo e a especificação da ferramenta aprovados (🤝) por duas famílias diferentes entre si e da família construtora (regra 9.3; G9-2/A009-1).
2. O texto do Entreviste-me para colar (navegador e celular), escrito do zero com máximo critério, em português e inglês. **Ainda não existe.**
3. Teste com uma pessoa real, do começo ao fim, nos dois caminhos (instalado e sem instalar, inclusive no celular), e retomada por outra IA.
4. Página no usehbn.org explicando o método em detalhe.
5. A ferramenta `hbn` (núcleo em Rust), com os testes da especificação de segurança passando.
6. O "aprovado" do titular.

## 13. Fontes literais da série 7

Fonte: [original da série 7](hbn/entrevistas/originais/serie-007-original.json). Os blocos 1 a 8 abaixo copiam o enunciado, a alternativa escolhida e o texto dessa alternativa. Os blocos 9 e 10 preservam a primeira pergunta e a pergunta refeita, incluindo as alternativas não escolhidas. As dez escolhas A, incluindo as respostas 9 e 10 do complemento e suas repetições, constam de `resultado.resposta_bruta`; a aplicação fora das citações é a redação deste rascunho. As propostas antes sem fonte anterior são identificadas como escolhidas pelo titular na série 7, pergunta N, e continuam sujeitas à revisão e ao "aprovado" do módulo (série 6, resposta 5; decisão 0006). Os detalhes indicados vêm do [preparo da série 7](hbn/entregas/preparo-serie-007/PREPARO-SERIE-007.md).

**Correção do registro (A013-1):** a orquestradora fez primeiro as perguntas 9 e 10 com 2 e 3 alternativas, contra a regra 4.3 do Entreviste-me aprovado. Elas foram refeitas com cinco alternativas: A a D e o campo livre E; as respostas foram as mesmas. A [série 7, seção "Perguntas 9 e 10 refeitas"](hbn/entrevistas/serie-007.md#perguntas-9-e-10-refeitas-achado-a013-1-do-ciclo-013) registra isso; o original guarda a primeira rodada nos blocos 5671/5672 e a repetição nos blocos 5825/5826. O JSON lista A a D na repetição; o campo livre E é descrito no registro da série, sem texto próprio de alternativa no JSON. Não se inventa uma transcrição de E.

### Pergunta 1

Pergunta literal (bloco de origem 5410):

> Série 7, pergunta 1. A lista das 10 regras que a IA escreveu sem você escolher (nomes de arquivos, ata, programa Claude à parte, fotografia do dossiê, hora do relógio, pasta das versões anteriores, rótulo novo, nome novo do resultado sem ferramenta, listas de comandos, rodada mantenho/mudo): o que você faz com elas?

Alternativa escolhida (resposta de origem 5413):

> A Confirma; 3 viram pergunta (Recomendado)

Texto literal da alternativa:

> Ficam confirmados os itens de forma (nomes, pastas, passos, rótulo e nome novos, que ainda passam pelo seu aprovado do módulo). Viram perguntas próprias os 3 em que a prática não bate com o texto: o programa Claude à parte (tem terminal, recebe o e-mail), a hora do relógio e as três listas de comandos.

### Pergunta 2

Pergunta literal (bloco de origem 5410):

> Série 7, pergunta 2. A cópia de trabalho (oficina): a construtora escreve só lá e eu trago os arquivos para o lugar final. No ciclo 009 os links quebraram nesse transporte. Como fica?

Alternativa escolhida (resposta de origem 5413):

> A Oficina + cópia com prova (Recomendado)

Texto literal da alternativa:

> A construtora escreve na oficina já com os caminhos finais; eu copio sem mudar nenhuma letra, gravo no livro a impressão digital antes e depois e confiro os links no lugar final; se algo mudar, paro e aviso. Como o entregador que fotografa o móvel antes e depois. A trava do Codex continua.

### Pergunta 3

Pergunta literal (bloco de origem 5410):

> Série 7, pergunta 3. Onde fica a ficha de firma (chave pública) das suas chaves, para que assinaturas antigas continuem conferíveis daqui a 5 anos, mesmo que o Mac de hoje tenha sumido?

Alternativa escolhida (resposta de origem 5413):

> A Livro + cópia + papel seu (Recomendado)

Texto literal da alternativa:

> Cada chave pública entra no livro com seu aprovado e vai junto ao GitHub privado; no cadastro a janela do sistema mostra o código dela e você anota num papel em casa. Em dúvida, vale o seu papel. Nenhuma IA escreve essa referência; uma anotação a cada chave nova.

### Pergunta 4

Pergunta literal (bloco de origem 5410):

> Série 7, pergunta 4. Quando você troca de Mac, manda consertar ou perde o Mac, como entra a chave nova sem que uma IA cadastre a dela no seu lugar?

Alternativa escolhida (resposta de origem 5413):

> A Antiga assina; senão, marca (Recomendado)

Texto literal da alternativa:

> Troca planejada: o Mac antigo assina a chave nova com seu Touch ID, depois de você conferir o código nas duas telas. Mac perdido: a chave nova só entra com sua confirmação na janela do sistema do Mac novo, e o livro grava para sempre "chave nova sem assinatura da anterior". Sem custo; exceção à regra de chave que você estaria criando.

### Pergunta 5

Pergunta literal (bloco de origem 5430):

> Série 7, pergunta 5. Ficou sem internet e a quarta-feira passou sem a publicação semanal. Quando a conexão volta, quando sai a publicação pendente?

Alternativa escolhida (resposta de origem 5431):

> A Na quarta seguinte (Recomendado)

Texto literal da alternativa:

> O privado recebe os ciclos na volta; o público espera a quarta seguinte, com seu aprovado, numa publicação só com a nota "inclui a semana de [data], não publicada por falta de conexão". Mantém a regra semanal sem exceção; o público pode esperar quase duas semanas.

### Pergunta 6

Pergunta literal (bloco de origem 5430):

> Série 7, pergunta 6. O livro-razão de um projeto avançou separado em duas máquinas (por exemplo, MacBook isolado numa fazenda e iMac no escritório). Quando se reencontram, o que acontece?

Alternativa escolhida (resposta de origem 5431):

> A Parar e você escolhe (Recomendado)

Texto literal da alternativa:

> A ferramenta não junta nada e mostra onde se separaram. Com seu aprovado você escolhe qual livro continua; o outro fica guardado intacto, e o que dele ainda valer entra de novo como registro novo, revisado. Nada some, a corrente continua inteira.

### Pergunta 7

Pergunta literal (bloco de origem 5430):

> Série 7, pergunta 7. Num computador sem o programa hbn, o comando de impressão digital que já vem no sistema (shasum no Mac) pode servir para conferir que as revisoras leram o mesmo texto?

Alternativa escolhida (resposta de origem 5431):

> A Sim, declarado, sem 🤝 (Recomendado)

Texto literal da alternativa:

> Em qualquer computador sem hbn, quem tem terminal roda o comando e o parecer diz "conferido pelo comando do sistema, não pela ferramenta hbn". Sem 🤝 e sem ato sem volta. Local, sem nuvem; é a própria IA que roda, então não vale como prova forte.

### Pergunta 8

Pergunta literal (bloco de origem 5430):

> Série 7, pergunta 8. Quando o pacote de revisão não cabe numa IA gratuita do celular (a colagem é cortada ou ela avisa que não consegue ler tudo), o que o useHBN faz?

Alternativa escolhida (resposta de origem 5431):

> A Partes numeradas (Recomendado)

Texto literal da alternativa:

> O pacote vai em "parte 1 de N"... cada uma identificada; a revisora só dá o parecer depois da última e repete a primeira e a última frase de cada parte; se errar, o parecer não vale. Mantém o "nunca um resumo"; não prova que leu o miolo, e se passar da memória total não resolve.

### Pergunta 9 — primeira vez, com desvio da regra 4.3 (A013-1)

Pergunta literal (bloco de origem 5671):

> A publicação pendente sai "na quarta seguinte à volta da conexão" (série 7, resposta 5). Se a conexão voltar justamente numa quarta-feira, qual quarta vale?

Alternativa escolhida (resposta de origem 5672):

> A A mesma quarta (Recomendado)

Texto literal da alternativa escolhida:

> Se voltou na quarta, a publicação sai nesse mesmo dia, com o seu aprovado. Mais simples e o público não espera mais uma semana.

Alternativas não escolhidas, com rótulo e texto literais:

> B A quarta da semana seguinte

> Volta na quarta: espera a próxima quarta. Dá tempo de conferir com calma o que acumulou; o público espera mais uma semana.

### Pergunta 9 — refeita com cinco alternativas (A013-1)

Pergunta literal (bloco de origem 5825):

> Pergunta 9, refeita com as cinco alternativas. Origem: na série 1 você escolheu publicação semanal na quarta; na série 7, resposta 5, a publicação que ficou pendente sai "na quarta seguinte à volta da conexão". Antes você respondeu "a mesma quarta" com só duas alternativas. Se a conexão voltar justamente numa quarta-feira, qual quarta vale?

Alternativa escolhida (resposta de origem 5826):

> A A mesma quarta (Recomendado)

Texto literal da alternativa escolhida:

> Voltou na quarta: a publicação pendente sai nesse mesmo dia, com o seu aprovado. Simples; o público não espera mais uma semana. Troca: menos tempo para conferir o que acumulou.

Alternativas não escolhidas, com rótulo e texto literais:

> B A quarta da semana seguinte

> Voltou na quarta: espera a próxima. Dá uma semana para conferir com calma; o público espera mais.

> C Mesma quarta até um horário

> Sai no mesmo dia se a conexão voltar antes de um horário que você fixa (por exemplo, meio-dia); depois disso, na semana seguinte. Equilíbrio; o horário seria escolha sua.

> D Perguntar naquele dia

> Ao voltar numa quarta, a IA pergunta "hoje ou na próxima quarta?". Você decide conforme o caso; uma pergunta a mais.

E era o campo livre, conforme `hbn/entrevistas/serie-007.md`, seção "Perguntas 9 e 10 refeitas"; não há descrição separada no JSON. A resposta A foi mantida (A013-1).

### Pergunta 10 — primeira vez, com desvio da regra 4.3 (A013-1)

Pergunta literal (bloco de origem 5671):

> Dois livros que avançaram separados (série 7, resposta 6): você escolhe com o seu "aprovado" qual livro continua. Se durante o isolamento uma das máquinas trocou de chave, qual chave assina essa escolha?

Alternativa escolhida (resposta de origem 5672):

> A A da máquina onde está (Recomendado)

Texto literal da alternativa escolhida:

> Assina a chave da máquina em que você está decidindo, desde que ela esteja na ficha do livro escolhido (com assinatura da anterior ou com a marca "chave nova sem assinatura da anterior"). A ferramenta mostra qual chave está assinando.

Alternativas não escolhidas, com rótulo e texto literais:

> B As duas chaves

> A escolha só vale com o aprovado nas duas máquinas, uma de cada lado. Mais forte; exige as duas máquinas presentes.

> C Pergunta própria depois

> Fica como limite declarado e vira pergunta numa série de segurança.

### Pergunta 10 — refeita com cinco alternativas (A013-1)

Pergunta literal (bloco de origem 5825):

> Pergunta 10, refeita com as cinco alternativas. Origem: na série 7, respostas 4 e 6, a chave antiga assina a nova (sem a antiga, marca permanente) e você escolhe com o seu aprovado qual livro continua quando dois livros avançaram separados. Antes você respondeu com só três alternativas. Se durante o isolamento uma das máquinas trocou de chave, qual chave assina a escolha do livro?

Alternativa escolhida (resposta de origem 5826):

> A A da máquina onde está (Recomendado)

Texto literal da alternativa escolhida:

> Assina a chave da máquina em que você decide, desde que ela esteja na ficha do livro escolhido (com assinatura da anterior ou com a marca "chave nova sem assinatura da anterior"); a ferramenta mostra qual chave assina. Uma máquina basta.

Alternativas não escolhidas, com rótulo e texto literais:

> B As duas chaves

> A escolha só vale com o aprovado nas duas máquinas, uma de cada lado. Mais forte; exige as duas máquinas presentes.

> C A chave de antes da separação

> Assina a chave que valia antes de os livros se separarem, se a máquina dela estiver disponível; sem ela, vale a A com a marca permanente. Liga a escolha ao passado comum; pode exigir a máquina antiga.

> D Limite e série de segurança

> Fica declarado como limite e vira pergunta numa série sobre segurança, junto com o conserto do Mac. Nada decidido agora.

E era o campo livre, conforme `hbn/entrevistas/serie-007.md`, seção "Perguntas 9 e 10 refeitas"; não há descrição separada no JSON. A resposta A foi mantida (A013-1).

## 14. Fontes literais da série 6 incorporadas

As regras usadas das respostas 2, 12, 15, 16, 19 e 20 permanecem incorporadas. O módulo Auditoria Cruzada ainda não existe como nova entrega. Abaixo estão as perguntas, escolhas e textos das alternativas do [original da série 6](hbn/entrevistas/originais/serie-006-original.json), para conferir os trechos citados em 9.1/9.3 e em A/G da especificação (pedido do ciclo 012).

### Série 6, pergunta 2

Pergunta literal (bloco de origem 3601):

> Quem escreve os textos daqui para a frente? Sua decisão 16: quem planeja não implementa. Nos ciclos 001 a 007, a mesma IA (eu, Claude, família Anthropic) planejou e escreveu. Com três famílias com canal direto (Anthropic, OpenAI, Google), a conta não fecha sozinha: se eu planejo e outra família escreve, uma revisora acaba sendo da minha família, ou é preciso uma quarta.

Alternativa escolhida (resposta de origem 3603):

> A OpenAI escreve; Google e Claude novo revisam (Recomendado)

Texto literal da alternativa:

> Eu entrevisto e planejo; o Codex escreve o texto; revisam o Gemini e uma sessão nova de Claude que não viu a entrevista nem o plano. Exemplo: o engenheiro projeta, outra empresa constrói, e um fiscal da escola do engenheiro, que não viu o projeto, vistoria junto com um de fora. Ganha: quem planeja não escreve, com as três famílias que já funcionam. Troca: a família de quem planejou revisa a execução do próprio plano.

### Série 6, pergunta 12

Pergunta literal (bloco de origem 3830):

> Série 6, pergunta 12. Como se revisa um conteúdo que não foi feito dentro do protocolo (por exemplo, um aluno traz um texto feito com o ChatGPT, ou de autor desconhecido)?

Alternativa escolhida (resposta de origem 3839):

> A Declara autor; desconhecido sem 🤝 (Recomendado)

Texto literal da alternativa:

> IA conhecida: a família dela não revisa. Pessoa: duas famílias quaisquer. Desconhecido: duas famílias, e o resultado diz "revisado por duas famílias (autor desconhecido)", nunca 🤝. Proposta minha para o caso desconhecido.

### Série 6, pergunta 15

Pergunta literal (bloco de origem 3902):

> Série 6, pergunta 15. Quando cada revisora diz "ok"? (A regra usada desde o ciclo 004 foi escrita pela IA; você nunca a escolheu.)

Alternativa escolhida (resposta de origem 3903):

> A Sem alto nem médio (Recomendado)

Texto literal da alternativa:

> O baixo não impede o ok e vai numa lista para a próxima versão; um baixo aberto por três ciclos vem a você decidir (os três ciclos são proposta minha). Na triagem, o verde espera mas não é esquecido.

### Série 6, pergunta 16

Pergunta literal (bloco de origem 3902):

> Série 6, pergunta 16. O que conta como "falha de segurança grave" (a que, com três ou mais revisoras, impede a aprovação mesmo com dois ok)?

Alternativa escolhida (resposta de origem 3903):

> A Alto marcado de segurança (Recomendado)

Texto literal da alternativa:

> Em cada achado alto a revisora marca se é de segurança (marcador falso, parecer falso, ato sem volta sem aprovado, escrita fora do plano). Segue o texto da regra sem alargá-lo; um alto que não é de segurança não segura com três revisoras.

### Série 6, pergunta 19

Pergunta literal (bloco de origem 3919):

> Série 6, pergunta 19. O que conta como "família" de IA, e quem mantém a tabela de famílias? (O programa agy roda Gemini e também Claude; modelos locais novos vão chegar.)

Alternativa escolhida (resposta de origem 3921):

> A Quem treinou + tabela (Recomendado)

Texto literal da alternativa:

> Família = empresa que treinou o modelo usado, conferido no registro do programa; nunca o programa que roda. Modelo ajustado de outro conta como a família de origem; origem desconhecida não revisa. Tabela única; mudar a tabela exige duas famílias e seu aprovado.

### Série 6, pergunta 20

Pergunta literal (bloco de origem 3919):

> Série 6, pergunta 20. Um modelo novo (por exemplo, uma IA local que aparecer amanhã): quando ele pode contar como revisora?

Alternativa escolhida (resposta de origem 3921):

> A Após entrar na tabela (Recomendado)

Texto literal da alternativa:

> Pode construir e ajudar logo, mas só conta como revisora depois que a família dele estiver na tabela. Como o estagiário que redige no primeiro dia mas só assina parecer depois de registrado.
