---
titulo: Shell scripts
slug: shell-scripts
categoria: legado
estado-na-origem-maio-2026: in-radar
data-entrada: 2026-05-02
ultima-revisao-historica: 2026-05-02 (E1.1 — Codex análise individual)
proxima-revisao-planejada-em-maio: 2026-08-02
licenca-target: usehbn (AGPLv3)
licenca-tecnologia: POSIX + implementações GPL/BSD/etc.
hbn-track: knowledge
audiencia: ambos
revisao-humana-pendente-em-maio: false
---

> **HISTÓRICO — fonte limpa, não é regra vigente.** Original de maio: sha256 `c1e36672f0d6b895bca5c12b02d6a7f399c32a5fec2f4f9787b316af5dc2202c`. 7 linha(s) retiradas por privacidade e separação do histórico privado; 4 referência(s) de estado datada(s) para evitar leitura como atual. Veja [AVISO](../AVISO.md).


# Shell scripts

## Por que está no radar

A entrada aparece nas fontes do radar como automação de shell. Interesse específico do useHBN: avaliar se Shell scripts ajuda a preservar, explicar e validar tecnologias sem substituir o protocolo por uma ferramenta.


## Resumo da tecnologia

Shell scripts é automação de shell. Tecnicamente, pipes, redirecionamentos, variáveis, exit codes, traps e comandos externos. Recursos centrais:
- pipes
- exit codes
- traps
- ambiente
- utilitários externos

Diferencial para o radar: permite estudar automação de shell com evidência concreta, mantendo a decisão de adoção fora da ferramenta. O posicionamento é útil quando reduz ambiguidade operacional; é inadequado quando cria dependência que o HBN não consegue reverter.

Licença: POSIX + implementações GPL/BSD/etc.. Mantenedor: POSIX/GNU/zsh e outros. Maturidade: onipresente e heterogêneo.

## Convergência com os 10 princípios useHBN

| # | Princípio | Convergência | Justificativa |
|---|---|---|---|
| 1 | Preservar antes de transformar | sim | Preserva o comportamento original ao manter pipes como fonte de verdade antes de qualquer tradução. Sinal E1.1: pipes. |
| 2 | Documentar antes de executar | parcial | Precisa documentar runtime, arquivos e convenções; em Shell scripts, exit codes costuma esconder regra de negócio. Sinal E1.1: exit codes. |
| 3 | Testar antes de refatorar | parcial | Testes de caracterização devem cobrir traps antes de refactor. Sinal E1.1: traps. |
| 4 | Explicar antes de automatizar | sim | Explicação vem do mapa de eventos, dados e efeitos colaterais de shell scripts. Sinal E1.1: ambiente. |
| 5 | Humano no controle por padrão | parcial | Controle humano é parcial porque execução legacy costuma tocar dados reais; backups e hearback ficam fora do runtime. Sinal E1.1: utilitários externos. |
| 6 | Toda evolução deve ser reversível | parcial | Reversibilidade exige exportar ambiente e artefatos; sem isso, rollback vira restauração manual. Sinal E1.1: shell scripts. |
| 7 | Nenhuma tecnologia fagocitada perde sua identidade | sim | A identidade é forte: Shell scripts continua sendo Shell scripts, mesmo com ponte para outra linguagem. Sinal E1.1: shell scripts. |
| 8 | O protocolo importa mais que a ferramenta | sim | O protocolo HBN envolve shell scripts; a tecnologia estudada não dita o método. Sinal E1.1: shell scripts. |
| 9 | Frameworks são descartáveis; princípios são permanentes | sim | Os princípios sobrevivem a qualquer migração; a ficha deve extrair padrões, não vender reescrita. Sinal E1.1: shell scripts. |
| 10 | Segurança e não-regressão > velocidade | parcial | Segurança exige leitura estática e dados sintéticos antes de executar shell scripts. Sinal E1.1: shell scripts. |

**Convergência média: 5/10 sim, 5/10 parcial, 0/10 não.**

## Divergências e riscos

- **Vendor risk**: POSIX/GNU/zsh e outros. Exit exige manter artefatos e decisões fora da ferramenta.
- **Velocidade de evolução**: onipresente e heterogêneo; pinagem ou revisão periódica é obrigatória antes de uso operacional.
- **Custo operacional**: envolve treinamento, manutenção e possível infraestrutura/serviço além do repositório.
- **Lock-in técnico**: médio se automação de shell virar fonte de verdade; baixo se ficar como camada auxiliar documentada.
- **Compatibilidade AGPLv3**: POSIX + implementações GPL/BSD/etc.; confirmar licença de código e termos de serviço antes de incorporar implementação.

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

- [Referência oficial/base](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html)

---
Texto público: AGPLv3.
