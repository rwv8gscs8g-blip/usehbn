# Barreira da Verdade — VISÃO

[Conceito: origem, estado e evolução](../../03-conceitos/barreira-da-verdade/VISAO.md).

**Estado deste módulo: VISÃO.** Há um procedimento **PRONTO** de quatro itens no [Entreviste-me aprovado, §6](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); esta página não cria outra regra. Quando a pessoa aponta divergência ou a ferramenta acha diferença, a resposta deve expor: o que fez com prova; o que disse que fez e não fez; o que não verificou; e a regra ou princípio violado, se houver. Fonte: decisão 0009, § “O que passa a valer como regra”, e MODULO-ENTREVISTE-ME-r17.md, §6. A ferramenta que emitiria o alerta ainda não existe (MAPA-V4-COMPLETA.md, §1 A2, item 2.04).

## Fontes históricas e limite

**Sem original de maio deste módulo.** As duas fontes preservadas ao lado vêm da v0.3 (MAPA-V4-COMPLETA.md, §1 A1, itens 1.30–1.31).

O [texto Truth Barrier da v0.3](TRUTH-BARRIER.md) é **HISTÓRICO**. O [código Python da v0.3](truth_barrier.py) está preservado como **fonte K−**, não como regra, verificador de verdade ou garantia vigente. Ele procura expressões de certeza e risco e devolve avisos; seu único teste citado pelo mapa é indireto e fraco (MAPA-V4-COMPLETA.md, §1 A1, item 1.31, e §2 A1, item 1.31). Os dois arquivos históricos, [código](truth_barrier.py) e [texto](TRUTH-BARRIER.md), conservam a licença Apache 2.0 original ([texto da licença](LICENSE-Apache-2.0)); o texto novo desta página é AGPLv3.

Não confundir esta Barreira da Verdade com o **Requisito G, Barreira/membrana**, da [especificação de segurança aprovada](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md), § “Requisito G”. Esse requisito é gabarito de uma ferramenta ainda não construída (decisão 0009, § “O que passa a valer como regra”; MAPA-V4-COMPLETA.md, §1 A1, itens 1.25 e 1.30).

## Interação, destino e ciclos

Na **VISÃO**, Entreviste-me recebe a contestação; [Marcadores](../marcadores/VISAO.md) mostram alerta só com sua condição comprovada; [Auditoria Cruzada](../auditoria-cruzada/VISAO.md) examina a evidência; [Segurança](../seguranca/VISAO.md) remete aos guards para atos técnicos. Fonte: MODULO-ENTREVISTE-ME-r17.md, §§6 e 9; ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md, Requisito G.

O próximo ciclo deve separar afirmação, fonte, teste e limite em casos reais, inclusive quando o disco contradiz a resposta. Um verificador futuro pode ajudar a detectar alegações sem prova, mas não pode certificar “verdade” só por heurística. A construtora prepara, duas famílias independentes revisam, o titular aprova o módulo e a Quarta acompanha erros e correções (série 6, respostas 2 e 5; série 9, resposta 12). **Contribuidor:** pode oferecer um caso reproduzível de alegação falsa, uma prova verificável, um teste negativo ou uma forma mais clara de declarar o não verificado (série 9, resposta 15).

## English summary

**VISION.** The approved Interview module already defines a four-part response to discrepancies. The old Python heuristic is historical source code marked K−, not a truth guarantee. Future cycles may test evidence checks with two independent AI reviewer families and human approval.

---
Texto público: AGPLv3.
