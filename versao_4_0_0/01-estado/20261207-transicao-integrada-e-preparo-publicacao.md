HOT_VERSION: versao_4_0_0 | BOOT: versao_4_0_0/BOOT.md | CONFIRMACAO_DISCO: SIM

# Transição integrada e preparo da publicação de validação

Fonte humana: [decisão 0021](../08-historia/decisoes/0021-assinatura-transicao-e-continuar-publicacao.md). O titular informou a assinatura e mandou conferir e continuar.

## Assinaturas e adoção exatas

A validação independente da coordenação e uma segunda auditoria aceitaram o ato, a autorização padrão, identidade, manifesto, dois pareceres e metadados reais. Candidato `26ad2b82fe2a64c38e2185a5a7b91c74ab582e19`, pai `92fb335b19ec707f718d6ec67728eb7def8ce954`, pacote `bd3cda123e53ce04dc7eb06c3090621326f7cec8a9e981c567b277f976fd16bb`. Manifesto SHA256 `881cb300a319edcf8cb40348d17870cd9efd971ad62b663701eb171f1878bb70`. Ato SHA256 `facb36a9572c1d78fb144fe61ece8b95969213bddec27fce9bbcd398f09e511e`.

Somente os três arquivos ausentes do checkpoint foram materializados, com criação exclusiva. O índice foi preparado separadamente, protegido por lock e substituído após avanço por comparação exata da BASE; os 12 caminhos foram conferidos antes/depois. Os 484 demais arquivos capturados foram preservados. Não houve reset, exclusão de trabalho, reescrita ou envio forçado.

O verificador normal depois da adoção retornou 0, conferindo metadados dos 5 commits e etiquetas com ambas listas locais. O envio normal para main foi aceito, e uma leitura remota confirmou `26ad2b82fe2a64c38e2185a5a7b91c74ab582e19`. O site ainda aponta ao commit estático anterior; não foi apresentada publicação nova.

## Estado remoto conferido sem alterações

O main está sem proteção de branch e não há rulesets. Não foram mudados. GitHub Actions está habilitado em geral, mas os workflows HBN Shield, Publicar Pages e Release já constam disabled_manually; nenhum foi ativado. Portanto não houve execução remota do Shield para este envio e não há verde remoto a afirmar. A rejeição da lógica antiga continua expressamente reconhecida no ato e nas evidências, sem fabricar sucesso.

Pages usa modo legacy com ramo site, raiz/, domínio usehbn.org e HTTPS. A rotina dinâmica pages-build-deployment está ativa. Esses ajustes não foram alterados. A publicação seguirá o ramo site pedido pelo titular, após integrar o conteúdo no main.

## Conteúdo e barreira de assinatura restantes

A aprovação de publicação já existe. O ato da transição cobre somente seus nove arquivos revisados e os três derivados; não cobre os sete arquivos protegidos do conteúdo: Entreviste-me humano PT/EN, texto para colar PT/EN, r17 e duas parciais da home. A regra de autorização nova por caminhos e hashes exatos permanece: guards/README.md, “Formato do manifesto e da autorização”. Será preparada somente uma assinatura padrão nova, usehbn-exuvia, com base exata no candidato já integrado. Não se pedirá outra escolha genérica de publicação, nem serão acrescentadas revisões de conteúdo antes do ciclo previsto pelo titular.

## Prévia local atual

Construção nova e pós-processamento único passaram. 113 HTML, 112 páginas no sitemap, 113 faixas; 240 caminhos internos, 128 destinos distintos e 127 links ao código conferidos. Zero style inline, scripts, formulários, e-mails, nota antiga do exercício ou erros de links/âncoras. Cópias do texto PT/EN e exercício coincidem com as fontes. CNAME usehbn.org; faixa de validação e issues preservados. Buscas nas listas privadas passaram tanto nas fontes quanto no site; termos não exibidos.

Logs da prévia ficam sob _local/publicacao-previa-20261207-01. Esses resultados são locais; a conferência no ar ocorrerá depois do envio e do Pages. A exportação final e a autorização dos sete caminhos serão congeladas antes do comando humano; nenhum modo de assinatura privada é executado pela IA.

## Autorização específica e exportação limpa conferidas

O primeiro congelamento de publicação reuniu 47 arquivos pendentes, exatamente 7 protegidos, com índice principal intacto na base 26ad2b82. Snapshot `3cfae66a37cbbf79fc5667474c6a3d570f58cbec1bb137b56941c3d2853cda88`; autorização padrão SHA256 `8cd5bbf331d038ac543c090882ba6c767f4cbfe66145c6a4490001687c4d952a`. Assinatura nova e manifesto final ainda ausentes deliberadamente; o manifesto será derivado com a assinatura real antes do commit.

A exportação limpa passou na cobertura e privacidade completa, com ambas as listas locais e temporários sob _local. As 154 entradas de construção do site são byte a byte idênticas às da prévia já conferida; nenhum arquivo de conteúdo, template, dado ou recurso do site mudou. As cópias do texto canônico PT/EN também permanecem nos hashes autorizados. A conclusão continua local, sem alegar site novo no ar.

Depois deste registro, o pacote será refechado para incluir esta evidência no livro, mantendo intactos os sete hashes protegidos. O comando humano assinará somente a autorização padrão desse pacote final. A aprovação de publicação continua válida. Adoção do conteúdo, envio do ramo site e conferência no ar serão realizados após validar essa assinatura.
