# Aprendizado sem vazamento — VISÃO

[Conceito: origem, estado e evolução](../../03-conceitos/aprendizado-sem-vazamento/VISAO.md).

**Estado desta página: VISÃO.** A separação entre protocolo e projeto está documentada, mas não há canal de exportação de lições comprovadamente seguro. A licença escolhida para a v4 é AGPLv3. [^cat] [^membrana] [^s9]

## Abertura

A proposta do catálogo é aprender com projetos sem transportar dados pessoais, credenciais, código privado ou segredos para o protocolo público. Cada lição compartilhável precisaria de fonte, limite e decisão de divulgação. [^cat]

## Para que serve

Um projeto real pode revelar um defeito ou método útil. A melhoria do protocolo deve preservar a autoridade e o sigilo do projeto de origem, inclusive quando a lição é resumida. [^cat] [^membrana]

## O que existe de fato

A [membrana herdada](../../02-regras/membrana/README.md) separa o projeto do protocolo e guarda seus próprios registros; a cópia limpa da v3 é **HISTÓRICO**, não uma função nova. Os [guards da v4](../../guards/README.md) incluem uma busca de padrões de privacidade **EM CONSTRUÇÃO**, cujo próprio texto diz que ela não prova ausência de todo segredo. Não foi localizado neste escopo um canal de lições exportáveis validado. [^membrana] [^guards] [^cat]

## O que mudou desde 25/09

O catálogo já apontava a falta de exportação segura. Desde então, o plano v4 incluiu uma conferência de privacidade antes da assinatura, e o J2 pediu busca e parada para dados sensíveis antes de formar pedidos de revisão no futuro núcleo Rust. Essas medidas tratam publicação e pacotes de revisão; não demonstram aprendizado federado nem autorizam retirar conteúdo de um projeto. [^cat] [^plano] [^guards]

## O que falta

Definir classificação de dados, autorização humana por lição, sanitização testada, verificação de segredos e proveniência que não exponha a origem protegida. Também falta um teste negativo de exportação indevida. [^cat] [^plano]

## Próximo passo e contribuição

Projetar uma ficha mínima de lição pública e ensaiá-la apenas com dados sintéticos. Quem contribuir pode oferecer exemplos de vazamento que a revisão deve recusar e um modo de conferir utilidade sem abrir conteúdo privado. [^cat] [^guards]

## Pergunta para o Entreviste-me

Que aprendizados o titular autorizaria compartilhar, e quais devem permanecer no projeto? A pergunta do catálogo está aberta. [^cat]

## Fontes

[^cat]: Catálogo histórico de 25/09, `versao_3_0_0/site/data/temas.toml`, tema 21. Proveniência externa à v4; o arquivo não foi copiado neste pacote. A alegação antiga de “retorno de lições” não é prova de canal implementado.
[^membrana]: [Dois sentidos de membrana](../../02-regras/membrana/README.md) e [cópia histórica limpa](../../02-regras/membrana/MEMBRANA-V3.md).
[^guards]: [Guards da v4](../../guards/README.md), “Privacidade” e “Testes e limites”.
[^plano]: `PLANO-EXUVIA-V4-v4.md`, §§D e I; `PLANO-EXUVIA-V4-J2.md`, J1.2(c). Proveniência da oficina, externa ao pacote público.
[^s9]: [Série 9](../../08-historia/entrevistas/serie-009.md), resposta 13.
