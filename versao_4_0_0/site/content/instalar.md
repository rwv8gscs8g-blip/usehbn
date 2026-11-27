+++
title = "Instalar e começar"
template = "page.html"
[extra]
state = "EM CONSTRUÇÃO"
+++

Esta é a referência detalhada para o caminho **com disco**. [Veja primeiro os caminhos para começar](/comece/).

**EM CONSTRUÇÃO.** O Release `v4.0.0` ainda depende de montagem, revisão e assinatura; esta página não afirma que já foi publicado. No lançamento, o titular monta localmente e assina os binários para **Mac Apple Silicon** e **Linux ARM**, além do pacote **`.zip`**. Os binários para **Windows** e **Linux x86_64** ficam para a primeira Quarta; nesses sistemas, use o caminho manual do `.zip` no lançamento. Há dois caminhos: usar o programa `usehbn` para colocar o pacote no projeto ou baixar e conferir o `.zip` à mão. A futura ferramenta de verificação `hbn` ainda não existe. Fontes: decisão 0012, item 10; plano v4 §§B, D, G e I; plano J2 §§J1.2–J1.5.

## Antes de começar

Quando o Release `v4.0.0` for publicado, procure `usehbn-v4.0.0.zip`, `usehbn-v4.0.0.zip.sig`, `SHA256SUMS` e `SHA256SUMS.sig`. A lista assinada `SHA256SUMS` reúne os hashes do `.zip` e dos binários publicados. Os binários previstos no lançamento são `usehbn-macos-arm64` para **Mac Apple Silicon** e `usehbn-linux-arm64` para **Linux ARM**. Em Windows ou Linux x86_64, siga [o caminho manual do `.zip`](#sem-instalador-confira-o-pacote-a-mao). Guarde os arquivos baixados juntos numa pasta de conferência.

Obtenha {{< repositorio config caminho="blob/main/versao_4_0_0/.hbn/operators/titular.pub" texto="a chave pública titular.pub no repositório" />}} pelo botão **Raw** e salve o arquivo como `titular.pub` nessa pasta. A chave não está copiada nesta página. A impressão digital esperada é `SHA256:M7I0BUdYFErvGQjp+tL016D9j89pFQ5wS0qgbi/D6KQ`; confira também a publicação do titular em um **canal externo** antes de confiar nela. Uma chave baixada do mesmo lugar que o pacote, sem essa comparação, não é prova independente.

Uma **família de IA** é a organização que treinou o modelo. Trocar o nome do programa ou escolher outro modelo da mesma organização não cria outra família. Para entregar conteúdo revisado, a construtora e as duas revisoras precisam ser de três famílias diferentes.

## Confira a assinatura da lista de hashes

`allowed_signers` é um arquivo local com a identidade `titular` e a chave pública. **Namespace** é o rótulo de uso dentro da assinatura: `usehbn-binarios` vale para a lista de hashes, e `usehbn-pacote` para o `.zip`. Isso impede usar uma assinatura feita para uma finalidade como prova de outra.

No macOS ou Linux, abra o Terminal na pasta de conferência:

```sh
ssh-keygen -lf titular.pub
printf 'titular %s\n' "$(cat titular.pub)" > allowed_signers
ssh-keygen -Y verify -f allowed_signers -I titular -n usehbn-binarios -s SHA256SUMS.sig < SHA256SUMS
```

No Windows, abra o PowerShell na pasta de conferência:

```powershell
ssh-keygen -lf .\titular.pub
$chave = (Get-Content -Raw .\titular.pub).Trim()
"titular $chave" | Set-Content -Encoding ascii .\allowed_signers
cmd /c "ssh-keygen -Y verify -f allowed_signers -I titular -n usehbn-binarios -s SHA256SUMS.sig < SHA256SUMS"
```

Compare a impressão mostrada por `ssh-keygen -lf` com a desta página **e** com o canal externo do titular. A verificação da assinatura deve mostrar `Good "usehbn-binarios" signature for titular`. Qualquer divergência ou erro: **não use o pacote**.

## Com o instalador, por sistema

Depois da assinatura da lista, confira o hash **do binário baixado**. O nome exato depende do Release; use o nome que aparece lá. A saída precisa mostrar `OK` para esse arquivo. `SHA256SUMS` assinado é a referência do hash.

### Mac Apple Silicon — lançamento

```sh
shasum -a 256 -c SHA256SUMS --ignore-missing
```

Depois de ver `OK` para o binário, substitua os dois caminhos pelos seus caminhos reais. Os comandos correspondem a `usehbn instalar` e `usehbn verificar` sem supor o nome do arquivo publicado:

```sh
BINARIO="CAMINHO_ABSOLUTO_DO_BINARIO_CONFERIDO"
PROJETO="CAMINHO_ABSOLUTO_DA_PASTA_DO_PROJETO"
chmod +x "$BINARIO"
cd "$PROJETO"
"$BINARIO" instalar
"$BINARIO" verificar
```

O programa reconfere assinatura e SHA-256 do pacote com a chave embutida e **não executa conteúdo do pacote**.

### Linux ARM — lançamento

```sh
sha256sum -c SHA256SUMS --ignore-missing
```

Depois de ver `OK` para o binário ARM, use os mesmos comandos de execução do macOS, com os caminhos reais do binário e da pasta do projeto. `instalar` e `verificar` rodam a partir dessa pasta. Em Linux x86_64, use o `.zip` manual até a primeira Quarta.

### Windows — binário previsto para a primeira Quarta

No lançamento v4.0.0, use o `.zip` manual descrito abaixo. Quando o binário Windows sair na primeira Quarta, no PowerShell substitua os caminhos pelos do binário listado no Release e da pasta do projeto:

```powershell
$binario = "CAMINHO_ABSOLUTO_DO_BINARIO_CONFERIDO"
$projeto = "CAMINHO_ABSOLUTO_DA_PASTA_DO_PROJETO"
certutil -hashfile "$binario" SHA256
Set-Location $projeto
& $binario instalar
& $binario verificar
```

Compare o hash exibido pelo `certutil` com a linha desse arquivo em `SHA256SUMS` **já autenticado**. Só execute o binário se bater. Os dois últimos comandos correspondem a `usehbn instalar` e `usehbn verificar`.

**Aviso do sistema:** estes binários ainda não têm assinatura do sistema operacional. O Gatekeeper no macOS e o SmartScreen no Windows podem avisar. Se decidir prosseguir, libere **só o arquivo conferido**, depois de comparar assinatura e hash. Não desligue a proteção do sistema inteiro. A instalação real por Release ainda precisa de ensaio final.

## Sem instalador: confira o pacote à mão

Baixe `usehbn-v4.0.0.zip` e `usehbn-v4.0.0.zip.sig` do mesmo Release. Depois de conferir a chave e a assinatura de `SHA256SUMS`, confira o hash do `.zip` pela linha correspondente da lista assinada. No macOS e Linux, o comando de hash acima verifica também o `.zip` se ele estiver na mesma pasta; procure uma linha `usehbn-v4.0.0.zip: OK`. No Windows, use:

```powershell
certutil -hashfile .\usehbn-v4.0.0.zip SHA256
```

Compare o resultado com a linha do `.zip` em `SHA256SUMS`. Depois confira a assinatura **do próprio `.zip`**. No macOS ou Linux:

```sh
ssh-keygen -Y verify -f allowed_signers -I titular -n usehbn-pacote -s usehbn-v4.0.0.zip.sig < usehbn-v4.0.0.zip
```

No Windows, no PowerShell:

```powershell
cmd /c "ssh-keygen -Y verify -f allowed_signers -I titular -n usehbn-pacote -s usehbn-v4.0.0.zip.sig < usehbn-v4.0.0.zip"
```

A saída correta é `Good "usehbn-pacote" signature for titular`. Qualquer outra saída, hash divergente ou arquivo ausente: **não use o pacote**. Depois da conferência, extraia o `.zip`, abra `00-LEIA-PRIMEIRO.md` e siga o [exercício dos alunos](/exercicio/). No navegador ou celular, cole a variante indicada ali e guarde o registro da conversa. Dizer apenas “usehbn” a uma IA sem os textos carregados não instala o protocolo.

## O que o programa faz e o que ainda falta

Os comandos `usehbn instalar`, `usehbn verificar`, `entrevista`, `pedidos`, `pareceres` e `conferir-pasta` pertencem ao workspace Rust em `06-arvores/estavel/`, **EM CONSTRUÇÃO**. A validação técnica é feita pelas revisoras de pares; o núcleo só organiza e mostra a rastreabilidade. Ele não autentica a pessoa nem os pareceres, não emite selo da ferramenta `hbn` e não autoriza atos sem volta. Uma corrente íntegra sem âncora externa pode ser reescrita por quem controla toda a pasta. Fontes: J2 §§J1.2(e), J1.3; `06-arvores/estavel/README.md` e `ESTADO.md`.
