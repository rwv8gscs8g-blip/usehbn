---
titulo: COBOL
slug: cobol
categoria: legado
estado-na-origem-maio-2026: in-radar
data-entrada: 2026-05-02
ultima-revisao-historica: 2026-05-02 (E1.1 — Codex análise individual)
proxima-revisao-planejada-em-maio: 2026-08-02
licenca-target: usehbn (AGPLv3)
licenca-tecnologia: linguagem/especificação; compiladores variam
hbn-track: knowledge
audiencia: ambos
revisao-humana-pendente-em-maio: false
---

> **HISTÓRICO — fonte limpa, não é regra vigente.** Original de maio: sha256 `41f5c0e36e6de05def60cd481b1177d7a124b50889a99cc9d4cc8cb098da3067`. 7 linha(s) retiradas por privacidade e separação do histórico privado; 4 referência(s) de estado datada(s) para evitar leitura como atual. Veja [AVISO](../AVISO.md).


# COBOL

## Por que está no radar

A entrada aparece nas fontes do radar como linguagem transacional de negócios. Interesse específico do useHBN: avaliar se COBOL ajuda a preservar, explicar e validar tecnologias sem substituir o protocolo por uma ferramenta.


## Resumo da tecnologia

COBOL é linguagem transacional de negócios. Tecnicamente, divisões COBOL, copybooks, records, batch e CICS/DB2. Recursos centrais:
- copybooks
- records
- batch jobs
- CICS/DB2
- aritmética decimal

Diferencial para o radar: permite estudar linguagem transacional de negócios com evidência concreta, mantendo a decisão de adoção fora da ferramenta. O posicionamento é útil quando reduz ambiguidade operacional; é inadequado quando cria dependência que o HBN não consegue reverter.

Licença: linguagem/especificação; compiladores variam. Mantenedor: ISO/IEC + vendors. Maturidade: mainframe maduro.

## Convergência com os 10 princípios useHBN

| # | Princípio | Convergência | Justificativa |
|---|---|---|---|
| 1 | Preservar antes de transformar | sim | Preserva o comportamento original ao manter copybooks como fonte de verdade antes de qualquer tradução. Sinal E1.1: copybooks. |
| 2 | Documentar antes de executar | parcial | Precisa documentar runtime, arquivos e convenções; em COBOL, records costuma esconder regra de negócio. Sinal E1.1: records. |
| 3 | Testar antes de refatorar | parcial | Testes de caracterização devem cobrir batch jobs antes de refactor. Sinal E1.1: batch jobs. |
| 4 | Explicar antes de automatizar | sim | Explicação vem do mapa de eventos, dados e efeitos colaterais de cobol. Sinal E1.1: CICS/DB2. |
| 5 | Humano no controle por padrão | parcial | Controle humano é parcial porque execução legacy costuma tocar dados reais; backups e hearback ficam fora do runtime. Sinal E1.1: aritmética decimal. |
| 6 | Toda evolução deve ser reversível | parcial | Reversibilidade exige exportar ambiente e artefatos; sem isso, rollback vira restauração manual. Sinal E1.1: cobol. |
| 7 | Nenhuma tecnologia fagocitada perde sua identidade | sim | A identidade é forte: COBOL continua sendo COBOL, mesmo com ponte para outra linguagem. Sinal E1.1: cobol. |
| 8 | O protocolo importa mais que a ferramenta | sim | O protocolo HBN envolve cobol; a tecnologia estudada não dita o método. Sinal E1.1: cobol. |
| 9 | Frameworks são descartáveis; princípios são permanentes | sim | Os princípios sobrevivem a qualquer migração; a ficha deve extrair padrões, não vender reescrita. Sinal E1.1: cobol. |
| 10 | Segurança e não-regressão > velocidade | parcial | Segurança exige leitura estática e dados sintéticos antes de executar cobol. Sinal E1.1: cobol. |

**Convergência média: 5/10 sim, 5/10 parcial, 0/10 não.**

## Divergências e riscos

- **Vendor risk**: ISO/IEC + vendors. Exit exige manter artefatos e decisões fora da ferramenta.
- **Velocidade de evolução**: mainframe maduro; pinagem ou revisão periódica é obrigatória antes de uso operacional.
- **Custo operacional**: envolve treinamento, manutenção e possível infraestrutura/serviço além do repositório.
- **Lock-in técnico**: médio se linguagem transacional de negócios virar fonte de verdade; baixo se ficar como camada auxiliar documentada.
- **Compatibilidade AGPLv3**: linguagem/especificação; compiladores variam; confirmar licença de código e termos de serviço antes de incorporar implementação.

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

- [Referência oficial/base](https://www.ibm.com/docs/en/cobol-zos)

---
Texto público: AGPLv3.
