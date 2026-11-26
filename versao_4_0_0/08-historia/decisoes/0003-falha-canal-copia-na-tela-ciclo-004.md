---
titulo: Falha de entrega do pedido ao Gemini no ciclo 004 e verificação de canal errada
tipo: registro-de-incidente
data: 2026-11-23
registrado_por: claude-opus-5-5 (orquestrador, com o bastão)
---
> **HISTÓRICO — cópia pública limpa.** Fonte: `versao_3_0_0/docs/exuvia-v4/hbn/decisoes/0003-falha-canal-copia-na-tela-ciclo-004.md`, documento completo. O histórico anterior é privado e arquivado; os registros brutos citados abaixo não estão publicados. Esta cópia não é byte a byte: recebeu esta nota, rodapé e limpeza editorial. As falas do titular conservadas mantêm a grafia original. Referências sem link são localizadores do acervo privado, não arquivos prometidos na v4. O estado vigente deve ser consultado na [nota dos quatro textos aprovados](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

> Limpeza específica: item 2 do incidente resumido sem metadados de sessões nem outro projeto. Impressão digital do original: [PROVENIENCIA.tsv](../PROVENIENCIA.tsv).


# Fala do titular

> "Esse erro de escrever no local errado é exatamente o que o protocolo existe para garantir que nao ocorra. Como estamos usando o protocolo como dogfooding é um indicador severo que nada está sendo respeitado pelas ias e nao está funcionando. Analise e corrija."

# O que aconteceu (com prova)

1. O parecer do Google do ciclo 004 não estava em `hbn/revisoes/ciclo-004/google-gemini.md`.
2. [Resumo editorial da fonte; caminhos, identificadores e horários de sessões retirados por privacidade.] Os registros consultados não mostravam a entrega do pedido do ciclo 004; registros de outro trabalho não eram prova de entrega deste pedido.
3. Portanto, o Gemini não escreveu em lugar errado: **o pedido não foi entregue**. Onde o texto foi colado: não verificado (fora dos registros do Antigravity).

# Falhas do protocolo (dogfooding)

1. **A cópia na tela não tem confirmação de entrega.** Nada permitia saber que o pedido não tinha chegado.
2. **A verificação de canal do construtor estava errada.** Em 22/11, o construtor procurou um programa chamado "gemini", não achou e declarou que não havia canal direto. O Antigravity instala o programa `agy`, que permite chamar o Gemini diretamente. Quatro ciclos dependeram de cópia manual sem necessidade.
3. **O programa `agy` também oferece modelos Claude.** Um canal direto sem modelo fixo poderia trocar a família revisora sem ninguém perceber.

# Correções

1. Ciclo 004: Gemini chamado por canal direto (`agy`, modelo `gemini-4-argon-low`, modo só plano, sandbox), com prompt salvo antes (prompt 02).
2. Regras para o rascunho 9 do módulo e para a especificação:
   - a verificação de canal procura todos os programas conhecidos de cada família e registra o comando usado e o resultado;
   - **o modelo da revisora é fixado e conferido** (a família tem de ser a declarada);
   - **cópia na tela exige confirmação de entrega**: o protocolo só considera o pedido entregue quando encontra o parecer gravado ou o registro da sessão da revisora; até lá, mostra "pedido ainda não entregue";
   - o titular nunca precisa adivinhar se o parecer chegou: o protocolo confere e diz.

---
*AGPLv3 a partir da v4; o histórico mantém a licença de sua publicação.*
