---
titulo: Visual Basic 6
slug: visual-basic-6
categoria: legado
estado-na-origem-maio-2026: in-radar
data-entrada: 2026-05-02
ultima-revisao-historica: 2026-05-02 (E1.1 — Codex análise individual)
proxima-revisao-planejada-em-maio: 2026-08-02
licenca-target: usehbn (AGPLv3)
licenca-tecnologia: proprietária Microsoft
hbn-track: knowledge
audiencia: ambos
revisao-humana-pendente-em-maio: false
---

> **HISTÓRICO — fonte limpa, não é regra vigente.** Original de maio: sha256 `b8ec7c8e6efbf532f02886425df6add5b0f9007adc0311c425e23d961f649ca1`. 7 linha(s) retiradas por privacidade e separação do histórico privado; 4 referência(s) de estado datada(s) para evitar leitura como atual. Veja [AVISO](../AVISO.md).


# Visual Basic 6

## Por que está no radar

A entrada aparece nas fontes do radar como RAD Windows COM/event-driven. Interesse específico do useHBN: avaliar se Visual Basic 6 ajuda a preservar, explicar e validar tecnologias sem substituir o protocolo por uma ferramenta.


## Resumo da tecnologia

Visual Basic 6 é RAD Windows COM/event-driven. Tecnicamente, forms, módulos BAS, classes, controles ActiveX e COM. Recursos centrais:
- forms
- BAS/classes
- ActiveX
- COM
- ADO/DAO

Diferencial para o radar: permite estudar RAD Windows COM/event-driven com evidência concreta, mantendo a decisão de adoção fora da ferramenta. O posicionamento é útil quando reduz ambiguidade operacional; é inadequado quando cria dependência que o HBN não consegue reverter.

Licença: proprietária Microsoft. Mantenedor: Microsoft (histórico). Maturidade: legado sem evolução.

## Convergência com os 10 princípios useHBN

| # | Princípio | Convergência | Justificativa |
|---|---|---|---|
| 1 | Preservar antes de transformar | sim | Preserva o comportamento original ao manter forms como fonte de verdade antes de qualquer tradução. Sinal E1.1: forms. |
| 2 | Documentar antes de executar | parcial | Precisa documentar runtime, arquivos e convenções; em Visual Basic 6, BAS/classes costuma esconder regra de negócio. Sinal E1.1: BAS/classes. |
| 3 | Testar antes de refatorar | parcial | Testes de caracterização devem cobrir ActiveX antes de refactor. Sinal E1.1: ActiveX. |
| 4 | Explicar antes de automatizar | sim | Explicação vem do mapa de eventos, dados e efeitos colaterais de visual basic 6. Sinal E1.1: COM. |
| 5 | Humano no controle por padrão | parcial | Controle humano é parcial porque execução legacy costuma tocar dados reais; backups e hearback ficam fora do runtime. Sinal E1.1: ADO/DAO. |
| 6 | Toda evolução deve ser reversível | parcial | Reversibilidade exige exportar ambiente e artefatos; sem isso, rollback vira restauração manual. Sinal E1.1: visual basic 6. |
| 7 | Nenhuma tecnologia fagocitada perde sua identidade | sim | A identidade é forte: Visual Basic 6 continua sendo Visual Basic 6, mesmo com ponte para outra linguagem. Sinal E1.1: visual basic 6. |
| 8 | O protocolo importa mais que a ferramenta | sim | O protocolo HBN envolve visual basic 6; a tecnologia estudada não dita o método. Sinal E1.1: visual basic 6. |
| 9 | Frameworks são descartáveis; princípios são permanentes | sim | Os princípios sobrevivem a qualquer migração; a ficha deve extrair padrões, não vender reescrita. Sinal E1.1: visual basic 6. |
| 10 | Segurança e não-regressão > velocidade | parcial | Segurança exige leitura estática e dados sintéticos antes de executar visual basic 6. Sinal E1.1: visual basic 6. |

**Convergência média: 5/10 sim, 5/10 parcial, 0/10 não.**

## Divergências e riscos

- **Vendor risk**: Microsoft (histórico). Exit exige manter artefatos e decisões fora da ferramenta.
- **Velocidade de evolução**: legado sem evolução; pinagem ou revisão periódica é obrigatória antes de uso operacional.
- **Custo operacional**: envolve treinamento, manutenção e possível infraestrutura/serviço além do repositório.
- **Lock-in técnico**: médio se RAD Windows COM/event-driven virar fonte de verdade; baixo se ficar como camada auxiliar documentada.
- **Compatibilidade AGPLv3**: proprietária Microsoft; confirmar licença de código e termos de serviço antes de incorporar implementação.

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

- [Referência oficial/base](https://learn.microsoft.com/en-us/previous-versions/visualstudio/visual-basic-6/visual-basic-6.0-documentation)

---
Texto público: AGPLv3.
