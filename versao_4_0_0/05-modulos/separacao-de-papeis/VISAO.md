# Separação de papéis — visão do tema 05

**Estado desta página: VISÃO.** A regra textual de construtora e duas revisoras independentes está **PRONTA** no [Entreviste-me r17, §9](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), aprovado pela [decisão 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md). A verificação forte de identidade e escrita continua **VISÃO** da [especificação r11, requisitos A e G](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md); [nota de estado](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

## Abertura

Quem entrevista e planeja, quem constrói, quem revisa e quem decide têm funções distintas. O r17 exige que a construtora não seja uma das duas revisoras e que as revisoras sejam de famílias diferentes entre si e da construtora. O titular decide nos pontos reservados a ele. Fonte: [Entreviste-me r17, §§9.1–9.3](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md).

## Para que serve

Reduzir autoaprovação e tornar visível quem examinou exatamente qual conteúdo. A família é a origem do modelo, não o nome do aplicativo; a tabela protegida e os recibos previstos pertencem à ferramenta futura. Fontes: [Entreviste-me r17, §§9.1–9.3 e 14](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [especificação r11, requisito A](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md).

## O que existe de fato

O contrato aprovado pede duas revisões sobre o mesmo pacote. Sem `hbn`, o resultado pode ser “revisado sem a ferramenta hbn”, com os limites declarados: não dá 🤝 nem libera ato sem volta. Os [guards da v4](../../guards/README.md) protegem o repositório no escopo descrito para esta versão; não são os recibos de identidade do requisito A. Fontes: [Entreviste-me r17, §9.3, item 2b](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [nota dos aprovados](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

## O que mudou desde 25/09

O catálogo histórico via papéis escritos, mas isolamento incompleto. Desde então, a série 6 detalhou o arranjo deste dossiê e o r17 aprovado fixou a revisão por duas famílias, incluindo o rótulo honesto sem ferramenta. O arranjo específico da orquestradora e de uma revisora da mesma família **não foi estendido a todo projeto**; o r17 deixa essa decisão ao titular. Fonte histórica: `versao_3_0_0/site/data/temas.toml`, tema 05; fontes atuais: [série 6](../../08-historia/entrevistas/serie-006.md), [Entreviste-me r17, §9](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), [decisão 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md).

## O que falta

Faltam prova da identidade da IA que produziu cada parecer e uma barreira que impeça escrita fora do plano. A especificação r11 descreve esses testes; a decisão 0009 aprovou o texto como gabarito, não como garantia em operação. Fontes: [especificação r11, requisitos A e G](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md); [decisão 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md).

## Próximo passo

Testar um ciclo com autor, duas famílias revisoras e hashes explícitos, marcando o que cada uma conferiu; depois usar os casos negativos da especificação para tentar falsificar papel ou parecer. Contribuições podem propor esses casos sem apresentar a revisão manual como identidade autenticada. Fontes: [Entreviste-me r17, §§7b e 9](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [especificação r11, requisito A](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md).

**Ponto em esclarecimento para uma série do Entreviste-me:** quais funções devem ser incompatíveis na mesma IA, mesmo sob pressão de prazo? Fonte da pergunta: catálogo histórico, tema 05.

## Fontes

- [Entreviste-me r17](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), [especificação r11](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md), [série 6](../../08-historia/entrevistas/serie-006.md), [decisão 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md) e [guards da v4](../../guards/README.md).
- **HISTÓRICO, fora do pacote público:** `versao_3_0_0/site/data/temas.toml`, tema 05, e `versao_3_0_0/core/02-papeis.md`. São proveniência, não regra nova da v4; ver [ponte](../../90-ponte-legado/INDICE.md).

Licença da v4: **AGPLv3** — [decisão 0011, §5](../../08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md); [texto da licença](../../LICENSE).
