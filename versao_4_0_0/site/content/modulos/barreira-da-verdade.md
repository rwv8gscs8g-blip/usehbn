+++
title = "Barreira da Verdade"
template = "page.html"
weight = 6
[extra]
state = "VISÃO"
rail_done = "r17 aprovado define resposta de quatro itens."
rail_now = "Testar alegação, fonte, prova e limite em casos reais."
rail_next = "Detectar alegações sem prova, sem prometer verdade automática."
+++

[Conceito: origem, estado e evolução](/conceitos/barreira-da-verdade/).

**Estado deste módulo: VISÃO.** Há um procedimento **PRONTO** de quatro itens no {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me aprovado, §6" />}}; esta página não cria outra regra. Quando a pessoa aponta divergência ou a ferramenta acha diferença, a resposta deve expor: o que fez com prova; o que disse que fez e não fez; o que não verificou; e a regra ou princípio violado, se houver. Fonte: decisão 0009, § “O que passa a valer como regra”, e MODULO-ENTREVISTE-ME-r17.md, §6. A ferramenta que emitiria o alerta ainda não existe (MAPA-V4-COMPLETA.md, §1 A2, item 2.04).

## O que existe hoje

**Sem original de maio deste módulo.** As duas fontes preservadas ao lado vêm da v0.3 (MAPA-V4-COMPLETA.md, §1 A1, itens 1.30–1.31).

O {{< repositorio config caminho="versao_4_0_0/05-modulos/barreira-da-verdade/TRUTH-BARRIER.md" texto="texto Truth Barrier da v0.3" />}} é **HISTÓRICO**. O {{< repositorio config caminho="versao_4_0_0/05-modulos/barreira-da-verdade/truth_barrier.py" texto="código Python da v0.3" />}} está preservado como **fonte K−**, não como regra, verificador de verdade ou garantia vigente. Ele procura expressões de certeza e risco e devolve avisos; seu único teste citado pelo mapa é indireto e fraco (MAPA-V4-COMPLETA.md, §1 A1, item 1.31, e §2 A1, item 1.31). Os dois arquivos históricos, {{< repositorio config caminho="versao_4_0_0/05-modulos/barreira-da-verdade/truth_barrier.py" texto="código" />}} e {{< repositorio config caminho="versao_4_0_0/05-modulos/barreira-da-verdade/TRUTH-BARRIER.md" texto="texto" />}}, conservam a licença Apache 2.0 original ({{< repositorio config caminho="versao_4_0_0/05-modulos/barreira-da-verdade/LICENSE-Apache-2.0" texto="texto da licença" />}}); o texto novo desta página é AGPLv3.

Não confundir esta Barreira da Verdade com o **Requisito G, Barreira/membrana**, da {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação de segurança aprovada" />}}, § “Requisito G”. Esse requisito é gabarito de uma ferramenta ainda não construída (decisão 0009, § “O que passa a valer como regra”; MAPA-V4-COMPLETA.md, §1 A1, itens 1.25 e 1.30).

## Como se liga aos outros módulos

Na **VISÃO**, Entreviste-me recebe a contestação; [Marcadores](/modulos/marcadores/) mostram alerta só com sua condição comprovada; [Auditoria Cruzada](/modulos/auditoria-cruzada/) examina a evidência; [Segurança](/modulos/seguranca/) remete aos guards para atos técnicos. Fonte: MODULO-ENTREVISTE-ME-r17.md, §§6 e 9; ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md, Requisito G.

## Para onde vai

O próximo ciclo deve separar afirmação, fonte, teste e limite em casos reais, inclusive quando o disco contradiz a resposta. Um verificador futuro pode ajudar a detectar alegações sem prova, mas não pode certificar “verdade” só por heurística. A construtora prepara, duas famílias independentes revisam, o titular aprova o módulo e a Quarta acompanha erros e correções (série 6, respostas 2 e 5; série 9, resposta 12). **Contribuidor:** pode oferecer um caso reproduzível de alegação falsa, uma prova verificável, um teste negativo ou uma forma mais clara de declarar o não verificado (série 9, resposta 15).

## Linha de evolução

1. **Feito:** r17 aprovado define resposta de quatro itens.
2. **Próxima Quarta:** Testar alegação, fonte, prova e limite em casos reais.
3. **Depois (VISÃO):** Detectar alegações sem prova, sem prometer verdade automática.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/barreira-da-verdade/VISAO.md" texto="Visão do módulo" />}}. Os caminhos de visão não atestam uma ferramenta executável pronta.

## Como contribuir

**Contribuição:** traga caso reproduzível de alegação falsa, prova verificável ou teste negativo, como propõe a visão.

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
