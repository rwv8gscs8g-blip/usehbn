---
titulo: HBN
slug: hbn
categoria: outros
estado-na-origem-maio-2026: phagocytosed
data-entrada: 2026-05-02
ultima-revisao-historica: 2026-05-02 (E1.1 — Codex análise individual)
proxima-revisao-planejada-em-maio: 2026-08-02
licenca-target: usehbn (AGPLv3)
licenca-tecnologia: protocolo useHBN; alvo AGPLv3
hbn-track: knowledge
audiencia: ambos
revisao-humana-pendente-em-maio: false
---

> **HISTÓRICO — fonte limpa, não é regra vigente.** Original de maio: sha256 `2df60f9f2ec2d2114d3b11c14a72aee5c93f1872e30d32d4191814a8d40af067`. 11 linha(s) retiradas por privacidade e separação do histórico privado; 4 referência(s) de estado datada(s) para evitar leitura como atual. Veja [AVISO](../AVISO.md).


# HBN

## Por que está no radar

A entrada aparece nas fontes do radar como protocolo humano-IA. Interesse específico do useHBN: avaliar se HBN ajuda a preservar, explicar e validar tecnologias sem substituir o protocolo por uma ferramenta.


## Resumo da tecnologia

HBN é protocolo humano-IA. Tecnicamente, usa bastão, readback, ERP, markers, mensagens e checkpoints. Recursos centrais:
- bastão
- ERP
- delta card
- markers
- mensageria

Diferencial para o radar: permite estudar protocolo humano-IA com evidência concreta, mantendo a decisão de adoção fora da ferramenta. O posicionamento é útil quando reduz ambiguidade operacional; é inadequado quando cria dependência que o HBN não consegue reverter.


## Convergência com os 10 princípios useHBN

| # | Princípio | Convergência | Justificativa |
|---|---|---|---|
| 1 | Preservar antes de transformar | sim | bastão deve operar sobre artefatos existentes sem virar fonte única. Sinal E1.1: bastão. |
| 2 | Documentar antes de executar | sim | ERP facilita documentação se schema, limites e decisão local vierem antes do uso. Sinal E1.1: ERP. |
| 3 | Testar antes de refatorar | sim | delta card pode virar fixture ou contrato; integração real ainda já consegue harness. Sinal E1.1: delta card. |
| 4 | Explicar antes de automatizar | sim | HBN torna estrutura ou fluxo visível, mas automação só depois de exemplos revisados. Sinal E1.1: markers. |
| 6 | Toda evolução deve ser reversível | sim | Reversível quando saídas são pequenas, diffáveis e recriáveis; estado oculto é bloqueio. Sinal E1.1: hbn. |
| 7 | Nenhuma tecnologia fagocitada perde sua identidade | sim | Funciona como camada de leitura/índice sem apagar a tecnologia fagocitada. Sinal E1.1: hbn. |
| 8 | O protocolo importa mais que a ferramenta | sim | Permanece peça descartável ao redor do protocolo; registry e histórico seguem infunciona melhor quandontes. Sinal E1.1: hbn. |
| 9 | Frameworks são descartáveis; princípios são permanentes | sim | A licença protocolo useHBN; alvo AGPLv3 e o exit plan já conseguem permitir troca sem perda de conhecimento. Sinal E1.1: hbn. |
| 10 | Segurança e não-regressão > velocidade | sim | markers pode expor dados ou acionar serviços; sandbox e threat model são obrigatórios. Sinal E1.1: hbn. |

**Convergência média: 10/10 sim, 0/10 parcial, 0/10 não.**

## Divergências e riscos

- **Custo operacional**: envolve treinamento, manutenção e possível infraestrutura/serviço além do repositório.
- **Lock-in técnico**: médio se protocolo humano-IA virar fonte de verdade; baixo se ficar como camada auxiliar documentada.
- **Compatibilidade AGPLv3**: protocolo useHBN; alvo AGPLv3; confirmar licença de código e termos de serviço antes de incorporar implementação.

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

- [Referência oficial/base](https://usehbn.org)
- Fonte radar: `AGENTS.md:3-21,108-176`

---
Texto público: AGPLv3.
