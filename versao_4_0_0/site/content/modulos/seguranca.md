+++
title = "Segurança"
template = "page.html"
weight = 26
[extra]
state = "VISÃO"
rail_done = "Guards v4 são a regra técnica; r11 é gabarito textual."
rail_now = "Testar falha reproduzível e bloqueio pelo guard."
rail_next = "Conferir garantias da ferramenta hbn quando ela existir."
+++

**Estado do material de maio: HISTÓRICO. Estado desta página: VISÃO.** O original `SEGURANCA.md`, sha256 `b79b77002340172ce5bfe566aee04dc31e3473617ff695dd3483d73aa9384585`, permanece no histórico privado porque descreve detalhes internos do primeiro resultado do uso objetivo do protocolo. Não há cópia pública byte a byte. Fontes: mapa da v4, tabela A2, item 2.11 e seção 4; plano v4, seção I; série 9, resposta 14.

## O que existe hoje

A regra técnica da v4 pertence a {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="guards/README.md" />}}. Esta visão apenas aponta para ela; não define nem repete seus critérios. O {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="texto aprovado da especificação r11" />}} é gabarito da futura ferramenta `hbn`, e a própria seção “Estado” diz que ela não existe e que suas garantias não estão em vigor. Fontes: plano v4, seção D (“Segurança tem um dono só”); decisão 0009, limites; especificação r11, “Estado”.

## Como se liga aos outros módulos

O [Entreviste-me](/modulos/entreviste-me/) expõe limites à pessoa; [Marcadores](/modulos/marcadores/) comunica resultados apenas quando a condição escrita permitir; [Auditoria Cruzada](/modulos/auditoria-cruzada/) examina a evidência; [Coordenação entre IAs](/modulos/coordenacao-entre-ias/) acompanha a autoria e os handoffs; a [Barreira da Verdade](/modulos/barreira-da-verdade/) trata da proporção entre afirmação e prova. Nenhuma dessas páginas substitui os guards. Fontes: r17, seções 3, 6, 7b e 9; especificação r11, “Estado”; plano v4, seção D.

## Para onde vai

A visão é ampliar a cobertura verificável dos guards e construir a ferramenta a partir do gabarito aprovado, com testes contra tentativas de burla e relato claro do que foi efetivamente conferido. Cada garantia futura precisa de código e prova antes de ser anunciada como funcionando. Fonte: série 9, resposta 15; especificação r11, abertura e “Estado”; plano v3, seções 3 e 5; plano v4, seção D.

## Linha de evolução

1. **Feito:** Guards v4 são a regra técnica; r11 é gabarito textual.
2. **Próxima Quarta:** Testar falha reproduzível e bloqueio pelo guard.
3. **Depois (VISÃO):** Conferir garantias da ferramenta hbn quando ela existir.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/seguranca/VISAO.md" texto="Visão do módulo" />}} · {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="Guards da v4" />}} · {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="Gabarito r11" />}}. Os caminhos de visão não atestam uma ferramenta executável pronta.

## Como contribuir

Um contribuidor pode propor uma falha reproduzível, um teste negativo ou um guard com evidência de bloqueio, indicando alvo, comando e resultado. A mudança segue revisão por duas famílias diferentes da construtora e “aprovado” do titular; as Quartas apresentam o que foi corrigido e o que continua pendente. O texto normativo fica em {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="guards/README.md" />}}. Fontes: série 6, respostas 2, 5 e 21; série 9, respostas 12 e 15; plano v4, seção D.

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
