---
titulo: Glasswing
slug: glasswing
categoria: outros
estado-na-origem-maio-2026: phagocytosed
data-entrada: 2026-05-02
ultima-revisao-historica: 2026-05-02 (E1.1 — Codex análise individual)
proxima-revisao-planejada-em-maio: 2026-08-02
licenca-target: usehbn (AGPLv3)
licenca-tecnologia: padrão local; alvo AGPLv3
hbn-track: knowledge
audiencia: ambos
revisao-humana-pendente-em-maio: false
---

> **HISTÓRICO — fonte limpa, não é regra vigente.** Original de maio: sha256 `b0a198cc9ff332f5e2078a76c40d6810a8dbb98ad1b3f359d7251253556ab607`. 12 linha(s) retiradas por privacidade e separação do histórico privado; 4 referência(s) de estado datada(s) para evitar leitura como atual. Veja [AVISO](../AVISO.md).


# Glasswing

## Por que está no radar

A entrada aparece nas fontes do radar como guardrails preventivos. Interesse específico do useHBN: avaliar se Glasswing ajuda a preservar, explicar e validar tecnologias sem substituir o protocolo por uma ferramenta.


## Resumo da tecnologia

Glasswing é guardrails preventivos. Tecnicamente, define G6/G7/G8, checks de hash, invariantes e cultura de bloqueio. Recursos centrais:
- G6
- G7
- G8
- pre-commit
- fail-fast

Diferencial para o radar: permite estudar guardrails preventivos com evidência concreta, mantendo a decisão de adoção fora da ferramenta. O posicionamento é útil quando reduz ambiguidade operacional; é inadequado quando cria dependência que o HBN não consegue reverter.


## Convergência com os 10 princípios useHBN

| # | Princípio | Convergência | Justificativa |
|---|---|---|---|
| 1 | Preservar antes de transformar | sim | G6 deve operar sobre artefatos existentes sem virar fonte única. Sinal E1.1: G6. |
| 2 | Documentar antes de executar | sim | G7 facilita documentação se schema, limites e decisão local vierem antes do uso. Sinal E1.1: G7. |
| 3 | Testar antes de refatorar | sim | G8 pode virar fixture ou contrato; integração real ainda já consegue harness. Sinal E1.1: G8. |
| 4 | Explicar antes de automatizar | sim | Glasswing torna estrutura ou fluxo visível, mas automação só depois de exemplos revisados. Sinal E1.1: pre-commit. |
| 6 | Toda evolução deve ser reversível | sim | Reversível quando saídas são pequenas, diffáveis e recriáveis; estado oculto é bloqueio. Sinal E1.1: glasswing. |
| 7 | Nenhuma tecnologia fagocitada perde sua identidade | sim | Funciona como camada de leitura/índice sem apagar a tecnologia fagocitada. Sinal E1.1: glasswing. |
| 8 | O protocolo importa mais que a ferramenta | sim | Permanece peça descartável ao redor do protocolo; registry e histórico seguem infunciona melhor quandontes. Sinal E1.1: glasswing. |
| 9 | Frameworks são descartáveis; princípios são permanentes | sim | A licença padrão local; alvo AGPLv3 e o exit plan já conseguem permitir troca sem perda de conhecimento. Sinal E1.1: glasswing. |
| 10 | Segurança e não-regressão > velocidade | sim | pre-commit pode expor dados ou acionar serviços; sandbox e threat model são obrigatórios. Sinal E1.1: glasswing. |

**Convergência média: 10/10 sim, 0/10 parcial, 0/10 não.**

## Divergências e riscos

- **Velocidade de evolução**: ativo como segurança preventiva; pinagem ou revisão periódica é obrigatória antes de uso operacional.
- **Custo operacional**: envolve treinamento, manutenção e possível infraestrutura/serviço além do repositório.
- **Lock-in técnico**: médio se guardrails preventivos virar fonte de verdade; baixo se ficar como camada auxiliar documentada.
- **Compatibilidade AGPLv3**: padrão local; alvo AGPLv3; confirmar licença de código e termos de serviço antes de incorporar implementação.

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

- [Referência pública useHBN](https://usehbn.org)

---
Texto público: AGPLv3.
