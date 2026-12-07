HOT_VERSION: versao_4_0_0 | BOOT: versao_4_0_0/BOOT.md | CONFIRMACAO_DISCO: SIM

# Conferência local do ciclo 1 — 07/12/2026

Construção da OpenAI; estas verificações técnicas não são revisão de pares. Nenhum ato remoto foi executado nesta sessão.

## Retomada

Base local: `92fb335b19ec707f718d6ec67728eb7def8ce954`. Foram preservados os 15 arquivos alterados e os seis novos arquivos encontrados. A decisão 0016 e a série 14 já estavam no disco; não foram recriadas nem tratadas como autorização de publicação.

## Construção

`zola --root versao_4_0_0/site build --base-url https://usehbn.org --output-dir <diretório novo em _local>`: saída 0. A cópia gerada contém 113 arquivos HTML, incluindo 112 páginas no sitemap e a página de erro. Não substitui a publicação atual.

## Privacidade

`bash _local/ferramentas/privacidade.sh versao_4_0_0`: saída 0, nenhum termo privado encontrado. Os termos não foram exibidos. A busca é limitada aos padrões e listas mantidos pelo titular; não prova ausência universal de dados privados.

## Páginas e recursos locais

Pós-processamento local: saída 0, 113 arquivos HTML com a faixa de validação e o link de comentários; domínio `usehbn.org`; nenhuma nota antiga de exercício em revisão.

Foram conferidos 240 caminhos internos, correspondentes a 128 destinos distintos, e os alvos locais de 126 links ao código. Nenhum caminho, destino ou âncora local ausente. Isso não confere respostas remotas do site ou do GitHub.

Nas páginas geradas: zero atributos `style`, zero elementos `script`, zero formulários e zero endereços de e-mail. O texto para colar coincide com a fonte em português e inglês na home, no guia e no exercício. O conteúdo do exercício coincide entre fonte e site, descontados título, navegação e destinos dos links. Uma primeira comparação byte a byte detectou essas diferenças editoriais esperadas; o critério normalizado passou.

## Integração

`bash versao_4_0_0/guards/hbn-guards-runner.sh`: saída 1. Mensagem: `BLOQUEADO: arquivo obrigatório ausente: versao_4_0_0/guards/identidade-publica.json.sig`.

Essa execução lê o índice existente, não é aprovação das edições ainda fora dele. O erro ocorre antes das demais verificações; não se afirma que ele seja o único impedimento. A autorização assinada das áreas protegidas, o manifesto e os pareceres ainda precisam do rito aplicável. Não houve alteração dos guards, uso de chave privada, commit, envio ou publicação.

## Continuidade

Solicitar a decisão do titular no chat com a pendência da assinatura explícita. Preparação e autorização pelo chat não substituem assinatura exigida. O teste real em chat gratuito, as revisões de outras famílias e a verificação no ar permanecem pendentes.

Confiança alta nos resultados locais reproduzidos. Estado remoto, execução por uma pessoa real, pareceres independentes e liberação de publicação não verificados.
