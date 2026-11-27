+++
title = "Aprendizado sem vazamento"
template = "page.html"
weight = 21
[extra]
state = "VISÃO"
rail_done = "A membrana herdada separa o projeto do protocolo e guarda seus próprios registros; a cópia limpa da v3 é HISTÓRICO, não uma função nova."
rail_now = "Projetar uma ficha mínima de lição pública e ensaiá-la apenas com dados sintéticos."
rail_next = "Definir classificação de dados, autorização humana por lição, sanitização testada, verificação de segredos e proveniência que não exponha a origem protegida."
+++

[Conceito: origem, estado e evolução](/conceitos/aprendizado-sem-vazamento/).

**Estado desta página: VISÃO.** A separação entre protocolo e projeto está documentada, mas não há canal de exportação de lições comprovadamente seguro. A licença escolhida para a v4 é AGPLv3. [^cat] [^membrana] [^s9]

## O que existe hoje

A proposta do catálogo é aprender com projetos sem transportar dados pessoais, credenciais, código privado ou segredos para o protocolo público. Cada lição compartilhável precisaria de fonte, limite e decisão de divulgação. [^cat]

A {{< repositorio config caminho="versao_4_0_0/02-regras/membrana/README.md" texto="membrana herdada" />}} separa o projeto do protocolo e guarda seus próprios registros; a cópia limpa da v3 é **HISTÓRICO**, não uma função nova. Os {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="guards da v4" />}} incluem uma busca de padrões de privacidade **EM CONSTRUÇÃO**, cujo próprio texto diz que ela não prova ausência de todo segredo. Não foi localizado neste escopo um canal de lições exportáveis validado. [^membrana] [^guards] [^cat]

O catálogo já apontava a falta de exportação segura. Desde então, o plano v4 incluiu uma conferência de privacidade antes da assinatura, e o J2 pediu busca e parada para dados sensíveis antes de formar pedidos de revisão no futuro núcleo Rust. Essas medidas tratam publicação e pacotes de revisão; não demonstram aprendizado federado nem autorizam retirar conteúdo de um projeto. [^cat] [^plano] [^guards]

## Como se liga aos outros módulos

Veja também [Separação de papéis — visão do tema 05](/modulos/separacao-de-papeis/). A relação descrita na visão não cria garantia nova.

## Para onde vai

Um projeto real pode revelar um defeito ou método útil. A melhoria do protocolo deve preservar a autoridade e o sigilo do projeto de origem, inclusive quando a lição é resumida. [^cat] [^membrana]

Definir classificação de dados, autorização humana por lição, sanitização testada, verificação de segredos e proveniência que não exponha a origem protegida. Também falta um teste negativo de exportação indevida. [^cat] [^plano]

## Linha de evolução

1. **Feito:** A membrana herdada separa o projeto do protocolo e guarda seus próprios registros; a cópia limpa da v3 é HISTÓRICO, não uma função nova.
2. **Próxima Quarta:** A fonte não fixa data; propõe: Projetar uma ficha mínima de lição pública e ensaiá-la apenas com dados sintéticos.
3. **Depois (VISÃO):** Definir classificação de dados, autorização humana por lição, sanitização testada, verificação de segredos e proveniência que não exponha a origem protegida.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/aprendizado-sem-vazamento/VISAO.md" texto="Visão do tema" />}}. A visão não equivale a código executável entregue.

{{< repositorio config caminho="versao_4_0_0/06-arvores/estavel/usehbn-nucleo/Cargo.toml" texto="Núcleo Rust — EM CONSTRUÇÃO" />}}. A validação técnica é feita pelas revisoras de pares; o núcleo só organiza e mostra a rastreabilidade. Seus comandos são **EM CONSTRUÇÃO**.

## Como contribuir

Projetar uma ficha mínima de lição pública e ensaiá-la apenas com dados sintéticos. Quem contribuir pode oferecer exemplos de vazamento que a revisão deve recusar e um modo de conferir utilidade sem abrir conteúdo privado. [^cat] [^guards]

Que aprendizados o titular autorizaria compartilhar, e quais devem permanecer no projeto? A pergunta do catálogo está aberta. [^cat]

## Fontes

[^cat]: Catálogo histórico de 25/09, `versao_3_0_0/site/data/temas.toml`, tema 21. Proveniência externa à v4; o arquivo não foi copiado neste pacote. A alegação antiga de “retorno de lições” não é prova de canal implementado.
[^membrana]: {{< repositorio config caminho="versao_4_0_0/02-regras/membrana/README.md" texto="Dois sentidos de membrana" />}} e {{< repositorio config caminho="versao_4_0_0/02-regras/membrana/MEMBRANA-V3.md" texto="cópia histórica limpa" />}}.
[^guards]: {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="Guards da v4" />}}, “Privacidade” e “Testes e limites”.
[^plano]: `PLANO-EXUVIA-V4-v4.md`, §§D e I; `PLANO-EXUVIA-V4-J2.md`, J1.2(c). Proveniência da oficina, externa ao pacote público.
[^s9]: {{< repositorio config caminho="versao_4_0_0/08-historia/entrevistas/serie-009.md" texto="Série 9" />}}, resposta 13.

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
