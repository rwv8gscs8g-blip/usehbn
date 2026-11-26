---
titulo: Canal da revisora Claude — processo separado
tipo: registro-de-decisao
data: 2026-11-23
origem: pergunta sobre o achado A009-13 do ciclo 009 (original em hbn/decisoes/0007-canal-da-revisora-claude-original.json, localização mantida no original privado)
registrado_por: claude-opus-5-5 (orquestradora)
---
> **HISTÓRICO — cópia pública limpa.** Fonte: `versao_3_0_0/docs/exuvia-v4/hbn/decisoes/0007-canal-da-revisora-claude.md`, documento completo. O histórico anterior é privado e arquivado; os registros brutos citados abaixo não estão publicados. Esta cópia não é byte a byte: recebeu esta nota, rodapé e limpeza editorial. As falas do titular conservadas mantêm a grafia original. Referências sem link são localizadores do acervo privado, não arquivos prometidos na v4. O estado vigente deve ser consultado na [nota dos quatro textos aprovados](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

> Limpeza específica: sem retirada de conteúdo pessoal identificada no corpo; referências brutas de origem continuam privadas. Impressão digital do original: [PROVENIENCIA.tsv](../PROVENIENCIA.tsv).


# Fala literal

Resposta: "A Processo separado (Recomendado)"

# O que passa a valer

1. A revisora da família Anthropic roda como **um programa `claude` à parte**, aberto na pasta do dossiê: sem a conversa da orquestradora, sem memória da conta, só com ferramentas de leitura (sem as ferramentas de escrita, a escrita fica travada pelo próprio programa) e com registro próprio da sessão.
2. O parecer é a saída desse programa, gravada byte a byte, com a impressão digital no livro.
3. Os achados do parecer do ciclo 009, feito pelo fluxo de subagentes, continuam valendo como achados (texto da alternativa escolhida).
4. **Limite:** quem abre o programa é a orquestradora, e o prompt é escrito por ela. Isso vale também para o Codex e o Gemini, até a ferramenta hbn existir (especificação, requisito A).

# Como o canal ficou na prática (acréscimo pelo achado A010-10 do ciclo 010)

O item 1 acima descreve o objetivo. O teste registrado em `hbn/revisoes/ciclo-010/VERIFICACAO-CANAL.txt` mostra como ficou:
- A sessão tem as ferramentas Read, Grep, Glob e **Bash**. A escrita não é impedida por falta de ferramenta. Ela é barrada pela lista de permissões (só `shasum` e `diff` liberados) e pelo modo restrito do programa: 3 tentativas de escrita dentro da pasta foram negadas, e nenhum arquivo foi criado.
- Sem a opção de memória desligada e sem a lista vazia de conectores, a sessão recebia a memória de outro projeto e os conectores da conta (Gmail, Drive). Com as opções, não recebe.
- A sessão ainda recebe automaticamente o e-mail da conta e o estado do repositório git (que lista arquivos de fora do dossiê).

**Precisão (achado A011-3 do ciclo 011):** a frase acima "só `shasum` e `diff` liberados" é incompleta. No ciclo 011, a revisora rodou também `cat`, `ls`, `wc`, `grep`, `date` e `cut` sem negação: o próprio programa libera os comandos que considera só de leitura. Ele recusou um laço com variável. A escrita foi negada nos testes do ciclo 010 (3 tentativas, 0 arquivos); a partir do ciclo 012, o teste de escrita é repetido a cada ciclo (achado A011-2).

# Correção do texto (série 8, pergunta 3: "A Aceita e corrige o texto")

O item 1 acima passa a ser lido assim: **leitura e busca (Read, Grep, Glob), mais o Bash limitado a comandos de leitura; a escrita é barrada pela lista de permissões e pelo modo restrito do programa, e um teste de escrita dentro do dossiê prova isso a cada ciclo.** Os comandos negados vão para o registro de cada revisão. O e-mail da conta e o estado do git continuam visíveis à revisora: limite declarado. A partir do ciclo 015, o comando fixa o esforço (`--effort medium`, decisão 0010) e usa a lista única de comandos (série 8, pergunta 4).

---
*AGPLv3 a partir da v4; o histórico mantém a licença de sua publicação.*
