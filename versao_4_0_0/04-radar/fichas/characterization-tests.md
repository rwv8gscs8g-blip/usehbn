---
titulo: Characterization tests
slug: characterization-tests
categoria: conhecimento-estruturado
estado-na-origem-maio-2026: phagocytosed
data-entrada: 2026-05-02
ultima-revisao-historica: 2026-05-02 (E1.1 — Codex análise individual)
proxima-revisao-planejada-em-maio: 2026-08-02
licenca-target: usehbn (AGPLv3)
licenca-tecnologia: conceito/processo
hbn-track: knowledge
audiencia: ambos
revisao-humana-pendente-em-maio: false
---

> **HISTÓRICO — fonte limpa, não é regra vigente.** Original de maio: sha256 `4280d8a7d3fb834c2f096b32ace09994076819ebb41f45d98bff13610ef2ee1f`. 8 linha(s) retiradas por privacidade e separação do histórico privado; 4 referência(s) de estado datada(s) para evitar leitura como atual. Veja [AVISO](../AVISO.md).


# Characterization tests

## Por que está no radar

A entrada aparece nas fontes do radar como testes do comportamento atual. Interesse específico do useHBN: avaliar se Characterization tests ajuda a preservar, explicar e validar tecnologias sem substituir o protocolo por uma ferramenta.


## Resumo da tecnologia

Characterization tests é testes do comportamento atual. Tecnicamente, captura comportamento existente em fixtures/golden tests antes de refatorar. Recursos centrais:
- golden tests
- fixtures
- snapshots
- comparação antes/depois
- gates

Diferencial para o radar: permite estudar testes do comportamento atual com evidência concreta, mantendo a decisão de adoção fora da ferramenta. O posicionamento é útil quando reduz ambiguidade operacional; é inadequado quando cria dependência que o HBN não consegue reverter.

Licença: conceito/processo. Mantenedor: comunidade XP/legado. Maturidade: maduro em modernização.

## Convergência com os 10 princípios useHBN

| # | Princípio | Convergência | Justificativa |
|---|---|---|---|
| 1 | Preservar antes de transformar | sim | golden tests deve operar sobre artefatos existentes sem virar fonte única. Sinal E1.1: golden tests. |
| 2 | Documentar antes de executar | sim | fixtures facilita documentação se schema, limites e decisão local vierem antes do uso. Sinal E1.1: fixtures. |
| 3 | Testar antes de refatorar | sim | snapshots pode virar fixture ou contrato; integração real ainda já consegue harness. Sinal E1.1: snapshots. |
| 4 | Explicar antes de automatizar | sim | Characterization tests torna estrutura ou fluxo visível, mas automação só depois de exemplos revisados. Sinal E1.1: comparação antes/depois. |
| 5 | Humano no controle por padrão | sim | Controle humano fica fora de characterization tests; comunidade XP/legado não decide transições do radar. Sinal E1.1: gates. |
| 6 | Toda evolução deve ser reversível | sim | Reversível quando saídas são pequenas, diffáveis e recriáveis; estado oculto é bloqueio. Sinal E1.1: characterization tests. |
| 7 | Nenhuma tecnologia fagocitada perde sua identidade | sim | Funciona como camada de leitura/índice sem apagar a tecnologia fagocitada. Sinal E1.1: characterization tests. |
| 8 | O protocolo importa mais que a ferramenta | sim | Permanece peça descartável ao redor do protocolo; registry e histórico seguem infunciona melhor quandontes. Sinal E1.1: characterization tests. |
| 9 | Frameworks são descartáveis; princípios são permanentes | sim | A licença conceito/processo e o exit plan já conseguem permitir troca sem perda de conhecimento. Sinal E1.1: characterization tests. |
| 10 | Segurança e não-regressão > velocidade | sim | comparação antes/depois pode expor dados ou acionar serviços; sandbox e threat model são obrigatórios. Sinal E1.1: characterization tests. |

**Convergência média: 10/10 sim, 0/10 parcial, 0/10 não.**

## Divergências e riscos

- **Vendor risk**: comunidade XP/legado. Exit exige manter artefatos e decisões fora da ferramenta.
- **Velocidade de evolução**: maduro em modernização; pinagem ou revisão periódica é obrigatória antes de uso operacional.
- **Custo operacional**: envolve treinamento, manutenção e possível infraestrutura/serviço além do repositório.
- **Lock-in técnico**: médio se testes do comportamento atual virar fonte de verdade; baixo se ficar como camada auxiliar documentada.
- **Compatibilidade AGPLv3**: conceito/processo; confirmar licença de código e termos de serviço antes de incorporar implementação.

## O que precisa para avançar de estado

- Definir POC pequeno, reversível e com dados sintéticos.
- Registrar entrada, saída, custo e rollback no ERP da esteira.
- Comparar contra alternativa mais simples baseada em arquivos/protocolo HBN puro.
- Só avançar de `phagocytosed` se o ganho for evidenciado por teste, log ou redução de risco.

## Histórico de transições

| Data | De | Para | Motivo | Decisor |
|---|---|---|---|---|
| 2026-05-02 | n/a | phagocytosed | Entrada inicial no bootstrap E1 do Radar | Codex CLI, sob spec Opus |
| 2026-05-02 | phagocytosed | phagocytosed | Reescrita de conteúdo (E1.1 — Codex análise individual) | Codex CLI |

## Referências

- [Referência oficial/base](https://martinfowler.com/bliki/CharacterizationTest.html)

---
Texto público: AGPLv3.
