# Guards da v4

**EM CONSTRUÇÃO:** implementação entregue para transporte, revisão por duas
famílias diferentes da construtora e assinatura do titular. Testes internos não
substituem esse rito. Fonte da regra: plano v3, §3; plano v4, §§B, C, D, G e I.
As fontes anteriores permanecem privadas; seus hashes estão no
[índice de proveniência](../90-ponte-legado/INDICE.md). Os estados de lançamento
estão em [01-estado](../01-estado/README.md).

## Uso

Requer Bash, Python 3.9 ou superior, Git e OpenSSH com `ssh-keygen -Y verify`.
Sem dependências Python externas e sem rede.

Na raiz do repositório, o `pre-commit` executa:

```sh
bash versao_4_0_0/guards/hbn-guards-runner.sh
```

O `commit-msg` executa o mesmo verificador sobre o índice e a mensagem futura:

```sh
bash versao_4_0_0/guards/hbn-guards-runner.sh --commit-msg "$1"
```

Não há trailers novos obrigatórios. Mensagem inexistente, vazia, link simbólico,
com byte nulo ou termo barrado é recusada. Os demais guards são repetidos.
Antes de cada envio, o hook local `pre-push` deve executar:

```sh
bash versao_4_0_0/guards/hbn-guards-runner.sh --pre-push
```

O Git fornece as refs do envio pela entrada padrão. Esse modo confere os
metadados dos objetos já criados em todos os registros alcançáveis e nas
etiquetas anotadas. Também pode ser executado manualmente, sem entrada padrão:
nesse caso confere `HEAD` e as etiquetas locais. O hook deve ser instalado no
repositório novo antes do primeiro envio; o CI é a segunda conferência. Com
entrada do Git, só aceita refs cuja ponta é o `HEAD` selecionado, pois a
política assinada usada na conferência vem dessa árvore. O
conteúdo de `.git/hooks/pre-push` pode ser:

```sh
#!/usr/bin/env bash
set -euo pipefail
exec bash versao_4_0_0/guards/hbn-guards-runner.sh --pre-push
```

Marque esse arquivo como executável com `chmod +x .git/hooks/pre-push`.

No CI, a partir de um checkout confiável do `main`:

```sh
HBN_DIFF_BASE=<sha-do-main-confiavel> bash <confianca>/versao_4_0_0/guards/ci-entry.sh --repo <candidato> --trusted-root <confianca>
bash <confianca>/versao_4_0_0/guards/tests/run-guard-tests.sh
```

O candidato pode ser um banco Git sem checkout: só seus objetos são lidos.
`--trusted-root` deve apontar para o mesmo registro que `HBN_DIFF_BASE`.
A base deve ser ancestral do candidato. No pull request, esse controle é do
workflow confiável, não do código do PR. Um push posterior usa o `main` anterior
como base. O ambiente não fornece chave, lista de exceções ou opção de bypass.
O código local pode ser alterado por quem tem acesso à máquina; o CI confiável
é a segunda barreira prevista no plano v4, §C.

Sem `HBN_DIFF_BASE`, o CI aceita apenas um único registro raiz, com assinatura
da exúvia, chave cuja impressão está fixada no código e manifesto completo.
Não usar uma base vazia como modo de ignorar a história. A confiança inicial
depende também da conferência humana da impressão publicada no LinkedIn
(plano v4, §I).

## O que é conferido

1. **Escopo:** a versão é `versao_4_0_0`; a raiz admite apenas `.gitignore`,
   `.hbn/active-version`, os arquivos `AGENTS.md`, `README.md`, `README.en.md`,
   `LICENSE`, `NOTICE`, `CITATION.cff`, `CODEOWNERS`, `.hbn/operators/` e
   `.github/workflows/` e `.github/ISSUE_TEMPLATE/`. Links simbólicos, submódulos e caminhos inseguros são
   recusados. Nova exúvia precisa de contrato próprio; este guard não permite
   trocar o ponteiro para uma versão arbitrária.
2. **Assinatura:** mudar `guards/`, `02-regras/`, `06-arvores/estavel/`,
   `site/templates/`, `site/config.toml`, `AGENTS.md`,
   `.hbn/active-version`, `.github/`, `CODEOWNERS` ou as cópias da chave em
   `.hbn/operators/` exige autorização nova do titular. A verificação usa
   `ssh-keygen -Y verify -I titular -n usehbn-exuvia`, com a chave e o
   `allowed_signers` confiáveis. A árvore estável inclui o workspace Rust,
   `Cargo.lock`, a chave embutida e a tabela de famílias. A cópia interna da
   chave é protegida também.
3. **Manifesto:** todas as entradas Git regulares, inclusive a raiz, devem ter
   sha256 correto e aparecer uma única vez, em ordem de caminhos. Exceções
   exatas: `versao_4_0_0/MANIFESTO-SHA256.txt`,
   `versao_4_0_0/EXUVIA-AUTORIZADA.md` e sua assinatura `.md.sig`.
4. **Privacidade:** todos os bytes públicos são examinados, incluindo os não
   alterados e strings de arquivos binários. A busca cobre caminhos pessoais,
   e-mails, formatos conhecidos de token/chave privada, credenciais atribuídas,
   identificadores estruturados de sessão e nomes identificáveis de conta ou
   máquina. Autor, responsável, mensagem de cada registro Git e metadados das
   etiquetas anotadas recebem os mesmos padrões, impressões e lista local.
   Uma lista de impressões cobre identificadores privados sem publicar os
   termos em texto legível. Detecção por padrões não prova ausência de todo
   segredo possível.
   A conferência do titular antes da assinatura continua necessária (plano v4,
   §I, A09).

As exceções estão em [privacidade-excecoes.txt](privacidade-excecoes.txt),
protegido pela mesma assinatura. São por caminho exato: chave pública sem
comentário, conta pública onde indispensável e três arquivos de hash fixado.
Neles, `sha256` suspende **só os padrões genéricos**: impressões e termos da
lista local continuam valendo. `LICENSE` passa sem exceção. Não existe exclusão
de uma pasta inteira. A política do candidato não
se aplica à própria mudança: a nova política só vira confiança no registro
seguinte, depois da integração autorizada. Essa restrição vale para as
**exceções**; na busca de identificadores, o guard usa a união das impressões
da base confiável, dos pais e do registro candidato. Assim, uma impressão nova
já barra conteúdo e metadados no próprio registro que a acrescenta.

O ensaio de montagem da árvore completa encontrou três falsos positivos de
padrões genéricos e uma cópia necessária da chave pública. As entradas são
estas (caminhos relativos à raiz pública):

| Caminho | Tipo | Motivo |
|---|---|---|
| `versao_4_0_0/06-arvores/estavel/usehbn-nucleo/src/reviews.rs` | `sha256` | Padrões genéricos de caminho usados pela varredura do núcleo produzem falso positivo; só os bytes conferidos da referência suspendem esses padrões. |
| `versao_4_0_0/06-arvores/estavel/usehbn/assets/titular.pub` | `public-key` | O instalador precisa da cópia da chave pública; o guard exige os bytes exatos da chave fixada, sem comentário. |
| `versao_4_0_0/06-arvores/estavel/scripts/construir.py` | `sha256` | Padrões genéricos de caminho usados pela construção do binário produzem falso positivo; só os bytes conferidos da referência suspendem esses padrões. |
| `versao_4_0_0/04-radar/fichas/typer.md` | `sha256` | O decorador de comando do Typer parece um e-mail; só os bytes conferidos da ficha suspendem esse padrão. |

Os três hashes estão na política. Qualquer byte diferente perde a exceção
`sha256`; a chave fora do caminho acima também perde a exceção `public-key`.

## Identidade pública dos registros

A decisão 0012, adendo da pergunta 12, autoriza uma identidade exata para os
campos Git `author`, `committer` e `tagger` (responsável pela etiqueta). A
declaração fica em [identidade-publica.json](identidade-publica.json), com
`nome` e `email` exatos, e recebe assinatura SSHSIG do titular no namespace
`usehbn-exuvia` em `identidade-publica.json.sig`. Os dois arquivos são
protegidos: mudança posterior exige autorização nova. O verificador recusa
marcador não preenchido, assinatura ausente/inválida e qualquer identidade
divergente nos objetos Git. Só os dois valores da própria declaração assinada
são excetuados da varredura desse arquivo. Mensagens e todos os outros
arquivos continuam sujeitos aos padrões, impressões e lista local.

Antes do primeiro registro, o transporte substitui os dois marcadores
`IDENTIDADE-PUBLICA-A-PREENCHER` pela identidade decidida pelo titular e
assina o arquivo. Então configure **neste repositório**:

```sh
git config --local user.name '<nome público exato>'
git config --local user.email '<e-mail público exato>'
git config --local --get user.name
git config --local --get user.email
```

Depois de criar o primeiro registro, **antes do primeiro envio**, confira os
metadados gravados com `git cat-file -p HEAD` e execute `--pre-push`. Uma
variável `GIT_AUTHOR_*` ou `GIT_COMMITTER_*` pode sobrepor a configuração
durante o registro; por isso o pre-push lê os objetos Git reais.
O fluxo de mesclagem pela interface do GitHub exige ensaio antes de ser
habilitado: o serviço pode criar um registro com `committer` diferente. Nesse
caso, o Shield do push detectaria a divergência **depois** de o metadado já
estar no repositório público. Este guard não comprova esse fluxo remoto.

**Decisão 0012, itens 5–6:** o titular mantém no repositório as impressões
SHA-256 assinadas e guarda uma lista legível só na sua máquina, fora do
repositório. A cobertura inclui **todas as máquinas, todas as máquinas virtuais,
o usuário local e a conta pessoal**. Nenhum nome é registrado aqui. A lista
local serve também à busca de termos que a lista de impressões não cobre.

`privacidade-impressoes.txt` já contém as impressões geradas na máquina do
titular, com cobertura conferida contra a lista legível local. Nenhum termo
legível entra neste repositório. Para conferir ou regenerar a lista,
normalize **o termo inteiro** em NFKD, retire acentos, use minúsculas e divida
em pedaços `[a-z0-9]+`. O termo deve ter **de um a três pedaços**. Gere só as
duas formas do termo completo: pedaços concatenados e pedaços unidos com `-`
(uma impressão se as formas coincidirem). **Não publique impressões de janelas
parciais**: o verificador usa janelas de um a três pedaços apenas ao examinar
os arquivos. Cada impressão é o sha256 minúsculo de `usehbn-priv-v1:` seguido
da forma inteira. Termos com mais de três pedaços não ficam cobertos no CI.
As impressões são SHA-256 **sem segredo**: quem conhece ou adivinha um termo
pode calcular a impressão e confirmar o palpite. Esse limite foi aceito pelo
titular na série 10, pergunta 5. O titular decide termo a termo quais
impressões publicar; termos mais sensíveis podem ficar só na lista local, sem
cobertura no CI.

Na máquina do titular, mantenha **dois arquivos privados fora do repositório**:
`termos-com-impressao.txt`, só com termos de um a três pedaços, e
`termos-so-locais.txt`, com termos que não devem receber impressão pública,
inclusive os de quatro pedaços ou mais. A segunda lista só é examinada na
máquina do titular; o CI não a recebe. O gerador de referência usa a mesma `fingerprint_window` do
verificador, lê os termos **somente da entrada padrão** e escreve **somente as
impressões** na saída padrão:

```sh
python3 -B versao_4_0_0/guards/gerar-impressoes.py < /caminho/privado/termos-com-impressao.txt > versao_4_0_0/guards/privacidade-impressoes.txt
HBN_PRIVACIDADE_LOCAL=/caminho/privado/termos-com-impressao.txt HBN_PRIVACIDADE_SO_LOCAL=/caminho/privado/termos-so-locais.txt python3 -B versao_4_0_0/guards/verify.py --privacy-coverage --repo .
```

O modo `--privacy-coverage` **é exigido antes da assinatura**: bloqueia se
faltar na lista publicada qualquer impressão inteira dos termos curtos do
primeiro arquivo ou se ele não estiver definido. Termos com mais de três
pedaços geram aviso e continuam na busca local; não os retire para obter
cobertura verde. A segunda lista não precisa de impressão publicada.
Depois de preparar **o índice candidato exato**, exporte essa árvore com
`git archive "$(git write-tree)" | tar -x -C "$diretorio_temporario"`.
Execute `--privacy-only` nessa exportação limpa, com o arquivo de impressões
já preenchido. `git archive HEAD` antes do commit examina o registro anterior.
Isso evita que
`target/`, `site/public/` e outros arquivos ignorados na máquina do titular
entrem na varredura. Confira também o `.zip` antes da assinatura. Só linhas
de 64 dígitos hexadecimais são aceitas na lista publicada; lista ausente,
vazia ou inválida bloqueia. O arquivo de impressões é protegido pela assinatura
e vem da base confiável; o candidato não escolhe outra lista.

`HBN_PRIVACIDADE_LOCAL` aponta para o primeiro arquivo UTF-8 e
`HBN_PRIVACIDADE_SO_LOCAL` para o segundo (opcional), ambos com um termo por
linha e fora do repositório. O guard compara o texto em NFKD,
sem acentos e em minúsculas, e também a sequência de pedaços `[a-z0-9]+`
concatenada. Assim cobre variantes com `_`, espaço, hífen e acento. Se a variável estiver definida e o arquivo
faltar, estiver vazio, contiver linha inválida ou ficar dentro do repositório,
a verificação bloqueia. A lista local não entra no pacote publicado. Restam
limites: o CI não detecta nome colado a outras letras ou dígitos, nome dividido
em mais de três pedaços, homóglifos nem letras que NFKD não converte para
ASCII. A busca local depende da lista mantida pelo titular e também não
interpreta homóglifos. A comparação dos pedaços concatenados pode também
bloquear a mais: um termo curto como `ana` casa entre palavras em `para nada`.

## Formato do manifesto e da autorização

O transporte gera o manifesto por último. Não há manifesto de lançamento nesta
entrega. Cada linha usa sha256 minúsculo, dois espaços e caminho da raiz do
repositório, por exemplo `versao_4_0_0/README.md`; não usa caminho da oficina.

`EXUVIA-AUTORIZADA.md` tem exatamente um bloco JSON:

```json
{
  "schema": "usehbn-exuvia-v1",
  "frase_titular": "O protocolo nasce para o público na V4. Começamos daqui.",
  "manifesto_sha256": "__HASH_MANIFESTO_TRANSPORTE__"
}
```

A frase é trecho literal da série 9, resposta 15. O marcador do hash deve ser
substituído pelos 64 caracteres reais antes da assinatura. O bloco de conteúdo
`__IMPRESSOES_CONTEUDO_TRANSPORTE__` do documento fundador também precisa ser
preenchido por máquina. Qualquer marcador de transporte residual bloqueia o
primeiro registro. A prosa e a lista humana de impressões podem ficar fora do
bloco JSON e são assinadas junto. A autorização
fundadora e sua assinatura ficam imutáveis depois do primeiro registro.

Autorização futura: arquivo novo
`01-estado/autorizacoes/AAAAMMDD-HHMMSS-assunto.md` e assinatura `.md.sig`.
Exemplo de estrutura, cujos placeholders não passam no guard:

```json
{
  "schema": "usehbn-autorizacao-v1",
  "base_commit": "SHA_COMPLETO_DO_PAI",
  "changes": [
    {
      "path": "versao_4_0_0/02-regras/arquivo.md",
      "status": "M",
      "mode": "100644",
      "sha256": "SHA256_EXATO_DO_ARQUIVO"
    }
  ]
}
```

`changes` é a lista exata e ordenada de **todos** os arquivos protegidos que
mudam. `A` cria, `M` altera, `D` remove. Para remoção, usa os bytes e modo
anteriores; para criação/alteração, os novos. Renomear equivale a remover e
criar. O modo Git é `100644` ou `100755`. Não são aceitos campo extra,
cobertura parcial, assinatura órfã, chave diferente ou namespace de pacote.

O caminho da autorização não pode ter aparecido na história anterior; o
`base_commit` deve ser o pai exato. Depois de usado, o arquivo não pode ser
alterado nem removido. Cada registro novo é conferido: uma violação transitória
continua bloqueada mesmo quando outro registro a desfaz. Merges que introduzem
uma árvore diferente das árvores dos pais são recusados; a proposta deve
reapresentar a mudança em registro com autorização própria. Merges sintéticos
sem árvore nova não reutilizam autorização: os registros dos pais são
conferidos separadamente. Essa restrição é uma escolha conservadora desta
implementação, sujeita à revisão externa.

Namespaces definidos pelo plano v4, §B: `usehbn-exuvia` para autorizações,
`usehbn-pacote` para o zip e `usehbn-binarios` para a lista de hashes dos
binários. Estes guards verificam o primeiro; a publicação e o instalador
tratam os demais. A IA não assina pelo titular.

## Verificação antes da assinatura

Na árvore final montada, ainda sem manifesto ou assinatura da exúvia, mas com
a identidade pública já preenchida e assinada:

```sh
bash versao_4_0_0/guards/hbn-guards-runner.sh --privacy-only --repo .
```

Esse modo lê inclusive arquivos não rastreados, não é autorização e não
valida o lançamento. Exclui somente `.git` na raiz; execute fora de uma bateria
que esteja criando chaves sintéticas temporárias. A orquestradora mostra o resultado ao titular, que confere
antes de assinar (plano v4, §I). No fluxo obrigatório, os arquivos públicos são
os blobs Git e a política vem da base confiável.

## Testes e limites

A suíte cria repositórios e chaves **sintéticos** em `guards/.test-tmp/` e
limpa ao terminar. Troca a impressão da chave fixada apenas numa cópia
descartável do código, nunca na implementação entregue. A verificação SSHSIG
usa um diretório temporário do sistema, fora de `guards/` e do checkout
candidato, e o remove. Não usa chave do titular, rede nem conta GitHub.

São testes internos da OpenAI: não valem como aprovação de duas famílias.
Não verificam proteção efetiva do `main`, ruleset, execução real do GitHub,
assinatura humana, montagem do instalador ou site. O manifesto publicado e
as assinaturas só serão conferidos depois do transporte.

Fonte histórica de desenho: runner, `ci-entry.sh`, guard de escrita quente,
suíte e baterias da v3. As cópias de referência em `origem-v3/` são
**HISTÓRICAS**, limpas, não executadas pelos guards v4 e sem vigência normativa.

---
useHBN v4 · AGPLv3 · [Licença](../LICENSE).
