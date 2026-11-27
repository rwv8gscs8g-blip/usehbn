+++
title = "Coordenação entre IAs"
template = "page.html"
weight = 25
[extra]
state = "VISÃO"
rail_done = "r17 descreve bastão, arquivos e retomada."
rail_now = "Ensaiar perda de mensagem e retomada compreensível."
rail_next = "Conferir automaticamente o que hoje depende de registro manual."
+++

**Estado do material de maio: HISTÓRICO. Estado desta página: VISÃO.** Existe um original de maio, `COORDENACAO-INTER-IA.md`, sha256 `d331f73f34a38d6481b9eee78de20cf9d8ae6aaa21633187d9de32093d74d9c6`. Ele permanece no histórico privado porque inclui detalhes internos do primeiro resultado do uso objetivo do protocolo. Não há cópia pública byte a byte nem módulo novo aprovado com esse nome. Fontes: mapa da v4, tabela A2, item 2.10 e seção 4; plano v4, seções D e I; série 9, resposta 14.

## O que existe hoje

O {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17" />}}, seção 7b, já contém regras aprovadas sobre canal direto ou cópia na tela, prompts salvos, bastão e limites sem ferramenta. A v3 quente também tem papéis e rito de onda descritos em `versao_3_0_0/BOOT.md`, seções 5–7; essa fonte da v3 não é uma nova especificação da v4. As decisões 0002 e 0003 registram o canal e a falha de entrega que motivou conferi-lo. Fonte de estado: mapa da v4, A2.2.10; decisão 0009, seção “O que passa a valer”.

## Como se liga aos outros módulos

O [Entreviste-me](/modulos/entreviste-me/) inicia e retoma o trabalho; a [Auditoria Cruzada](/modulos/auditoria-cruzada/) precisa de pedidos e pareceres atribuídos às famílias corretas; [Marcadores](/modulos/marcadores/) torna o estado legível; a [Segurança](/modulos/seguranca/) aponta para as travas técnicas. A relação com o livro e a passagem de bastão já está no r17, seção 7b. Esta visão não adota as convenções antigas do original de maio como regra.

## Para onde vai

A visão é uma coordenação que mostre à pessoa quem escreve, quem revisa, o que foi enviado, o que foi recebido e o que falta, inclusive quando o canal direto não funcionar. A ferramenta futura deve conferir o que hoje depende de registro manual. São metas; não há aqui promessa de implementação já provada. Fontes: decisão 0002, seção “Atualização”; decisão 0003, seção “Correções”; r17, seções 7b e 9.2; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11" />}}, seção “Estado” e requisitos A, B e F.

## Linha de evolução

1. **Feito:** r17 descreve bastão, arquivos e retomada.
2. **Próxima Quarta:** Ensaiar perda de mensagem e retomada compreensível.
3. **Depois (VISÃO):** Conferir automaticamente o que hoje depende de registro manual.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/coordenacao-entre-ias/VISAO.md" texto="Visão do módulo" />}}. Os caminhos de visão não atestam uma ferramenta executável pronta.

## Como contribuir

Um contribuidor pode propor um caso de perda de mensagem, uma forma de retomada compreensível ou um teste que detecte troca de família ou escrita fora do escopo. O desenho vai a duas famílias revisoras diferentes da construtora, e só se torna regra após “aprovado” do titular. As Quartas mostram as falhas observadas e a próxima melhoria. Fontes: decisão 0003, seção “Falhas do protocolo”; série 6, respostas 2, 5 e 8; série 9, respostas 12 e 15.

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
