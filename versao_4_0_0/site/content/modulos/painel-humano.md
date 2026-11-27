+++
title = "Painel humano"
template = "page.html"
weight = 13
[extra]
state = "VISÃO"
rail_done = "A v4 tem uma pasta de estado e livro-razão preparada para a v4."
rail_now = "Prototipar as vistas “o que vale”, “o que mudou” e “o que pede minha decisão” com dados públicos de exemplo; testar se pessoas sem acesso ao código entendem riscos e pendências."
rail_next = "Falta uma vista testada com pessoas, alimentada pelo estado verdadeiro, que mostre evidência e limites de cada decisão sem sugerir que um clique assina ou libera uma onda."
+++

**Estado desta página: VISÃO.** Ela não cria um painel operacional nem um meio de aprovar mudanças. A licença escolhida para a v4 é AGPLv3. [^cat] [^s9]

## O que existe hoje

Uma pessoa deveria encontrar estado, provas, pendências e decisões em linguagem clara, sem precisar navegar por pastas ocultas. Este era o propósito do tema 13 no catálogo de 25/09. [^cat]

A v4 tem uma pasta de {{< repositorio config caminho="versao_4_0_0/01-estado/README.md" texto="estado e livro-razão" />}} preparada para a v4. O {{< repositorio config caminho="versao_4_0_0/MAPA.md" texto="mapa da v4" />}} distingue fonte, decisão e trabalho por fazer. Esses arquivos não demonstram uma interface operacional nem aprovação biométrica. [^estado] [^mapa] [^cat]

O catálogo descrevia uma vitrine estática e um painel ausente. Em 23/11, o titular pediu um site que mostre o que existe, o que será construído e como cada parte evolui; a v4 passou a ter um mapa público e páginas de visão. Isso melhora a explicação, mas ainda não constitui o painel de operação imaginado no catálogo. [^cat] [^s9] [^mapa]

## Como se liga aos outros módulos

Veja também [Livro-razão — visão do tema 08](/modulos/livro-razao/). A relação descrita na visão não cria garantia nova.

## Para onde vai

O painel proposto traduz o livro-razão e o estado em respostas a três perguntas: o que vale, o que mudou e o que pede minha decisão. A autoridade continua com o titular; a apresentação de uma informação não é um hearback assinado. [^cat] [^estado]

Falta uma vista testada com pessoas, alimentada pelo estado verdadeiro, que mostre evidência e limites de cada decisão sem sugerir que um clique assina ou libera uma onda. A aprovação requer seu próprio registro e escopo. [^cat] [^estado]

## Linha de evolução

1. **Feito:** A v4 tem uma pasta de estado e livro-razão preparada para a v4.
2. **Próxima Quarta:** A fonte não fixa data; propõe: Prototipar as vistas “o que vale”, “o que mudou” e “o que pede minha decisão” com dados públicos de exemplo; testar se pessoas sem acesso ao código entendem riscos e pendências.
3. **Depois (VISÃO):** Falta uma vista testada com pessoas, alimentada pelo estado verdadeiro, que mostre evidência e limites de cada decisão sem sugerir que um clique assina ou libera uma onda.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/painel-humano/VISAO.md" texto="Visão do tema" />}}. A visão não equivale a código executável entregue.

## Como contribuir

Prototipar as vistas “o que vale”, “o que mudou” e “o que pede minha decisão” com dados públicos de exemplo; testar se pessoas sem acesso ao código entendem riscos e pendências. Quem contribuir pode propor desenho de tela e roteiro de teste, com fonte para cada informação exibida. É proposta de trabalho, não função pronta. [^cat] [^s9]

Quais três informações devem aparecer primeiro ao abrir o painel? A pergunta veio do catálogo e permanece em esclarecimento com o titular. [^cat]

## Fontes

[^cat]: Catálogo histórico de 25/09, `versao_3_0_0/site/data/temas.toml`, tema 13. Proveniência externa à v4; o arquivo não foi copiado neste pacote.
[^estado]: {{< repositorio config caminho="versao_4_0_0/01-estado/README.md" texto="Estado da v4" />}} e {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="ESTADO.md" />}}.
[^mapa]: {{< repositorio config caminho="versao_4_0_0/MAPA.md" texto="Mapa público da v4" />}}, em especial os estados e os itens 4.01 e 5.21.
[^s9]: {{< repositorio config caminho="versao_4_0_0/08-historia/entrevistas/serie-009.md" texto="Série 9" />}}, respostas 9, 12, 13 e 15.

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
