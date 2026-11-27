+++
title = "Três Árvores"
template = "page.html"
weight = 20
[extra]
state = "VISÃO"
rail_done = "Três sentidos documentados; Rust na Estável EM CONSTRUÇÃO."
rail_now = "Distinguir sentidos e definir o que cada árvore guarda."
rail_next = "Testar critérios de promoção e recuo com prova e aprovado."
+++

**Estado do módulo: VISÃO.** O modelo original de maio é **HISTÓRICO**. A resposta literal “2)=a” do titular na decisão 0001, item 2, foi registrada com a interpretação de retomar o sentido original das três árvores; a interpretação ainda precisa de lapidação. A série 2, resposta 8, previa a fábrica Rust no Desenvolvimento. O J2 §0 a levou para a Estável como workspace **EM CONSTRUÇÃO**, ainda não **ESTÁVEL**; a leitura do J1.1 foi confirmada pela série 10 (decisão 0012, item 8). {{< repositorio config caminho="versao_4_0_0/06-arvores/INDEX.md" texto="Exploração e Desenvolvimento" />}} permanecem vazios, com arquivos de estado. A promoção exige testes, revisão por duas famílias e aprovado do titular.

## O que existe hoje

THREE-TREES-ARCHITECTURE.md, §§ “Visão geral” e “Movimento entre árvores”, descreve Exploração para hipóteses, Desenvolvimento para amadurecimento e Estável para uso comprovado. O documento cita detalhes internos de outro projeto; por privacidade, o original byte a byte fica no histórico privado, sha256 43c553fdfecbaed212326b3bffa789740a0bf980bb2fbc67acb5982eb820fb88 (MAPA-V4-COMPLETA.md, §1 A1, item 1.18, e §4). Não há original de maio publicável ao lado.

“Árvore” também foi usada como rótulo de artefato na v3; ali, a promoção ou despromoção estava vedada. Um terceiro uso nomeava a troca da versão quente. Esses três usos precisam de nomes distintos antes de virar regra da v4 (MAPA-V4-COMPLETA.md, §2 A1, item 1.19). Os limiares numéricos do documento histórico não são critérios aprovados para a v4.

## Como se liga aos outros módulos

Na **VISÃO**, [Radar](/modulos/radar/) mostra o que se estuda; [Fagocitose](/modulos/fagocitose/) documenta a maturação; [Cápsulas](/modulos/capsulas-de-consentimento/) podem registrar a autorização de passagem; [Auditoria Cruzada](/modulos/auditoria-cruzada/) e [Segurança](/modulos/seguranca/) verificam provas antes de qualquer promoção. Fonte histórica: THREE-TREES-ARCHITECTURE.md, §§ “Movimento entre árvores” e “Filtros aplicados em cada árvore”; série 2, resposta 8. A Estável recebe o workspace Rust **EM CONSTRUÇÃO**; o código só passa a **ESTÁVEL** com a prova e o aprovado do titular. A leitura do J1.1 foi confirmada pela série 10 (decisão 0012, item 8).

## Para onde vai

Um primeiro ciclo distingue os três sentidos e define o que uma árvore guarda. Outro propõe critérios de entrada e saída com teste negativo e rollback, começando por caso público pequeno. Uma mudança de arquitetura ou promoção de árvore tem plano revisto antes da construção (série 6, resposta 9). A construtora prepara, duas famílias diferentes revisam, o titular aprova, e as Quartas seguintes observam o resultado (série 6, respostas 2 e 5; série 9, resposta 12). Isto ainda é **VISÃO**, sem promoção automática.

## Linha de evolução

1. **Feito:** Três sentidos documentados; Rust na Estável EM CONSTRUÇÃO.
2. **Próxima Quarta:** Distinguir sentidos e definir o que cada árvore guarda.
3. **Depois (VISÃO):** Testar critérios de promoção e recuo com prova e aprovado.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/tres-arvores/VISAO.md" texto="Visão do módulo" />}} · {{< repositorio config caminho="versao_4_0_0/06-arvores/INDEX.md" texto="As três árvores" />}} · {{< repositorio config caminho="versao_4_0_0/06-arvores/estavel/usehbn-nucleo/Cargo.toml" texto="Núcleo Rust — EM CONSTRUÇÃO" />}}. Os caminhos de visão não atestam uma ferramenta executável pronta.

A validação técnica é feita pelas revisoras de pares; o núcleo só organiza e mostra a rastreabilidade. Seus comandos são **EM CONSTRUÇÃO**; ele não prova identidade das IAs nem substitui a futura ferramenta `hbn` e as garantias do r11.

## Como contribuir

**Contribuidor:** pode propor critério de prova, exemplo de recuo, documentação de migração entre linguagens ou uma distinção mais clara entre árvore e selo, sempre com evidência e limite declarado (série 9, resposta 15; decisão 0001, item 11).

*Licença: AGPL-3.0-only para este texto público; fontes históricas conservam sua licença própria.*
