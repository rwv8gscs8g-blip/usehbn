# Engenharia reversa — VISÃO

[Conceito: origem, estado e evolução](../../03-conceitos/engenharia-reversa/VISAO.md).

**Estado desta página: VISÃO.** Há fontes de método, não um adaptador genérico pronto. A licença escolhida para a v4 é AGPLv3. [^cat] [^s9]

## Abertura

Engenharia reversa, neste tema, é estudar software legado por comportamento, testes e evidências antes de mudar sua estrutura. A intenção antiga deve ser tratada como hipótese quando não houver prova. [^cat]

## Para que serve

Permitir manutenção segura quando documentação ou autores originais não estão disponíveis, preservando o que o sistema realmente faz antes de refatorar. [^cat] [^ficha]

## O que existe de fato

O catálogo da v3 citava um projeto consumidor como caso de uso, sem auditoria independente do piloto nem prova de adaptador portátil. A v4 preserva no [Radar](../../04-radar/VISAO.md) uma ficha **HISTÓRICA** sobre testes de caracterização; ela descreve uma técnica a investigar, não uma função entregue. [^cat] [^radar] [^ficha]

## O que mudou desde 25/09

O tema saiu do catálogo histórico e ganhou esta visão própria na pedra fundadora, conforme o acréscimo 2 do briefing. O [mapa da v4](../../MAPA.md) distingue fontes históricas de módulos prontos, e o [Radar](../../04-radar/VISAO.md) preserva fichas com aviso de defeitos. Nenhuma dessas mudanças valida um método genérico de engenharia reversa. [^brief] [^mapa] [^radar] [^cat]

## O que falta

Definir captura de comportamento com amostras seguras, testes de regressão, limites legais, tratamento de dados protegidos e registro explícito das hipóteses sobre decisões antigas. Um caso real autorizado precisaria de revisão independente antes de virar método anunciado. [^cat] [^ficha]

## Próximo passo e contribuição

Escolher um caso pequeno com dados sintéticos ou autorizados, registrar comportamento antes da mudança e comparar depois. Quem contribuir pode propor um exemplo reproduzível, um teste de regressão e um critério de quando a evidência é suficiente; a decisão de adotar continua humana. [^cat] [^ficha]

## Pergunta para o Entreviste-me

Se a intenção original se perdeu, que grau de evidência bastaria para propor uma mudança? O catálogo deixou a resposta em aberto. [^cat]

## Fontes

[^cat]: Catálogo histórico de 25/09, `versao_3_0_0/site/data/temas.toml`, tema 22; `versao_3_0_0/core/07-projetos-membrana.md`, “Dogfooding como prova”. Proveniência externa à v4; os arquivos não foram copiados integralmente neste pacote.
[^ficha]: [Ficha histórica de testes de caracterização](../../04-radar/fichas/characterization-tests.md), especialmente “Por que está no radar” e “O que precisa para avançar de estado”.
[^radar]: [Visão do Radar](../../04-radar/VISAO.md) e [aviso sobre as fichas](../../04-radar/AVISO.md).
[^mapa]: [Mapa público da v4](../../MAPA.md), item 5.21 e estados.
[^brief]: `BRIEFING-DE-DESIGN.md`, acréscimo 2. Proveniência da oficina, externa ao pacote público.
[^s9]: [Série 9](../../08-historia/entrevistas/serie-009.md), respostas 13 e 15.
