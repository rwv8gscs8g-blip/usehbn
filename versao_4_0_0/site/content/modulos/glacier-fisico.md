+++
title = "Glacier físico"
template = "page.html"
weight = 15
[extra]
state = "VISÃO"
rail_done = "A ponte legada enumera material anterior e impressões digitais."
rail_now = "Desenhar um piloto reversível com material já frio, sem tocar a origem."
rail_next = "Definir o que pode sair da área ativa; produzir manifesto, hashes e cópia conferida; testar restauração e independência com a mídia desconectada; obter decisão humana antes de qualquer remoção da origem."
+++

[Conceito: origem, estado e evolução](/conceitos/glacier/).

**Estado desta página: VISÃO.** O tema não autoriza mover nem apagar arquivos. O arquivo histórico privado da v4 e uma possível mídia física desconectável são coisas diferentes. A licença escolhida para a v4 é AGPLv3. [^cat] [^plano] [^s9]

## O que existe hoje

Glacier físico é a ideia de guardar uma exúvia antiga em mídia que possa ser desconectada, sem fazer a versão nova depender dela para funcionar. No catálogo de 25/09, o volume estava montado naquela leitura; essa observação não prova migração, restauração ou estado atual da mídia. [^cat]

A {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="ponte legada" />}} enumera material anterior e impressões digitais. A {{< repositorio config caminho="versao_4_0_0/TRANSICAO.md" texto="transição" />}} registra os limites do histórico público. Não há, nessas fontes, prova de cópia verificada para um SSD, ensaio de restauração ou operação com a mídia desconectada. [^ponte] [^transicao] [^cat]

O catálogo tratava o Glacier físico como proposta e relatava apenas uma mídia montada. Em 23/11, decidiu-se que o repositório anterior ficará privado e arquivado; o plano v4 preserva trechos internalizados e hashes no pacote público. Isso resolve parte da ponte documental, não a proposta de migração física. [^cat] [^s9] [^plano] [^ponte]

## Como se liga aos outros módulos

Veja também [Exúvia](/modulos/exuvia/). A relação descrita na visão não cria garantia nova.

## Para onde vai

Preservar passado auditável e liberar espaço, com uma ponte verificável de proveniência. O histórico não volta a governar a versão corrente só porque está acessível. [^cat] [^ponte]

Definir o que pode sair da área ativa; produzir manifesto, hashes e cópia conferida; testar restauração e independência com a mídia desconectada; obter decisão humana antes de qualquer remoção da origem. O estado físico atual do volume não foi conferido para esta página. [^cat]

## Linha de evolução

1. **Feito:** A ponte legada enumera material anterior e impressões digitais.
2. **Próxima Quarta:** A fonte não fixa data; propõe: Desenhar um piloto reversível com material já frio, sem tocar a origem.
3. **Depois (VISÃO):** Definir o que pode sair da área ativa; produzir manifesto, hashes e cópia conferida; testar restauração e independência com a mídia desconectada; obter decisão humana antes de qualquer remoção da origem.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/glacier-fisico/VISAO.md" texto="Visão do tema" />}}. A visão não equivale a código executável entregue.

## Como contribuir

Desenhar um piloto reversível com material já frio, sem tocar a origem. Contribuições úteis são um procedimento de conferência, um ensaio de restauração e uma forma de comparar os hashes com a {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="ponte" />}}. [^cat] [^ponte]

Que prova o titular quer ver antes de autorizar a desconexão física de uma exúvia antiga? A pergunta continua aberta. [^cat]

## Fontes

[^cat]: Catálogo histórico de 25/09, `versao_3_0_0/site/data/temas.toml`, tema 15. O catálogo registra a fonte primária privada do diagnóstico; ela não foi copiada para a v4.
[^s9]: {{< repositorio config caminho="versao_4_0_0/08-historia/entrevistas/serie-009.md" texto="Série 9" />}}, resposta 24.
[^plano]: `PLANO-EXUVIA-V4-v4.md`, seções H.2 e I/M2. Proveniência da oficina, externa ao pacote público.
[^ponte]: {{< repositorio config caminho="versao_4_0_0/90-ponte-legado/INDICE.md" texto="Índice da ponte legada" />}}.
[^transicao]: {{< repositorio config caminho="versao_4_0_0/TRANSICAO.md" texto="Transição da v4" />}}.

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
