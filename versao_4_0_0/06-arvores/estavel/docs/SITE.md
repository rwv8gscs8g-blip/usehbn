# Árvore Estável: núcleo local em Rust

**EM CONSTRUÇÃO.** Esta página é conteúdo para integração ao site; não comprova publicação. A pasta se chama `estavel`, mas a promoção depende de testes passando, revisão de duas famílias e “aprovado” do titular. Fontes: J2 J1.1/J1.5 e DESIGN na [tabela de fontes](FONTES.md).

[English](SITE.en.md). O workspace tem uma biblioteca, `usehbn-nucleo`, e um programa, `usehbn`. O instalador foi trazido para esse programa; a biblioteca organiza séries do Entreviste-me, registros locais, pedidos e leitura dos pareceres. Fonte: J2 J1.2 e [workspace](../Cargo.toml).

**O que faz nesta implementação:** valida regras objetivas das séries, guarda fala literal e interpretação separadamente, encadeia o livro local, prepara pacotes integrais para famílias diferentes, busca dados sensíveis antes de gerar pedidos e organiza uma lista de conferência. O núcleo aponta a resposta de origem ou marca “sem fonte”. **A validação técnica cabe às revisoras de pares; o núcleo só organiza e mostra a rastreabilidade.** Fontes: [séries](../usehbn-nucleo/src/series.rs), [revisões](../usehbn-nucleo/src/reviews.rs), [armazenamento](../usehbn-nucleo/src/storage.rs), J2 J1.2.

**Com quem interage:** a pessoa e sua IA preparam os dados locais; as revisoras recebem pedidos e devolvem pareceres por um canal externo a este programa. A [tabela de famílias](../usehbn-nucleo/dados/familias.json) liga modelos a famílias; o nome de um programa não prova qual modelo respondeu. Um parecer em disco pode ter sido escrito por qualquer IA. Fontes: [regras de revisão](../usehbn-nucleo/src/reviews.rs), J2 J1.2(f)/J1.3 e R17 §7b.

**Limites atuais:** toda saída do núcleo contém `(não verificado — sem a ferramenta hbn)`. A corrente está sem âncora e pode ser reescrita por quem tenha acesso à pasta. Não há autenticação das revisoras, garantia de ausência de segredos ou autorização automática de ato sem volta. A conferência não cumpre o item 12.5 do r17. Fontes: J2 J1.3/J1.4, SEG e [CLI](../usehbn/src/core_cli.rs).

**Evolução prevista:** o código permanece **EM CONSTRUÇÃO** até as provas de promoção. As garantias A–G da ferramenta hbn são **VISÃO**, não capacidades deste núcleo. Está **DECIDIDO** lançar primeiro o que estiver aprovado; o instalador mínimo e as visões têm prioridade, conforme a decisão 0011 e J2 J1.5. Fontes: J2, SEG e D0011 na [tabela de fontes](FONTES.md).

**Como experimentar e contribuir:** veja o [uso local](USO.md), leia os [testes dos comandos](../usehbn/tests/core_commands.rs) e confira os [resultados registrados](VERIFICACAO.md). Mudanças devem trazer fonte, caso negativo adequado e limites honestos, preservando a revisão por famílias e a decisão final do titular. A licença é [AGPLv3](../LICENSE). Fontes: J2 J1.1–J1.5 e [manifesto do workspace](../Cargo.toml).
