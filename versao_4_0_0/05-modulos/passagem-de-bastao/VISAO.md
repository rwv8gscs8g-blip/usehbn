# Passagem de bastão — visão do tema 10

[Conceito: origem, estado e evolução](../../03-conceitos/bastao/VISAO.md).

**Estado desta página: VISÃO.** A regra de um portador por vez para o livro e o estado está **PRONTA como texto** no [Entreviste-me r17, §7b](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), aprovado pela [decisão 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md). A posse verificável é requisito da futura ferramenta `hbn`, não função provada nesta oficina. Fonte: [especificação r11, requisito B](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md); [nota dos aprovados](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

## Abertura

Passar o bastão é entregar à próxima IA o estado, o escopo e as pendências sem depender da memória do chat anterior. No r17, apenas uma IA por vez escreve no livro e no `estado.md`; cada prompt enviado identifica quem tem o bastão e o único arquivo permitido à destinatária. Sem `hbn`, isso é regra escrita, não exclusividade mecânica. Fontes: [Entreviste-me r17, §7b, itens 2, 3 e 6](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md).

## Para que serve

Evitar que duas IAs alterem a mesma história ao mesmo tempo e permitir retomada após troca de sessão ou perda de contexto. A futura ferramenta deve vincular a capacidade ao ciclo e ao escopo, gravar com trava e transferir a posse sem estado intermediário. Fontes: [Entreviste-me r17, §§7b–8](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [especificação r11, requisito B](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md).

## O que existe de fato

Há o contrato textual aprovado e a exigência de prompts salvos antes do envio. A v4 desta oficina começa com [livro vazio](../../01-estado/livro-razao.jsonl) e [estado editorial](../../01-estado/ESTADO.md); nenhum deles prova portador exclusivo. O token e o guard da v3 são antecedentes **HISTÓRICOS**, não uma capacidade já instalada na v4. Fontes: [Entreviste-me r17, §7b](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [estado inicial](../../01-estado/ESTADO.md); proveniência histórica `versao_3_0_0/core/02-papeis.md` e `versao_3_0_0/guards/assert-baton-token.sh`.

## O que mudou desde 25/09

O catálogo histórico chamava a passagem de **parcial**: contrato escrito, sem exclusividade garantida. O r17 aprovado tornou explícito o portador único, os prompts numerados e o limite sem ferramenta; a especificação r11 detalhou testes contra escrita concorrente e transferência interrompida. O estado de implementação continua aberto. Fonte histórica: `versao_3_0_0/site/data/temas.toml`, tema 10; fontes atuais: [Entreviste-me r17, §7b](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), [especificação r11, requisito B](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md), [decisão 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md).

## O que falta

Faltam capacidade não legível por outras IAs, trava atômica, recuperação após queda e prova adversarial com duas sessões. Um hash de token em texto, por si, não impede gravação direta na pasta; o requisito B exige controle fora do alcance da IA. Fonte: [especificação r11, requisito B, burlas e testes negativos](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md).

## Próximo passo

Registrar um handoff pequeno com escopo, último elo e próxima ação, depois ensaiar duas sessões tentando escrever ao mesmo tempo. A contribuição deve anotar qual limite foi observado no ambiente usado, sem declarar que a regra escrita já bloqueou a outra IA. Fontes: [Entreviste-me r17, §§7b–8](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [especificação r11, requisito B](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md).

**Ponto em esclarecimento para uma série do Entreviste-me:** qual decisão humana cabe quando o bastão desaparece durante trabalho urgente? Fonte da pergunta: catálogo histórico, tema 10.

## Fontes

- [Entreviste-me r17](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), [especificação r11](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md), [decisão 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md) e [estado inicial](../../01-estado/ESTADO.md).
- **HISTÓRICO, fora do pacote público:** `versao_3_0_0/site/data/temas.toml`, tema 10; `versao_3_0_0/core/02-papeis.md`; `versao_3_0_0/guards/assert-baton-token.sh`. Ver [ponte](../../90-ponte-legado/INDICE.md).

Licença da v4: **AGPLv3** — [decisão 0011, §5](../../08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md); [texto da licença](../../LICENSE).
