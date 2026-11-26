---
titulo: LangSmith
slug: langsmith
categoria: observabilidade
estado-na-origem-maio-2026: in-radar
data-entrada: 2026-05-02
ultima-revisao-historica: 2026-05-02 (E1.1 — Codex análise individual)
proxima-revisao-planejada-em-maio: 2026-08-02
licenca-target: usehbn (AGPLv3)
licenca-tecnologia: proprietária/SaaS; SDKs OSS
hbn-track: knowledge
audiencia: ambos
revisao-humana-pendente-em-maio: false
---

> **HISTÓRICO — fonte limpa, não é regra vigente.** Original de maio: sha256 `65ea504e7874e388599812306f42f579b2ed7d36533b08918222445b5917960a`. 8 linha(s) retiradas por privacidade e separação do histórico privado; 5 referência(s) de estado datada(s) para evitar leitura como atual. Veja [AVISO](../AVISO.md).


# LangSmith

## Por que está no radar

A entrada aparece nas fontes do radar como observabilidade SaaS LLM. Interesse específico do useHBN: avaliar se LangSmith ajuda a preservar, explicar e validar tecnologias sem substituir o protocolo por uma ferramenta.


## Resumo da tecnologia

LangSmith é observabilidade SaaS LLM. Tecnicamente, captura traces, datasets, evaluators e comparações de runs para chains/agentes. Recursos centrais:
- traces LLM
- datasets
- evaluators
- feedback humano
- prompt/version management

Diferencial para o radar: permite estudar observabilidade SaaS LLM com evidência concreta, mantendo a decisão de adoção fora da ferramenta. O posicionamento é útil quando reduz ambiguidade operacional; é inadequado quando cria dependência que o HBN não consegue reverter.

Licença: proprietária/SaaS; SDKs OSS. Mantenedor: LangChain Inc.. Maturidade: produto maduro no ecossistema LangChain.

## Convergência com os 10 princípios useHBN

| # | Princípio | Convergência | Justificativa |
|---|---|---|---|
| 1 | Preservar antes de transformar | parcial | Registra contexto de execução, mas preservação depende de apontar traces para commits e artefatos originais. Sinal E1.1: traces LLM. |
| 2 | Documentar antes de executar | sim | traces LLM transforma execução em evidência auditável quando os campos são descritos no ERP. Sinal E1.1: datasets. |
| 3 | Testar antes de refatorar | sim | datasets permite comparar runs e detectar regressões com mais precisão que leitura manual. Sinal E1.1: evaluators. |
| 4 | Explicar antes de automatizar | parcial | Explica latência, inputs e outputs; interpretação final ainda precisa de comentário humano. Sinal E1.1: feedback humano. |
| 6 | Toda evolução deve ser reversível | sim | Reversibilidade funciona melhor quando de exportar evaluators para formato local, não apenas UI do fornecedor. Sinal E1.1: langsmith. |
| 7 | Nenhuma tecnologia fagocitada perde sua identidade | parcial | Observa VBA/agentes/CLI sem alterar sua identidade; trace é evidência, não fonte primária. Sinal E1.1: langsmith. |
| 8 | O protocolo importa mais que a ferramenta | parcial | Converge se langsmith for backend trocável; delta card e ERP seguem canônicos. Sinal E1.1: langsmith. |
| 9 | Frameworks são descartáveis; princípios são permanentes | não | No estado registrado em maio de 2026, LangSmith conflita com este princípio: LangChain Inc. não pode virar guardião exclusivo da verdade operacional. O risco supera o ganho até haver experimento controlado. Sinal E1.1: langsmith. |

**Convergência média: 4/10 sim, 5/10 parcial, 1/10 não.**

## Divergências e riscos

- **Vendor risk**: LangChain Inc.. Exit exige manter artefatos e decisões fora da ferramenta.
- **Velocidade de evolução**: produto maduro no ecossistema LangChain; pinagem ou revisão periódica é obrigatória antes de uso operacional.
- **Custo operacional**: envolve treinamento, manutenção e possível infraestrutura/serviço além do repositório.
- **Lock-in técnico**: médio se observabilidade SaaS LLM virar fonte de verdade; baixo se ficar como camada auxiliar documentada.
- **Compatibilidade AGPLv3**: proprietária/SaaS; SDKs OSS; confirmar licença de código e termos de serviço antes de incorporar implementação.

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

- [Referência oficial/base](https://docs.smith.langchain.com/)
- [Documentação técnica](https://www.langchain.com/langsmith)
- [Referência complementar](https://python.langchain.com/docs/langsmith/)

---
Texto público: AGPLv3.
