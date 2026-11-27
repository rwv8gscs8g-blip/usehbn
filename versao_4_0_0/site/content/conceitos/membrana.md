+++
title = "Membrana"
template = "page.html"
weight = 3
[extra]
state = "VISÃO"
rail_done = "snapshot e fronteira entre repositório do protocolo e projeto consumidor, sem promoção automática dos scripts antigos."
rail_now = "exigir escopo de escrita, proteção de fontes, teste negativo da barreira e aviso quando a contenção não puder ser provada."
rail_next = "ensaiar escrita fora do plano e ato protegido por caminho externo no ambiente real, declarando o alcance por ferramenta."
+++

**Estado na v4: VISÃO para contenção completa.** O Requisito G está **PRONTO como texto-gabarito aprovado**, mas a ferramenta `hbn` e a barreira completa ainda não existem. Fonte: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md" texto="nota dos quatro textos" />}} e {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="Requisito G" />}}.

## Origem

Há dois sentidos documentados. Na v3, membrana era um pacote do protocolo para um projeto, com manifesto de origem e integridade; essa forma está **HISTÓRICA** na {{< repositorio config caminho="versao_4_0_0/02-regras/membrana/MEMBRANA-V3.md" texto="cópia limpa" />}}. Na especificação v4, é a barreira de execução que limita onde a IA escreve e encaminha atos protegidos pela ferramenta. Fonte: {{< repositorio config caminho="versao_4_0_0/02-regras/membrana/README.md" texto="“Os dois sentidos de membrana”" />}} e {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="Requisito G" />}}.

## Linha de evolução

1. **HISTÓRICO — v3:** snapshot e fronteira entre repositório do protocolo e projeto consumidor, sem promoção automática dos scripts antigos. Fonte: {{< repositorio config caminho="versao_4_0_0/02-regras/membrana/MEMBRANA-V3.md" texto="membrana v3" />}} e {{< repositorio config caminho="versao_4_0_0/02-regras/membrana/README.md" texto="leitura de seus limites" />}}.
2. **PRONTO como gabarito — v4:** exigir escopo de escrita, proteção de fontes, teste negativo da barreira e aviso quando a contenção não puder ser provada. A existência do texto não demonstra essas garantias em execução. Fonte: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11, G" />}}.
3. **VISÃO — próxima prova:** ensaiar escrita fora do plano e ato protegido por caminho externo no ambiente real, declarando o alcance por ferramenta. Fonte: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="testes negativos de G" />}}.

## Pontos ainda em esclarecimento

- **Série proposta ao titular:** a membrana deve ter módulo próprio ou permanecer arquitetura compartilhada? O {{< repositorio config caminho="versao_4_0_0/MAPA.md" texto="mapa, item 1.26" />}} registra a pergunta sem decisão.
- **Série proposta ao titular:** qual ambiente pode receber cada nível de garantia quando só parte das ações passa pela ferramenta? Fonte: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="Requisito G" />}}.

## Fontes

{{< repositorio config caminho="versao_4_0_0/02-regras/membrana/README.md" texto="Membrana v3" />}} · {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11" />}} · {{< repositorio config caminho="versao_4_0_0/MAPA.md" texto="mapa público" />}}. Texto novo sob {{< repositorio config caminho="versao_4_0_0/LICENSE" texto="AGPLv3" />}}.
