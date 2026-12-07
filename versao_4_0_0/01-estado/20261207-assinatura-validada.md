HOT_VERSION: versao_4_0_0 | BOOT: versao_4_0_0/BOOT.md | CONFIRMACAO_DISCO: SIM

# Assinatura da identidade validada — 07/12/2026

## Resultado

O titular informou “assinei.”. A conferência no disco, sem executar o modo de assinatura, retornou 0. A verificação direta por `ssh-keygen -Y verify`, principal `titular` e namespace `usehbn-exuvia`, também retornou 0. São duas execuções locais da mesma ferramenta, não revisão de pares.

A chave pública é byte a byte igual à registrada na base e corresponde à impressão fixada no verificador. A IA não leu nem utilizou chave privada.

- Documento: `guards/identidade-publica.json`.
- SHA256 do documento: `2d9316006bf70123114d849cb6ae830b6ecccdaba5c62b5616c254c3a1524585`.
- SHA256 da assinatura: `c19b9d0858bb10929007eb9c90c8ee50d304648fb589715fe34784df51a16c92`.

Isso autentica a declaração de identidade pública. Não assina os textos, os templates, o manifesto ou a adoção de uma nova regra. A aprovação condicionada da publicação continua registrada na decisão 0017.

## Integração

O runner normal, repetido após a assinatura, retornou 1: exige `identidade-publica.json.sig` na árvore antiga selecionada como confiança. A assinatura atual não altera o HEAD anterior. A implementação não oferece inscrição posterior de identidade. O fluxo de integração executa o código dessa base antiga; executar apenas uma versão nova no candidato não comprova aprovação pela base.

A conferência direta dos quatro registros anteriores confirmou que seus autores e responsáveis coincidem com a identidade pública agora assinada, sem imprimir valores privados.

Também foram confirmados: manifesto ausente, autorização nova das mudanças protegidas ausente, autorização fundadora com dois marcadores e sem assinatura; `VALIDACAO.md` não pertence à lista de raiz do guard, embora esteja no escopo autorizado pelo titular.

## Privacidade completa

Uma exportação limpa de 475 arquivos candidatos, sem pastas ignoradas, foi examinada pelo guard de privacidade. A conferência retornou 1 por conta pública fora da exceção de caminho em `README.md`.

Um diagnóstico separado identificou 23 arquivos recusados. Ele removeu entradas somente de um mapa em memória para enumerar os erros; não alterou a exportação e não é resultado de aprovação. Os termos privados e o terminal recebido não foram copiados para os artefatos públicos. As ocorrências precisam de classificação antes de qualquer correção: identificador real deve ser retirado; exemplo sintético ou conta pública necessária requer solução estrita e revisada. Não há autorização para exceções genéricas.

A busca simples anterior nas listas locais continua sendo evidência desse teste específico; não equivale à aprovação do guard completo.

## Continuidade

[Proposta concreta de regularização](20261207-proposta-regularizacao-inscricao.md), ainda sem implementação ou adoção. Consultas a outras famílias dependem de autorização própria no chat. Nenhum serviço externo foi chamado, nenhum guard foi alterado, nenhum commit ou envio foi feito nesta sessão.

Confiança alta na autenticidade da declaração. Integração, privacidade completa, revisão por outras famílias e publicação continuam sem liberação.

## Atualização: classificação dos 23 impedimentos

A classificação factual local identificou 20 arquivos com referências à conta pública já configurada do projeto e três com exemplos genéricos ou sintéticos de caminho. Os gatilhos foram conferidos sem imprimir valores; nenhum identificador real foi encontrado como causa desses 23 bloqueios. Isso não é declaração universal de ausência de dados privados, aprovação do guard ou autorização para alterar a política. Não houve edição dos arquivos para fazê-los passar.
