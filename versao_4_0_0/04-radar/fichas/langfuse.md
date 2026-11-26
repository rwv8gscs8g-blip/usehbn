---
titulo: Langfuse
slug: langfuse
categoria: observabilidade
estado-na-origem-maio-2026: in-radar
data-entrada: 2026-05-02
ultima-revisao-historica: 2026-05-02 (E1.1 — Codex análise individual)
proxima-revisao-planejada-em-maio: 2026-08-02
licenca-target: usehbn (AGPLv3)
licenca-tecnologia: MIT/Apache-2.0 por componentes OSS; cloud comercial
hbn-track: knowledge
audiencia: ambos
revisao-humana-pendente-em-maio: false
---

> **HISTÓRICO — fonte limpa, não é regra vigente.** Original de maio: sha256 `1a16e9b90a6591414e57c541cd55982b767d1024f4eab08c6d193cd36eaebcdd`. 8 linha(s) retiradas por privacidade e separação do histórico privado; 4 referência(s) de estado datada(s) para evitar leitura como atual. Veja [AVISO](../AVISO.md).


# Langfuse

## Por que está no radar

A entrada aparece nas fontes do radar como observabilidade LLM open source. Interesse específico do useHBN: avaliar se Langfuse ajuda a preservar, explicar e validar tecnologias sem substituir o protocolo por uma ferramenta.


## Resumo da tecnologia

Langfuse é observabilidade LLM open source. Tecnicamente, registra traces, spans, generations, scores, datasets e prompts com SDKs e UI. Recursos centrais:
- self-host
- traces e spans
- datasets/scores
- prompt management
- SDKs Python/JS

Diferencial para o radar: permite estudar observabilidade LLM open source com evidência concreta, mantendo a decisão de adoção fora da ferramenta. O posicionamento é útil quando reduz ambiguidade operacional; é inadequado quando cria dependência que o HBN não consegue reverter.

Licença: MIT/Apache-2.0 por componentes OSS; cloud comercial. Mantenedor: Langfuse GmbH + comunidade. Maturidade: maduro, com self-host relevante.

## Convergência com os 10 princípios useHBN

| # | Princípio | Convergência | Justificativa |
|---|---|---|---|
| 1 | Preservar antes de transformar | parcial | Registra contexto de execução, mas preservação depende de apontar traces para commits e artefatos originais. Sinal E1.1: self-host. |
| 2 | Documentar antes de executar | sim | self-host transforma execução em evidência auditável quando os campos são descritos no ERP. Sinal E1.1: traces e spans. |
| 3 | Testar antes de refatorar | sim | traces e spans permite comparar runs e detectar regressões com mais precisão que leitura manual. Sinal E1.1: datasets/scores. |
| 4 | Explicar antes de automatizar | parcial | Explica latência, inputs e outputs; interpretação final ainda precisa de comentário humano. Sinal E1.1: prompt management. |
| 6 | Toda evolução deve ser reversível | sim | Reversibilidade funciona melhor quando de exportar datasets/scores para formato local, não apenas UI do fornecedor. Sinal E1.1: langfuse. |
| 7 | Nenhuma tecnologia fagocitada perde sua identidade | sim | Observa VBA/agentes/CLI sem alterar sua identidade; trace é evidência, não fonte primária. Sinal E1.1: langfuse. |
| 8 | O protocolo importa mais que a ferramenta | sim | Converge se langfuse for backend trocável; delta card e ERP seguem canônicos. Sinal E1.1: langfuse. |
| 9 | Frameworks são descartáveis; princípios são permanentes | parcial | Langfuse GmbH + comunidade não pode virar guardião exclusivo da verdade operacional. Sinal E1.1: langfuse. |

**Convergência média: 6/10 sim, 4/10 parcial, 0/10 não.**

## Divergências e riscos

- **Vendor risk**: Langfuse GmbH + comunidade. Exit exige manter artefatos e decisões fora da ferramenta.
- **Velocidade de evolução**: maduro, com self-host relevante; pinagem ou revisão periódica é obrigatória antes de uso operacional.
- **Custo operacional**: envolve treinamento, manutenção e possível infraestrutura/serviço além do repositório.
- **Lock-in técnico**: médio se observabilidade LLM open source virar fonte de verdade; baixo se ficar como camada auxiliar documentada.
- **Compatibilidade AGPLv3**: MIT/Apache-2.0 por componentes OSS; cloud comercial; confirmar licença de código e termos de serviço antes de incorporar implementação.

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

- [Referência oficial/base](https://langfuse.com/docs)
- [Documentação técnica](https://github.com/langfuse/langfuse)
- [Referência complementar](https://langfuse.com/self-hosting)

---
Texto público: AGPLv3.
