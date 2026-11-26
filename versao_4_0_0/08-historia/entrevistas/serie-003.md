---
titulo: Entreviste-me — série 3 (decisões abertas pelo ciclo 001 de validação de pares)
tipo: entrevista
data: 2026-11-23
conduzida_por: claude-opus-5-5 (família Anthropic)
versao_do_modulo: rascunho 5
registro_integral: hbn/entrevistas/originais/serie-003-original.json (perguntas e alternativas exatas, com linha e hash do registro da sessão)
---
> **HISTÓRICO — cópia pública limpa.** Fonte: `versao_3_0_0/docs/exuvia-v4/hbn/entrevistas/serie-003.md`, documento completo. O histórico anterior é privado e arquivado; os registros brutos citados abaixo não estão publicados. Esta cópia não é byte a byte: recebeu esta nota, rodapé e limpeza editorial. As falas do titular conservadas mantêm a grafia original. Referências sem link são localizadores do acervo privado, não arquivos prometidos na v4. O estado vigente deve ser consultado na [nota dos quatro textos aprovados](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

> Limpeza específica: sem retirada de conteúdo pessoal identificada no corpo; referências brutas de origem continuam privadas. Impressão digital do original: [PROVENIENCIA.tsv](../PROVENIENCIA.tsv).


# Série 3

## Bloco 1 (perguntas 1 a 4)

| Nº | Pergunta (resumo; texto integral nos originais) | Resposta (texto exato) |
|---|---|---|
| 1 | Dois modos (navegador e estação) | E (livre): "Quero uma explicação clara de como funcionaria em cada modo para apresentar.  A ideia é que a pessoa possa dar um comando de terminal, baixar o aplicativo e começar a usar ou ter um processo que possa ir aderindo e incluindo o usehbn em seu processo de trabalho, nada do que explicou parece com uma forma simples de uso direto.  Melhor será utilizar nas ferramentas baixadas ou fazer um plugin por exemplo. avance na explicação." |
| 2 | Impasse entre revisoras | "A Vira pergunta para você (Recomendado)" |
| 3 | Revisora indisponível | "A Substituir ou esperar, você escolhe (Recomendado)" |
| 4 | Mais de 2 revisoras | "A Dois ok, nenhum bloqueio grave (Recomendado)" |

[interpretação, a confirmar no bloco 2] 1: o caminho principal é instalar (um comando de terminal ou um plugin nas ferramentas de IA que a pessoa já usa) e aderir aos poucos; o uso sem instalar não é o caminho principal. Explicação para apresentar em `hbn/entregas/COMO-SE-USA-O-USEHBN.md`.

## Bloco 2 (perguntas 5 a 8)

| Nº | Pergunta (resumo) | Resposta (texto exato) |
|---|---|---|
| 5 | Como o useHBN chega às pessoas | "A Comando + plugins (Recomendado)" — um comando instala o programa hbn e os plugins nas IAs do computador; adesão aos poucos; sem instalar só para experimentar e para a aula |
| 6 | Ferramenta do Touch ID | "A Programa próprio em Rust (Recomendado)" — o hbn chama o Touch ID e a janela do sistema mostra o resumo do que é aprovado; até lá, atos sem volta feitos pelo titular |
| 7 | Palavras durante a sessão | E (livre): "Quero B, mas com uma tabela de frases e coisas que a ia tenha indexado previamente que possam ser utilizados como comandos  orientativos.  Com os clicos de evolução a própria evolução vai garar a sua sintexe.  Por exemplo, antes precisávamos de um orquestrador, agora opus e GPT já possuem orquestrador. Podemos começar fazendo aplicativos específicos para essas duas IAs e depois ampliando para as demais depois que validarmos as duas.  ( ou  começar por anthropic, open ai e google. ). como empresas provedoras de ias." |
| 8 | Confirmação em lote das interpretações | "A Todas corretas (Recomendado)" — confirmadas: "promotor" = "prompt"; aviso curto + marcadores originais; "usehbn" em qualquer ponto + pergunta de adesão; na v4, o que funciona é refeito em Rust após lapidado |

[interpretação, a confirmar] 7: sem palavras fixas obrigatórias (linguagem natural), mas com uma tabela de frases de referência que a IA conhece de antemão e que orientam a sessão; a tabela evolui nos ciclos. Plugins/aplicativos começam pelas IAs que já têm orquestrador próprio (Anthropic e OpenAI), ou pelas três empresas (Anthropic, OpenAI, Google); pergunta 9.

## Bloco 3 (perguntas 9 a 12)

| Nº | Pergunta (resumo) | Resposta (texto exato) |
|---|---|---|
| 9 | Por quais empresas começam os plugins | "A Anthropic, OpenAI e Google (Recomendado)" |
| 10 | Ciclo 002 de validação de pares (aprovado?) | E (livre): "Quero que ao  usar com uma ia  o programa já faça a validação das outras duas automaticamente.  ( ou com integração, ou com o instruções na tela "abra a IA xxx na pasta Tal e cole yyy) ." |
| 11 | Melhoria: exemplo e "ganha / troca" | "A Melhor, manter (Recomendado)" |
| 12 | Melhoria: o que ajudaria a próxima série | "A Resumo antes de cada bloco (Recomendado)" |

[interpretação, a confirmar na série 4] 10: regra do produto: ao usar uma IA, o programa faz a validação pelas outras duas automaticamente, por integração quando houver, ou mostrando na tela a instrução exata ("abra a IA X na pasta Y e cole Z"). Lida também como aprovação para rodar o ciclo 002 deste jeito: Codex por integração (chamado direto) e Gemini por instrução na tela (Antigravity).

## Retificação (23/11/2026)
A interpretação da resposta 10 como "aprovação para rodar o ciclo 002" foi, na hora, leitura do construtor, como apontaram as duas revisoras no ciclo 003. Em 23/11, o titular confirmou na série 4, resposta 4 ("A Era aprovação também"), que a resposta valia também como aprovação. Texto acima preservado.

---
*AGPLv3 a partir da v4; o histórico mantém a licença de sua publicação.*
