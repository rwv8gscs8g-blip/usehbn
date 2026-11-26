# Estado da Árvore Estável

**EM CONSTRUÇÃO.** Há um workspace Rust com `usehbn-nucleo` e `usehbn`. O nome `estavel/` é o destino definido por J2; não certifica estabilidade. Fontes: [J2, R17 e decisões](docs/FONTES.md).

A leitura J1.1 de que a Árvore Estável é a árvore em Rust foi confirmada pelo titular na série 10 (decisão 0012, item 8). A série 2, resposta 8, previa a fábrica em desenvolvimento.

A promoção exige, em conjunto:

1. Testes passando, com negativos das regras e segurança.
2. Revisão de duas famílias diferentes da construtora e entre si.
3. **Aprovado do titular** sobre o conteúdo revisado.

A evidência local está em [VERIFICACAO](docs/VERIFICACAO.md). A colaboração nesta construção é da família OpenAI; não constitui revisão de duas famílias. Não houve aprovado do titular desta implementação nem publicação. J2 J1.5 mantém os comandos do núcleo em construção enquanto esses requisitos faltarem.

**Distribuição decidida para o lançamento v4.0.0:** binários Mac Apple Silicon e Linux ARM mais `usehbn-v4.0.0.zip`. O titular monta os dois binários localmente nos sistemas de destino, confere os hashes e os cobre por uma única `SHA256SUMS` assinada; o `.zip` recebe também assinatura própria. Windows e Linux x86_64 ficam para a primeira Quarta e, no lançamento, usam o `.zip` manualmente. O procedimento está no [README](README.md). Não há prova de montagem Linux ARM nesta oficina; a montagem e as assinaturas dependem do transporte pelo titular.

**PRONTO como regra:** os quatro textos aprovados na decisão 0009, no alcance declarado. **DECIDIDO:** workspace e comandos do J2. **EM CONSTRUÇÃO:** este código. **VISÃO:** ferramenta hbn com garantias A–G. **HISTÓRICO:** base anterior preservada. Fontes: [FONTES](docs/FONTES.md).

O núcleo só organiza e mostra rastreabilidade. A validação técnica é feita pelas revisoras de pares. Nenhuma conferência local libera ato sem volta ou satisfaz r17 §12.5. [English](ESTADO.en.md).
