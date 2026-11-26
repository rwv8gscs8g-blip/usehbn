# Ponte com o legado

**HISTÓRICO.** Este é um índice de integridade, não uma cópia dos arquivos nem uma lista de regras da v4. O repositório anterior fica **privado e arquivado**. O que permanece verificável em público são os trechos internalizados nesta v4 — como o aviso de licença em `NOTICE`, as [decisões e séries limpas](../08-historia/README.md) — e as impressões digitais neste índice. Um hash não dá acesso ao original privado nem prova autoria, aprovação ou funcionamento. Fonte: plano v4, §I, M2; série 9, resposta 24.

O inventário completo deste recorte está em [ARQUIVOS.tsv](ARQUIVOS.tsv). Cada linha contém área, identificador opaco do caminho, caminho relativo ao repositório histórico privado quando publicável, SHA-256 dos bytes originais, tamanho, procedência e limite. Os caminhos são texto de proveniência, não links quebrados para pastas ausentes no repositório novo.

| Área | Arquivos indexados | Caminho retido por privacidade |
|---|---:|---:|
| `versao_0_3_x` | 1026 | 25 |
| `versao_2_0_0` | 133 | 0 |
| `versao_3_0_0` | 175 | 0 |
| `dossie` | 959 | 571 |

Total: **2293 arquivos**. O SHA-256 de `ARQUIVOS.tsv` nesta construção é `28359fbe6000e87a2c1367ab80e13c4686f117b5ae0686366b8ffddecbf8a40a`. Este hash identifica o índice; não substitui o manifesto final do pacote.

As fontes abreviadas são: plano v3 = `versao_3_0_0/docs/exuvia-v4/hbn/revisoes/exuvia-v4-plano/PLANO-EXUVIA-V4-v3.md`; plano v4 = o arquivo `PLANO-EXUVIA-V4-v4.md` no mesmo diretório; mapa completo = `versao_3_0_0/docs/exuvia-v4/hbn/entregas/exuvia-v4/MAPA-V4-COMPLETA.md`. A [série 9 limpa](../08-historia/entrevistas/serie-009.md) está internalizada.

## Como o recorte foi feito

- **Versões antigas:** todos os blobs de `versao_0_3_x/`, `versao_2_0_0/` e `versao_3_0_0/` na referência local `origin/main`, registro `fcd149d7af8b61432577ce3adfe2b50bd4504504`. Os hashes foram calculados sobre os bytes dos objetos Git dessa referência, não sobre a cópia de trabalho modificada. Fonte verificável: `git ls-tree -rz --full-tree <registro>` e `git cat-file --batch`.
- **Dossiê autorizado:** arquivos existentes em `versao_3_0_0/docs/exuvia-v4/` no momento desta construção. Os hashes foram calculados sobre seus bytes no disco. Não se afirma que esses arquivos estejam no repositório remoto. Fontes: plano v3, §§4 e 7; mapa completo, §§1 e 4.
- A oficina desta exúvia está fora do índice para evitar que a entrega indexe a si mesma enquanto muda. 19 arquivos de cópias de trabalho da outra frente foram excluídos. O ramo de reestruturação e os arquivos sem registro dessa frente não foram incorporados. Fonte: plano v3, §7.
- Arquivos brutos, pareceres, JSON, livros e outros registros aparecem **apenas como metadados e hash**. Nenhum desses conteúdos foi copiado por este índice. Os pareceres de revisões do plano anteriores à rodada 5 não foram usados para elaborar o texto; somente seus hashes integram o inventário de bytes do acervo.
- Nomes que identificam conta, máquina, pessoa ou estrutura interna de projeto consumidor são retidos. O campo de caminho fica vazio; não foi inventado um endereço substituto. O identificador opaco é o SHA-256 do caminho relativo original e permite ao titular relacionar a linha com o acervo privado. Essa retenção é uma limitação deliberada à publicação de caminhos exatos. Fontes: mapa completo, §4; plano v3, §4; plano v4, §I, A09.
- Os hashes não são autorização para publicar os originais. O acervo é fonte histórica, não material a executar.

## Cobertura por área

A v0.3 inclui documentação, método, módulos, princípios, código, testes, ferramentas, decisões e registros que constam da referência indicada. A v2 inclui seu esqueleto, a transição e guards históricos. A v3 inclui seu BOOT, núcleo, guards, esquemas e registros da mesma referência. O dossiê inclui decisões, séries, inventários, textos aprovados, versões de trabalho, fontes recuperadas e provas do processo, com as exclusões explicitadas acima. A classificação de maturidade de cada área está no [MAPA](../MAPA.md); presença no índice não significa que o código funcione ou que uma proposta tenha sido aprovada.

## Limites de verificação

Não foi consultado o GitHub para atualizar `origin/main`, verificar visibilidade, arquivamento, existência de forks ou disponibilidade do acervo. O nome futuro `usehbn-historico` e o estado privado/arquivado são decisões do plano, não atos públicos realizados por esta construção. Não foram executados programas do legado. Não foram abertas chaves privadas. Não foi gerado `MANIFESTO-SHA256.txt`; isso cabe ao transporte.

---
*AGPLv3 a partir da v4; o histórico mantém a licença de sua publicação.*
