---
titulo: Lançamento de 23/11/2026 — escopo, exceção à quarta e repositório novo
tipo: registro-de-decisao
data: 2026-11-23
origem: falas e respostas do titular no chat em 23/11/2026 (perguntas de publicação; série 9, respostas 12, 13, 16 a 22) — originais em hbn/entrevistas/originais/serie-009-original.json e hbn/entregas/exuvia-v4/FALAS-DO-TITULAR-PUBLICACAO-original.json
registrado_por: claude-opus-5-5 (orquestradora)
---
> **HISTÓRICO — cópia pública limpa.** Fonte: `versao_3_0_0/docs/exuvia-v4/hbn/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md`, documento completo. O histórico anterior é privado e arquivado; os registros brutos citados abaixo não estão publicados. Esta cópia não é byte a byte: recebeu esta nota, rodapé e limpeza editorial. As falas do titular conservadas mantêm a grafia original. Referências sem link são localizadores do acervo privado, não arquivos prometidos na v4. O estado vigente deve ser consultado na [nota dos quatro textos aprovados](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

> Limpeza específica: nome da conta retirado. Impressão digital do original: [PROVENIENCIA.tsv](../PROVENIENCIA.tsv).


# Falas literais (trechos)
- "preciso avançar hoje e publicar o usehbn com a nova versão estável e o exercício dos alunos, que é o uso do módulo entreviste-me para montar projetos."
- Perguntas de publicação: conteúdo "A Estável 0009 + kit revisado (Recomendado)"; onde "B Exúvia completa (versao_4_0_0)"; quando "A Hoje, exceção registrada (Recomendado)".
- Série 9, resposta 12: "Vamos documentar tudo o que existe, o que vai existir e o ciclo de desenvolvimento que está a caminho com evoluçòes e novas versões todas as quartas. O que estará  pronto é o entreviste-me.. Mas todos os outros pontos estarão descritos  no mínimo  como documento de visão de cada um dos módulos e de como vai ser construido em ciclos de iteração e automelhoria continua auxiliada por ias e humanos."
- Série 9, respostas 16 a 22: assinatura do titular na exúvia e no .zip; proteção do main; licença; repositório novo; renomear o antigo para usehbn-historico; a orquestradora cria e renomeia; usehbn.org passa para o novo.

# O que fica decidido
1. **Exceção à regra da quarta (série 1):** o lançamento da V4 sai hoje, 23/11/2026 (segunda-feira). As publicações seguintes voltam à quarta.
2. **Escopo do lançamento:** a V4 é a pedra fundadora pública. Pronto e valendo como regra: o Entreviste-me (r17, decisão 0009) e os outros três textos da decisão 0009. Os demais módulos e os princípios saem como documentos de visão, com o estado de cada um.
3. **A seção 12 do Entreviste-me r17** (🤝, ferramenta hbn com testes, texto para colar e teste com pessoa real) continua valendo para o **lançamento com ferramenta** (v5). Este lançamento é da pedra fundadora, sem a ferramenta; isso fica dito na NOTA-DE-ESTADO do r17 e na porta de entrada. O teste com uma pessoa real **não foi feito** e é a primeira tarefa da primeira Quarta.
4. **Repositório novo** `usehbn` [nome da conta retirado] para a V4; o atual é renomeado `usehbn-historico` e arquivado, com aviso; usehbn.org passa para o novo.
5. **Licença AGPLv3** no repositório novo; o histórico mantém a licença com que foi publicado.

# Adendo de 23/11/2026 — fala J (acrescentado ao fim; as linhas acima não mudam)
registrado_por: claude-opus-5-5 (orquestradora). Origem: registro bruto da sessão, linha 7729, sha256 da linha `de86aee5af6ca5f9bed1be45df311eec28521cf1483da72fd4d9a65951a2d3e7`, 2026-11-24T01:51:51Z (22:51 em Brasília); ponteiro em `hbn/entregas/exuvia-v4/FALA-DO-TITULAR-J-original.json`.

## Fala literal (itens 2 a 5)
- "como vamos ter um lançamento mundial quero tudo no site extremamente bonito, elegante, lapidado, e polido. Crie um agente adicional com o Opus Desing ou o Codex ultra para conseguir dar uma proposta super elegante de tudo."
- "Faça com que ao clicar em cada módulo possamos saber o que ele faz/fará e como a evolução pretende caminhar.  Auxilie a navegação. O site vai ser a visão clara do que tem no código"
- "Já faça com que a primeira árvore RUST seja a árvore estável do sistema.   A parte do Entreviste-me deve ser o início da parte mais robusta de todo o resto. Uma mecanica de entrevista, e validação por pares de IAs que tragram clareza ao pensamento humano apresentado e validação técnica de todos os pontos apresentados."
- "Use outras IAS em ciclos iterativos para trazer já uma proposta extremamente bonita, lapidada, bonita e  segura."

## O que muda (plano J2, aprovado pelos pares na rodada 7)
1. `versao_4_0_0/07-instalador/` passa a ser `versao_4_0_0/06-arvores/estavel/` (workspace Rust com o núcleo do Entreviste-me e o instalador `usehbn`), marcado **EM CONSTRUÇÃO**; vira ESTÁVEL só com testes, revisão de duas famílias e o "aprovado" do titular. A lista do guard (b) passa a proteger `06-arvores/estavel/`.
2. O núcleo não é a ferramenta hbn e não tem as garantias A a G.
3. O design do site sai de propostas independentes julgadas por duas famílias; **a escolha final é do titular**.

## A confirmar com o titular (Entreviste-me, na volta)
A leitura J1.1: "a primeira árvore RUST seja a árvore estável" = a Árvore Estável é a árvore em Rust, e o código entra nela EM CONSTRUÇÃO. A série 2, resposta 8, previa a fábrica Rust em `desenvolvimento/`; a confirmação decide.

> **Nota posterior de estado:** a série 9, resposta 24, e o plano v4, §§H.2 e I (M2), fixaram o histórico como **privado e arquivado**. Esta nota explica a sucessão; não altera a redação histórica acima.

> **Nota posterior de 24/11/2026:** a [decisão 0012, item 8](0012-serie-10-lancamento-da-v4.md) confirmou a leitura J1.1 registrada acima. O workspace Rust fica em `06-arvores/estavel/` **EM CONSTRUÇÃO**; a redação “a confirmar” permanece como registro do estado anterior.

---
*AGPLv3 a partir da v4; o histórico mantém a licença de sua publicação.*
