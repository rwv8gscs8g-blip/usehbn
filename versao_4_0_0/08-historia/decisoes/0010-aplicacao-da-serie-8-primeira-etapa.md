---
titulo: Aplicação da série 8 — primeira etapa (a partir do ciclo 015)
tipo: registro-de-decisao
data: 2026-11-23
origem: série 8 (hbn/entrevistas/serie-008.md; originais em hbn/entrevistas/originais/serie-008-original.json), respostas 1 a 13 e complementos
registrado_por: claude-opus-5-5 (orquestradora)
---
> **HISTÓRICO — cópia pública limpa.** Fonte: `versao_3_0_0/docs/exuvia-v4/hbn/decisoes/0010-aplicacao-da-serie-8-primeira-etapa.md`, documento completo. O histórico anterior é privado e arquivado; os registros brutos citados abaixo não estão publicados. Esta cópia não é byte a byte: recebeu esta nota, rodapé e limpeza editorial. As falas do titular conservadas mantêm a grafia original. Referências sem link são localizadores do acervo privado, não arquivos prometidos na v4. O estado vigente deve ser consultado na [nota dos quatro textos aprovados](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

> Limpeza específica: sem retirada de conteúdo pessoal identificada no corpo; referências brutas de origem continuam privadas. Impressão digital do original: [PROVENIENCIA.tsv](../PROVENIENCIA.tsv).


# O que entra já no ciclo 015 (série 8, resposta 12: "A Duas etapas")

## Tabela de escolha da construtora OpenAI (resposta 2: "A Confirma + mudança de sentido em ultra")

| Natureza da tarefa | Modelo | Esforço |
|---|---|---|
| Correção de texto, inclusive a redação de uma regra aprovada sem mudar o que ela permite ou proíbe | `gpt-6-sol` | high |
| Segurança, ou correção que muda o que uma regra aprovada permite ou proíbe, ou regra nova | `gpt-6-sol` | ultra |
| Decisão de arquitetura (núcleo, mudança de princípio, promoção de árvore) | `gpt-6-astra` | ultra |

Na dúvida entre duas linhas, vale a de cima. O plano diz qual linha foi usada e por quê. **Teste mínimo do Sol com ultra feito antes do ciclo 015:** `gpt-6-sol`, "reasoning effort: ultra", respondeu "OK" (23/11/2026).

## Revisoras (resposta 11: "A Entram como estão; fixar esforço")

| Família | Modelo | Esforço fixado |
|---|---|---|
| Google | `gemini-4-neon-medium` (decisão 0005) | medium (está no nome) |
| Anthropic | `claude-opus-5-5`, programa à parte (decisão 0007) | `--effort medium` no comando. Teste de 23/11: sem a opção, a sessão relata "reasoning_effort 10"; com `--effort medium`, também 10; `high` = 15; `xhigh` = 40. "Medium" é o nível que as revisoras usaram até o ciclo 014. |

## Ficha por chamada (respostas 5 e 6: "A Hora da gravação + início e fim"; "A Ficha curta com resultado")

A partir do ciclo 015, cada chamada a uma IA ganha uma linha em `hbn/revisoes/<ciclo>/FICHAS.jsonl`, ao lado dos pareceres: papel, família, programa, modelo e esforço pedidos, modelo e esforço efetivos (lidos do registro do programa), início e fim lidos do relógio, custo com a origem ("preço de tabela", "cobrado" ou "não registrado") e, no ciclo seguinte, o resultado confirmado (achados confirmados ou derrubados; itens resolvidos; problemas novos e "quem causou"). O campo "quando" do livro é descrito como **"hora em que a linha foi gravada"**. Levar esses campos ao recibo da especificação fica para um ciclo de mudança da especificação, com novo "aprovado" (decisão 0009).

## Lista única de comandos das revisoras (resposta 4: "A Uma lista única só de leitura")

`shasum, diff, cat, ls, grep, head, tail, wc, date`, dita no começo de cada prompt, igual para as duas revisoras. Saem `sed`, `find`, `echo` e `rg`. No programa claude, a lista entra em `--allowedTools`; no agy, em `permissions.allow`.

## Orçamento por semana (resposta 9: "C"; complementos: "A Medir 1 semana e você fixa", "A Reserva só com arquitetura na fila")

Na primeira semana só se anota o gasto, por família, na unidade que existe (dólares a preço de tabela para a Anthropic; número de chamadas para OpenAI e Google). Na primeira Quarta, a orquestradora mostra os números e propõe um valor por família; o titular aprova ou muda. Reserva do Astra só quando houver decisão de arquitetura na fila.

## Como aparece para o titular (resposta 13: "A Uma linha por ciclo + quadro na Quarta")

Uma linha no fim de cada ciclo; um quadro na Quarta.

# O que fica para a próxima Quarta (resposta 12, segunda etapa)

Cadastro com papéis e lista de candidatos (resposta 10: "C Descoberta automática na Quarta"; complemento: "A Agendar: listar e testar só nomes novos", que vale como o "aprovado" para criar a tarefa agendada quando o programa de descoberta existir e tiver passado pela revisão); fichas por modelo; Régua com no máximo uma mudança de célula por Quarta (resposta 7); mudanças propostas por uma família, conferidas por duas outras e aprovadas pelo titular (resposta 8); teste de bancada.

# O que ainda falta escrever

O módulo **Ponderação** (rascunho 1), escrito pela construtora OpenAI a partir da série 8, revisado pelas duas famílias e com o "aprovado" do titular (série 6, respostas 2 e 5). Até lá, o que está acima é prática registrada da orquestradora, a confirmar no módulo.

---
*AGPLv3 a partir da v4; o histórico mantém a licença de sua publicação.*
