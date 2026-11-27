+++
title = "Radar"
template = "page.html"
weight = 17
[extra]
state = "VISÃO"
rail_done = "Módulo e 56 fichas históricas têm defeitos declarados."
rail_now = "Reparar fichas, contagem e critérios com o titular."
rail_next = "Testar entrada, revisão e recuo em casos reais."
+++

[Conceito: origem, estado e evolução](/conceitos/radar/).

**Estado do módulo: VISÃO; original de maio: HISTÓRICO.** A {{< repositorio config caminho="versao_4_0_0/05-modulos/radar/RADAR.md" texto="cópia byte a byte do original" />}} tem sha256 4989a3c9094a1366aa2426216ccc3256a7ef86949907af60ec2d7fa25c10a836. O {{< repositorio config caminho="versao_4_0_0/04-radar/VISAO.md" texto="conjunto de 56 fichas limpas" />}} está separado, com {{< repositorio config caminho="versao_4_0_0/04-radar/AVISO.md" texto="AVISO dos defeitos" />}}. Fonte: MAPA-V4-COMPLETA.md, §1 A2, item 2.12.

## O que existe hoje

O texto de maio apresenta seis estados, da observação ao arquivamento, e revisões periódicas (RADAR.md, §§ “Os seis estados” e “Cadência de revisão”). É modelo **HISTÓRICO**, ainda sem lapidação como regra. O estado das fichas também é histórico; o índice antigo diz 55, mas existem 56, e a régua de convergência não é consistente (MAPA-V4-COMPLETA.md, §2 A2, item 2.12).

## Como se liga aos outros módulos

O Radar pode alimentar [Fagocitose](/modulos/fagocitose/), que examina incorporação; [Cápsulas](/modulos/capsulas-de-consentimento/) podem documentar uma passagem; [Quarta](/modulos/quarta/) pode rever atrasos; [Auditoria Cruzada](/modulos/auditoria-cruzada/) pode questionar uma promoção. Essas relações vêm do original, § “Conexão com outros módulos”, e são **VISÃO** para a v4.

## Para onde vai

Um ciclo de lapidação precisa conferir fontes, reparar as 16 fichas com texto gerado com erro, corrigir a contagem e decidir com o titular a régua de princípios e os critérios de passagem. Outro ciclo testa o fluxo de entrada e revisão com casos reais. Cada versão vai a duas famílias revisoras diferentes da construtora e ao “aprovado” do titular; a Quarta acompanha o que funcionou e o que pede correção (série 6, respostas 2 e 5; série 9, resposta 12). Não há hoje um cadastro v4 validado (MAPA-V4-COMPLETA.md, §2 A2, item 2.12).

## Linha de evolução

1. **Feito:** Módulo e 56 fichas históricas têm defeitos declarados.
2. **Próxima Quarta:** Reparar fichas, contagem e critérios com o titular.
3. **Depois (VISÃO):** Testar entrada, revisão e recuo em casos reais.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/radar/VISAO.md" texto="Visão do módulo" />}}. Os caminhos de visão não atestam uma ferramenta executável pronta.

## Como contribuir

**Contribuidor:** pode trazer ficha nova ou correção com fonte datada, licença, evidência, risco e proposta de estado. Pode também apontar erro do arquivo histórico, sem alterar o original byte a byte (RADAR.md, §§ “Cinco vias de entrada” e “Estrutura de uma ficha”; série 9, resposta 15).

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
