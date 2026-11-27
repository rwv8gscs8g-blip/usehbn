+++
title = "Readback e hearback — visão do tema 07"
template = "page.html"
weight = 7
[extra]
state = "VISÃO"
rail_done = "Há o texto aprovado do r17 e, na preparação da v4, um guard em construção para mudanças protegidas com autorização nova, hash dos arquivos e assinatura do titular."
rail_now = "Montar um caso de readback compreensível que cite arquivos e hashes exatos, depois confrontá-lo com uma autorização de teste e pedir a duas famílias que procurem ambiguidade."
rail_next = "Falta definir uma apresentação curta e completa do escopo no chat, ligar essa apresentação aos bytes assinados e testar a recusa de aprovação falsa ou reaproveitada."
+++

**Estado desta página: VISÃO.** O par readback/hearback tem rito na v3, aqui **HISTÓRICO**. Na v4, a revisão por pares e o “aprovado” do titular são **PRONTOS como texto** no {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17" />}}; a autorização assinada para a exúvia e mudanças protegidas está **DECIDIDA** no plano v4. Esses atos não importam automaticamente o JSON da v3. Fontes: {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decisão 0009" />}}; {{< repositorio config caminho="versao_4_0_0/01-estado/FONTES.md" texto="fontes do plano v4" />}}, P4 §B.

## O que existe hoje

Readback é a devolução, pela IA, do que entendeu e do escopo da obra; hearback é a confirmação ou correção humana registrada para esse escopo. Na v3, o contrato incluía `files_allowed`, evidência de leitura e `human_status`; o hearback podia receber assinatura SSH do titular. Isso descreve a origem histórica do tema, sem afirmar que a v4 já opera o mesmo rito. Fonte histórica: `versao_3_0_0/core/03-rito-da-onda.md`, §§ “Readback” e “Hearback”.

Há o texto aprovado do r17 e, na preparação da v4, um {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="guard em construção" />}} para mudanças protegidas com autorização nova, hash dos arquivos e assinatura do titular. A {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decisão 0011" />}} aprova o escopo do lançamento fundador, mas não prova que o manifesto final, as assinaturas ou o transporte já tenham ocorrido. Fonte de estado: {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="estado inicial da v4" />}}.

O catálogo histórico chamava o tema de **parcial** e citava o hearback 0011 da v3, limitado à fase de desenho. Depois, a decisão 0009 aprovou o r17 e a decisão 0011 fixou o escopo do lançamento; o plano v4 especificou assinatura do titular para a exúvia e mudanças protegidas. Nenhum desses fatos transforma o hearback antigo em autorização da v4. Fonte histórica: `versao_3_0_0/site/data/temas.toml`, tema 07; fontes atuais: {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decisão 0009" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decisão 0011" />}}, {{< repositorio config caminho="versao_4_0_0/01-estado/FONTES.md" texto="fontes do plano" />}}, P4 §§B e G.

## Como se liga aos outros módulos

Veja também [Auditoria Cruzada](/modulos/auditoria-cruzada/). A relação descrita na visão não cria garantia nova.

## Para onde vai

Evitar que um “sim” vago seja usado para outra mudança. A pessoa deve ver o que vai mudar, qual evidência foi lida, que revisão houve e qual ato específico ela confirma. O r17 exige pareceres sobre o mesmo pacote e reserva atos sem volta ao titular; o plano v4 exige assinatura sobre autorizações de escopo exato. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §§9–10" />}}; {{< repositorio config caminho="versao_4_0_0/01-estado/FONTES.md" texto="fontes do plano v4" />}}, P4 §§B e G.

Falta definir uma apresentação curta e completa do escopo no chat, ligar essa apresentação aos bytes assinados e testar a recusa de aprovação falsa ou reaproveitada. O {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="guard da v4" />}} documenta testes internos; a revisão por outras famílias e a assinatura humana do pacote final ainda são passos do plano. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §§9–10" />}}; {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="estado inicial" />}}.

## Linha de evolução

1. **Feito:** Há o texto aprovado do r17 e, na preparação da v4, um guard em construção para mudanças protegidas com autorização nova, hash dos arquivos e assinatura do titular.
2. **Próxima Quarta:** A fonte não fixa data; propõe: Montar um caso de readback compreensível que cite arquivos e hashes exatos, depois confrontá-lo com uma autorização de teste e pedir a duas famílias que procurem ambiguidade.
3. **Depois (VISÃO):** Falta definir uma apresentação curta e completa do escopo no chat, ligar essa apresentação aos bytes assinados e testar a recusa de aprovação falsa ou reaproveitada.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/readback-e-hearback/VISAO.md" texto="Visão do tema" />}}. A visão não equivale a código executável entregue.

## Como contribuir

Montar um caso de readback compreensível que cite arquivos e hashes exatos, depois confrontá-lo com uma autorização de teste e pedir a duas famílias que procurem ambiguidade. Um contribuidor pode propor exemplos em que o mesmo “aprovado” tentaria cobrir escopos diferentes. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §9" />}}; {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="guard da v4, formato de autorização" />}}.

**Ponto em esclarecimento para uma série do Entreviste-me:** o que cabe numa aprovação curta e o que precisa de explicação mais longa? Fonte da pergunta: catálogo histórico, tema 07.

## Fontes

- {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decisão 0009" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decisão 0011" />}}, {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="guard da v4" />}} e {{< repositorio config caminho="versao_4_0_0/01-estado/FONTES.md" texto="fontes do plano" />}}.
- **HISTÓRICO, fora do pacote público:** `versao_3_0_0/site/data/temas.toml`, tema 07; `versao_3_0_0/core/03-rito-da-onda.md`; `versao_3_0_0/.hbn/hearbacks/hb0011-jaula-autorizacao-quorum-design-hearback.json`. A {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="ponte" />}} delimita a proveniência privada.

Licença da v4: **AGPLv3** — {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decisão 0011, §5" />}}; {{< repositorio config caminho="versao_4_0_0/LICENSE" texto="texto da licença" />}}.

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
