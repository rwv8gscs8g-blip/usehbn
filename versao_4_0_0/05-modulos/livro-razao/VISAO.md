# Livro-razão — visão do tema 08

[Conceito: origem, estado e evolução](../../03-conceitos/livro-razao/VISAO.md).

**Estado desta página: VISÃO; formato PRONTO como texto; verificação EM CONSTRUÇÃO.** O formato de registro está **PRONTO como texto** no [Entreviste-me r17, §§8–8.1](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), aprovado pela [decisão 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md). O [livro novo da v4](../../01-estado/livro-razao.jsonl) está vazio e **sem âncora**; a [página de estado](../../01-estado/ESTADO.md) é editorial, não saída da ferramenta `hbn`.

## Abertura

O livro-razão registra atos numa sequência verificável, com número, tempo, autor, família, ato, texto, alvo, hash, elo anterior e elo. A pessoa deve conseguir reencontrar decisões e entregas sem depender da memória de um chat. O r17 também prevê um `estado.md` gerado do livro e uma página humana por ciclo. Fontes: [Entreviste-me r17, §§8–8.1](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md).

## Para que serve

Preservar a ordem e a proveniência: o que foi dito, construído, revisado e aprovado, e sobre quais bytes. Uma corrente de hashes sem âncora detecta certos erros, mas uma IA com escrita na pasta pode refazê-la; o texto aprovado manda declarar esse limite. Fontes: [Entreviste-me r17, §8.1](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [especificação r11, requisitos B e D](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md).

## O que existe de fato

A preparação da v4 abriu um [livro v4 vazio](../../01-estado/livro-razao.jsonl), sem copiar a corrente privada do dossiê. O r17 descreve a árvore `hbn/` para projetos; o plano J2 prevê um núcleo Rust que escreve um registro compatível, mas não o iguala à ferramenta `hbn` nem lhe atribui âncora ou posse protegida. Fontes: [estado inicial](../../01-estado/ESTADO.md), [Entreviste-me r17, §8](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), plano aprovado `PLANO-EXUVIA-V4-J2.md`, §§J1.2–J1.4 (proveniência fora do pacote público), e [nota dos aprovados](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

## O que mudou desde 25/09

O catálogo histórico falava em `REGISTRY.md` e julgava sua integridade incompleta. O r17 aprovado passou a especificar, para o projeto, `hbn/livro-razao.jsonl`, `estado.md`, a página gerada e o estado “sem âncora”. A v4 começou um livro próprio vazio: a proveniência do dossiê anterior permanece histórica, sem importar o livro bruto. Fonte histórica: `versao_3_0_0/site/data/temas.toml`, tema 08, e `versao_3_0_0/core/04-artefatos.md`; fontes atuais: [Entreviste-me r17, §§8–8.1](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), [estado inicial](../../01-estado/ESTADO.md).

## O que falta

Faltam gravação e conferência por ferramenta com posse do bastão, estado gerado, âncora assinada e apresentação humana do livro. O requisito D ainda é gabarito, não proteção em vigor; sem a ferramenta, o resultado deve manter o aviso de limite. Fontes: [especificação r11, requisitos B e D](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md); [nota dos aprovados](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

## Próximo passo

Testar o formato em um projeto pequeno: registrar uma decisão, uma revisão e uma entrega, conferir elos e mostrar uma página legível. Um contribuidor pode propor caso negativo de linha alterada, removida ou reescrita, declarando se há âncora. Fontes: [Entreviste-me r17, §§8–9](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [especificação r11, requisito D](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md).

**Ponto em esclarecimento para uma série do Entreviste-me:** que mapa de pastas permite à pessoa localizar uma decisão sem pedir ajuda à IA? Fonte da pergunta: catálogo histórico, tema 08.

## Fontes

- [Entreviste-me r17](../../02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), [especificação r11](../../02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md), [estado inicial](../../01-estado/ESTADO.md), [livro v4](../../01-estado/livro-razao.jsonl) e [decisão 0009](../../08-historia/decisoes/0009-aprovado-do-titular-ciclo-014.md).
- **HISTÓRICO, fora do pacote público:** `versao_3_0_0/site/data/temas.toml`, tema 08, e `versao_3_0_0/core/04-artefatos.md`; referência de origem, não regra vigente. Ver [ponte](../../90-ponte-legado/INDICE.md).

Licença da v4: **AGPLv3** — [decisão 0011, §5](../../08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md); [texto da licença](../../LICENSE).
