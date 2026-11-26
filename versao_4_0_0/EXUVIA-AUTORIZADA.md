# Autorização da quarta exúvia

O titular autorizou o nascimento público do useHBN v4 em um repositório novo, com a árvore integrada da raiz e de `versao_4_0_0/`. Esta autorização vale para os bytes identificados pelo manifesto completo e somente após a assinatura SSHSIG do titular no namespace `usehbn-exuvia`. A conferência do primeiro registro exige a assinatura, o manifesto íntegro e a frase literal abaixo.

Frase literal do titular, série 9, resposta 15:

> O protocolo nasce para o público na V4. Começamos daqui.

A decisão 0011 registra a escolha da exúvia completa e a assinatura do titular na autorização e no pacote. A decisão 0012 fixa o escopo do lançamento e a identidade pública de autor e de quem registra, conferida separadamente pelo guard.

```json
{"schema":"usehbn-exuvia-v1","frase_titular":"O protocolo nasce para o público na V4. Começamos daqui.","manifesto_sha256":"__HASH_MANIFESTO_TRANSPORTE__"}
```

**Impressões digitais do conteúdo, inseridas por máquina no transporte:**

```text
__IMPRESSOES_CONTEUDO_TRANSPORTE__
```

O campo de impressões acima corresponde ao `MANIFESTO-SHA256.txt` completo: uma linha por arquivo da raiz nova e da v4, conforme o contrato dos guards. O hash no bloco JSON identifica os bytes exatos desse manifesto. Esses são os únicos campos de conteúdo que o transporte substitui neste texto; a assinatura cobre o texto final.

Ordem do transporte: consolidar conteúdo → gerar manifesto e inserir os campos de máquina → conferir privacidade com as listas locais e o pacote exato → titular assina este texto em `usehbn-exuvia` → montar um único pacote reprodutível → titular assina o pacote em `usehbn-pacote`. A lista `SHA256SUMS` dos binários recebe assinatura própria em `usehbn-binarios`.

Fontes: plano v4 §§B e I; [série 9](08-historia/entrevistas/serie-009.md), respostas 15–16, 25; [decisão 0011](08-historia/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md); [decisão 0012](08-historia/decisoes/0012-serie-10-lancamento-da-v4.md).

AGPLv3 — [licença integral](LICENSE).
