HOT_VERSION: versao_4_0_0 | BOOT: versao_4_0_0/BOOT.md | CONFIRMACAO_DISCO: SIM

# Escolhas no chat e assinatura — 07/12/2026

Construção e verificações técnicas da OpenAI; não são revisão de pares. Fontes: [série 15](../08-historia/entrevistas/serie-015.md) e [decisão 0017](../08-historia/decisoes/0017-escolhas-no-chat-e-publicacao-condicionada.md).

## Conteúdo

O texto executado pelas IAs pede A–E clicáveis nos controles nativos quando houver suporte, ou uma opção por linha; aceita letras ou texto digitado. E continua livre, inclusive no campo “Outro” identificado. Destaque automático não é resposta enviada; links não simulam botões. As cinco cópias por idioma foram sincronizadas, com atualização das explicações humana e técnica. Não se afirma que todos os aplicativos oferecem botões ou seguirão o texto.

## Construção

`zola --root versao_4_0_0/site build --base-url https://usehbn.org --output-dir <pasta nova em _local>`: saída 0. Após pós-processamento local: 113 arquivos HTML, 112 páginas no sitemap, 113 faixas de validação e nenhuma nota antiga do exercício. Domínio da cópia: `usehbn.org`.

## Páginas e recursos locais

Conferência local: saída 0; 240 caminhos internos, 128 destinos distintos e alvos locais de 127 links ao código, sem arquivo ou âncora ausente. Os textos para colar coincidem com suas fontes na home, no guia e no exercício em ambos os idiomas. O exercício coincide com a fonte, descontados título, navegação e destinos dos links. Nas páginas: zero e-mails, atributos style, elementos script e formulários.

## Privacidade

Busca local na versão: saída 0, nenhum termo privado encontrado, sem exibir termos. A varredura é limitada às listas e padrões existentes.

## Assinatura

A identidade pública recebeu o nome e endereço público de autoria fornecidos pelo titular. A chave pública correspondente foi conferida contra a referência fixada; a IA não abriu nem utilizou chave privada.

O único comando preparado para execução pelo titular confere o hash fixado do documento e só então permite assinar. A preparação sem assinatura passou nas conferências públicas e retornou 2, indicando assinatura ausente. Não executou a assinatura. O modo de assinatura ainda não foi demonstrado.

## Integração

Guard normal: saída 1, `BLOQUEADO: arquivo obrigatório ausente: versao_4_0_0/guards/identidade-publica.json.sig`.

A leitura direta do HEAD confirmou quatro registros anteriores, identidade com marcador e assinatura ausente nessa base. O verificador escolhe a árvore do HEAD em `guards/verify.py:581` e exige sua identidade assinada em `:497` antes de analisar a mudança. Uma assinatura válida do documento atual comprova essa declaração; não resolve sozinha a inscrição ausente na base anterior. Não foi encontrado fluxo implementado para essa inscrição posterior. Nenhum guard foi alterado ou contornado.

## Continuidade

Publicação aprovada, condicionada à liberação exigida; não repetir a mesma pergunta. O titular autorizou copiar e colar um único comando de assinatura, mantendo escolhas e aprovações no chat. Após o titular assinar, conferir autenticidade com a chave pública e tratar os demais impedimentos antes de publicar.

Confiança alta nos resultados locais. Sem publicação, consulta remota, teste humano do protocolo, pareceres de outras famílias ou assinatura demonstrada.
