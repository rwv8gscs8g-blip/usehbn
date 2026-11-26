# Membrana

**Estado na v4: VISÃO para contenção completa.** O Requisito G está **PRONTO como texto-gabarito aprovado**, mas a ferramenta `hbn` e a barreira completa ainda não existem. Fonte: [nota dos quatro textos](../../02-regras/protocolo/NOTA-DE-ESTADO.md) e [Requisito G](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md#requisito-g--barreira-membrana-condição-para-todas-as-garantias).

## Origem

Há dois sentidos documentados. Na v3, membrana era um pacote do protocolo para um projeto, com manifesto de origem e integridade; essa forma está **HISTÓRICA** na [cópia limpa](../../02-regras/membrana/MEMBRANA-V3.md). Na especificação v4, é a barreira de execução que limita onde a IA escreve e encaminha atos protegidos pela ferramenta. Fonte: [“Os dois sentidos de membrana”](../../02-regras/membrana/README.md) e [Requisito G](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md#requisito-g--barreira-membrana-condição-para-todas-as-garantias).

## Linha de evolução

1. **HISTÓRICO — v3:** snapshot e fronteira entre repositório do protocolo e projeto consumidor, sem promoção automática dos scripts antigos. Fonte: [membrana v3](../../02-regras/membrana/MEMBRANA-V3.md) e [leitura de seus limites](../../02-regras/membrana/README.md).
2. **PRONTO como gabarito — v4:** exigir escopo de escrita, proteção de fontes, teste negativo da barreira e aviso quando a contenção não puder ser provada. A existência do texto não demonstra essas garantias em execução. Fonte: [especificação r11, G](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md#requisito-g--barreira-membrana-condição-para-todas-as-garantias).
3. **VISÃO — próxima prova:** ensaiar escrita fora do plano e ato protegido por caminho externo no ambiente real, declarando o alcance por ferramenta. Fonte: [testes negativos de G](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md#requisito-g--barreira-membrana-condição-para-todas-as-garantias).

## Pontos ainda em esclarecimento

- **Série proposta ao titular:** a membrana deve ter módulo próprio ou permanecer arquitetura compartilhada? O [mapa, item 1.26](../../MAPA.md) registra a pergunta sem decisão.
- **Série proposta ao titular:** qual ambiente pode receber cada nível de garantia quando só parte das ações passa pela ferramenta? Fonte: [Requisito G](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md#requisito-g--barreira-membrana-condição-para-todas-as-garantias).

## Fontes

[Membrana v3](../../02-regras/membrana/README.md) · [especificação r11](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md) · [mapa público](../../MAPA.md). Texto novo sob [AGPLv3](../../LICENSE).
