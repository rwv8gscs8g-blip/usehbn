# Os dois sentidos de membrana

**HISTÓRICO:** na v3, membrana era um pacote do protocolo para um projeto, com origem e integridade declaradas. A [cópia limpa do core/07](MEMBRANA-V3.md) preserva esse desenho sem os casos internos. Os scripts legados não são executados nem promovidos aqui; o mapa de origem §1/A1, 1.24, os classifica sem prova suficiente.

**PRONTO como texto-gabarito:** na v4, o [Requisito G da especificação r11](../protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md#requisito-g--barreira-membrana-condição-para-todas-as-garantias) descreve uma barreira de execução. Ela deve limitar a escrita ao plano, proteger fontes e estado interno, encaminhar os atos protegidos pela ferramenta e testar sua própria contenção. Sem barreira provada, deve declarar que a garantia cobre só o que passa pela ferramenta. A decisão 0009 aprova o texto; a ferramenta e essa proteção completa **não existem**.

**DECIDIDO:** o modo isolado prevê IAs locais de três famílias e verificação local. A [decisão 0004](../../08-historia/decisoes/0004-funcionamento-isolado-e-ias-locais.md), com sua nota de precisão, distingue o resumo confirmado na série 6, resposta 1, dos detalhes interpretados pela orquestradora. **EM CONSTRUÇÃO / não implementado:** integração com IAs locais e modo isolado. Fonte: r17 §1; especificação r11, estado e regra comum.

Um manifesto detecta diferença de bytes; sozinho não impede que a IA escreva por fora. Os guards desta entrega têm o alcance descrito em [guards](../../guards/README.md); não substituem a membrana completa nem atualizam projetos consumidores. Fontes: especificação r11, G; plano v3 §§3–5.

AGPLv3 — [licença integral](../../LICENSE).
