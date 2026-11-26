# Contrato dos workflows da v4

**EM CONSTRUÇÃO:** os arquivos foram escritos e passaram pela validação local descrita abaixo. Sua existência não comprova execução no GitHub nem proteção aplicada ao repositório. **DECIDIDO:** as assinaturas, a proteção do `main` e a publicação conforme o plano e a decisão 0012, itens 3 e 9. Fontes: plano v3, §3–6; plano v4, B–D, G e I; decisões 0011–0012 e série 009, respostas 16–22.

## Shield: confiança e proposta separadas

O [hbn-shield.yml](hbn-shield.yml) usa `pull_request_target` para obter a definição do workflow da base. O uso desse evento só é aceitável aqui porque o conteúdo do PR nunca é executado. O Shield exige que o ramo de origem comece por `quarta/`, inclusive em forks. O PR entra por SHA completo em um repositório Git temporário, sem checkout: o Shield tenta buscar o SHA; se isso falhar, busca `refs/pull/<n>/head`, exige que o objeto do SHA exista e fixa a referência local exatamente no SHA do evento. O código, a chave e as exceções de privacidade vêm de outro checkout: `main` para PR; `before` do `main` para um envio posterior. O próprio GitHub recomenda não montar nem executar código não confiável nesse evento. O ensaio ainda precisa provar essa busca com um PR real de fork de outra conta. Fontes: decisão 0012, item 3; plano v4, C; [documentação do evento](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request_target).

O Shield recebe também envios de etiquetas. Nesse evento busca apenas a ref da etiqueta anunciada, exige etiqueta anotada na ponta atual do `main` e confere seus metadados com o código e a identidade assinada da base. No PR continua sem buscar etiquetas. A proteção de etiquetas no servidor e um ensaio real do evento ainda são necessários; um workflow obtido de uma etiqueta não é, por si, uma âncora confiável.

O contrato com [ci-entry.sh](../../versao_4_0_0/guards/ci-entry.sh) é:

```sh
HBN_DIFF_BASE=<sha-da-base> bash <confiança>/<ativa>/guards/ci-entry.sh \
  --repo <objetos-da-proposta> --trusted-root <confiança>
```

O SHA da base precisa existir nos objetos da proposta e ser seu ancestral. A proposta desatualizada é recusada. Não há execução de actions locais, testes, dependências ou scripts vindos do PR, nem cache compartilhado com ele. A suíte executada é a da base confiável. O token tem somente `contents: read`, não é persistido pelo checkout e não é passado ao código verificador. Fontes: plano v4, C; implementação em [hbn-shield.yml](hbn-shield.yml) e [ci-entry.sh](../../versao_4_0_0/guards/ci-entry.sh).

No primeiro envio, não existe base anterior: o CI omite `HBN_DIFF_BASE` e exige um único registro raiz, `EXUVIA-AUTORIZADA.md` assinado no namespace `usehbn-exuvia` e o manifesto íntegro. Os arquivos `.github/`, inclusive os modelos de issue, entram nesse primeiro registro assinado. O primeiro código ainda precisa da revisão e da assinatura humanas antes do envio; não há um `main` anterior capaz de conferir o próprio nascimento. Apagar e recriar `main` reabre esse caso: o candidato confere o próprio código, o PIN do verificador e a chave. A proteção do servidor precisa impedir a exclusão e o envio forçado para `main`. Fontes: decisão 0012, item 9; plano v4, B, regra do primeiro registro; [verificador](../../versao_4_0_0/guards/verify.py).

O verificador exige uma lista válida em `versao_4_0_0/guards/privacidade-impressoes.txt`. As impressões foram geradas na máquina do titular e a cobertura foi conferida; a lista legível permanece fora do repositório. Arquivo ausente, vazio ou inválido bloqueia a conferência. A camada local lê `HBN_PRIVACIDADE_LOCAL` (termos com impressão, até três pedaços) e, se definida, `HBN_PRIVACIDADE_SO_LOCAL` (termos só locais), ambos fora do repositório; arquivo definido que falte ou esteja dentro dele bloqueia. Antes da assinatura e da publicação, o titular deve repetir `--privacy-coverage` com essas listas, varrer com `--privacy-only` a exportação limpa do índice candidato exato (`git archive "$(git write-tree)"` depois de preparar o índice) e conferir o ZIP.

Antes do primeiro registro, o titular substitui os marcadores de nome e e-mail na lista protegida de identidade pública, assina a lista e configura `git config --local user.name` e `git config --local user.email` com os valores exatos autorizados. Fora dos dois valores da própria declaração assinada, nome e e-mail pessoais são aceitos somente nos campos `author` e `committer` dos registros e `tagger` das etiquetas anotadas; mensagens e demais arquivos continuam sujeitos às mesmas regras de privacidade e impressões. O guard bloqueia lista sem assinatura, marcador residual ou valor divergente. Depois de criar o primeiro registro e **antes do primeiro envio**, o titular confere `git cat-file -p HEAD`, inclusive autor, quem registra e mensagem, contra a lista assinada. O verificador confere os metadados de todo registro e etiqueta anotada alcançados no envio e no CI.

O hook local `pre-push` executa `bash versao_4_0_0/guards/hbn-guards-runner.sh --pre-push` antes de qualquer envio. Ele confere os objetos Git alcançáveis e as etiquetas anotadas com a identidade assinada; só aceita uma ref cuja ponta seja o `HEAD` selecionado, para não aplicar a política de outro ramo ao envio. O titular seleciona o ramo ou registro a enviar antes de usar o hook. O roteiro de instalação dos três hooks (`pre-commit`, `commit-msg` e `pre-push`) está no [README dos guards](../../versao_4_0_0/guards/README.md). O CI repete a conferência com código de base confiável. O titular confere a saída do hook antes de permitir o envio.

## Pages: publicação depois da conferência

O [pages.yml](pages.yml) é acionado pelo término do Shield. Só aceita sucesso do workflow em `.github/workflows/hbn-shield.yml`, após um envio ao `main` do próprio repositório. Monta exatamente o SHA que passou, lê `.hbn/active-version`, instala Zola `0.22.1` com o SHA256 oficial fixado e monta `<ativa>/site`. Exige `site/config.toml` e `site/static/CNAME` com `usehbn.org`. O site deve chegar pronto para Zola. Fontes: plano v3, §4 e §6; plano v4, D e I; [artefatos oficiais do Zola](https://github.com/getzola/zola/releases/expanded_assets/v0.22.1).

O trabalho de montagem tem somente leitura. `pages: write`, `id-token: write` e `actions: read` ficam no trabalho de publicação, que recebe o artefato pelo fluxo oficial do Pages. **Ligar o Pages e criar/configurar o ambiente `github-pages` somente depois de aplicar e conferir os rulesets do `main` e dos nomes de ramos.** Domínio, certificado e `Enforce HTTPS` são atos de publicação posteriores. Fontes: plano v4, C e I; [deploy-pages](https://github.com/actions/deploy-pages/tree/d6db90164ac5ed86f2b6aed7e0febac5b3c0c03e).

## Release: lançamento local e primeira Quarta manual

No lançamento v4.0.0, o titular monta **localmente no sistema de destino** `usehbn-macos-arm64` (Mac Apple Silicon) e `usehbn-linux-arm64` (Linux ARM), além de exportar `usehbn-v4.0.0.zip`. Confere os hashes dos três arquivos em **uma única** `SHA256SUMS`, assina essa lista em `usehbn-binarios` e assina o pacote `.zip` em `usehbn-pacote`. A lista assinada cobre os binários. As montagens e assinaturas reais ainda exigem prova no transporte. Windows e Linux x86_64 ficam para a primeira Quarta; no lançamento, nesses sistemas se confere e usa o `.zip` manualmente. Procedimento: [README da Árvore Estável](../../versao_4_0_0/06-arvores/estavel/README.md#artefatos-do-lançamento-v400).

O [release.yml](release.yml) roda **somente por `workflow_dispatch`**, com etiqueta explícita. Até a primeira Quarta, nenhum envio de `v*` monta ou publica binários automaticamente. O fluxo da primeira Quarta confere que a etiqueta pertence ao histórico do `main` e usa o código e a chave da base ancestral para verificar o registro. A montagem exige `06-arvores/estavel/Cargo.toml` e `Cargo.lock`, usa Rust `1.89.0`, executa `cargo test --locked` e monta `x86_64-unknown-linux-gnu`, selecionando `-p usehbn --bin usehbn`. O JSON do Cargo deve mostrar exatamente um binário regular no alvo; os caminhos do ambiente são remapeados e procurados nos bytes. Fontes: plano v3, §5; plano v4, B e G, N09; implementação do workflow.

| Artefato da execução manual | Situação |
|---|---|
| `usehbn-linux-x86_64` | Candidato da primeira Quarta, ainda sem publicação pelo fluxo |
| `ORIGEM-linux-x86_64.txt` | Repositório, etiqueta, registro, alvo e compilador usados |
| `SHA256SUMS` | Lista única candidata: lista assinada já publicada mais os hashes dos dois artefatos novos; requer nova conferência e assinatura do titular |

O fluxo baixa `SHA256SUMS` e `SHA256SUMS.sig` do Release existente, verifica a assinatura no namespace `usehbn-binarios`, acrescenta os hashes novos e guarda os três arquivos como artefato por 14 dias. Não anexa nem substitui arquivos do Release e não lê chave privada. O titular confere o candidato, assina a `SHA256SUMS` atualizada e publica os arquivos. Não há `SHA256SUMS-x86_64` separado. Windows e os demais alvos exigem montagem e validação próprias na primeira Quarta.

## Configuração de servidor ainda necessária

**DECIDIDO, ainda sem prova de aplicação nesta entrega:** depois do primeiro envio, configurar no GitHub um ruleset ativo para `main` que exija pull request, exija o check `HBN Shield / conferir` do GitHub Actions no SHA do PR e fixe **zero aprovações**. Desativar a exigência de revisão de CODEOWNERS no ruleset; o [CODEOWNERS](../../CODEOWNERS) continua identificando áreas protegidas. A assinatura SSHSIG do titular na autorização exata faz o papel da revisão da conta única, além da revisão por duas famílias exigida pelo protocolo. Impedir envio direto, exclusão e envio forçado no `main`, com `Restrict deletions` e `Block force pushes`, sem atores de contorno. Em outro ruleset de nomes para todos os ramos do repositório, aceitar apenas `main` ou nomes que casem com `^quarta/.+$`; não restringir a criação de `quarta/*`. O Shield também confere o prefixo do ramo de origem do PR, inclusive de fork. Essas proteções devem entrar logo depois do primeiro envio, antes do Release e do Pages. Um administrador ainda pode desligar o ruleset; esse ato exige registro. Fontes: decisão 0012, item 3; [regras disponíveis](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets) e [configuração de rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository).

**Conta única:** o titular cria `quarta/*`, abre o PR e mescla após Shield verde, pareceres exigidos e autorização assinada. Não se exige aprovação da própria conta. A assinatura e a conferência do registro continuam exigidas. A configuração remota e o ensaio desse fluxo permanecem pendentes.

Antes de usar a mesclagem pela interface, o titular precisa ensaiar qual autor e qual responsável pelo registro o GitHub grava no objeto resultante. Se algum desses campos divergir da identidade assinada, o guard bloqueará o objeto, mas a conferência posterior ao envio não desfaz um registro que já entrou. Esse modo de mesclagem só pode ser usado após o ensaio confirmar a identidade exata e a barreira do ruleset; o procedimento remoto ainda não foi provado nesta oficina.

No envio ao `main`, o GitHub executa `hbn-shield.yml` e `pages.yml` do próprio registro enviado. O Shield desse evento detecta problemas, mas não impede que o registro já tenha entrado. A base `before` só é confiável se o envio anterior passou; cada envio usa um grupo de concorrência baseado no próprio SHA, para que um envio seguinte não cancele sua conferência. A barreira de entrada depende da proteção no servidor e da assinatura. A conferência de `pages.yml` por caminho impede aceitar um workflow homônimo, mas não torna confiável o YAML do próprio envio.

Há limites que precisam ser conferidos no ensaio do GitHub:

- O evento `pull_request_target` precisa ser permitido na política de Actions. A documentação atual anuncia bloqueio padrão em repositórios públicos a partir de **2 de dezembro de 2026**, salvo política aplicável que o permita. Esta entrega não alterou política alguma. Fonte: [uso seguro do evento](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target).
- Um PR real vindo de fork de outra conta precisa comprovar a busca por SHA e, se necessário, pela ref de reserva, mantendo o SHA do evento. O ensaio deve tentar três envios seguidos ao `main` e verificar que cada SHA recebe sua própria conferência. No evento real que aciona Pages, registrar o valor observado de `workflow_run.path` e conferir que ele é exatamente `.github/workflows/hbn-shield.yml`, como exige `pages.yml`; se divergir, a publicação fica bloqueada até corrigir o contrato.
- Um status exigido somente pelo nome não prova, sozinho, qual workflow o produziu. O recurso de exigir um workflow por identidade está documentado para organizações e empresas; não foi verificado como disponível para a conta deste repositório. O ensaio deve tentar um PR que altere o workflow e que crie outro check de mesmo nome, comprovando a recusa antes de anunciar essa proteção como operacional. Fontes: [regras de workflows](https://docs.github.com/en/enterprise-cloud%40latest/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets#require-workflows-to-pass-before-merging); plano v4, C, modelo de conta única.
- O ensaio deve tentar apagar `main` e fazer um envio forçado: as duas tentativas precisam falhar. Deve testar um envio que altere `hbn-shield.yml` e um workflow homônimo chamado "HBN Shield", antes de atribuir ao Shield no envio ou ao Pages uma proteção que eles não conseguem garantir.
- O evento de etiqueta usa o workflow daquela referência. A configuração de etiquetas e do ambiente `release` precisa impedir publicação por referências não aprovadas; o teste deve tentar uma etiqueta fora do `main`. O teste de ancestralidade aqui não substitui a proteção do próprio workflow no servidor. Fonte: [eventos do GitHub](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#push); plano v4, B e C.
- Não foi ativada fila de merge; os workflows não declaram `merge_group`. Ativá-la exige uma evolução conferida do contrato, não apenas uma opção no servidor. Fonte: [limites dos eventos de workflows exigidos](https://docs.github.com/en/enterprise-cloud%40latest/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/troubleshooting-rules#supported-ruleset-workflow-events).

## Dependências fixadas e validação realizada

As Actions abaixo foram conferidas em páginas dos repositórios oficiais e fixadas pelos commits completos, não por etiquetas móveis:

| Action | Etiqueta consultada | Commit usado |
|---|---|---|
| [checkout](https://github.com/actions/checkout/commit/11d5960a326750d5838078e36cf38b85af677262) | v4.4.0 | `11d5960a326750d5838078e36cf38b85af677262` |
| [upload-pages-artifact](https://github.com/actions/upload-pages-artifact/commit/7b1f4a764d45c48632c6b24a0339c27f5614fb0b) | v4.0.0 | `7b1f4a764d45c48632c6b24a0339c27f5614fb0b` |
| [deploy-pages](https://github.com/actions/deploy-pages/commit/d6db90164ac5ed86f2b6aed7e0febac5b3c0c03e) | v4.0.5 | `d6db90164ac5ed86f2b6aed7e0febac5b3c0c03e` |
| [upload-artifact](https://github.com/actions/upload-artifact/commit/ea165f8d65b6e75b540449e92b4886f43607fa02) | v4.6.2 | `ea165f8d65b6e75b540449e92b4886f43607fa02` |
| [download-artifact](https://github.com/actions/download-artifact/commit/d3f86a106a0bac45b974a628896c90dbdf5c8093) | v4.3.0 | `d3f86a106a0bac45b974a628896c90dbdf5c8093` |

Resultado local desta correção: os três arquivos foram lidos por `Psych` do Ruby; todos os blocos `run` passaram por `bash -n`; todos os usos de Actions têm 40 caracteres hexadecimais; há `permissions` explícitas nos workflows e trabalhos. Isso valida sintaxe e a estrutura inspecionada, não a execução no serviço. `actionlint` estava indisponível e os commits das Actions não foram reconferidos nesta correção.

Na aplicação da decisão 0012 nesta oficina, `hbn-shield.yml`, `ISSUE_TEMPLATE/proposta.md` e `ISSUE_TEMPLATE/config.yml` foram lidos por `Psych`; o bloco `run` alterado do Shield passou por `bash -n`. A suíte final de guards e o resultado observado estão em [VERIFICACAO.md](../../versao_4_0_0/guards/VERIFICACAO.md). Isso não comprova o ruleset remoto nem o evento real de PR.

O seletor do executável do Release passou por cinco casos locais em pasta temporária: aceitou um único arquivo `usehbn` regular dentro do alvo e recusou outro nome, dois binários, caminho fora do alvo e caminho de ambiente embutido. O Python do bloco passou por `compile`. Essa bateria usa arquivos sintéticos; não substitui a montagem Linux.

**Não verificado:** execução real no GitHub; correspondência dos checks exigidos ao SHA do PR; políticas de Actions; proteção do `main`, etiquetas e ambientes; teste de PR adversário; montagem Linux ARM no sistema de destino; existência do Release; domínio e HTTPS. Não foi enviado conteúdo nem alterada configuração remota.

Os planos citados pertencem ao dossiê anterior, privado e arquivado. As fontes internalizadas e os SHA256 da [ponte de legado](../../versao_4_0_0/90-ponte-legado/INDICE.md) são a parte verificável em público. Fontes: plano v4, I, M2; rodada 5, Anthropic, M2.

AGPLv3. Veja [LICENSE](../../LICENSE) e [NOTICE](../../NOTICE).
