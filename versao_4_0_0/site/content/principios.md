+++
title = "Princípios P1–P14"
template = "page.html"
[extra]
state = "EM CONSTRUÇÃO"
+++

**Estado do documento:** EM CONSTRUÇÃO para a v4. P1–P13 são **VISÃO — texto herdado da v3, sem aprovação na v4** (decisão 0011, item 2). P14 está **DECIDIDO** pelo
titular, com redação ainda **proposta**. O texto integral original de maio
permanece em origem, marcado **HISTÓRICO**.

**Fonte de P1–P13:** `core/01-principios.md` da v3, seções “P1–P13” e
“Cadência de revisão”; MAPA-V4-COMPLETA, §1/A1, itens 1.01, 1.05, 1.06 e
1.09–1.12; Plano v4, §D. As declarações, axiomas, critérios e relações abaixo
foram transcritos da v3. Ajustaram-se referências históricas e termos de
privacidade. Nenhuma proposta de P14, P13 ou cadência foi promovida a regra.

## Como ler os estados

- **VISÃO — texto herdado da v3, sem aprovação na v4:** P1–P13 eram regra ativa na v3 e tinham peso constitucional igual; na v4 não valem como regra adotada (decisão 0011, item 2).
- **DECIDIDO:** escolha do titular que ainda precisa de redação, revisão ou
  promulgação; não substitui a regra herdada.
- **HISTÓRICO:** origem preservada para consulta, sem vigência própria.

A isonomia dos 13 princípios e o seu uso para avaliar tecnologias, módulos e
decisões arquiteturais por convergência constam de `core/01-principios.md`,
introdução e nota de isonomia. O mapa §1/A1, 1.01, avisa que P11–P13 aparecem
na v3 em forma condensada, sem aprovado próprio para essa forma curta.

## P1–P13 — texto herdado da v3

### P1 — Preservar antes de transformar

**Estado:** VISÃO — texto herdado da v3, sem aprovação na v4. **Fonte:** `core/01-principios.md` da v3, seção P1.

**Declaração canônica:** Todo artefato existente é preservado em estado
original antes de qualquer transformação. Cópias sanitizadas operam sobre o
original; o original fica intocado.

**Axiomas derivados:**

- Backups versionados antes de mudança estrutural
- Cópia de espelho local antes de migração
- Original sobrevive a falha da transformação

**Como verificar:** existe snapshot/backup do estado pré-transformação
recuperável sem perda?

**Materializa-se em:** Cápsulas (cópia sanitizada), Fagocitose (cada fase
preserva o estado anterior).

### P2 — Documentar antes de executar

**Estado:** VISÃO — texto herdado da v3, sem aprovação na v4. **Fonte:** `core/01-principios.md` da v3, seção P2.

**Declaração canônica:** Antes de executar mudança não-trivial, a intenção, o
escopo e o critério de sucesso ficam documentados em arquivo do repositório.
Execução sem documentação prévia é violação.

**Axiomas derivados:**

- ADR (Architecture Decision Record) precede mudança estrutural
- Plano de microdelta precede execução em ondas
- Readback vazio é execução não documentada

**Como verificar:** existe documento (ADR, plano, readback) anterior ao commit
que executa a mudança?

**Materializa-se em:** Coordenação inter-IA (mensageria + readbacks), Auditoria
Cruzada (audit-trail YAML por pedido).

### P3 — Testar antes de refatorar

**Estado:** VISÃO — texto herdado da v3, sem aprovação na v4. **Fonte:** `core/01-principios.md` da v3, seção P3.

**Declaração canônica:** Refatoração só ocorre sobre código com cobertura de
teste ativa. Refatorar sem testes verdes equivale a reescrita às escuras.

**Axiomas derivados:**

- "Trio mínimo verde" antes e depois da refatoração
- Suíte de teste é primeira coisa a estabilizar
- Testes ausentes implicam refatoração proibida até suíte existir

**Como verificar:** baseline de testes verdes documentado antes do diff de
refatoração?

**Materializa-se em:** Fagocitose (gates F2 -> F3 exigem testes verdes),
Cápsulas (validação de schema é teste).

### P4 — Explicar antes de automatizar

**Estado:** VISÃO — texto herdado da v3, sem aprovação na v4. **Fonte:** `core/01-principios.md` da v3, seção P4.

**Declaração canônica:** Toda automação tem explicação textual em documento
canônico antes de ser implementada. Comportamento automático sem explicação
humana legível é caixa-preta proibida.

**Axiomas derivados:**

- Pipelines CI/CD têm README explicativo
- Hooks de protocolo têm documento de origem
- Comando `hbn` tem `--help` que cita o documento canônico

**Como verificar:** se um humano ler apenas a documentação, ela explica o que o
automatismo faz e por quê?

**Materializa-se em:** Marcadores (vocabulário documentado), Fagocitose (cada
fase tem doc/01).

### P5 — Humano no controle por padrão

**Estado:** VISÃO — texto herdado da v3, sem aprovação na v4. **Fonte:** `core/01-principios.md` da v3, seção P5.

**Declaração canônica:** Decisões irreversíveis ou de impacto sistêmico exigem
confirmação humana explícita. IAs podem propor, executar operações reversíveis e
validar; aprovação final em pontos de risco é sempre humana.

**Axiomas derivados:**

- Operador é tiebreaker em conflito entre IAs
- Promoção para repositório público exige consentimento explícito
- Cápsula assinada exige `consent.json` com humano nomeado

**Como verificar:** existe trilha de aprovação humana para cada decisão de
impacto irreversível?

**Materializa-se em:** Cápsulas de Consentimento (humano assina), Coordenação
inter-IA (operador é tiebreaker), Auditoria Cruzada (decisão do titular após
síntese).

### P6 — Toda evolução deve ser reversível

**Estado:** VISÃO — texto herdado da v3, sem aprovação na v4. **Fonte:** `core/01-principios.md` da v3, seção P6.

**Declaração canônica:** Cada mudança tem caminho de rollback testado e
documentado. Evoluções sem reversão definida ferem o princípio, mesmo que
pareçam inofensivas.

**Axiomas derivados:**

- Rollback é testado, não presumido
- Despromoção de tecnologia (F4 -> F0) é caminho válido
- Migrations têm `down` antes de `up` ser aplicada em produção

**Como verificar:** existe procedimento documentado e exercitado de reverter a
mudança?

**Materializa-se em:** Fagocitose (despromoção via ADR), Radar (estado
`archived` permite reentrada), Cápsulas (revogação por hash).

### P7 — Nenhuma tecnologia fagocitada perde sua identidade

**Estado:** VISÃO — texto herdado da v3, sem aprovação na v4. **Fonte:** `core/01-principios.md` da v3, seção P7.

**Declaração canônica:** Quando o useHBN incorpora uma tecnologia, o contexto, a
fonte e o racional originais são preservados. A incorporação não apaga a
história do que foi absorvido.

**Axiomas derivados:**

- `lesson.md` da cápsula referencia origem
- `evidence.json` carrega refs do material original
- Histórico de transições é append-only

**Como verificar:** alguém olhando a tecnologia incorporada consegue chegar à
fonte original?

**Materializa-se em:** Cápsulas (`evidence.json` + redução não destrói
referências), Radar (histórico de transições preservado).

### P8 — O protocolo importa mais que a ferramenta

**Estado:** VISÃO — texto herdado da v3, sem aprovação na v4. **Fonte:** `core/01-principios.md` da v3, seção P8.

**Declaração canônica:** Convenções textuais e schemas formais são a camada
permanente; ferramentas que os implementam são intercambiáveis. Quando
ferramenta e protocolo divergem, protocolo vence.

**Axiomas derivados:**

- CLI `hbn` é uma implementação possível, não a única
- Cápsulas são spec textual; podem ser implementadas em qualquer linguagem
- Marcadores são labels textuais; emojis são afetação humana

**Como verificar:** o protocolo sobrevive a substituição da ferramenta de
implementação atual?

**Materializa-se em:** Marcadores (vocabulário independe de tooling), Cápsulas
(JSON + Markdown ferramenta-agnóstico), Coordenação inter-IA (arquivos no
filesystem, não daemon).

### P9 — Frameworks são descartáveis; princípios são permanentes

**Estado:** VISÃO — texto herdado da v3, sem aprovação na v4. **Fonte:** `core/01-principios.md` da v3, seção P9.

**Declaração canônica:** Adoção de framework ou biblioteca é decisão revisável
conforme contexto evolui. Os princípios constitucionais são o que não muda.
Lock-in em framework é falha de design.

**Axiomas derivados:**

- Toda dependência externa tem critério de saída documentado
- Substituição de framework é evento esperado, não trauma
- Framework arquivado vira ficha em `archived` no radar

**Como verificar:** se a dependência X for descontinuada amanhã, o useHBN
sobrevive sem reescrita massiva?

**Materializa-se em:** Radar (estado `archived` é caminho normal), P11
(Minimalismo de Cadeia herda este princípio diretamente).

### P10 — Segurança e não-regressão > velocidade

**Estado:** VISÃO — texto herdado da v3, sem aprovação na v4. **Fonte:** `core/01-principios.md` da v3, seção P10.

**Declaração canônica:** Quando há tensão entre velocidade de entrega e gates de
segurança/não-regressão, segurança vence. Onda fechada com gate de segurança
violado não é onda fechada.

**Axiomas derivados:**

- 8 vetores Glasswing (G1-G8) bloqueiam fechamento se violados
- Trio mínimo verde antes de tag de release
- Truth Barrier impede claims sem evidência

**Como verificar:** existe gate automatizado que bloqueia entrega se
segurança/não-regressão for comprometida?

**Materializa-se em:** Segurança (G1-G8 inteiro), Auditoria Cruzada (gate de
aprovação multi-IA), Fagocitose (F4 -> F5 exige >= 30 dias sem regressão).

### P11 — Minimalismo de Cadeia

**Estado:** VISÃO — texto herdado da v3, sem aprovação na v4. **Fonte:** `core/01-principios.md` da v3, seção P11.

**Declaração condensada:** Cada nova dependência adicionada ao useHBN deve
passar pelo filtro: a cadeia mínima que ela traz tem ganho desproporcional ao
seu custo de manutenção?

**Origem histórica:** arquivamento de Typer (2026-05-06) — cadeia Click+Rich+
alternatives sem ganho proporcional sobre argparse.

**Marker histórico:** HBN MINIMALIST GATE.

**Regra herdada da v3:** esta seção.
**Consulta histórica:** texto integral de maio.

### P12 — Substrato Sólido

**Estado:** VISÃO — texto herdado da v3, sem aprovação na v4. **Fonte:** `core/01-principios.md` da v3, seção P12.

**Declaração condensada:** O substrato comum dos módulos do useHBN deve ser
linguagem que oferece estabilidade de décadas, não conforto imediato. Rust é a
escolha (linguagem-base da Árvore Estável).

**Origem histórica:** inversão arquitetural do uv (2026-05-06) — se a vantagem é
Rust, o substrato deveria ser escrito em Rust direto.

**Marker histórico:** HBN SUBSTRATO GATE.

**Regra herdada da v3:** esta seção.
**Consulta histórica:** texto integral de maio.

> **Nota — sobrecarga semântica resolvida 2026-05-09:** o sentido de "regras só
> mudam após N ciclos" usado em alguns docs anteriores é agora chamado de
> **"Cadência Constitucional"** e vive como cláusula operacional do ADR-001
> (Quarta de Sanitização), não como princípio numerado novo. P12 canônico é
> exclusivamente "linguagem-base estável".

> **HISTÓRICO:** nesta nota da v3, “atual” refere-se à época da v3; ela não
> atesta o estado do código v4.
>
> **Nota — P12 e o runtime Python atual (ajuste cross-IA Codex 2026-05-10):**
> P12 orienta a Árvore Estável **futura** do useHBN. **NÃO invalida** o runtime
> Python v0.3.0 atual; runtime Python e P12 coexistem. A transição para Rust é
> processo plurianual via fagocitose (estágios Routed -> Studied -> Digested ->
> Mastered -> Contributed). Bumpar v0.3.0 para reescrever em Rust não é ação
> imediata nem prevista para próximas releases. P12 é farol de longo prazo, não
> mandato operacional.

### P13 — AI-Language-Abstraction

**Estado:** VISÃO — texto herdado da v3, sem aprovação na v4. **Fonte:** `core/01-principios.md` da v3, seção P13.

**Declaração condensada:** O operador humano é fluente em qualquer linguagem que
sua IA fala. Decisões de linguagem são tomadas para otimizar a IA como cliente
prioritário, não a ergonomia humana direta.

**Em palavras simples (explicação para este site, sem criar regra):** a pessoa decide o objetivo e confere o resultado. A IA pode traduzir entre a conversa e a linguagem do código; isso não dispensa a decisão humana nem significa que a pessoa saiba programar em toda linguagem.

**Origem histórica:** decisão do titular por Rust (2026-05-06) apesar de nunca
ter digitado Rust — IA traduz, humano supervisiona.

**Marker histórico:** HBN AI-ABSTRACTION GATE.

**Regra herdada da v3:** esta seção.
**Consulta histórica:** texto integral de maio.

## P14 — Durar além das pessoas e tecnologias e fazer o bem

**Estado: DECIDIDO pelo titular; redação proposta, ainda sem vigência como
princípio.** A fala preservada de 01/10, seção “P14”, diz literalmente:

> "P14 — Durar além das pessoas e tecnologias e fazer o bem."

A decisão 0001, item 7, registra literalmente: “7)=A. p14 entra, Pelo menos
2 IAS.” A mesma resposta permite mais IAs e fixa no mínimo duas famílias
diferentes. A fala de 01/10 também disse: “Esse é um princípio que queremos
incorporar como proposta.”

**Redação proposta pela construtora, não aprovada:** O useHBN deve buscar
durar além de pessoas e tecnologias e orientar sua evolução para fazer o bem,
mantendo as pessoas no comando. Essa frase sintetiza a fala de 01/10, seção
“P14”; ainda precisa de delimitação, evidência e aprovação.

A v3 exige, para adicionar P14+, duas incidências reais documentadas,
auditoria cruzada, decisão humana, cápsula de auditoria e nova versão
constitucional (`core/01-principios.md`, “Cadência de revisão”;
`ADR-009-constituicao-p1-p13.md`, §4). O mapa §1/A1, 1.06 e 1.09,
registra que a aplicação de todo esse rito ao P14 ainda precisa de
esclarecimento. A escolha do titular sobre duas famílias não transforma
esta proposta em regra pronta.

## Decisões pendentes de redação

- **P13 — DECIDIDO para revisão:** a fala de 01/10, seção “P13”, pede revisão
  à luz do chat como interface. A declaração condensada da v3 permanece
  acima até o rito de mudança. Fonte: fala preservada de 01/10, seção P13;
  MAPA-V4-COMPLETA, §1/A1, 1.05.
- **P5 e P14 — DECIDIDO em rodada conceitual, sem promulgação:** suspender
  ação diante de risco fundamentado de dano grave e tratar sucessão
  autorizada pelo humano. A escolha registrada foi apenas a letra das
  opções; o texto das alternativas não é fala literal do titular.
  Fonte: respostas-principios-serie-01, tabela UH-01-06/07;
  MAPA-V4-COMPLETA, §1/A1, 1.07.
- **Cadência — DECIDIDO como direção de revisão, sem alterar a regra:**
  a resposta UH-01-11 escolheu revisão contínua; o próprio registro diz
  que isso não muda a cadência anual vigente. Fonte:
  respostas-principios-serie-01, UH-01-11; MAPA-V4-COMPLETA, §1/A1, 1.10.

## Revisão dos princípios

Na v3, a revisão de P1–P13 é **anual** e fora da Quarta de Sanitização.
Mudança de redação ou novo princípio exige auditoria cruzada de pelo menos
duas famílias de IA, decisão humana após síntese, cápsula que registre o
motivo e preservação do texto anterior com `superseded-by`. A adição de P14+
exige ainda duas incidências reais documentadas. A decisão 0001, item 7,
confirmou o mínimo de duas famílias diferentes. A revisão contínua proposta
na rodada conceitual não alterou essa regra. Fontes:
`core/01-principios.md`, “Cadência de revisão”;
`ADR-009-constituicao-p1-p13.md`, §4–5; decisão 0001, item 7;
MAPA-V4-COMPLETA, §1/A1, 1.09–1.10.

## Limites desta transcrição

A tabela princípio→módulo e os exemplos de implementação da v3 indicam
relações de desenho; não provam que cada módulo ou guard esteja operacional
na v4. Em especial, a menção herdada a oito vetores Glasswing em P10
não comprova oito vetores implantados (MAPA-V4-COMPLETA, §2/A2, 2.11).
A matriz princípio→teste→responsável→exceção ainda **não existe**
(MAPA-V4-COMPLETA, §1/A1, 1.13). Os textos integrais de maio em
origem são **HISTÓRICO**.

---
*Licença: AGPLv3. Consulte o arquivo LICENSE da raiz do repositório.*
