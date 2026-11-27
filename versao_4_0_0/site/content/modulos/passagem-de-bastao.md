+++
title = "Passagem de bastão — visão do tema 10"
template = "page.html"
weight = 10
[extra]
state = "VISÃO"
rail_done = "Há o contrato textual aprovado e a exigência de prompts salvos antes do envio."
rail_now = "Registrar um handoff pequeno com escopo, último elo e próxima ação, depois ensaiar duas sessões tentando escrever ao mesmo tempo."
rail_next = "Faltam capacidade não legível por outras IAs, trava atômica, recuperação após queda e prova adversarial com duas sessões."
+++

[Conceito: origem, estado e evolução](/conceitos/bastao/).

**Estado desta página: VISÃO.** A regra de um portador por vez para o livro e o estado está **PRONTA como texto** no {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §7b" />}}, aprovado pela {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decisão 0009" />}}. A posse verificável é requisito da futura ferramenta `hbn`, não função provada nesta oficina. Fonte: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11, requisito B" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md" texto="nota dos aprovados" />}}.

## O que existe hoje

Passar o bastão é entregar à próxima IA o estado, o escopo e as pendências sem depender da memória do chat anterior. No r17, apenas uma IA por vez escreve no livro e no `estado.md`; cada prompt enviado identifica quem tem o bastão e o único arquivo permitido à destinatária. Sem `hbn`, isso é regra escrita, não exclusividade mecânica. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §7b, itens 2, 3 e 6" />}}.

Há o contrato textual aprovado e a exigência de prompts salvos antes do envio. A v4 desta oficina começa com {{< repositorio config caminho="versao_4_0_0/01-estado/livro-razao.jsonl" texto="livro vazio" />}} e {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="estado editorial" />}}; nenhum deles prova portador exclusivo. O token e o guard da v3 são antecedentes **HISTÓRICOS**, não uma capacidade já instalada na v4. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §7b" />}}; {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="estado inicial" />}}; proveniência histórica `versao_3_0_0/core/02-papeis.md` e `versao_3_0_0/guards/assert-baton-token.sh`.

O catálogo histórico chamava a passagem de **parcial**: contrato escrito, sem exclusividade garantida. O r17 aprovado tornou explícito o portador único, os prompts numerados e o limite sem ferramenta; a especificação r11 detalhou testes contra escrita concorrente e transferência interrompida. O estado de implementação continua aberto. Fonte histórica: `versao_3_0_0/site/data/temas.toml`, tema 10; fontes atuais: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §7b" />}}, {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11, requisito B" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decisão 0009" />}}.

## Como se liga aos outros módulos

Veja também [Coordenação entre IAs](/modulos/coordenacao-entre-ias/). A relação descrita na visão não cria garantia nova.

## Para onde vai

Evitar que duas IAs alterem a mesma história ao mesmo tempo e permitir retomada após troca de sessão ou perda de contexto. A futura ferramenta deve vincular a capacidade ao ciclo e ao escopo, gravar com trava e transferir a posse sem estado intermediário. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §§7b–8" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11, requisito B" />}}.

Faltam capacidade não legível por outras IAs, trava atômica, recuperação após queda e prova adversarial com duas sessões. Um hash de token em texto, por si, não impede gravação direta na pasta; o requisito B exige controle fora do alcance da IA. Fonte: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11, requisito B, burlas e testes negativos" />}}.

## Linha de evolução

1. **Feito:** Há o contrato textual aprovado e a exigência de prompts salvos antes do envio.
2. **Próxima Quarta:** A fonte não fixa data; propõe: Registrar um handoff pequeno com escopo, último elo e próxima ação, depois ensaiar duas sessões tentando escrever ao mesmo tempo.
3. **Depois (VISÃO):** Faltam capacidade não legível por outras IAs, trava atômica, recuperação após queda e prova adversarial com duas sessões.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/passagem-de-bastao/VISAO.md" texto="Visão do tema" />}}. A visão não equivale a código executável entregue.

## Como contribuir

Registrar um handoff pequeno com escopo, último elo e próxima ação, depois ensaiar duas sessões tentando escrever ao mesmo tempo. A contribuição deve anotar qual limite foi observado no ambiente usado, sem declarar que a regra escrita já bloqueou a outra IA. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §§7b–8" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11, requisito B" />}}.

**Ponto em esclarecimento para uma série do Entreviste-me:** qual decisão humana cabe quando o bastão desaparece durante trabalho urgente? Fonte da pergunta: catálogo histórico, tema 10.

## Fontes

- {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17" />}}, {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decisão 0009" />}} e {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="estado inicial" />}}.
- **HISTÓRICO, fora do pacote público:** `versao_3_0_0/site/data/temas.toml`, tema 10; `versao_3_0_0/core/02-papeis.md`; `versao_3_0_0/guards/assert-baton-token.sh`. Ver {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="ponte" />}}.

Licença da v4: **AGPLv3** — {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decisão 0011, §5" />}}; {{< repositorio config caminho="versao_4_0_0/LICENSE" texto="texto da licença" />}}.

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
