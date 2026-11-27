+++
title = "Engenharia reversa"
template = "page.html"
weight = 22
[extra]
state = "VISÃO"
rail_done = "O catálogo da v3 citava um projeto consumidor como caso de uso, sem auditoria independente do piloto nem prova de adaptador portátil."
rail_now = "Escolher um caso pequeno com dados sintéticos ou autorizados, registrar comportamento antes da mudança e comparar depois."
rail_next = "Definir captura de comportamento com amostras seguras, testes de regressão, limites legais, tratamento de dados protegidos e registro explícito das hipóteses sobre decisões antigas."
+++

[Conceito: origem, estado e evolução](/conceitos/engenharia-reversa/).

**Estado desta página: VISÃO.** Há fontes de método, não um adaptador genérico pronto. A licença escolhida para a v4 é AGPLv3. [^cat] [^s9]

## O que existe hoje

Engenharia reversa, neste tema, é estudar software legado por comportamento, testes e evidências antes de mudar sua estrutura. A intenção antiga deve ser tratada como hipótese quando não houver prova. [^cat]

O catálogo da v3 citava um projeto consumidor como caso de uso, sem auditoria independente do piloto nem prova de adaptador portátil. A v4 preserva no {{< repositorio config caminho="versao_4_0_0/04-radar/VISAO.md" texto="Radar" />}} uma ficha **HISTÓRICA** sobre testes de caracterização; ela descreve uma técnica a investigar, não uma função entregue. [^cat] [^radar] [^ficha]

O tema saiu do catálogo histórico e ganhou esta visão própria na pedra fundadora, conforme o acréscimo 2 do briefing. O {{< repositorio config caminho="versao_4_0_0/MAPA.md" texto="mapa da v4" />}} distingue fontes históricas de módulos prontos, e o {{< repositorio config caminho="versao_4_0_0/04-radar/VISAO.md" texto="Radar" />}} preserva fichas com aviso de defeitos. Nenhuma dessas mudanças valida um método genérico de engenharia reversa. [^brief] [^mapa] [^radar] [^cat]

## Como se liga aos outros módulos

Veja também [Radar](/modulos/radar/). A relação descrita na visão não cria garantia nova.

## Para onde vai

Permitir manutenção segura quando documentação ou autores originais não estão disponíveis, preservando o que o sistema realmente faz antes de refatorar. [^cat] [^ficha]

Definir captura de comportamento com amostras seguras, testes de regressão, limites legais, tratamento de dados protegidos e registro explícito das hipóteses sobre decisões antigas. Um caso real autorizado precisaria de revisão independente antes de virar método anunciado. [^cat] [^ficha]

## Linha de evolução

1. **Feito:** O catálogo da v3 citava um projeto consumidor como caso de uso, sem auditoria independente do piloto nem prova de adaptador portátil.
2. **Próxima Quarta:** A fonte não fixa data; propõe: Escolher um caso pequeno com dados sintéticos ou autorizados, registrar comportamento antes da mudança e comparar depois.
3. **Depois (VISÃO):** Definir captura de comportamento com amostras seguras, testes de regressão, limites legais, tratamento de dados protegidos e registro explícito das hipóteses sobre decisões antigas.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/engenharia-reversa/VISAO.md" texto="Visão do tema" />}}. A visão não equivale a código executável entregue.

## Como contribuir

Escolher um caso pequeno com dados sintéticos ou autorizados, registrar comportamento antes da mudança e comparar depois. Quem contribuir pode propor um exemplo reproduzível, um teste de regressão e um critério de quando a evidência é suficiente; a decisão de adotar continua humana. [^cat] [^ficha]

Se a intenção original se perdeu, que grau de evidência bastaria para propor uma mudança? O catálogo deixou a resposta em aberto. [^cat]

## Fontes

[^cat]: Catálogo histórico de 25/09, `versao_3_0_0/site/data/temas.toml`, tema 22; `versao_3_0_0/core/07-projetos-membrana.md`, “Dogfooding como prova”. Proveniência externa à v4; os arquivos não foram copiados integralmente neste pacote.
[^ficha]: {{< repositorio config caminho="versao_4_0_0/04-radar/fichas/characterization-tests.md" texto="Ficha histórica de testes de caracterização" />}}, especialmente “Por que está no radar” e “O que precisa para avançar de estado”.
[^radar]: {{< repositorio config caminho="versao_4_0_0/04-radar/VISAO.md" texto="Visão do Radar" />}} e {{< repositorio config caminho="versao_4_0_0/04-radar/AVISO.md" texto="aviso sobre as fichas" />}}.
[^mapa]: {{< repositorio config caminho="versao_4_0_0/MAPA.md" texto="Mapa público da v4" />}}, item 5.21 e estados.
[^brief]: `BRIEFING-DE-DESIGN.md`, acréscimo 2. Proveniência da oficina, externa ao pacote público.
[^s9]: {{< repositorio config caminho="versao_4_0_0/08-historia/entrevistas/serie-009.md" texto="Série 9" />}}, respostas 13 e 15.

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
