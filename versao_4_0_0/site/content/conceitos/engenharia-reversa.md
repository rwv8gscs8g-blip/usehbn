+++
title = "Engenharia reversa"
template = "page.html"
weight = 13
[extra]
state = "VISÃO"
rail_done = "documentação citou um caso de uso, sem torná-lo piloto auditado de ferramenta geral."
rail_now = "a documentação pública recupera P1–P3 sem os adotar como regra v4."
rail_next = "ensaiar um caso autorizado."
+++

**Estado na v4:** VISÃO; método portátil não demonstrado. Veja a [página do tema ou módulo](/modulos/engenharia-reversa/) para alcance, evidências e questões abertas.

## Origem

O método proposto preserva o estado anterior, documenta a hipótese e testa antes de transformar; isso dialoga com P1–P3 em VISÃO, herdados da v3. O caso consumidor citado na fonte antiga permanece privado e não é publicado como evidência de produto. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/principios/PRINCIPIOS.md" texto="princípios P1–P3" />}}, {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="ponte e seus limites" />}}, catálogo histórico, tema 22.

## Linha de evolução

1. **HISTÓRICO — v3:** documentação citou um caso de uso, sem torná-lo piloto auditado de ferramenta geral. Fonte: catálogo histórico, tema 22, `de_fato`, no {{< repositorio config caminho="versao_4_0_0/03-conceitos/FONTES.md" texto="registro de fontes" />}}.
2. **VISÃO — texto herdado da v3:** a documentação pública recupera P1–P3 sem os adotar como regra v4. Fonte: {{< repositorio config caminho="versao_4_0_0/02-regras/principios/PRINCIPIOS.md" texto="princípios" />}}.
3. **VISÃO — método portátil:** ensaiar um caso autorizado, com comportamento observável, amostras seguras, testes de regressão e hipóteses separadas de fatos. Fonte: catálogo histórico, tema 22, `falta` e `proximo`, no {{< repositorio config caminho="versao_4_0_0/03-conceitos/FONTES.md" texto="registro de fontes" />}}.
