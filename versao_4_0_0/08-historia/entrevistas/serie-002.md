---
titulo: Entreviste-me — série 2 (o que fica na exúvia v4; caminho até a v5)
tipo: entrevista
data: 2026-11-22
conduzida_por: claude-opus-5-5 (família Anthropic)
meio: chat do Claude Code, caixa de perguntas com botões (A a D; E no campo "Outro")
total_previsto: 12 perguntas (10 de conteúdo + 2 de melhoria do próprio Entreviste-me)
versao_do_modulo: rascunho 3
---
> **HISTÓRICO — cópia pública limpa.** Fonte: `versao_3_0_0/docs/exuvia-v4/hbn/entrevistas/serie-002.md`, documento completo. O histórico anterior é privado e arquivado; os registros brutos citados abaixo não estão publicados. Esta cópia não é byte a byte: recebeu esta nota, rodapé e limpeza editorial. As falas do titular conservadas mantêm a grafia original. Referências sem link são localizadores do acervo privado, não arquivos prometidos na v4. O estado vigente deve ser consultado na [nota dos quatro textos aprovados](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

> Limpeza específica: sem retirada de conteúdo pessoal identificada no corpo; referências brutas de origem continuam privadas. Impressão digital do original: [PROVENIENCIA.tsv](../PROVENIENCIA.tsv).


# Série 2

## Bloco 1 (perguntas 1 a 4)

| Nº | Pergunta (resumo) | Resposta (texto exato) |
|---|---|---|
| 1 | Quanto código entra na v4 | E (livre): "Quero a alternativa d em rust para tudo o que já funciona. Mas claramente documentado e desenvolvido depois de passar pela lapidação do entreviste me.  Precisa ser construído como um protocolo que vai evoluir.  E precisa ter clareza." |
| 2 | Como os 8 módulos entram na v4 | "A Original + página lapidada (Recomendado)" — texto original intacto + página curta lapidada por módulo, cada uma passando por uma série do Entreviste-me |
| 3 | Ordem de lapidação | "A Pelo que o Entreviste-me usa (Recomendado)" — Entreviste-me → Marcadores → Auditoria Cruzada → Coordenação entre IAs → Segurança → Radar → Fagocitose → Cápsulas → Árvores |
| 4 | Melhoria contínua do Entreviste-me | "A Revisão ao fim de cada série (Recomendado)" — 2 ou 3 perguntas sobre a própria entrevista; nova versão do módulo; vai para a validação de pares |

[interpretação, a confirmar no bloco 2] Resposta 1: na v4, tudo o que já funciona é refeito em Rust, mas só depois de lapidado pelo Entreviste-me, documentado com clareza e construído para evoluir. Isso aproxima a v4 da v5; o bloco 2 pergunta onde fica a fronteira.

## Bloco 2 (perguntas 5 a 8)

| Nº | Pergunta (resumo) | Resposta (texto exato) |
|---|---|---|
| 5 | Fronteira v4 / v5 | "A v5 = refatoração completa (Recomendado)" — v4: textos recuperados e lapidados + o que já funciona refeito em Rust com as mesmas regras (94 burlas barradas); v5: reorganização completa apontada pelas quartas da v4 |
| 6 | Primeira peça em Rust | "A O núcleo de verificação (Recomendado)" — livro-razão com corrente, verificador de marcadores, verificador das séries do Entreviste-me, trava de escrever só na pasta |
| 7 | As 40 travas shell até o Rust | "A Ficam como gabarito (Recomendado)" — funcionam até o Rust barrar as mesmas 94 burlas lado a lado; formato vira aviso; cópias 0.3 e 2 ao histórico; corrigir já o defeito do CI |
| 8 | Onde roda a fábrica Rust do useHBN | "A Dentro do usehbn (Recomendado)" — 06-arvores/desenvolvimento, testes no usehbn-dev privado, revisão por duas famílias, promoção à Estável só com prova |

## Bloco 3 (perguntas 9 a 12)

| Nº | Pergunta (resumo) | Resposta (texto exato) |
|---|---|---|
| 9 | Validação de pares do módulo (aprovado?) | E (livre): "Use o codex direto e o Gemini via antigravity.   Quando uma pessoa estiver utilizando o protocolo faça com que identifique as formas de acesso a pasta ou que ela mesma copie e cole e o prompt. Mas o promotor já indique onde as ias precisam ser e escrever para manter o livro razão e o bastão das ias funcionando" |
| 10 | Dogfooding da árvore hbn/ | "A Sim, já no dossiê (Recomendado)" |
| 11 | Melhoria: como estavam as perguntas | "C Mais explicação" — explicar mais cada consequência, com exemplos |
| 12 | Melhoria: ritmo | "A 4 por vez (Recomendado)" |

[interpretação] 9: aprovado chamar o Codex diretamente; o Gemini entra pelo Antigravity, com um prompt que o titular cola e que já diz onde ler e onde escrever (livro-razão e bastão). Regra geral do módulo: o Entreviste-me identifica como cada IA acessa a pasta; se não houver acesso, a pessoa cola o prompt, e o prompt sempre diz onde as IAs leem e escrevem. "promotor" foi lido como "prompt" [a confirmar].

---
*AGPLv3 a partir da v4; o histórico mantém a licença de sua publicação.*
