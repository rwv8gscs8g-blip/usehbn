HOT_VERSION: versao_4_0_0 | BOOT: versao_4_0_0/BOOT.md | CONFIRMACAO_DISCO: SIM

# Verificação excepcional da inscrição inicial

**CANDIDATO LOCAL — não adotado.** As decisões 0019 e 0020 autorizam preparar, testar e
revisar esta correção, incluindo a coautoria histórica exata. Não autoriza aplicá-la antes da assinatura humana dos
arquivos finais. O verificador normal continua sem fallback de inscrição.

## O que este programa faz

`verify_initial_transition.py` só lê objetos Git e documentos assinados. Não
assina, cria registros, muda referências, chama serviços ou publica. Verifica
somente um filho direto da base literal indicada em `BASE`; `HEAD` precisa
continuar nessa base antes e depois da conferência. Ao avançar o ramo, esse
pré-requisito deixa de ser verdadeiro. Não existe parâmetro para trocar a base
ou a chave de produção.

O programa carrega as primitivas de `verify.py` do objeto Git da base fixada,
em um módulo sem executar sua entrada principal. Não importa o verificador do
worktree nem executa código da candidata. A impressão fixada é conferida; os
arquivos de chave, operadores, ponteiro, regras de acesso, workflows e
autorização fundadora permanecem intactos pelo delta estrito.

As leituras Git bloqueiam protocolos e busca preguiçosa de objetos. A mesma
restrição é inserida após a sanitização de ambiente das primitivas da base;
um objeto ausente resulta em falha, não em acesso remoto.

O checkpoint pode conter apenas identidade assinada, política exata,
manifesto, uma autorização protegida nova e seu `.sig`, os dois programas da
transição, este documento, a suíte nova e seu encaixe no runner. As edições
no verificador normal são a inclusão literal de `VALIDACAO.md` em `ROOT_FILES`
e o tratamento restrito da coautoria histórica descrito abaixo. A função
`expected_normal_verifier` reconstrói os bytes por alterações literais da BASE;
qualquer diferença adicional é recusada.
Nenhum conteúdo do site ou outro trabalho pendente entra nesse checkpoint.
Remoções, mudanças de modo e outros caminhos são recusados.

## Política explícita deste ato

A lista anterior de exceções é preservada. O incremento contém somente 22
caminhos de referências à conta pública já configurada e três exceções de
hash para exemplos sintéticos ou genéricos. Acrescenta ainda uma única regra
`git-message-public-email`, com campos fechados `kind`, `commit`,
`message_sha256` e `email_sha256`. Ela fixa o commit BASE, o SHA256 integral
da mensagem de 147 bytes e o SHA256 do único endereço público de coautoria.
O endereço não é escrito em claro na política. Os hashes dos três arquivos vêm dos bytes da base;
esses três arquivos não podem mudar. `expected_policy(base_tree, guard)`
retorna os bytes determinísticos esperados: lista anterior, as 25 adições de
arquivo ordenadas por caminho e a regra histórica exata ao final, JSON com
dois espaços e quebra de linha final. Não há exceção de
pasta inteira, padrão livre ou suspensão de impressões/listas locais.

Aplicar essa política à primeira inscrição é uma exceção nova e explícita,
assinada pelo titular. O programa não declara que a política antiga aprovou a
própria substituição. Depois de conferir o ato, usa apenas em memória a
identidade autenticada e essa política exata para executar as verificações de
mudança, autorização, manifesto, privacidade e metadados da base. Chave,
impressões e outras regras continuam vindo da base. Os temporários de
assinatura ficam sob `_local/` e somente os criados pelo programa são limpos.

Na coautoria histórica, o helper puro exige simultaneamente tipo commit,
identificador literal, hash da mensagem e um único endereço com o hash exato.
Remove somente esse endereço do texto dos padrões genéricos; impressões e
listas privadas recebem o texto original. Outro commit, mensagem, endereço,
byte ou regra não recebe a exceção. Autor e committer continuam exigindo a
identidade pública assinada.

O verificador normal contém o mesmo helper puro. No verificador de transição,
o adaptador valida e retira somente a regra histórica da política enviada às
primitivas antigas, que não conhecem esse tipo. Durante cada chamada de
`git_metadata`, usa a regra do trusted dessa chamada e o scanner original com
`generic_text` restrito; restaura as funções em `finally`. Não importa fonte
candidata nem suspende outros padrões, impressões ou listas. A aplicação no
verificador separado ocorre após conferir o ato assinado e a política exata.

O runner das duas suítes confere o ponteiro ativo regular, sem links
simbólicos, antes de criar qualquer pasta. Rejeita `_local/` simbólico, cria
um diretório próprio novo nessa pasta e força `TMPDIR`, mesmo se o ambiente
tiver fornecido outro valor. Ao terminar, tenta apenas `rmdir` desse
diretório: conteúdo remanescente é preservado e torna o resultado falho.
Assim, as primitivas antigas usadas pelos testes também recebem temporários
dentro do escopo. Nenhuma limpeza recursiva é aplicada a dados desconhecidos.

## Documentos externos à candidata

O ato e seu `.sig` ficam sob `_local/`, fora da árvore candidata; isso evita
uma referência circular entre o hash do commit e o próprio ato. Ao lado dele
ficam `review-Google.md` e `review-Anthropic.md`, sem links simbólicos.

O ato contém exatamente um bloco JSON, com chaves únicas e sem campos extras:

```json
{
  "schema": "usehbn-initial-transition-v1",
  "base_commit": "SHA_COMPLETO_DA_BASE_FIXADA",
  "candidate_commit": "SHA_COMPLETO_DO_FILHO_DIRETO",
  "manifest_sha256": "HASH_DO_MANIFESTO_FINAL",
  "authorization_path": "CAMINHO_DA_AUTORIZACAO_NOVA",
  "authorization_sha256": "HASH_DA_AUTORIZACAO",
  "verifier_sha256": "HASH_DO_VERIFICADOR_SEPARADO",
  "policy_before_sha256": "HASH_DA_POLITICA_DA_BASE",
  "policy_after_sha256": "HASH_DA_POLITICA_EXATA",
  "review_bundle_sha256": "HASH_DO_PACOTE_REVISADO",
  "reviews": [
    {"family": "Google", "sha256": "HASH_DO_PARECER_GOOGLE"},
    {"family": "Anthropic", "sha256": "HASH_DO_PARECER_ANTHROPIC"}
  ],
  "changes": [],
  "acknowledges_legacy_ci_rejection": true,
  "allows_reviewed_transition_verifier_once": true,
  "adopts_exact_policy_delta": true,
  "keeps_history_and_key": true,
  "historical_public_email": {
    "kind": "git-message-public-email",
    "commit": "92fb335b19ec707f718d6ec67728eb7def8ce954",
    "message_sha256": "d24523648bef620c892d721bd24043cf4b9277583a53912d8d2b488303e1667c",
    "email_sha256": "cd29c5ac348a026a3ec5286890908fffb5bf6ab77f20672171be323a70c95026"
  },
  "adopts_exact_historical_public_email": true
}
```

Os marcadores do exemplo não passam. `changes` deve ser o delta integral
exato, incluindo manifesto e autorização. O ato recebe assinatura do titular
com namespace `usehbn-transicao`. A autorização padrão da mudança continua
obrigatória, com namespace `usehbn-exuvia`, base e hashes protegidos exatos.
A assinatura da identidade não substitui nenhuma delas.

## Pacote e pareceres

`review_bundle_sha256(tree)` calcula SHA256 do JSON canônico da lista ordenada
de objetos `path`, `mode`, `sha256` dos nove arquivos em `REVIEW_PATHS`.
Usa `sort_keys=True`, `ensure_ascii=False` e separadores `,` e `:`. Esse pacote
inclui todos os novos programas e testes, a regra normal alterada, o runner,
este documento, a política e a identidade com sua assinatura. O ato vincula
separadamente o commit, manifesto e autorização finais.

Cada parecer integral deve ter, uma única vez, estas linhas, com sua família
e o hash real do mesmo pacote:

```text
FAMILIA: Google
REVIEW_BUNDLE_SHA256: HASH_REAL_DO_PACOTE
VEREDITO_TRANSICAO: APROVA
```

O segundo usa `FAMILIA: Anthropic`. Os hashes dos dois arquivos devem ser
distintos e coincidir com os do ato. Um parecer contrário ou de outro pacote
é recusado. Essa conferência vincula arquivos; não certifica por si a
identidade remota do modelo ou a qualidade da leitura. A origem das consultas
e seus limites precisam permanecer nas evidências e na conferência humana.

## Execução de verificação

O helper revisionável `prepare_initial_transition.py` participa dos nove
arquivos do pacote. Seu preparo local não usa chave privada:

```sh
python3 -I -B versao_4_0_0/guards/prepare_initial_transition.py --prepare _local/PASTA_NOVA
```

Somente depois de congelar os bytes e receber os dois pareceres sobre o mesmo
hash, o titular executa uma única linha no próprio terminal:

```sh
python3 -I -B versao_4_0_0/guards/prepare_initial_transition.py --assinar _local/PACOTE_REVISADO --expected-bundle HASH_INFORMADO_NO_CHAT
```

Esse modo exige terminal interativo e o hash informado no chat. O titular
assina dois documentos no mesmo comando: autorização das mudanças exatas e
ato excepcional. O helper gera manifesto e objeto de commit local com pai
exato, sem avançar `HEAD` ou enviar. Autorização, sua assinatura e cópia do manifesto
ficam somente no pacote sob `_local/`; os caminhos públicos são inseridos no
objeto Git pelo índice alternativo, sem escrever esses arquivos no worktree.
Um manifesto já existente no worktree permanece intacto. A IA nunca executa esse modo. O modo
`--check PACOTE --expected-bundle HASH` apenas confere os bytes e pareceres,
sem assinatura. Antes de retornar os bytes congelados, inclusive antes da
primeira assinatura humana, `preflight` confere identidade Git planejada,
metadados de toda a história da BASE, etiquetas e privacidade da árvore
proposta. Se a lista local estiver configurada, confere também sua cobertura.
Usar a política proposta nesse diagnóstico em memória não é adotar a exceção
nem chamar a rejeição antiga de verde. A entrada humana fornecida pelo chat
configura as duas listas locais existentes; nenhum termo é exibido ou enviado
aos revisores. `--prepare` é uma ação da construtora anterior ao quórum, não
uma conferência humana de código revisado. Os marcadores dos exemplos devem ser substituídos pelo pacote
e hash efetivamente revisados; eles não passam nas conferências.

Depois das revisões e da assinatura humana, somente para conferir:

```sh
python3 -I -B versao_4_0_0/guards/verify_initial_transition.py --repo . --candidate SHA_COMPLETO --act _local/pacote/ato.md
```

Sucesso significa `transicao_verificada_sem_aplicacao`. O resultado reconhece
a rejeição do código antigo, sem chamar a integração antiga de verde. A
adoção é um ato separado, ainda sujeito à assinatura, verificação do ramo e
permissões de publicação; este programa não o executa. Reescrever referências
fora desse programa não é impedido por um verificador somente de leitura:
proteções de ramo e a preservação do histórico continuam necessárias.
