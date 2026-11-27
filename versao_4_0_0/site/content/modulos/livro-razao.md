+++
title = "Livro-razão — visão do tema 08"
template = "page.html"
weight = 8
[extra]
state = "VISÃO"
rail_done = "A preparação da v4 abriu um livro v4 vazio, sem copiar a corrente privada do dossiê."
rail_now = "Testar o formato em um projeto pequeno: registrar uma decisão, uma revisão e uma entrega, conferir elos e mostrar uma página legível."
rail_next = "Faltam gravação e conferência por ferramenta com posse do bastão, estado gerado, âncora assinada e apresentação humana do livro."
+++

[Conceito: origem, estado e evolução](/conceitos/livro-razao/).

**Estado desta página: VISÃO; formato PRONTO como texto; verificação EM CONSTRUÇÃO.** O formato de registro está **PRONTO como texto** no {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §§8–8.1" />}}, aprovado pela {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decisão 0009" />}}. O {{< repositorio config caminho="versao_4_0_0/01-estado/livro-razao.jsonl" texto="livro novo da v4" />}} está vazio e **sem âncora**; a {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="página de estado" />}} é editorial, não saída da ferramenta `hbn`.

## O que existe hoje

O livro-razão registra atos numa sequência verificável, com número, tempo, autor, família, ato, texto, alvo, hash, elo anterior e elo. A pessoa deve conseguir reencontrar decisões e entregas sem depender da memória de um chat. O r17 também prevê um `estado.md` gerado do livro e uma página humana por ciclo. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §§8–8.1" />}}.

A preparação da v4 abriu um {{< repositorio config caminho="versao_4_0_0/01-estado/livro-razao.jsonl" texto="livro v4 vazio" />}}, sem copiar a corrente privada do dossiê. O r17 descreve a árvore `hbn/` para projetos; o plano J2 prevê um núcleo Rust que escreve um registro compatível, mas não o iguala à ferramenta `hbn` nem lhe atribui âncora ou posse protegida. Fontes: {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="estado inicial" />}}, {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §8" />}}, plano aprovado `PLANO-EXUVIA-V4-J2.md`, §§J1.2–J1.4 (proveniência fora do pacote público), e {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md" texto="nota dos aprovados" />}}.

O catálogo histórico falava em `REGISTRY.md` e julgava sua integridade incompleta. O r17 aprovado passou a especificar, para o projeto, `hbn/livro-razao.jsonl`, `estado.md`, a página gerada e o estado “sem âncora”. A v4 começou um livro próprio vazio: a proveniência do dossiê anterior permanece histórica, sem importar o livro bruto. Fonte histórica: `versao_3_0_0/site/data/temas.toml`, tema 08, e `versao_3_0_0/core/04-artefatos.md`; fontes atuais: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §§8–8.1" />}}, {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="estado inicial" />}}.

## Como se liga aos outros módulos

Veja também [Entreviste-me](/modulos/entreviste-me/). A relação descrita na visão não cria garantia nova.

## Para onde vai

Preservar a ordem e a proveniência: o que foi dito, construído, revisado e aprovado, e sobre quais bytes. Uma corrente de hashes sem âncora detecta certos erros, mas uma IA com escrita na pasta pode refazê-la; o texto aprovado manda declarar esse limite. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §8.1" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11, requisitos B e D" />}}.

Faltam gravação e conferência por ferramenta com posse do bastão, estado gerado, âncora assinada e apresentação humana do livro. O requisito D ainda é gabarito, não proteção em vigor; sem a ferramenta, o resultado deve manter o aviso de limite. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11, requisitos B e D" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md" texto="nota dos aprovados" />}}.

## Linha de evolução

1. **Feito:** A preparação da v4 abriu um livro v4 vazio, sem copiar a corrente privada do dossiê.
2. **Próxima Quarta:** A fonte não fixa data; propõe: Testar o formato em um projeto pequeno: registrar uma decisão, uma revisão e uma entrega, conferir elos e mostrar uma página legível.
3. **Depois (VISÃO):** Faltam gravação e conferência por ferramenta com posse do bastão, estado gerado, âncora assinada e apresentação humana do livro.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/livro-razao/VISAO.md" texto="Visão do tema" />}}. A visão não equivale a código executável entregue.

{{< repositorio config caminho="versao_4_0_0/06-arvores/estavel/usehbn-nucleo/Cargo.toml" texto="Núcleo Rust — EM CONSTRUÇÃO" />}}. A validação técnica é feita pelas revisoras de pares; o núcleo só organiza e mostra a rastreabilidade. Seus comandos são **EM CONSTRUÇÃO**.

## Como contribuir

Testar o formato em um projeto pequeno: registrar uma decisão, uma revisão e uma entrega, conferir elos e mostrar uma página legível. Um contribuidor pode propor caso negativo de linha alterada, removida ou reescrita, declarando se há âncora. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17, §§8–9" />}}; {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11, requisito D" />}}.

**Ponto em esclarecimento para uma série do Entreviste-me:** que mapa de pastas permite à pessoa localizar uma decisão sem pedir ajuda à IA? Fonte da pergunta: catálogo histórico, tema 08.

## Fontes

- {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17" />}}, {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11" />}}, {{< repositorio config caminho="versao_4_0_0/01-estado/ESTADO.md" texto="estado inicial" />}}, {{< repositorio config caminho="versao_4_0_0/01-estado/livro-razao.jsonl" texto="livro v4" />}} e {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md" texto="decisão 0009" />}}.
- **HISTÓRICO, fora do pacote público:** `versao_3_0_0/site/data/temas.toml`, tema 08, e `versao_3_0_0/core/04-artefatos.md`; referência de origem, não regra vigente. Ver {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="ponte" />}}.

Licença da v4: **AGPLv3** — {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="decisão 0011, §5" />}}; {{< repositorio config caminho="versao_4_0_0/LICENSE" texto="texto da licença" />}}.

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
