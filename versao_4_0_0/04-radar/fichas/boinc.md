---
titulo: BOINC
slug: boinc
categoria: computacao-distribuida
estado-na-origem-maio-2026: in-radar
data-entrada: 2026-05-02
ultima-revisao-historica: 2026-05-02 (E1.1 — Codex análise individual)
proxima-revisao-planejada-em-maio: 2026-08-02
licenca-target: usehbn (AGPLv3)
licenca-tecnologia: LGPL/GPL por componente
hbn-track: knowledge
audiencia: ambos
revisao-humana-pendente-em-maio: false
---

> **HISTÓRICO — fonte limpa, não é regra vigente.** Original de maio: sha256 `5145e39e423316ba0e2d90ae64e8851abbd6a47b5071e5cc2d43bbc162e55acc`. 8 linha(s) retiradas por privacidade e separação do histórico privado; 4 referência(s) de estado datada(s) para evitar leitura como atual. Veja [AVISO](../AVISO.md).


# BOINC

## Por que está no radar

A entrada aparece nas fontes do radar como computação distribuída voluntária. Interesse específico do useHBN: avaliar se BOINC ajuda a preservar, explicar e validar tecnologias sem substituir o protocolo por uma ferramenta.


## Resumo da tecnologia

BOINC é computação distribuída voluntária. Tecnicamente, coordena workunits, clients, schedulers, validação e crédito. Recursos centrais:
- workunits
- scheduler
- clients
- validação
- crédito

Diferencial para o radar: permite estudar computação distribuída voluntária com evidência concreta, mantendo a decisão de adoção fora da ferramenta. O posicionamento é útil quando reduz ambiguidade operacional; é inadequado quando cria dependência que o HBN não consegue reverter.

Licença: LGPL/GPL por componente. Mantenedor: UC Berkeley + comunidade. Maturidade: maduro em computação voluntária.

## Convergência com os 10 princípios useHBN

| # | Princípio | Convergência | Justificativa |
|---|---|---|---|
| 1 | Preservar antes de transformar | parcial | workunits deve operar sobre artefatos existentes sem virar fonte única. Sinal E1.1: workunits. |
| 2 | Documentar antes de executar | parcial | scheduler facilita documentação se schema, limites e decisão local vierem antes do uso. Sinal E1.1: scheduler. |
| 3 | Testar antes de refatorar | sim | clients pode virar fixture ou contrato; integração real ainda já consegue harness. Sinal E1.1: clients. |
| 4 | Explicar antes de automatizar | parcial | BOINC torna estrutura ou fluxo visível, mas automação só depois de exemplos revisados. Sinal E1.1: validação. |
| 5 | Humano no controle por padrão | parcial | Controle humano fica fora de boinc; UC Berkeley + comunidade não decide transições do radar. Sinal E1.1: crédito. |
| 6 | Toda evolução deve ser reversível | parcial | Reversível quando saídas são pequenas, diffáveis e recriáveis; estado oculto é bloqueio. Sinal E1.1: boinc. |
| 7 | Nenhuma tecnologia fagocitada perde sua identidade | parcial | Funciona como camada de leitura/índice sem apagar a tecnologia fagocitada. Sinal E1.1: boinc. |
| 8 | O protocolo importa mais que a ferramenta | sim | Permanece peça descartável ao redor do protocolo; registry e histórico seguem infunciona melhor quandontes. Sinal E1.1: boinc. |
| 9 | Frameworks são descartáveis; princípios são permanentes | sim | A licença LGPL/GPL por componente e o exit plan já conseguem permitir troca sem perda de conhecimento. Sinal E1.1: boinc. |
| 10 | Segurança e não-regressão > velocidade | parcial | validação pode expor dados ou acionar serviços; sandbox e threat model são obrigatórios. Sinal E1.1: boinc. |

**Convergência média: 3/10 sim, 7/10 parcial, 0/10 não.**

## Divergências e riscos

- **Vendor risk**: UC Berkeley + comunidade. Exit exige manter artefatos e decisões fora da ferramenta.
- **Velocidade de evolução**: maduro em computação voluntária; pinagem ou revisão periódica é obrigatória antes de uso operacional.
- **Custo operacional**: envolve treinamento, manutenção e possível infraestrutura/serviço além do repositório.
- **Lock-in técnico**: médio se computação distribuída voluntária virar fonte de verdade; baixo se ficar como camada auxiliar documentada.
- **Compatibilidade AGPLv3**: LGPL/GPL por componente; confirmar licença de código e termos de serviço antes de incorporar implementação.

## O que precisa para avançar de estado

- Definir POC pequeno, reversível e com dados sintéticos.
- Registrar entrada, saída, custo e rollback no ERP da esteira.
- Comparar contra alternativa mais simples baseada em arquivos/protocolo HBN puro.
- Só avançar de `in-radar` se o ganho for evidenciado por teste, log ou redução de risco.

## Histórico de transições

| Data | De | Para | Motivo | Decisor |
|---|---|---|---|---|
| 2026-05-02 | n/a | in-radar | Entrada inicial no bootstrap E1 do Radar | Codex CLI, sob spec Opus |
| 2026-05-02 | in-radar | in-radar | Reescrita de conteúdo (E1.1 — Codex análise individual) | Codex CLI |

## Referências

- [Referência oficial/base](https://boinc.berkeley.edu/)

---
Texto público: AGPLv3.
