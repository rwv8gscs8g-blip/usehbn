# Segurança — visão do módulo

**Estado do material de maio: HISTÓRICO. Estado desta página: VISÃO.** O original `SEGURANCA.md`, sha256 `b79b77002340172ce5bfe566aee04dc31e3473617ff695dd3483d73aa9384585`, permanece no histórico privado porque descreve detalhes internos do primeiro resultado do uso objetivo do protocolo. Não há cópia pública byte a byte. Fontes: mapa da v4, tabela A2, item 2.11 e seção 4; plano v4, seção I; série 9, resposta 14.

## Onde está a regra

A regra técnica da v4 pertence a [guards/](../../guards/). Esta visão apenas aponta para ela; não define nem repete seus critérios. O [texto aprovado da especificação r11](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md) é gabarito da futura ferramenta `hbn`, e a própria seção “Estado” diz que ela não existe e que suas garantias não estão em vigor. Fontes: plano v4, seção D (“Segurança tem um dono só”); decisão 0009, limites; especificação r11, “Estado”.

## Como se liga aos outros módulos

O [Entreviste-me](../entreviste-me/VISAO.md) expõe limites à pessoa; [Marcadores](../marcadores/VISAO.md) comunica resultados apenas quando a condição escrita permitir; [Auditoria Cruzada](../auditoria-cruzada/VISAO.md) examina a evidência; [Coordenação entre IAs](../coordenacao-entre-ias/VISAO.md) acompanha a autoria e os handoffs; a [Barreira da Verdade](../barreira-da-verdade/VISAO.md) trata da proporção entre afirmação e prova. Nenhuma dessas páginas substitui os guards. Fontes: r17, seções 3, 6, 7b e 9; especificação r11, “Estado”; plano v4, seção D.

## Para onde vai

A visão é ampliar a cobertura verificável dos guards e construir a ferramenta a partir do gabarito aprovado, com testes contra tentativas de burla e relato claro do que foi efetivamente conferido. Cada garantia futura precisa de código e prova antes de ser anunciada como funcionando. Fonte: série 9, resposta 15; especificação r11, abertura e “Estado”; plano v3, seções 3 e 5; plano v4, seção D.

## Ciclos e contribuição

Um contribuidor pode propor uma falha reproduzível, um teste negativo ou um guard com evidência de bloqueio, indicando alvo, comando e resultado. A mudança segue revisão por duas famílias diferentes da construtora e “aprovado” do titular; as Quartas apresentam o que foi corrigido e o que continua pendente. O texto normativo fica em [guards/](../../guards/). Fontes: série 6, respostas 2, 5 e 21; série 9, respostas 12 e 15; plano v4, seção D.

## English summary

**Historical May material; this page is a VISION.** The May original stays private because it contains internal material. The v4 technical rules belong to `guards/`; the approved tool specification is an acceptance guide, not an implemented guarantee. Contributors can propose reproducible failures and negative tests, followed by two other reviewer families, holder approval and Wednesday iterations. Sources: plan v4 §D; decision 0009; series 9 answers 12 and 15.

*Licença da v4: AGPLv3 — série 9, resposta 13.*
