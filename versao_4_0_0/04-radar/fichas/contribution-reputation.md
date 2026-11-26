---
titulo: Contribution reputation
slug: contribution-reputation
categoria: computacao-distribuida
estado-na-origem-maio-2026: archived
data-entrada: 2026-05-02
proxima-revisao-planejada-em-maio: 2027-05-02
licenca-target: usehbn (AGPLv3)
licenca-tecnologia: conceito; implementações variam
motivo-arquivamento: foco-estrategico-temporario
pode-reentrar-se: Conceito genérico sem implementação no radar
hbn-track: knowledge
audiencia: ambos
revisao-humana-pendente-em-maio: false
---

> **HISTÓRICO — fonte limpa, não é regra vigente.** Original de maio: sha256 `ae52cc557b12f3999ca53d6fde4362671e73917e3b1c990d50f1c0096bf8b802`. 9 linha(s) retiradas por privacidade e separação do histórico privado; 3 referência(s) de estado datada(s) para evitar leitura como atual. Veja [AVISO](../AVISO.md).


# Contribution reputation

## Por que está no radar


Está marcado como `in-radar` porque foi citado como referência, alvo ou dependência conceitual, mas ainda não há ciclo operacional dedicado. O próximo passo é decidir se merece análise comparativa mais profunda.

## Resumo da tecnologia

Tecnologia ou padrão de coordenação distribuída. Entra no radar por analogia direta com a tese de processamento distribuído de tokens: tarefas cognitivas pequenas, validação redundante, reputação e consenso. O risco principal é importar complexidade social ou operacional antes de ter protocolo suficiente.


## Convergência com os 10 princípios useHBN

| # | Princípio | Convergência | Justificativa (1-2 linhas) |
|---|---|---|---|
| 1 | Preservar antes de transformar | parcial | Contribution reputation ajuda em parte, mas depende de disciplina de uso, limites claros e validação humana antes de virar regra. |
| 2 | Documentar antes de executar | parcial | Contribution reputation ajuda em parte, mas depende de disciplina de uso, limites claros e validação humana antes de virar regra. |
| 3 | Testar antes de refatorar | sim | Contribution reputation pode reforçar este princípio quando usado como suporte explícito ao protocolo, com evidência e rastreabilidade. |
| 4 | Explicar antes de automatizar | parcial | Contribution reputation ajuda em parte, mas depende de disciplina de uso, limites claros e validação humana antes de virar regra. |
| 5 | Humano no controle por padrão | parcial | Contribution reputation ajuda em parte, mas depende de disciplina de uso, limites claros e validação humana antes de virar regra. |
| 6 | Toda evolução deve ser reversível | parcial | Contribution reputation ajuda em parte, mas depende de disciplina de uso, limites claros e validação humana antes de virar regra. |
| 7 | Nenhuma tecnologia fagocitada perde sua identidade | parcial | Contribution reputation ajuda em parte, mas depende de disciplina de uso, limites claros e validação humana antes de virar regra. |
| 8 | O protocolo importa mais que a ferramenta | sim | Contribution reputation pode reforçar este princípio quando usado como suporte explícito ao protocolo, com evidência e rastreabilidade. |
| 9 | Frameworks são descartáveis; princípios são permanentes | sim | Contribution reputation pode reforçar este princípio quando usado como suporte explícito ao protocolo, com evidência e rastreabilidade. |
| 10 | Segurança e não-regressão > velocidade | parcial | Contribution reputation ajuda em parte, mas depende de disciplina de uso, limites claros e validação humana antes de virar regra. |

## Divergências e riscos

- Risco de captura por ferramenta se Contribution reputation for promovido sem prova empírica.
- Risco de documentação alucinatória se a ficha virar premissa sem validação por fonte oficial, código real ou caso de uso local.

## O que precisa para avançar de estado

- Confirmar fontes oficiais e casos de uso mínimos.
- Definir um experimento pequeno, reversível e auditável.
- Registrar evidência objetiva no ERP da esteira correspondente.
- Obter decisão humana explícita quando a transição for `convergence-mapped` → `candidate`.

## Histórico de transições

| Data | De | Para | Motivo | Decisor |
|---|---|---|---|---|
| 2026-05-02 | n/a | in-radar | Entrada inicial no bootstrap E1 do Radar. | Codex CLI, sob spec Opus |

## Referências

- https://git-scm.com/book/en/v2/Distributed-Git-Distributed-Workflows
## Nota de arquivamento E1.1

Conteúdo da E1 mantido como referência histórica; ficha arquivada em 2026-05-02 antes de receber análise individual. Motivo: foco estratégico temporário. Reentrada permitida se o contexto mudar: Conceito genérico sem implementação no radar.

---
Texto público: AGPLv3.
