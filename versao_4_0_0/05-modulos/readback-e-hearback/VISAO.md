# Readback e hearback — visão do tema 07

**Estado desta página: VISÃO.** O par readback/hearback tem rito na v3, aqui **HISTÓRICO**. Na v4, a revisão por pares e o “aprovado” do titular são **PRONTOS como texto** no [Entreviste-me r17](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); a autorização assinada para a exúvia e mudanças protegidas está **DECIDIDA** no plano v4. Esses atos não importam automaticamente o JSON da v3. Fontes: [decisão 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md); [fontes do plano v4](../../01-estado/FONTES.md), P4 §B.

## Abertura

Readback é a devolução, pela IA, do que entendeu e do escopo da obra; hearback é a confirmação ou correção humana registrada para esse escopo. Na v3, o contrato incluía `files_allowed`, evidência de leitura e `human_status`; o hearback podia receber assinatura SSH do titular. Isso descreve a origem histórica do tema, sem afirmar que a v4 já opera o mesmo rito. Fonte histórica: `versao_3_0_0/core/03-rito-da-onda.md`, §§ “Readback” e “Hearback”.

## Para que serve

Evitar que um “sim” vago seja usado para outra mudança. A pessoa deve ver o que vai mudar, qual evidência foi lida, que revisão houve e qual ato específico ela confirma. O r17 exige pareceres sobre o mesmo pacote e reserva atos sem volta ao titular; o plano v4 exige assinatura sobre autorizações de escopo exato. Fontes: [Entreviste-me r17, §§9–10](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [fontes do plano v4](../../01-estado/FONTES.md), P4 §§B e G.

## O que existe de fato

Há o texto aprovado do r17 e, na preparação da v4, um [guard em construção](../../guards/README.md) para mudanças protegidas com autorização nova, hash dos arquivos e assinatura do titular. A [decisão 0011](../../08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md) aprova o escopo do lançamento fundador, mas não prova que o manifesto final, as assinaturas ou o transporte já tenham ocorrido. Fonte de estado: [estado inicial da v4](../../01-estado/ESTADO.md).

## O que mudou desde 25/09

O catálogo histórico chamava o tema de **parcial** e citava o hearback 0011 da v3, limitado à fase de desenho. Depois, a decisão 0009 aprovou o r17 e a decisão 0011 fixou o escopo do lançamento; o plano v4 especificou assinatura do titular para a exúvia e mudanças protegidas. Nenhum desses fatos transforma o hearback antigo em autorização da v4. Fonte histórica: `versao_3_0_0/site/data/temas.toml`, tema 07; fontes atuais: [decisão 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md), [decisão 0011](../../08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md), [fontes do plano](../../01-estado/FONTES.md), P4 §§B e G.

## O que falta

Falta definir uma apresentação curta e completa do escopo no chat, ligar essa apresentação aos bytes assinados e testar a recusa de aprovação falsa ou reaproveitada. O [guard da v4](../../guards/README.md) documenta testes internos; a revisão por outras famílias e a assinatura humana do pacote final ainda são passos do plano. Fontes: [Entreviste-me r17, §§9–10](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [estado inicial](../../01-estado/ESTADO.md).

## Próximo passo

Montar um caso de readback compreensível que cite arquivos e hashes exatos, depois confrontá-lo com uma autorização de teste e pedir a duas famílias que procurem ambiguidade. Um contribuidor pode propor exemplos em que o mesmo “aprovado” tentaria cobrir escopos diferentes. Fontes: [Entreviste-me r17, §9](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [guard da v4, formato de autorização](../../guards/README.md).

**Ponto em esclarecimento para uma série do Entreviste-me:** o que cabe numa aprovação curta e o que precisa de explicação mais longa? Fonte da pergunta: catálogo histórico, tema 07.

## Fontes

- [Entreviste-me r17](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), [decisão 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md), [decisão 0011](../../08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md), [guard da v4](../../guards/README.md) e [fontes do plano](../../01-estado/FONTES.md).
- **HISTÓRICO, fora do pacote público:** `versao_3_0_0/site/data/temas.toml`, tema 07; `versao_3_0_0/core/03-rito-da-onda.md`; `versao_3_0_0/.hbn/hearbacks/hb0011-jaula-autorizacao-quorum-design-hearback.json`. A [ponte](../../90-ponte-legado/INDICE.md) delimita a proveniência privada.

Licença da v4: **AGPLv3** — [decisão 0011, §5](../../08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md); [texto da licença](../../LICENSE).
