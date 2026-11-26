---
titulo: Modelo e esforço do Codex conforme a natureza da tarefa
tipo: registro-de-decisao
data: 2026-11-23
origem: fala do titular no chat (registro bruto, linha 5879; original em hbn/decisoes/0008-modelo-e-esforco-do-codex-original.json)
registrado_por: claude-opus-5-5 (orquestradora)
aplica_em: construções a partir do ciclo 015 (o ciclo 014 já estava em andamento com gpt-6-astra, esforço ultra)
---
> **HISTÓRICO — cópia pública limpa.** Fonte: `versao_3_0_0/docs/exuvia-v4/hbn/decisoes/0008-modelo-e-esforco-do-codex.md`, documento completo. O histórico anterior é privado e arquivado; os registros brutos citados abaixo não estão publicados. Esta cópia não é byte a byte: recebeu esta nota, rodapé e limpeza editorial. As falas do titular conservadas mantêm a grafia original. Referências sem link são localizadores do acervo privado, não arquivos prometidos na v4. O estado vigente deve ser consultado na [nota dos quatro textos aprovados](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

> Limpeza específica: caminho pessoal da configuração retirado. Impressão digital do original: [PROVENIENCIA.tsv](../PROVENIENCIA.tsv).


# Fala literal

> "1) no próximo fluxo, mude o Codex para GPT sol, esforço Ultra ou inferior conforme a natureza da tarefa a ser verificada. .  Para não esgotarmos os créditos com revisões operacionais.  O Astra deve ser reservado para decisòes arquiteturais."

# O que foi conferido antes de aplicar

- `gpt-6.1-sol` (o nome que está na configuração do Codex): **recusado** com a conta do ChatGPT ("The 'gpt-6.1-sol' model is not supported when using Codex with a ChatGPT account."), com esforço alto e ultra.
- `gpt-6.1-sol-mini`: recusado pelo mesmo motivo.
- **`gpt-6-sol`: funciona** (respondeu "OK" com esforço alto).
- `gpt-6-astra`: funciona (em uso desde o ciclo 001).
- A configuração do titular ([caminho pessoal retirado]) não foi alterada; modelo e esforço vão em cada chamada (`-m` e `-c model_reasoning_effort=`).

# [leitura da orquestradora, a confirmar na lista de regras da próxima série (série 6, resposta 23)]

| Natureza da tarefa | Modelo | Esforço |
|---|---|---|
| Correção de texto a partir de achados (redação, fonte, coerência), como a maioria dos ciclos 009 a 014 | `gpt-6-sol` | alto (`high`) |
| Regra de segurança nova ou achado de segurança (especificação A a G, chaves, barreira) | `gpt-6-sol` | ultra |
| Decisão de arquitetura: estrutura de algo grande (núcleo em Rust), mudança de princípio, promoção de árvore (a lista da série 6, resposta 9) | `gpt-6-astra` | ultra |

Cada pedido de construção diz, no plano, qual linha da tabela usou e por quê (série 6, resposta 7), e o modelo e o esforço efetivos são lidos do registro do programa (linhas "model:" e "reasoning effort:").

---
*AGPLv3 a partir da v4; o histórico mantém a licença de sua publicação.*
