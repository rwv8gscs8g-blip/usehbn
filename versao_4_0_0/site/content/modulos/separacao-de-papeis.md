+++
title = "Separação de papéis — visão do tema 05"
template = "page.html"
weight = 5
[extra]
state = "VISÃO"
rail_done = "O contrato aprovado pede duas revisões sobre o mesmo pacote."
rail_now = "Testar um ciclo com autor, duas famílias revisoras e hashes explícitos, marcando o que cada uma conferiu; depois usar os casos negativos da especificação para tentar falsificar papel ou parecer."
rail_next = "Faltam prova da identidade da IA que produziu cada parecer e uma barreira que impeça escrita fora do plano."
+++

**Estado desta página: VISÃO.** A regra textual de construtora e duas revisoras independentes está **PRONTA** no {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §9" />}}, aprovado pela {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decisão 0009" />}}. A verificação forte de identidade e escrita continua **VISÃO** da {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11, requisitos A e G" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md" texto="nota de estado" />}}.

## O que existe hoje

Quem entrevista e planeja, quem constrói, quem revisa e quem decide têm funções distintas. O r17 exige que a construtora não seja uma das duas revisoras e que as revisoras sejam de famílias diferentes entre si e da construtora. O titular decide nos pontos reservados a ele. Fonte: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §§9.1–9.3" />}}.

O contrato aprovado pede duas revisões sobre o mesmo pacote. Sem `hbn`, o resultado pode ser “revisado sem a ferramenta hbn”, com os limites declarados: não dá 🤝 nem libera ato sem volta. Os {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="guards da v4" />}} protegem o repositório no escopo descrito para esta versão; não são os recibos de identidade do requisito A. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §9.3, item 2b" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md" texto="nota dos aprovados" />}}.

O catálogo histórico via papéis escritos, mas isolamento incompleto. Desde então, a série 6 detalhou o arranjo deste dossiê e o r17 aprovado fixou a revisão por duas famílias, incluindo o rótulo honesto sem ferramenta. O arranjo específico da orquestradora e de uma revisora da mesma família **não foi estendido a todo projeto**; o r17 deixa essa decisão ao titular. Fonte histórica: `versao_3_0_0/site/data/temas.toml`, tema 05; fontes atuais: {{< repositorio config caminho="versao_4_0_0/08-historia/entrevistas/serie-006.md" texto="série 6" />}}, {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §9" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decisão 0009" />}}.

## Como se liga aos outros módulos

Veja também [Auditoria Cruzada](/modulos/auditoria-cruzada/). A relação descrita na visão não cria garantia nova.

## Para onde vai

Reduzir autoaprovação e tornar visível quem examinou exatamente qual conteúdo. A família é a origem do modelo, não o nome do aplicativo; a tabela protegida e os recibos previstos pertencem à ferramenta futura. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §§9.1–9.3 e 14" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11, requisito A" />}}.

Faltam prova da identidade da IA que produziu cada parecer e uma barreira que impeça escrita fora do plano. A especificação r11 descreve esses testes; a decisão 0009 aprovou o texto como gabarito, não como garantia em operação. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11, requisitos A e G" />}}; {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decisão 0009" />}}.

## Linha de evolução

1. **Feito:** O contrato aprovado pede duas revisões sobre o mesmo pacote.
2. **Próxima Quarta:** A fonte não fixa data; propõe: Testar um ciclo com autor, duas famílias revisoras e hashes explícitos, marcando o que cada uma conferiu; depois usar os casos negativos da especificação para tentar falsificar papel ou parecer.
3. **Depois (VISÃO):** Faltam prova da identidade da IA que produziu cada parecer e uma barreira que impeça escrita fora do plano.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/separacao-de-papeis/VISAO.md" texto="Visão do tema" />}}. A visão não equivale a código executável entregue.

## Como contribuir

Testar um ciclo com autor, duas famílias revisoras e hashes explícitos, marcando o que cada uma conferiu; depois usar os casos negativos da especificação para tentar falsificar papel ou parecer. Contribuições podem propor esses casos sem apresentar a revisão manual como identidade autenticada. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §§7b e 9" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11, requisito A" />}}.

**Ponto em esclarecimento para uma série do Entreviste-me:** quais funções devem ser incompatíveis na mesma IA, mesmo sob pressão de prazo? Fonte da pergunta: catálogo histórico, tema 05.

## Fontes

- {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17" />}}, {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/entrevistas/serie-006.md" texto="série 6" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decisão 0009" />}} e {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="guards da v4" />}}.
- **HISTÓRICO, fora do pacote público:** `versao_3_0_0/site/data/temas.toml`, tema 05, e `versao_3_0_0/core/02-papeis.md`. São proveniência, não regra nova da v4; ver {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="ponte" />}}.

Licença da v4: **AGPLv3** — {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decisão 0011, §5" />}}; {{< repositorio config caminho="versao_4_0_0/LICENSE" texto="texto da licença" />}}.

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
