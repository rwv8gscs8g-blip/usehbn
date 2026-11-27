+++
title = "Entreviste-me"
template = "page.html"
weight = 11
[extra]
state = "PRONTO"
rail_done = "r17 aprovado como texto; entrada e registro descritos."
rail_now = "Testar com uma pessoa real a entrada pelo chat."
rail_next = "Automatizar registro, revisoras e conferências locais."
+++

**Estado do módulo: PRONTO como texto aprovado. Estado deste arquivo: VISÃO.** O texto que vale é {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17" />}}, aprovado pelo titular na decisão 0009, seção “O que passa a valer como regra”, apesar do cabeçalho antigo do próprio r17. Esta visão não altera suas regras. A {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md" texto="nota de estado" />}} explica a diferença entre publicar a pedra fundadora e lançar a ferramenta. Fonte do recorte: decisão 0011, itens 2 e 3; série 9, resposta 12.

## O que existe hoje

O r17 descreve a entrada pelo chat, séries de perguntas, aprofundamento, registro, revisão de pares e limites dos marcadores; veja suas seções 1–4, 7b e 9. O {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/COMO-SE-USA-O-USEHBN-r11.md" texto="Como se usa r11" />}} também é texto aprovado, pela decisão 0009; sua tabela “O que existe hoje” retrata o momento anterior a essa decisão. A ferramenta `hbn` de verificação ainda não existe; por isso as garantias que dependem dela não estão em vigor. Fontes: {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md" texto="especificação r11" />}}, seção “Estado”; r17, seções 2, 3.1 e 12; decisão 0009, limites; mapa da v4, seção A2, item 2.05.

O teste completo com uma pessoa real não foi feito e é tarefa da primeira Quarta. A seção 12 do r17 permanece como critério para o lançamento **com** ferramenta. Fonte: decisão 0011, item 3; plano v3 da exúvia, seção 2. **Sem original de maio** para este módulo: mapa da v4, tabela A2, itens 2.01 e 2.20. A entrada da v3 é fonte posterior, não um original de maio.

## Como se liga aos outros módulos

Os [Marcadores](/modulos/marcadores/) mostram o estado com os limites do r17, seção 3. A [Auditoria Cruzada](/modulos/auditoria-cruzada/) desenvolve a revisão de duas outras famílias descrita no r17, seção 9. A [Coordenação entre IAs](/modulos/coordenacao-entre-ias/) acompanha bastão, arquivos e retomadas do r17, seção 7b. A [Segurança](/modulos/seguranca/) aponta para as verificações técnicas. A [Ponderação](/modulos/ponderacao/) trata da escolha registrada de modelo e esforço; ela não muda o conteúdo da entrevista. Fontes: r17, seções 3, 7b e 9; decisão 0010, seções “Tabela” e “Ficha”.

## Para onde vai

A visão é uma entrada utilizável em computador ou celular, com texto para colar quando não houver instalação, e depois automação do registro, das chamadas às revisoras e das conferências locais. O modo isolado com IAs locais de três famílias é previsto e ainda não existe. Estas são metas, não garantias atuais. Fontes: r17, seções 2 e 7b; decisão 0004, “Confirmação” e “Precisão”; série 9, respostas 1, 4 e 12.

## Linha de evolução

1. **Feito:** r17 aprovado como texto; entrada e registro descritos.
2. **Próxima Quarta:** Testar com uma pessoa real a entrada pelo chat.
3. **Depois (VISÃO):** Automatizar registro, revisoras e conferências locais.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/entreviste-me/VISAO.md" texto="Visão do módulo" />}} · {{< repositorio config caminho="versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17" />}} · {{< repositorio config caminho="versao_4_0_0/06-arvores/estavel/usehbn-nucleo/Cargo.toml" texto="Núcleo Rust — EM CONSTRUÇÃO" />}}. Os caminhos de visão não atestam uma ferramenta executável pronta.

A validação técnica é feita pelas revisoras de pares; o núcleo só organiza e mostra a rastreabilidade. Seus comandos são **EM CONSTRUÇÃO**; ele não prova identidade das IAs nem substitui a futura ferramenta `hbn` e as garantias do r11.

## Como contribuir

Cada série recolhe sugestões de melhoria da própria entrevista; uma mudança vira nova versão, passa por duas famílias revisoras diferentes da construtora e só substitui o aprovado com novo “aprovado” do titular. A evolução pública seguinte é apresentada nas Quartas. Uma pessoa pode propor perguntas mais claras, um exemplo de uso real, formas acessíveis de responder no chat ou testes que mostrem um limite; a proposta precisa trazer o trecho afetado, a fonte e o resultado observado. Fontes: r17, seção 4, item 8, e seção 9; série 6, respostas 2, 5 e 8; série 9, respostas 12 e 15.

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
