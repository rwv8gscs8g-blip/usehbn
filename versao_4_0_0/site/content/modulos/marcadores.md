+++
title = "Marcadores"
template = "page.html"
weight = 23
[extra]
state = "PRONTO"
rail_done = "r7 aprovado define 12 sinais condicionais; nove não podem ser usados."
rail_now = "Testar as condições e os avisos sem a ferramenta hbn."
rail_next = "Conferir sinais com evidência técnica, após construção da ferramenta."
+++

**Estado do módulo: PRONTO como texto aprovado. Estado deste arquivo: VISÃO.** A regra está em {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-MARCADORES-r7.md" texto="Marcadores r7" />}}, aprovado pela decisão 0009, seção “O que passa a valer como regra”, apesar do cabeçalho antigo do próprio r7. O {{< repositorio config caminho="versao_4_0_0/05-modulos/marcadores/ORIGINAL-MAIO.md" texto="original de maio" />}} é **HISTÓRICO** e está preservado byte a byte; suas referências antigas não são links de navegação da v4. Fonte: mapa da v4, tabela A2, itens 2.02 e 2.03; r7, seções 1 e 4.

## O que existe hoje

O original registra 21 sinais. O r7 organiza 12 com condição escrita e nove ainda sem condição; esses nove não podem ser usados. Há ressalvas expressas para as condições de ✅, ⚖️ e 🟣, que não devem ser resolvidas por esta visão. Sem a ferramenta `hbn`, os sinais permitidos levam o aviso de não verificação; 🤝, 🟢 e 🔵 não aparecem como verificados. Fonte: r7, seções 2, 3, 5 e 6; mapa da v4, seção A2, item 2.02; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11" />}}, seção “Estado”.

O titular disse literalmente: “Esses marcadores não podem ser só cerimônia.  Devem representar segurança real”. Fonte: decisão 0001, “Fala adicional (22/11/2026)”; r7, seção 1. Esta frase explica por que um sinal não é prova só por aparecer no chat.

## Como se liga aos outros módulos

O [Entreviste-me](/modulos/entreviste-me/) mostra os sinais à pessoa; a [Auditoria Cruzada](/modulos/auditoria-cruzada/) dá contexto aos sinais de revisão; a [Coordenação entre IAs](/modulos/coordenacao-entre-ias/) aos de bastão e retomada. {{< repositorio config caminho="versao_4_0_0/02-regras/principios/PRINCIPIOS.md" texto="Princípios" />}}, [Três Árvores](/modulos/tres-arvores/) e [Cápsulas de Consentimento](/modulos/capsulas-de-consentimento/) são as fontes de condições ainda pendentes. A [Segurança](/modulos/seguranca/) remete à prova técnica. Fonte: r7, seção 3, tabela dos nove sem condição, e seção 4; r17, seção 3.3.

## Para onde vai

A visão é que a ferramenta emita cada sinal após conferir no disco a condição escrita e permita conferir a prova a qualquer momento. Condições dos nove pendentes serão propostas junto com os módulos responsáveis, sem presumir que já estão aprovadas ou implementadas. Fonte: r7, seções 2, 3 e 6; especificação r11, requisito E, como gabarito ainda sem implementação.

## Linha de evolução

1. **Feito:** r7 aprovado define 12 sinais condicionais; nove não podem ser usados.
2. **Próxima Quarta:** Testar as condições e os avisos sem a ferramenta hbn.
3. **Depois (VISÃO):** Conferir sinais com evidência técnica, após construção da ferramenta.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/marcadores/VISAO.md" texto="Visão do módulo" />}} · {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-MARCADORES-r7.md" texto="Marcadores r7" />}}. Os caminhos de visão não atestam uma ferramenta executável pronta.

## Como contribuir

Um contribuidor pode propor uma condição verificável, um teste negativo, uma explicação mais clara no idioma da pessoa ou um sinal novo sem sobreposição. A proposta deve dizer qual evidência a ferramenta examinaria. Mudanças seguem novo ciclo, revisão por duas famílias diferentes da construtora e “aprovado” do titular; as Quartas apresentam candidatos e resultados. Fonte: r7, seções 2 e 4; série 6, respostas 2 e 5; série 9, respostas 12 e 15.

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
