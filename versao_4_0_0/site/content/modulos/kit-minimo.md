+++
title = "Kit mínimo — visão do tema 03"
template = "page.html"
weight = 3
[extra]
state = "VISÃO"
rail_done = "Há o texto aprovado do Entreviste-me e o desenho do caminho sem instalação."
rail_now = "Entregar o exercício e testar sua primeira parte com alguém novo, anotando tempo, dúvidas e limitações de cada ambiente."
rail_next = "Faltam o texto para colar, a conferência de links e idioma, a verificação do instalador e um teste com pessoa real."
+++

**Estado desta página: VISÃO.** A entrada progressiva e o exercício para alunos estão **DECIDIDOS**; o pacote, o texto para colar e o instalador mínimo seguem **EM CONSTRUÇÃO** até revisão e verificação. O {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17" />}} é **PRONTO como regra textual**; a ferramenta `hbn` não faz parte do kit pronto. Fontes: {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decisão 0011, §§2–3" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md" texto="nota dos aprovados" />}}.

## O que existe hoje

O kit é a menor porta de uso: começar no chat com fala livre, registrar o que foi decidido e pedir revisão por outras duas famílias quando houver entrega. O caminho sem instalar cabe no navegador ou no celular; se nada for gravado em disco, a pessoa guarda o bloco REGISTRO. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §§2, 7b e 9" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/COMO-SE-USA-O-USEHBN-r11.md" texto="Como se usa r11, “O caminho sem instalar”" />}}.

Há o texto aprovado do Entreviste-me e o desenho do caminho sem instalação. A série 9 decidiu um exercício em sete partes, com configuração básica, construção, duas avaliações, versão 2 e autoavaliação enviada pelo próprio aluno. O plano J2 prevê um instalador mínimo e um núcleo em Rust, mas sua construção não prova a existência da ferramenta `hbn` com as garantias A–G. Fontes: {{< repositorio config caminho="versao_4_0_0/08-historia/entrevistas/serie-009.md" texto="série 9, respostas 1–9" />}}; {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decisão 0011" />}}; plano aprovado `PLANO-EXUVIA-V4-J2.md`, §§J1.2–J1.5, fonte de proveniência ainda fora do pacote público.

O catálogo histórico chamava o kit de **proposto**, uma receita sem pacote testado. Depois, o titular rejeitou uma tentativa de kit feita sem entrevista, definiu o exercício na série 9 e aprovou o Entreviste-me r17 como texto no ciclo 014. A decisão 0011 registra que o teste com pessoa real ainda faltava. Fonte histórica: `versao_3_0_0/site/data/temas.toml`, tema 03; fontes atuais: {{< repositorio config caminho="versao_4_0_0/01-estado/FONTES.md" texto="mapa de origem, A5.10 e 5.22, registrado em FONTES" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/entrevistas/serie-009.md" texto="série 9" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decisões 0009" />}} e {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="0011" />}}.

## Como se liga aos outros módulos

Veja também [Entreviste-me](/modulos/entreviste-me/). A relação descrita na visão não cria garantia nova.

## Para onde vai

Permitir que alguém teste o protocolo em seu projeto ou exercício sem adotar uma pilha técnica nova. A adesão progressiva é parte do desenho aprovado; os controles mecânicos variam conforme haja apenas conversa, registro em disco ou a futura ferramenta `hbn`. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/COMO-SE-USA-O-USEHBN-r11.md" texto="Como se usa r11, “Aderir aos poucos”" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §§2–3" />}}.

Faltam o texto para colar, a conferência de links e idioma, a verificação do instalador e um teste com pessoa real. Até essa evidência, copiar Markdown não equivale a ter guards ou uma barreira de escrita. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §§2, 3 e 12" />}}; {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decisão 0011, §3" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11, requisito G" />}}.

## Linha de evolução

1. **Feito:** Há o texto aprovado do Entreviste-me e o desenho do caminho sem instalação.
2. **Próxima Quarta:** A fonte não fixa data; propõe: Entregar o exercício e testar sua primeira parte com alguém novo, anotando tempo, dúvidas e limitações de cada ambiente.
3. **Depois (VISÃO):** Faltam o texto para colar, a conferência de links e idioma, a verificação do instalador e um teste com pessoa real.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/kit-minimo/VISAO.md" texto="Visão do tema" />}}. A visão não equivale a código executável entregue.

{{< repositorio config caminho="versao_4_0_0/06-arvores/estavel/usehbn-nucleo/Cargo.toml" texto="Núcleo Rust — EM CONSTRUÇÃO" />}} · {{< repositorio config caminho="versao_4_0_0/06-arvores/estavel/usehbn/Cargo.toml" texto="Instalador — EM CONSTRUÇÃO" />}}. A validação técnica é feita pelas revisoras de pares; o núcleo só organiza e mostra a rastreabilidade. Seus comandos são **EM CONSTRUÇÃO**.

## Como contribuir

Entregar o exercício e testar sua primeira parte com alguém novo, anotando tempo, dúvidas e limitações de cada ambiente. Fonte: {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decisão 0011, §3" />}}.

Contribuições úteis são relatos de uso do texto no navegador, celular ou projeto com disco, indicando onde a pessoa precisou de ajuda e o que ficou sem prova. **Pergunta para uma próxima série do Entreviste-me:** qual benefício mínimo deve aparecer nos primeiros minutos? Fonte da pergunta: catálogo histórico, tema 03; fonte do teste inicial: {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decisão 0011, §3" />}}.

## Fontes

- {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17" />}}, {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/COMO-SE-USA-O-USEHBN-r11.md" texto="Como se usa r11" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/entrevistas/serie-009.md" texto="série 9" />}}, {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decisão 0009" />}} e {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decisão 0011" />}}.
- **HISTÓRICO, fora do pacote público:** `versao_3_0_0/site/data/temas.toml`, tema 03; origem da estrutura e da comparação de 25/09. A {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="ponte" />}} delimita o acervo privado.

Licença da v4: **AGPLv3** — {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decisão 0011, §5" />}}; {{< repositorio config caminho="versao_4_0_0/LICENSE" texto="texto da licença" />}}.

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
