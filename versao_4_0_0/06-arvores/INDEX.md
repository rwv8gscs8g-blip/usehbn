# Três Árvores — estado da v4

**Estado: DECIDIDO para a estrutura; VISÃO para a operação.** Estas três pastas registram o caminho de exploração, desenvolvimento e estabilidade. Exploração e Desenvolvimento estão vazias, com arquivos de estado; a Estável recebe o workspace Rust **EM CONSTRUÇÃO** (J2 §0), ainda não **ESTÁVEL**. A presença do código não comprova uma garantia.

| Árvore | Estado nesta entrega | Para que serve |
|---|---|---|
| [Exploração](exploracao/ESTADO.md) | VISÃO; sem obra nesta pasta | Estudar hipóteses e experimentar tecnologias. |
| [Desenvolvimento](desenvolvimento/ESTADO.md) | Sem implementação; conserva seu estado | Construir e testar candidatos. |
| [Estável](estavel/ESTADO.md) | **EM CONSTRUÇÃO**; workspace Rust, sem promoção | Abrigar o núcleo em construção; só promover após a prova. |

**Fontes e limite.** A arquitetura original de maio descreveu as três árvores (`THREE-TREES-ARCHITECTURE.md`, §§ “Visão geral” e “Movimento entre árvores”; MAPA-V4-COMPLETA §1/A1, itens 1.18–1.22). A série 2, resposta 8, previa a fábrica Rust em `06-arvores/desenvolvimento`. O J2 §0 a levou para `06-arvores/estavel/`, inicialmente **EM CONSTRUÇÃO**; a leitura do J1.1 foi confirmada pela série 10 (decisão 0012, item 8). A passagem a **ESTÁVEL** exige testes, revisão de duas famílias e aprovado do titular. A v3 também usa “árvore” para rótulos de maturidade de artefatos e veda promoção/despromoção desses rótulos naquela versão (`versao_3_0_0/core/04-artefatos.md`, § “Árvores”). Os sentidos ainda precisam de uma regra única na v4; este índice não cria essa regra. Veja a [visão do módulo Três Árvores](../05-modulos/tres-arvores/VISAO.md).

As propostas de critérios, testes e movimentos passam por série do Entreviste-me, construção, revisão por duas famílias diferentes da construtora e aprovado do titular; a Quarta examina o que aprendeu (decisão 0001, itens 5 e 14; série 9, resposta 12). Até lá, qualquer critério detalhado do original é **HISTÓRICO**, não regra nova da v4.

*useHBN v4.0.0 — AGPLv3.*
