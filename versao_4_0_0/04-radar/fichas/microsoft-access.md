---
titulo: Microsoft Access
slug: microsoft-access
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

> **HISTÓRICO — fonte limpa, não é regra vigente.** Original de maio: sha256 `94f2a4f9b159a47482f69deadcc3723d0e79fea6bb91cf814c2621d560224c64`. 7 linha(s) retiradas por privacidade e separação do histórico privado; 4 referência(s) de estado datada(s) para evitar leitura como atual. Veja [AVISO](../AVISO.md).


# Microsoft Access

## Por que está no radar

A entrada aparece nas fontes do radar como banco+UI desktop Office. Interesse específico do useHBN: avaliar se Microsoft Access ajuda a preservar, explicar e validar tecnologias sem substituir o protocolo por uma ferramenta.


## Resumo da tecnologia

Microsoft Access é banco+UI desktop Office. Tecnicamente, ACCDB/MDB, ACE/Jet, queries, forms, relatórios, macros e VBA. Recursos centrais:
- ACCDB/MDB
- queries
- forms
- relatórios
- VBA

Diferencial para o radar: permite estudar banco+UI desktop Office com evidência concreta, mantendo a decisão de adoção fora da ferramenta. O posicionamento é útil quando reduz ambiguidade operacional; é inadequado quando cria dependência que o HBN não consegue reverter.

Licença: proprietária Microsoft. Mantenedor: Microsoft. Maturidade: maduro em aplicações departamentais.

## Convergência com os 10 princípios useHBN

| # | Princípio | Convergência | Justificativa |
|---|---|---|---|
| 1 | Preservar antes de transformar | sim | Preserva o comportamento original ao manter ACCDB/MDB como fonte de verdade antes de qualquer tradução. Sinal E1.1: ACCDB/MDB. |
| 2 | Documentar antes de executar | parcial | Precisa documentar runtime, arquivos e convenções; em Microsoft Access, queries costuma esconder regra de negócio. Sinal E1.1: queries. |
| 3 | Testar antes de refatorar | parcial | Testes de caracterização devem cobrir forms antes de refactor. Sinal E1.1: forms. |
| 4 | Explicar antes de automatizar | sim | Explicação vem do mapa de eventos, dados e efeitos colaterais de microsoft access. Sinal E1.1: relatórios. |
| 5 | Humano no controle por padrão | parcial | Controle humano é parcial porque execução legacy costuma tocar dados reais; backups e hearback ficam fora do runtime. Sinal E1.1: VBA. |
| 6 | Toda evolução deve ser reversível | parcial | Reversibilidade exige exportar ambiente e artefatos; sem isso, rollback vira restauração manual. Sinal E1.1: microsoft access. |
| 7 | Nenhuma tecnologia fagocitada perde sua identidade | sim | A identidade é forte: Microsoft Access continua sendo Microsoft Access, mesmo com ponte para outra linguagem. Sinal E1.1: microsoft access. |
| 8 | O protocolo importa mais que a ferramenta | sim | O protocolo HBN envolve microsoft access; a tecnologia estudada não dita o método. Sinal E1.1: microsoft access. |
| 9 | Frameworks são descartáveis; princípios são permanentes | sim | Os princípios sobrevivem a qualquer migração; a ficha deve extrair padrões, não vender reescrita. Sinal E1.1: microsoft access. |
| 10 | Segurança e não-regressão > velocidade | parcial | Segurança exige leitura estática e dados sintéticos antes de executar microsoft access. Sinal E1.1: microsoft access. |

**Convergência média: 5/10 sim, 5/10 parcial, 0/10 não.**

## Divergências e riscos

- **Vendor risk**: Microsoft. Exit exige manter artefatos e decisões fora da ferramenta.
- **Velocidade de evolução**: maduro em aplicações departamentais; pinagem ou revisão periódica é obrigatória antes de uso operacional.
- **Custo operacional**: envolve treinamento, manutenção e possível infraestrutura/serviço além do repositório.
- **Lock-in técnico**: médio se banco+UI desktop Office virar fonte de verdade; baixo se ficar como camada auxiliar documentada.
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

- [Referência oficial/base](https://support.microsoft.com/access)

---
Texto público: AGPLv3.
