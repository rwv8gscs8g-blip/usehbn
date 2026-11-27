+++
title = "Auditoria Cruzada"
template = "page.html"
weight = 9
[extra]
state = "DECIDIDO"
rail_done = "r17 aprovado pede duas famílias revisoras."
rail_now = "Ensaiar pareceres independentes sobre o mesmo pacote."
rail_next = "Conferir identidade e rastreabilidade pela ferramenta futura."
+++

**Estado do módulo: DECIDIDO; redação própria ainda não aprovada. Estado deste arquivo: VISÃO.** A série 6 tem 24 respostas registradas, mas ainda não há módulo novo de Auditoria Cruzada aprovado. O {{< repositorio config caminho="versao_4_0_0/05-modulos/auditoria-cruzada/ORIGINAL-MAIO.md" texto="original de maio" />}} é **HISTÓRICO**, preservado byte a byte; seus links e seus critérios não substituem a regra atual. Fontes: série 6, “Série 6 completa”; mapa da v4, tabela A2, itens 2.07 e 2.08; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17" />}}, seção 9.

## O que existe hoje

O r17, seção 9, já descreve a revisão por duas famílias diferentes da construtora, o resultado, a devolução e os limites sem a ferramenta. Na série 6, respostas 2, 5, 9, 11, 13, 15, 16 e 17, o titular escolheu quem constrói e revisa neste dossiê, o “aprovado” por módulo, revisão prévia de plano nos casos definidos, ângulos comuns, tratamento de divergências e achados. Isso é **DECIDIDO**; a especificação própria continua por escrever e validar. Fonte: mapa da v4, seção A2, item 2.07; série 6, blocos 1, 3, 4 e 5.

O original de maio usa convergência de 80% como filtro. A escolha posterior para “ok” foi “A Sem alto nem médio (Recomendado)”; portanto o filtro histórico não deve ser apresentado como critério vigente. Fontes: original de maio, seção “Filtros / Gates”; série 6, resposta 15; r17, seção 9.3; mapa da v4, seção 2, item 2.07.

## Como se liga aos outros módulos

O [Entreviste-me](/modulos/entreviste-me/) recolhe a decisão humana e remete ao rito de revisão; [Marcadores](/modulos/marcadores/) mostra apenas estados cuja condição esteja escrita. A [Coordenação entre IAs](/modulos/coordenacao-entre-ias/) preserva o pacote, os pareceres e a passagem do bastão; a [Segurança](/modulos/seguranca/) encaminha provas e bloqueios técnicos. Fontes: r17, seções 3.3, 7b e 9; original de maio, seção “Conexão com outros módulos”, apenas como histórico.

## Para onde vai

A visão é um módulo próprio que torne legíveis para pessoas e IAs o pacote comum, a independência das revisoras, as provas de cada parecer, as divergências e o motivo de cada resultado. A ferramenta futura precisará conferir esses fatos; o texto aprovado da {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11" />}} é gabarito, e suas garantias ainda não estão em vigor. Fontes: série 6, respostas 4, 6, 11 e 13; r17, seções 9.2–9.4; especificação r11, seção “Estado” e requisito A.

## Linha de evolução

1. **Feito:** r17 aprovado pede duas famílias revisoras.
2. **Próxima Quarta:** Ensaiar pareceres independentes sobre o mesmo pacote.
3. **Depois (VISÃO):** Conferir identidade e rastreabilidade pela ferramenta futura.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/auditoria-cruzada/VISAO.md" texto="Visão do módulo" />}} · {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17" />}} · {{< repositorio config caminho="versao_4_0_0/06-arvores/estavel/usehbn-nucleo/Cargo.toml" texto="Núcleo Rust — EM CONSTRUÇÃO" />}}. Os caminhos de visão não atestam uma ferramenta executável pronta.

A validação técnica é feita pelas revisoras de pares; o núcleo só organiza e mostra a rastreabilidade. Seus comandos são **EM CONSTRUÇÃO**; ele não prova identidade das IAs nem substitui a futura ferramenta `hbn` e as garantias do r11.

## Como contribuir

Um contribuidor pode propor casos de divergência, critérios de validade do parecer, exemplos legíveis de devolução e testes contra falsa revisão. Cada rascunho registra as alternativas, passa por duas famílias diferentes da construtora e vai ao titular para “aprovado” próprio. Achados geram nova versão; as Quartas tornam visível a evolução. Fontes: série 6, respostas 2–5, 7, 8, 10 e 17; série 9, respostas 12 e 15.

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
