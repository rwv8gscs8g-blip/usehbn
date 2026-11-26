# Mapa da v4: o que existe e o que vem

[English](MAPA.en.md) · [Comece aqui](00-LEIA-PRIMEIRO.md) · [Fontes](01-estado/FONTES.md)

Esta página cobre **todos os 144 IDs** do mapa completo, sem apagar lacunas. É uma síntese editorial **EM CONSTRUÇÃO** para a pedra fundadora pública. O estado de cada item distingue texto aprovado, decisão humana, construção, visão e história; não afirma que todas as peças previstas já foram entregues. Fontes: M, §1, A1–A5; P3, §§4 e 6; P4, §§D e I.

## Estados e limites

| Estado | Como ler |
|---|---|
| **PRONTO** | Vale como regra pelo aprovado do titular, apenas no alcance dos quatro textos da decisão 0009. Não põe em funcionamento a ferramenta descrita neles. |
| **DECIDIDO** | O titular escolheu a direção; ainda pode faltar redação, construção, revisão ou execução. |
| **EM CONSTRUÇÃO** | Há trabalho de construção ou preparação; não equivale a aprovado. |
| **VISÃO** | Direção, hipótese ou lacuna documentada; detalhes ainda não decididos. |
| **HISTÓRICO** | Fonte ou evidência de outra etapa; não é regra atual por estar copiada ou indexada. |

**Hoje, pronto é o Entreviste-me como regra**, junto dos outros três textos aprovados. A especificação de segurança é gabarito de uma ferramenta ainda inexistente. A §12 do r17 continua aplicável ao lançamento com ferramenta; esta publicação é da pedra fundadora, com o teste de pessoa real ainda não feito. Fontes: D9; D11, itens 2–3; S9, resposta 12.

**Código e medições.** K+ (com prova), K~ (prova parcial) e K− (sem prova ou código morto) são classificações do inventário histórico relatadas por M. Contagens como 391 testes, 94 burlas e os médios por ciclo não foram produzidas por novos testes deste mapa. Os guards e workflows da v4 são novos, precisam de testes próprios e revisão; não herda automaticamente resultados antigos. Fontes: M, §0 e §1/A3; P3, §3; P4, §§B–C e G.

**Destinos.** Os caminhos são relativos a `versao_4_0_0/` no lugar final; links para arquivos da raiz usam `../`. Os destinos desta árvore têm links; o `MANIFESTO-SHA256.txt` será gerado no transporte. “Índice” preserva metadados e SHA-256; não publica conteúdo bruto. Fontes: P3, §§4 e 6; P4, §D.

**Numeração.** `06-arvores/` e `06-exercicio-dos-alunos/` conservam o prefixo `06-` porque o instalador, antes previsto como `07-instalador/`, foi incorporado à Árvore Estável em `06-arvores/estavel/` pelo adendo da decisão 0011. O exercício já integrado manteve seu nome para preservar as referências. Por isso não há pasta `07-`; a duplicação indica dois percursos paralelos, não uma etapa omitida.

## Fontes e atualizações

- **M:** `versao_3_0_0/docs/exuvia-v4/hbn/entregas/exuvia-v4/MAPA-V4-COMPLETA.md`, §1, área A1–A5 e ID indicado em cada linha. O caminho identifica a fonte no acervo privado; seu SHA-256 está em [FONTES](01-estado/FONTES.md).
- **P3 / P4:** `PLANO-EXUVIA-V4-v3.md` / `PLANO-EXUVIA-V4-v4.md`, no diretório histórico `versao_3_0_0/docs/exuvia-v4/hbn/revisoes/exuvia-v4-plano/`. P4 acrescenta as seções A–I ao P3; as determinações mais recentes prevalecem.
- **J2:** acréscimo `PLANO-EXUVIA-V4-J2.md`, §§0 e J1.1; a leitura da fala J foi confirmada pela série 10 (decisão 0012, item 8).
- **D1–D12:** decisões 0001–0012, com nomes originais e hashes em [08-historia](08-historia/README.md). **S2, S6, S8, S9, S10:** séries correspondentes em [08-historia/entrevistas/](08-historia/entrevistas/); R significa resposta. [Série 9](08-historia/entrevistas/serie-009.md) e [série 10](08-historia/entrevistas/serie-010.md).
- **R5:** pareceres `rodada-5/google-gemini.md` e `rodada-5/anthropic-claude.md`, no diretório dos planos; ambos com veredito “ok”. As notas de privacidade e limites de publicação foram incorporadas; pareceres anteriores do plano não foram usados nesta construção.

As decisões posteriores a M resolvem a licença em **AGPL-3.0-only** (decisão 0012, item 4), registram as decisões 0011 e 0012 antes ausentes, rejeitam o kit v1 (S9, cabeçalho), e fixam o histórico anterior como **privado e arquivado** (S9, resposta 24; P4, §I/M2). O público verifica os trechos internalizados e os hashes da [ponte](90-ponte-legado/INDICE.md). Isso não comprova que renomeação, arquivamento, Release, Pages ou proteção do main já aconteceram.

## A1. Princípios, árvores, membrana, bastão, livro, verdade e Quarta

| ID | Estado | O que existe, limite e avanço | Destino na v4 | Fonte |
|---|---|---|---|---|
| 1.01 | VISÃO | P1–P13 herdados da v3; a forma da v4 não recebeu aprovação própria. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.01; P3 §4; D11 item 2 |
| 1.02 | HISTÓRICO | Constituição original de maio, preservada como fonte. | [02-regras/principios/origem/](02-regras/principios/origem/) | M §1/A1, 1.02; P3 §4 |
| 1.03 | HISTÓRICO | Tese 38: origem privada; sem publicação de conteúdo interno do projeto consumidor. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A1, 1.03; P4 §I/M2; S9 R14 |
| 1.04 | HISTÓRICO | Textos integrais originais de P11, P12 e P13, como fontes de maio. | [02-regras/principios/origem/](02-regras/principios/origem/) | M §1/A1, 1.04; P3 §4 |
| 1.05 | DECIDIDO | Revisão de P13: intenção humana e chat como interface; redação ainda a lapidar. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.05; D1 item 7; P3 §4 |
| 1.06 | DECIDIDO | P14 entra por decisão do titular; redação proposta, ainda não regra aprovada. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.06; D1 item 7; P4 §D |
| 1.07 | DECIDIDO | Suspensão por dano grave e sucessão: escolhas conceituais, sem promulgação completa. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.07; P3 §4 |
| 1.08 | DECIDIDO | Auditoria periódica e retenção de cópias: o prazo ainda precisa de definição. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.08; P3 §4 |
| 1.09 | VISÃO | Rito único para mudar princípios: reunir herança e decisão, sem adotar regra nova aqui. | [02-regras/principios/](02-regras/principios/); [02-regras/rito/](02-regras/rito/) | M §1/A1, 1.09; D1 item 7; P3 §4 |
| 1.10 | VISÃO | Revisão anual versus contínua: conflito histórico ainda a resolver com o titular. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.10; P3 §4 |
| 1.11 | HISTÓRICO | Isonomia, desconfiança produtiva, causas mecânicas e evolução: herança da v3. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.11; P3 §4 |
| 1.12 | VISÃO | Tabela princípio → módulo precisa corrigir referências a módulos inexistentes. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.12; P3 §4 |
| 1.13 | VISÃO | Matriz princípio → teste → responsável → exceção prevista; ainda não construída. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.13; P3 §4 |
| 1.14 | VISÃO | Complementos de P2, P4, P6 e P10 são propostas de IA, não decisões ratificadas. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.14; P3 §4 |
| 1.15 | PRONTO | Marcadores de portão e árvore constam do texto; sem condição não podem ser emitidos. | [02-regras/protocolo/MODULO-MARCADORES-r7.md](02-regras/protocolo/MODULO-MARCADORES-r7.md) | M §1/A1, 1.15; D9; P3 §4 |
| 1.16 | VISÃO | Posição dos Princípios na ordem de lapidação permanece uma lacuna. | [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.16; P3 §4 |
| 1.17 | HISTÓRICO | Fala do titular de outubro sobre princípios e árvores: fonte histórica, com privacidade. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [02-regras/principios/](02-regras/principios/) | M §1/A1, 1.17; P3 §4; P4 §I/M2 |
| 1.18 | HISTÓRICO | Três Árvores no sentido original; distinguir escolha literal e interpretação de IA. | [05-modulos/tres-arvores/](05-modulos/tres-arvores/); [06-arvores/](06-arvores/) | M §1/A1, 1.18; P3 §4; P4 §D |
| 1.19 | HISTÓRICO | Rótulos de árvore e selo de prova tiveram sentidos diferentes; não confundir com promoção aprovada. | [05-modulos/tres-arvores/](05-modulos/tres-arvores/); [06-arvores/](06-arvores/) | M §1/A1, 1.19; P3 §4; P4 §D |
| 1.20 | VISÃO | Ponte com gradiente do compilador é proposta histórica, ainda sem decisão de adoção. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/tres-arvores/](05-modulos/tres-arvores/) | M §1/A1, 1.20; P3 §4 |
| 1.21 | EM CONSTRUÇÃO | O workspace Rust entra em `06-arvores/estavel/`, sem promoção a ESTÁVEL; a ferramenta hbn com garantias A–G continua VISÃO. A leitura da fala J foi confirmada pela série 10 (decisão 0012, item 8). | [06-arvores/estavel/](06-arvores/estavel/); [05-modulos/tres-arvores/](05-modulos/tres-arvores/) | M §1/A1, 1.21; S2 R5–8; J2 §§0, J1.1 |
| 1.22 | HISTÓRICO | Comparação de linguagens é fonte; a revisão anunciada de Zig não foi feita. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/tres-arvores/](05-modulos/tres-arvores/) | M §1/A1, 1.22; P3 §4 |
| 1.23 | HISTÓRICO | Membrana v3: pacote, fronteira e hashes; sensibilização era proposta. | [02-regras/membrana/](02-regras/membrana/) | M §1/A1, 1.23; P3 §4 |
| 1.24 | HISTÓRICO | Scripts da membrana v3: K− no inventário; não executados por este mapa. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [02-regras/membrana/](02-regras/membrana/) | M §1/A1, 1.24; P3 §4 |
| 1.25 | PRONTO | Requisito G descreve a barreira como gabarito aprovado; a ferramenta não existe. | [02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md](02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md); [02-regras/membrana/](02-regras/membrana/) | M §1/A1, 1.25; D9; P3 §4 |
| 1.26 | VISÃO | A pasta da membrana está prevista; o alcance de um módulo próprio ainda precisa de lapidação. | [02-regras/membrana/](02-regras/membrana/) | M §1/A1, 1.26; P3 §4 |
| 1.27 | PRONTO | Bastão: regra escrita; posse verificável pela ferramenta ainda não implementada. | [02-regras/protocolo/](02-regras/protocolo/) | M §1/A1, 1.27; D9 |
| 1.28 | PRONTO | Livro-razão: formato escrito; gerador de estado e verificador ainda faltam. | [02-regras/protocolo/](02-regras/protocolo/); [01-estado/](01-estado/) | M §1/A1, 1.28; D9; P3 §4 |
| 1.29 | HISTÓRICO | O livro bruto do dossiê permanece privado; o novo estado começa sem âncora. | [01-estado/](01-estado/); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A1, 1.29; P3 §4; P4 §I/M2 |
| 1.30 | PRONTO | Barreira da Verdade: quatro itens no r17; regras antigas não substituem esse texto. | [02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md](02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [05-modulos/barreira-da-verdade/](05-modulos/barreira-da-verdade/) | M §1/A1, 1.30; D9; P3 §4 |
| 1.31 | HISTÓRICO | truth_barrier.py: código heurístico K−, fonte de estudo, sem nova prova. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/barreira-da-verdade/](05-modulos/barreira-da-verdade/) | M §1/A1, 1.31; P3 §4 |
| 1.32 | HISTÓRICO | guardian.py: K~ no inventário; o alcance do teste não foi reconferido. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A1, 1.32; P3 §4 |
| 1.33 | HISTÓRICO | Quarta original e cadência constitucional: documentos ratificados, execução não demonstrada. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/quarta/](05-modulos/quarta/) | M §1/A1, 1.33; P3 §4 |
| 1.34 | DECIDIDO | Quarta como evolução semanal; a primeira execução ainda precisa de evidência. | [CONTRIBUA.md](CONTRIBUA.md); [05-modulos/quarta/](05-modulos/quarta/) | M §1/A1, 1.34; S9 R12; D10; P3 §4 |
| 1.35 | DECIDIDO | Publicação às quartas, com a exceção registrada para a pedra fundadora. | [CONTRIBUA.md](CONTRIBUA.md); [01-estado/](01-estado/) | M §1/A1, 1.35; D11 item 1; S9 R12 |
| 1.36 | HISTÓRICO | Radar semanal e consolidação são fontes para a Quarta, sem provar execução. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/quarta/](05-modulos/quarta/) | M §1/A1, 1.36; P3 §4 |

## A2. Módulos

| ID | Estado | O que existe, limite e avanço | Destino na v4 | Fonte |
|---|---|---|---|---|
| 2.01 | PRONTO | Entreviste-me r17 vale como regra; a nota explica o lançamento sem ferramenta. | [02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md](02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); [05-modulos/entreviste-me/](05-modulos/entreviste-me/) | M §1/A2, 2.01; D9; D11 item 3 |
| 2.02 | PRONTO | Marcadores r7: texto aprovado; nove condições pendentes e limites continuam declarados. | [02-regras/protocolo/MODULO-MARCADORES-r7.md](02-regras/protocolo/MODULO-MARCADORES-r7.md); [05-modulos/marcadores/](05-modulos/marcadores/) | M §1/A2, 2.02; D9 |
| 2.03 | HISTÓRICO | Marcadores originais de maio permanecem como fonte de proveniência. | [05-modulos/marcadores/](05-modulos/marcadores/) | M §1/A2, 2.03; P3 §4 |
| 2.04 | PRONTO | Especificação de segurança r11 aprovada como gabarito; nenhuma garantia da ferramenta está ativa. | [02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md](02-regras/protocolo/ESPEC-SEGURANCA-FERRAMENTA-HBN-r11.md) | M §1/A2, 2.04; D9 |
| 2.05 | PRONTO | Como se usa r11 aprovado; sua tabela antiga recebe explicação na nota, sem alterar os bytes. | [02-regras/protocolo/COMO-SE-USA-O-USEHBN-r11.md](02-regras/protocolo/COMO-SE-USA-O-USEHBN-r11.md); [02-regras/protocolo/NOTA-DE-ESTADO.md](02-regras/protocolo/NOTA-DE-ESTADO.md) | M §1/A2, 2.05; D9; P3 §2/4 |
| 2.06 | EM CONSTRUÇÃO | Ciclo 015 permanece rascunho; não substitui os quatro textos aprovados. | [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A2, 2.06; D9; P3 §4 |
| 2.07 | DECIDIDO | Auditoria Cruzada tem escolhas na série 6; seu documento de visão não é uma nova regra aprovada. | [05-modulos/auditoria-cruzada/](05-modulos/auditoria-cruzada/) | M §1/A2, 2.07; S6; P3 §4 |
| 2.08 | HISTÓRICO | Auditorias de maio e da v0.3: fontes históricas, com conteúdo bruto retido. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/auditoria-cruzada/](05-modulos/auditoria-cruzada/) | M §1/A2, 2.08; P3 §7; P4 §I/M2 |
| 2.09 | EM CONSTRUÇÃO | Ponderação r1 existe na oficina 015; ainda depende de revisão e aprovação. | [05-modulos/ponderacao/](05-modulos/ponderacao/); [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md) | M §1/A2, 2.09; D10; P3 §4 |
| 2.10 | HISTÓRICO | Coordenação entre IAs: fontes originais e especificações, ainda a lapidar. | [05-modulos/coordenacao-entre-ias/](05-modulos/coordenacao-entre-ias/) | M §1/A2, 2.10; P3 §4 |
| 2.11 | HISTÓRICO | Segurança original é fonte; a regra técnica da v4 pertence a guards/. | [05-modulos/seguranca/](05-modulos/seguranca/); [guards/](guards/) | M §1/A2, 2.11; P4 §D |
| 2.12 | HISTÓRICO | Radar: fontes e fichas com defeitos declarados, sem promoção automática a regra. | [04-radar/](04-radar/); [05-modulos/radar/](05-modulos/radar/) | M §1/A2, 2.12; P3 §4 |
| 2.13 | HISTÓRICO | Fagocitose: reunir modelos e fontes antes de adotar um desenho único. | [05-modulos/fagocitose/](05-modulos/fagocitose/) | M §1/A2, 2.13; P3 §4 |
| 2.14 | HISTÓRICO | Cápsulas de Consentimento: fonte original, sem esquema e código comprovados. | [05-modulos/capsulas-de-consentimento/](05-modulos/capsulas-de-consentimento/) | M §1/A2, 2.14; P3 §4 |
| 2.15 | HISTÓRICO | Índice e arquitetura de módulos originais alimentam o índice novo, sem promoção normativa. | [05-modulos/INDEX.md](05-modulos/INDEX.md) | M §1/A2, 2.15; P4 §D |
| 2.16 | DECIDIDO | Ordem de lapidação vem da série 2; a posição dos Princípios continua pendente. | [05-modulos/INDEX.md](05-modulos/INDEX.md) | M §1/A2, 2.16; S2 R3; P3 §4 |
| 2.17 | DECIDIDO | IA local e modo isolado foram decididos em resumo; implementação ainda não existe. | [02-regras/membrana/](02-regras/membrana/); [05-modulos/seguranca/](05-modulos/seguranca/) | M §1/A2, 2.17; D4; S6 R1; P3 §4 |
| 2.18 | VISÃO | Integrações e módulos futuros são estudos ou previsões, sem adoção nesta entrega. | [04-radar/](04-radar/); [05-modulos/INDEX.md](05-modulos/INDEX.md) | M §1/A2, 2.18; P3 §4 |
| 2.19 | HISTÓRICO | Documentos da v0.3 com forma de módulo continuam indexados; classificação ainda a fazer. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A2, 2.19; P3 §4 |
| 2.20 | HISTÓRICO | Entrada v3 é fonte; registros pessoais não são republicados. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/entreviste-me/](05-modulos/entreviste-me/) | M §1/A2, 2.20; P3 §4/7 |
| 2.21 | VISÃO | A proposta antiga do exercício foi sucedida pela série 9; o percurso novo está em preparação. | [06-exercicio-dos-alunos/](06-exercicio-dos-alunos/) | M §1/A2, 2.21; S9 R1/5/8; P3 §4/6 |

## A3. Código e ferramentas

| ID | Estado | O que existe, limite e avanço | Destino na v4 | Fonte |
|---|---|---|---|---|
| 3.01 | DECIDIDO | Reconstrução em Rust segue lapidação do protocolo; núcleo do Entreviste-me e instalador são peças distintas no workspace Rust. | [06-arvores/](06-arvores/); [06-arvores/estavel/](06-arvores/estavel/) | M §1/A3, 3.01; S2 R5–8; S9 R6/9; P3 §5 |
| 3.02 | HISTÓRICO | A bateria registrada tem 94 burlas, não 96; isso não é uma execução nova. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [guards/](guards/) | M §1/A3, 3.02; P3 §4 |
| 3.03 | VISÃO | Ferramenta hbn: núcleo de verificação previsto, ainda inexistente. | [06-arvores/desenvolvimento/](06-arvores/desenvolvimento/); [05-modulos/INDEX.md](05-modulos/INDEX.md) | M §1/A3, 3.03; D9; D11 item 3 |
| 3.04 | HISTÓRICO | Suíte v3: 391 casos e K~ no inventário; não executada novamente por este mapa. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [guards/](guards/) | M §1/A3, 3.04; P3 §4 |
| 3.05 | HISTÓRICO | Bateria v3: 94 burlas e K+ numa cópia; não prova a v4. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [guards/](guards/) | M §1/A3, 3.05; P3 §4 |
| 3.06 | HISTÓRICO | Contenção e baterias da v3: K~; não incorporar material da frente excluída. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.06; P3 §7 |
| 3.07 | HISTÓRICO | Runner e travas v3 são gabarito com prova parcial; os guards v4 têm construção própria. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [guards/](guards/) | M §1/A3, 3.07; P3 §3/4 |
| 3.08 | EM CONSTRUÇÃO | CI v4 é novo; o estado ruim do CI v3 não foi revalidado nem tomado como prova da v4. | [guards/ci-entry.sh](guards/ci-entry.sh); [.github/workflows/hbn-shield.yml](../.github/workflows/hbn-shield.yml) | M §1/A3, 3.08; P3 §3; P4 §C |
| 3.09 | EM CONSTRUÇÃO | Contratos de ganchos locais da v4 estão em construção; instalação no destino não foi feita aqui. | [guards/hbn-guards-runner.sh](guards/hbn-guards-runner.sh); [AGENTS.md](../AGENTS.md) | M §1/A3, 3.09; P3 §3; P4 §G/N02 |
| 3.10 | HISTÓRICO | Assinatura do hearback é antecedente histórico; a v4 exige assinaturas próprias do titular. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [EXUVIA-AUTORIZADA.md](EXUVIA-AUTORIZADA.md); [.hbn/operators/](../.hbn/operators/) | M §1/A3, 3.10; P4 §B |
| 3.11 | DECIDIDO | A v4 nasce em repositório novo; a ponte de ativação pelos guards v3 foi substituída. | [TRANSICAO.md](TRANSICAO.md); [EXUVIA-AUTORIZADA.md](EXUVIA-AUTORIZADA.md) | M §1/A3, 3.11; S9 R19–22; P3 §3; P4 §H/I |
| 3.12 | HISTÓRICO | Exúvia atômica K−, rollback K+ e atualização de snapshot K−: evidência antiga, sem execução aqui. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.12; P3 §3/4 |
| 3.13 | HISTÓRICO | Dezoito esquemas JSON da v3 foram classificados K−; formato não equivale a teste. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.13; P3 §4 |
| 3.14 | HISTÓRICO | Pacote Python v0.3: K+ histórico e órfão; fonte de conceitos para Rust. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [06-arvores/](06-arvores/) | M §1/A3, 3.14; P3 §4 |
| 3.15 | HISTÓRICO | Guards v0.3 e v2 são cópias históricas sem efeito na v4. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.15; P3 §4 |
| 3.16 | HISTÓRICO | Sobras de auditoria e trabalho não são ferramentas aprovadas nem são executadas. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.16; P3 §7 |
| 3.17 | EM CONSTRUÇÃO | Montagem antiga do Zola não prova o site v4; o site novo depende das fontes da v4. | [site/](site/) | M §1/A3, 3.17; P3 §4/6; P4 §D |
| 3.18 | HISTÓRICO | Ferramentas antigas de entrevista e publicação têm limites de prova e ficam como índice privado. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.18; P3 §7 |
| 3.19 | HISTÓRICO | Ferramentas de faxina e conferência: K+ no inventário, sem integração demonstrada. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.19; P3 §4/7 |
| 3.20 | HISTÓRICO | Instalador de guard v3: K~; não é o instalador usehbn da v4. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [06-arvores/estavel/](06-arvores/estavel/) | M §1/A3, 3.20; P3 §5 |
| 3.21 | HISTÓRICO | Guard de admissão perdido pertence a cópias de outra frente excluída; não incorporado. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md), limites | M §1/A3, 3.21; P3 §7 |
| 3.22 | VISÃO | Candidatas externas ao usehbn não foram trazidas ou testadas nesta construção. | [MAPA.md](MAPA.md), limites; [06-arvores/](06-arvores/) | M §1/A3, 3.22; P3 §7 |
| 3.23 | HISTÓRICO | Referência privada de projeto consumidor: nenhum conteúdo interno é publicado. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.23; P3 §7; S9 R14; P4 §I/M2 |
| 3.24 | EM CONSTRUÇÃO | Workflows antigos são substituídos por propostas v4 na raiz do repositório novo. | [.github/workflows/](../.github/workflows/) | M §1/A3, 3.24; P3 §3/4; P4 §C/G |
| 3.25 | HISTÓRICO | Ferramentas de registro e canal foram usadas, mas o código não está guardado como produto. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [01-estado/](01-estado/) | M §1/A3, 3.25; P3 §4 |
| 3.26 | EM CONSTRUÇÃO | Hashes dos aprovados são fonte; o manifesto final será gerado no transporte, não nesta oficina. | [02-regras/protocolo/](02-regras/protocolo/); `MANIFESTO-SHA256.txt (transporte)` (planejado) | M §1/A3, 3.26; D9; P4 §B |
| 3.27 | HISTÓRICO | O ramo de outra frente e seus arquivos sem registro estão fora do conteúdo incorporado. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md), limites | M §1/A3, 3.27; P3 §7 |
| 3.28 | HISTÓRICO | Configurações locais de programas são privadas; nenhum conteúdo é publicado. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A3, 3.28; P3 §7; P4 §I/M2 |

## A4. História, decisões e processo

| ID | Estado | O que existe, limite e avanço | Destino na v4 | Fonte |
|---|---|---|---|---|
| 4.01 | HISTÓRICO | Linha do tempo consolidada com limites das fontes; a contagem antiga de exúvias era inconsistente. | [TRANSICAO.md](TRANSICAO.md); [08-historia/](08-historia/) | M §1/A4, 4.01; P3 §4 |
| 4.02 | HISTÓRICO | v0.3, Honest Foundation: legado de regras, código e custo de contexto. | [TRANSICAO.md](TRANSICAO.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A4, 4.02; P3 §4 |
| 4.03 | HISTÓRICO | v2 foi construída, mas não ativada; não é regra vigente. | [TRANSICAO.md](TRANSICAO.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A4, 4.03; P3 §4 |
| 4.04 | HISTÓRICO | v3 trouxe trava de versão; sua integridade como produto foi registrada como parcial. | [TRANSICAO.md](TRANSICAO.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A4, 4.04; P3 §4 |
| 4.05a | DECIDIDO | Resolver problemas e reduzir burocracia tem prioridade sobre ser apenas menor. | `08-historia/decisoes/`; `00-LEIA-PRIMEIRO.md` | M §1/A4, 4.05a; D1 item 0 |
| 4.05b | PRONTO | Medição da carga sobre o titular é regra escrita; não há série de medidas demonstrada. | `02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md`; `01-estado/` | M §1/A4, 4.05b; D9 |
| 4.06 | VISÃO | Comparação do que se perdeu entre versões é proposta de IA, não avaliação ratificada. | [TRANSICAO.md](TRANSICAO.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A4, 4.06; P3 §4 |
| 4.07 | HISTÓRICO | Falas antigas preservam origem; não ganham efeito normativo por constarem no acervo. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A4, 4.07; P3 §4; P4 §I/M2 |
| 4.08 | HISTÓRICO | As 17 respostas da decisão 0001 distinguem fala literal e interpretação da IA. | [08-historia/decisoes/0001-respostas-e-falas-do-titular-20261122.md](08-historia/decisoes/0001-respostas-e-falas-do-titular-20261122.md) | M §1/A4, 4.08; D1 |
| 4.09 | PRONTO | Canal direto ou cópia na tela e prompts salvos valem pelo r17 aprovado. | [02-regras/protocolo/](02-regras/protocolo/); [08-historia/decisoes/](08-historia/decisoes/) | M §1/A4, 4.09; D2; D9 |
| 4.10 | HISTÓRICO | Incidente 0003: pedido não entregue e verificação de canal errada; fonte das correções. | [08-historia/decisoes/0003-falha-canal-copia-na-tela-ciclo-004.md](08-historia/decisoes/0003-falha-canal-copia-na-tela-ciclo-004.md) | M §1/A4, 4.10; D3 |
| 4.11 | DECIDIDO | Funcionamento isolado: confirmação foi da forma resumida, não de todo acréscimo interpretativo. | [08-historia/decisoes/0004-funcionamento-isolado-e-ias-locais.md](08-historia/decisoes/0004-funcionamento-isolado-e-ias-locais.md); [02-regras/membrana/](02-regras/membrana/) | M §1/A4, 4.11; D4; S6 R1 |
| 4.12 | DECIDIDO | Troca da revisora Google para Neon Medium ficou registrada; não revalida ciclos anteriores. | [08-historia/decisoes/0005-motor-do-gemini-neon-medium.md](08-historia/decisoes/0005-motor-do-gemini-neon-medium.md) | M §1/A4, 4.12; D5; S8 R1 |
| 4.13 | PRONTO | Decisão 0009 aprova quatro textos e substitui as versões da 0006, sem apagar o histórico. | [02-regras/protocolo/](02-regras/protocolo/); [08-historia/decisoes/](08-historia/decisoes/) | M §1/A4, 4.13; D9 |
| 4.14 | DECIDIDO | Claude revisora em processo separado, com limites e correções do canal declarados. | [08-historia/decisoes/0007-canal-da-revisora-claude.md](08-historia/decisoes/0007-canal-da-revisora-claude.md) | M §1/A4, 4.14; D7; S8 R3 |
| 4.15 | DECIDIDO | Escolha de modelo e esforço é prática registrada; Ponderação ainda depende do próprio ciclo. | [08-historia/decisoes/](08-historia/decisoes/); [05-modulos/ponderacao/](05-modulos/ponderacao/) | M §1/A4, 4.15; D8; D10 |
| 4.16 | DECIDIDO | Séries 1–8 e a série 9 estão limpas; só o conteúdo aprovado vira regra. | [08-historia/entrevistas/](08-historia/entrevistas/) | M §1/A4, 4.16; D9; D11; P3 §4 |
| 4.17 | HISTÓRICO | Ciclos 001–008: resumo público, sem publicar pareceres ou registros brutos. | [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md) | M §1/A4, 4.17; P3 §4/7 |
| 4.18 | HISTÓRICO | Médios 009–014: 11→4→2→1→1→0 por parecer; não são problemas únicos nem teste de eficácia. | [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md) | M §1/A4, 4.18; P3 §4 |
| 4.19 | HISTÓRICO | Erros e lições incluem falhas da entrevista, transporte, regras e consolidação. | [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md) | M §1/A4, 4.19; P3 §4 |
| 4.20 | HISTÓRICO | Pareceres, prompts e registros brutos ficam privados; público recebe síntese e hashes. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [08-historia/](08-historia/) | M §1/A4, 4.20; P3 §7; P4 §I/M2 |
| 4.21 | HISTÓRICO | JSON originais das falas não são republicados; cópias Markdown limpas conservam o que é publicável. | [08-historia/](08-historia/); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A4, 4.21; P3 §7; P4 §I/M2 |
| 4.22 | HISTÓRICO | Versões intermediárias e preparos permanecem fontes privadas, sem virar regra atual. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md) | M §1/A4, 4.22; D9; P4 §I/M2 |
| 4.23 | EM CONSTRUÇÃO | Ciclo 015 e construção v4 seguem em oficina; plano recebeu dois ok e kit v1 foi rejeitado. | [01-estado/](01-estado/); [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md) | M §1/A4, 4.23; S9 cabeçalho; P3 §6; R5 |
| 4.24 | DECIDIDO | Exceção de lançamento foi registrada na decisão 0011; isso não prova publicação realizada. | [08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md](08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md) | M §1/A4, 4.24; D11 item 1 |
| 4.25 | HISTÓRICO | O mapa registrou material fora do Git; presença no disco não prova proteção no remoto. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [01-estado/](01-estado/) | M §1/A4, 4.25; P3 §6/7 |
| 4.26 | HISTÓRICO | Tentativa de exercício de outubro é histórica; a entrega efetiva não foi confirmada. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [06-exercicio-dos-alunos/](06-exercicio-dos-alunos/) | M §1/A4, 4.26; S9 R1; P3 §4 |

## A5. Público, comunidade científica e alunos

| ID | Estado | O que existe, limite e avanço | Destino na v4 | Fonte |
|---|---|---|---|---|
| 5.01 | EM CONSTRUÇÃO | README da raiz nova apresenta a v4 em PT/EN; o antigo fica como histórico. | [README.md](../README.md); [README.en.md](README.en.md) | M §1/A5, 5.01; P3 §4/6 |
| 5.02 | HISTÓRICO | A licença antiga não é trocada retroativamente; a v4 tem LICENSE e NOTICE próprios. | [LICENSE](../LICENSE); [NOTICE](../NOTICE); [TRANSICAO.md](TRANSICAO.md) | M §1/A5, 5.02; S9 R13/18; P4 §D/I |
| 5.03 | DECIDIDO | AGPL-3.0-only foi escolhida para a v4; texto integral oficial e aviso adaptado à decisão 0012 ficam separados. | [LICENSE](../LICENSE); [NOTICE](../NOTICE); [LICENSE](LICENSE) | M §1/A5, 5.03; S9 R13/23; P4 §D; D12 item 4 |
| 5.04 | HISTÓRICO | Análises e ADR de licença são fontes históricas; não substituem a escolha atual. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.04; S9 R13; P4 §D |
| 5.05 | HISTÓRICO | Cópia do site Jekyll é evidência antiga; o endereço ao vivo não foi conferido aqui. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [site/](site/) | M §1/A5, 5.05; P3 §4/6 |
| 5.06 | EM CONSTRUÇÃO | Site v4 será gerado das fontes de texto; o conteúdo Zola v3 não é aprovação da nova página. | [site/](site/) | M §1/A5, 5.06; P3 §4/6; P4 §D |
| 5.07 | DECIDIDO | Site honesto, ligação com o GitHub, fonte única e prévia local orientam a publicação. | [site/](site/); [.github/workflows/pages.yml](../.github/workflows/pages.yml) | M §1/A5, 5.07; P3 §4/6/7 |
| 5.08 | HISTÓRICO | Entrada pública de novembro é rascunho antigo; o percurso atual vem da série 9. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [06-exercicio-dos-alunos/](06-exercicio-dos-alunos/) | M §1/A5, 5.08; S9 R1/5; P3 §4 |
| 5.09 | EM CONSTRUÇÃO | Propostas de raiz anteriores são fonte; a raiz nova aplica a versão, licença e segurança atuais. | [AGENTS.md](../AGENTS.md); [README.md](../README.md); [.github/workflows/](../.github/workflows/) | M §1/A5, 5.09; P3 §4; P4 §B/C/D/G |
| 5.10 | HISTÓRICO | Kit do aluno v1 foi rejeitado: não publicar; novo exercício deve seguir a entrevista da série 9. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [06-exercicio-dos-alunos/](06-exercicio-dos-alunos/) | M §1/A5, 5.10; S9 cabeçalho e R1/5; P3 §4 |
| 5.11 | DECIDIDO | Português e inglês devem partir da mesma fonte, com NOME.md e NOME.en.md. | [00-LEIA-PRIMEIRO.md](00-LEIA-PRIMEIRO.md); [MAPA.md](MAPA.md); [site/](site/); [06-exercicio-dos-alunos/](06-exercicio-dos-alunos/) | M §1/A5, 5.11; S9 R4; P3 §4 |
| 5.12 | DECIDIDO | Lançamento é da pedra fundadora; §12 do r17 continua para o lançamento com ferramenta. | [02-regras/protocolo/NOTA-DE-ESTADO.md](02-regras/protocolo/NOTA-DE-ESTADO.md); [00-LEIA-PRIMEIRO.md](00-LEIA-PRIMEIRO.md) | M §1/A5, 5.12; D11 item 3 |
| 5.13 | HISTÓRICO | Falas de publicação são internalizadas em trechos e decisões limpas; originais permanecem privados. | [08-historia/decisoes/](08-historia/decisoes/); [08-historia/entrevistas/serie-009.md](08-historia/entrevistas/serie-009.md) | M §1/A5, 5.13; D11; P4 §I/M2 |
| 5.14 | DECIDIDO | Uso por pessoa real ainda não foi testado; é a primeira tarefa da primeira Quarta. | [01-estado/](01-estado/); [06-exercicio-dos-alunos/](06-exercicio-dos-alunos/) | M §1/A5, 5.14; D11 item 3 |
| 5.15 | HISTÓRICO | Os ciclos são um caso documental único; não demonstram eficácia causal do protocolo. | [08-historia/RELATORIO-DOS-CICLOS.md](08-historia/RELATORIO-DOS-CICLOS.md) | M §1/A5, 5.15; P3 §4 |
| 5.16 | HISTÓRICO | Tese 38 é hipótese histórica; origem privada e alegações não recebem validação por este mapa. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.16; P4 §I/M2; S9 R14 |
| 5.17 | HISTÓRICO | Fontes antigas de fagocitose permanecem material de estudo, sem promoção de código. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [05-modulos/fagocitose/](05-modulos/fagocitose/) | M §1/A5, 5.17; P3 §4 |
| 5.18 | HISTÓRICO | Explicações didáticas antigas são fonte; a porta atual separa o que existe do que é visão. | [00-LEIA-PRIMEIRO.md](00-LEIA-PRIMEIRO.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.18; S9 R12/15; P3 §4 |
| 5.19 | HISTÓRICO | Credenciamento pode ser citado como primeiro resultado do uso objetivo; conteúdo interno não é divulgado. | [TRANSICAO.md](TRANSICAO.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.19; S9 R14; P4 §A/I |
| 5.20 | HISTÓRICO | Revisão arquitetural de abril é fonte de autocrítica, sem prova nova nesta construção. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.20; P3 §4 |
| 5.21 | HISTÓRICO | Escala antiga de 22 temas é proposta histórica; não reutilizar seus números como estado atual. | [MAPA.md](MAPA.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.21; P3 §4 |
| 5.22 | HISTÓRICO | Kit v3.1.0 também foi rejeitado; é distinto do kit v1 rejeitado depois. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [06-exercicio-dos-alunos/](06-exercicio-dos-alunos/) | M §1/A5, 5.22; S9 cabeçalho; P3 §4 |
| 5.23 | VISÃO | Modo educacional de cinco níveis é fonte antiga; sua adoção não está decidida. | [02-regras/rito/](02-regras/rito/); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.23; P3 §4 |
| 5.24 | HISTÓRICO | Podcast e estudo mestre são materiais históricos; normas citadas não foram reconferidas. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.24; P3 §4/7 |
| 5.25 | EM CONSTRUÇÃO | Contribuição e citação ganham textos da v4; documentos antigos ficam no índice. | [CONTRIBUA.md](CONTRIBUA.md); [CITATION.cff](../CITATION.cff); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.25; S9 R9/15; P4 §D |
| 5.26 | DECIDIDO | Plano v4 complementa o v3 e recebeu dois ok na rodada 5; isso não aprova automaticamente a construção. | [01-estado/FONTES.md](01-estado/FONTES.md); [01-estado/](01-estado/) | M §1/A5, 5.26; P3 §6; P4 §A–I; R5 |
| 5.27 | HISTÓRICO | Proposta e Documento Completo brutos ficam privados; somente fontes e hashes entram no índice. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.27; P3 §7; P4 §I/M2 |
| 5.28 | PRONTO | Tabela do guia sobre ausências é texto aprovado, lido com a nota de estado atual. | [02-regras/protocolo/COMO-SE-USA-O-USEHBN-r11.md](02-regras/protocolo/COMO-SE-USA-O-USEHBN-r11.md); [02-regras/protocolo/NOTA-DE-ESTADO.md](02-regras/protocolo/NOTA-DE-ESTADO.md) | M §1/A5, 5.28; D9; D11 item 3 |
| 5.29 | DECIDIDO | Histórico anterior fica privado e arquivado; a v4 publica cópias limpas e hashes, sem controlar forks antigos. | [TRANSICAO.md](TRANSICAO.md); [08-historia/](08-historia/); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [NOTICE](../NOTICE) | M §1/A5, 5.29; S9 R24; P4 §H/I/M2 |
| 5.30 | HISTÓRICO | Catálogo antigo de todas as versões é proposta privada; não é o mapa público da v4. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md); [MAPA.md](MAPA.md) | M §1/A5, 5.30; P3 §7; P4 §I/M2 |
| 5.31 | HISTÓRICO | Fontes antigas do site permanecem no acervo; presença no índice não autoriza publicar seus dados. | [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.31; P3 §7; P4 §I/M2 |
| 5.32 | HISTÓRICO | Entrada antiga do dossiê fica privada; a entrada pública da v4 é BOOT e LEIA-PRIMEIRO. | [BOOT.md](BOOT.md); [00-LEIA-PRIMEIRO.md](00-LEIA-PRIMEIRO.md); [90-ponte-legado/INDICE.md](90-ponte-legado/INDICE.md) | M §1/A5, 5.32; P3 §4; P4 §I/M2 |

## O que este mapa não verificou

Não executou o código legado, site, instalador ou guards; não visitou o serviço publicado nem consultou o GitHub; não fez teste com pessoa real; não aprovou módulos, visões ou princípios. O estado dos outros componentes precisa de conferência após o transporte. A revisão final de privacidade do pacote inteiro e a conferência do titular antes da assinatura continuam pendentes, conforme P4, §I/A09. O manifesto será gerado no transporte, conforme P4, §B.

A lista dos 144 IDs foi comparada automaticamente com M: sem omissões, acréscimos ou duplicações. PT e EN foram gerados da mesma tabela de construção, com a mesma ordem, estado, destino e referência por ID. A tradução é editorial; citações literais do titular devem ser consultadas nas séries e decisões limpas.

---
*AGPLv3 a partir da v4; o histórico mantém a licença de sua publicação.*
