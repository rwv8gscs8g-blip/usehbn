+++
title = "Exúvia"
template = "page.html"
weight = 14
[extra]
state = "VISÃO"
rail_done = "Há plano de transição, mapa da v4 e decisão de criar a v4 como pedra fundadora pública em repositório novo."
rail_now = "Revisar o mapa contra o índice da ponte legada e registrar lacunas ou conflitos de proveniência para a revisão por pares."
rail_next = "Conferir destino de regras, decisões, intenções adiadas, testes e dívidas; verificar hashes e links; ensaiar recuperação; colher pareceres e autorização sobre os bytes finais."
+++

[Conceito: origem, estado e evolução](/conceitos/exuvia-exoesqueleto/).

**Estado desta página: VISÃO. A escolha de fazer a v4 em um repositório novo está DECIDIDA; a construção e a verificação da mudança estão EM CONSTRUÇÃO.** A página não promove a v4 nem declara uma migração concluída. A licença escolhida é AGPL-3.0-only. [^d11] [^d12] [^plano] [^s9]

## O que existe hoje

Na metáfora fundadora, o exoesqueleto protege e também pode limitar o crescimento. A exúvia troca a casca por outra capaz de sustentar e proteger melhor, enquanto o passado fica preservado como história. [^fitness] [^cat]

Há {{< repositorio config caminho="versao_4_0_0/TRANSICAO.md" texto="plano de transição" />}}, {{< repositorio config caminho="versao_4_0_0/MAPA.md" texto="mapa da v4" />}} e decisão de criar a v4 como pedra fundadora pública em repositório novo. O histórico anterior ficará privado e arquivado, segundo o plano v4 corrigido; trechos internalizados e impressões digitais mantêm uma ponte pública de proveniência. [^d11] [^plano] [^ponte] [^transicao]

Em 25/09, o catálogo registrava o rito da v3 e a lacuna de curadoria semântica. Em 23/11, o titular decidiu a v4 completa e o repositório novo. Em 24/11, a decisão 0012 fixou AGPL-3.0-only e o fluxo de ramos `quarta/*`. [^d12] O plano v4 passou a exigir manifesto, assinatura do titular, revisão cruzada e guarda do histórico privado. Ainda falta demonstrar a execução da passagem e conferir item por item o que atravessou. [^cat] [^s9] [^d11] [^plano] [^mapa]

**Conta única, decisão 0012.** O titular cria um ramo `quarta/*`, abre pull request e o mescla após Shield verde, pareceres exigidos e autorização assinada. O ruleset exige zero aprovações de conta; a assinatura do titular faz o papel da revisão. No primeiro envio, o candidato confere a si mesmo; apagar e recriar `main` reabre esse limite. O ensaio deve incluir um envio que altera `hbn-shield.yml` e outro workflow chamado “HBN Shield”; a conferência no envio detecta, mas só a proteção no servidor com assinatura impede a entrada. Configuração e ensaio remoto não ocorreram nesta oficina. {{< repositorio config caminho=".github/workflows/CONTRATO.md" texto="Contrato dos workflows" />}}.

## Como se liga aos outros módulos

Veja também [Glacier físico](/modulos/glacier-fisico/). A relação descrita na visão não cria garantia nova.

## Para onde vai

Uma versão nova deve reunir o que funcionou, registrar o que foi deixado e provar que a nova proteção é suficiente. O rito da v3 descreve inventário, confronto entre versões, auditoria por famílias distintas e decisão humana; esses critérios são fonte de desenho, não prova automática de que a v4 já os cumpriu. [^fitness] [^rito] [^mapa]

Conferir destino de regras, decisões, intenções adiadas, testes e dívidas; verificar hashes e links; ensaiar recuperação; colher pareceres e autorização sobre os bytes finais. A mera cópia de arquivos não prova que as ideias sobreviveram. [^cat] [^fitness] [^plano]

## Linha de evolução

1. **Feito:** Há plano de transição, mapa da v4 e decisão de criar a v4 como pedra fundadora pública em repositório novo.
2. **Próxima Quarta:** A fonte não fixa data; propõe: Revisar o mapa contra o índice da ponte legada e registrar lacunas ou conflitos de proveniência para a revisão por pares.
3. **Depois (VISÃO):** Conferir destino de regras, decisões, intenções adiadas, testes e dívidas; verificar hashes e links; ensaiar recuperação; colher pareceres e autorização sobre os bytes finais.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/exuvia/VISAO.md" texto="Visão do tema" />}}. A visão não equivale a código executável entregue.

## Como contribuir

Revisar o {{< repositorio config caminho="versao_4_0_0/MAPA.md" texto="mapa" />}} contra o {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="índice da ponte legada" />}} e registrar lacunas ou conflitos de proveniência para a revisão por pares. Quem contribuir pode trazer um caso perdido, com fonte e destino proposto, sem tratar o histórico como norma vigente. [^mapa] [^ponte] [^plano]

O que jamais pode ficar para trás quando uma versão inteira envelhece? O catálogo deixou a pergunta aberta para o titular. [^cat]

## Fontes

[^cat]: Catálogo histórico de 25/09, `versao_3_0_0/site/data/temas.toml`, tema 14. Proveniência externa à v4; o arquivo não foi copiado neste pacote.
[^fitness]: `versao_3_0_0/core/exuvia-fitness-criteria.md`, seções “Para humanos” e “Os oito critérios”. Fonte histórica externa; não é regra vigente da v4.
[^rito]: `versao_3_0_0/core/06-freeze-fitness-exuvia.md`, seção “Ciclo de muda”. Fonte histórica externa; não é regra vigente da v4.
[^d11]: {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md" texto="Decisão 0011" />}}, itens 1–5.
[^d12]: {{< repositorio config caminho="versao_4_0_0/08-historia/decisoes/0012-serie-10-lancamento-da-v4.md" texto="Decisão 0012" />}}, itens 3–4.
[^s9]: {{< repositorio config caminho="versao_4_0_0/08-historia/entrevistas/serie-009.md" texto="Série 9" />}}, respostas 12–20 e 23–24.
[^plano]: `PLANO-EXUVIA-V4-v4.md`, seções B, H e I; `PLANO-EXUVIA-V4-J2.md`, §0 e J1. Proveniência da oficina, externa ao pacote público.
[^mapa]: {{< repositorio config caminho="versao_4_0_0/MAPA.md" texto="Mapa público da v4" />}}, itens 3.12 e 4.01; {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="ponte legada" />}}.
[^ponte]: {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="Índice da ponte legada" />}}.
[^transicao]: {{< repositorio config caminho="versao_4_0_0/TRANSICAO.md" texto="Transição da v4" />}}.

*Licença: AGPL-3.0-only para este texto público; fontes históricas conservam sua licença própria.*
