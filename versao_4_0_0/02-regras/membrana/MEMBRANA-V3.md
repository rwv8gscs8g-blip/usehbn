# Membrana herdada da v3 — cópia limpa

**HISTÓRICO.** Não é regra nova da v4. Origem: `versao_3_0_0/core/07-projetos-membrana.md`, seções Membrana, Runner project-mode e Regras de fronteira. O cabeçalho operacional e os exemplos internos do consumidor foram retirados; o restante preserva a redação, inclusive referências a scripts antigos que não são entregues aqui. O sha256 original está no registro de proveniência da oficina e na ponte.

# 07 — Projetos e membrana

[Trecho sobre o caso consumidor omitido por privacidade. O restante abaixo preserva o texto da fonte.]

## Membrana (snapshot determinístico)

Um projeto NÃO espelha o repo do protocolo. Ele recebe uma **membrana**:
`install-snapshot.sh` (herdado, `scripts/` do incumbente) gera
`.usehbn-snapshot/` no projeto a partir de uma TAG do protocolo, com manifesto
determinístico (contagem de arquivos + sha256 do conjunto). Integridade
conferível a qualquer momento (`assert-snapshot-integrity`). Projeto commita a
membrana sob o rito DELE (readback de projeto + firewall próprio).

## Runner project-mode

O projeto instala shims finos que chamam `. usehbn-snapshot/guards/` após
verificação de integridade; subset bloqueante no pre-commit do projeto.
O projeto tem seu próprio `.hbn/` (readbacks, results, messages) e seu próprio
livro-razão — números de artefato do projeto NUNCA se misturam com os do
protocolo.

## Regras de fronteira

- Protocolo nunca escreve no espaço de domínio do projeto; projeto nunca
  escreve no repo do protocolo. Comunicação = artefatos em `inbox/` (protocolo)
  e `.hbn/messages/` (projeto).
[Exemplo interno de consumidor omitido por privacidade.]
- Atualização da membrana = nova tag do protocolo + reinstalação por
  snapshot — nunca edição in-place.

## Dogfooding como prova

[Trecho sobre validação interna do consumidor omitido por privacidade.]

AGPLv3 — [licença integral](../../LICENSE).
