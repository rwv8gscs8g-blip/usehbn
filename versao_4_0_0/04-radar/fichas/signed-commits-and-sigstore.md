---
titulo: Signed commits and Sigstore
slug: signed-commits-and-sigstore
categoria: outros
estado-na-origem-maio-2026: under-analysis
data-entrada: 2026-05-02
ultima-revisao-historica: 2026-05-02 (E1.1 — Codex análise individual)
proxima-revisao-planejada-em-maio: 2026-06-02
licenca-target: usehbn (AGPLv3)
licenca-tecnologia: Git/GitHub standards + Sigstore Apache-2.0
hbn-track: knowledge
audiencia: ambos
revisao-humana-pendente-em-maio: false
---

> **HISTÓRICO — fonte limpa, não é regra vigente.** Original de maio: sha256 `7e21dab5b81c5825dda93e16990922af10f92b05241a1b627070253fe2f7efdd`. 8 linha(s) retiradas por privacidade e separação do histórico privado; 4 referência(s) de estado datada(s) para evitar leitura como atual. Veja [AVISO](../AVISO.md).


# Signed commits and Sigstore

## Por que está no radar

A entrada aparece nas fontes do radar como integridade criptográfica. Interesse específico do useHBN: avaliar se Signed commits and Sigstore ajuda a preservar, explicar e validar tecnologias sem substituir o protocolo por uma ferramenta.


## Resumo da tecnologia

Signed commits and Sigstore é integridade criptográfica. Tecnicamente, usa GPG/SSH/S/MIME para commits e OIDC/Rekor para artefatos. Recursos centrais:
- verified commits
- OIDC
- Rekor
- attestations
- keyless signing

Diferencial para o radar: permite estudar integridade criptográfica com evidência concreta, mantendo a decisão de adoção fora da ferramenta. O posicionamento é útil quando reduz ambiguidade operacional; é inadequado quando cria dependência que o HBN não consegue reverter.

Licença: Git/GitHub standards + Sigstore Apache-2.0. Mantenedor: GitHub/Git/Sigstore/OpenSSF. Maturidade: maduro em assinatura e attestations.

## Convergência com os 10 princípios useHBN

| # | Princípio | Convergência | Justificativa |
|---|---|---|---|
| 1 | Preservar antes de transformar | parcial | verified commits deve operar sobre artefatos existentes sem virar fonte única. Sinal E1.1: verified commits. |
| 2 | Documentar antes de executar | sim | OIDC facilita documentação se schema, limites e decisão local vierem antes do uso. Sinal E1.1: OIDC. |
| 3 | Testar antes de refatorar | sim | Rekor pode virar fixture ou contrato; integração real ainda já consegue harness. Sinal E1.1: Rekor. |
| 4 | Explicar antes de automatizar | parcial | Signed commits and Sigstore torna estrutura ou fluxo visível, mas automação só depois de exemplos revisados. Sinal E1.1: attestations. |
| 5 | Humano no controle por padrão | sim | Controle humano fica fora de signed commits and sigstore; GitHub/Git/Sigstore/OpenSSF não decide transições do radar. Sinal E1.1: keyless signing. |
| 6 | Toda evolução deve ser reversível | sim | Reversível quando saídas são pequenas, diffáveis e recriáveis; estado oculto é bloqueio. Sinal E1.1: signed commits and sigstore. |
| 7 | Nenhuma tecnologia fagocitada perde sua identidade | sim | Funciona como camada de leitura/índice sem apagar a tecnologia fagocitada. Sinal E1.1: signed commits and sigstore. |
| 8 | O protocolo importa mais que a ferramenta | sim | Permanece peça descartável ao redor do protocolo; registry e histórico seguem infunciona melhor quandontes. Sinal E1.1: signed commits and sigstore. |
| 9 | Frameworks são descartáveis; princípios são permanentes | sim | A licença Git/GitHub standards + Sigstore Apache-2.0 e o exit plan já conseguem permitir troca sem perda de conhecimento. Sinal E1.1: signed commits and sigstore. |
| 10 | Segurança e não-regressão > velocidade | sim | attestations pode expor dados ou acionar serviços; sandbox e threat model são obrigatórios. Sinal E1.1: signed commits and sigstore. |

**Convergência média: 8/10 sim, 2/10 parcial, 0/10 não.**

## Divergências e riscos

- **Vendor risk**: GitHub/Git/Sigstore/OpenSSF. Exit exige manter artefatos e decisões fora da ferramenta.
- **Velocidade de evolução**: maduro em assinatura e attestations; pinagem ou revisão periódica é obrigatória antes de uso operacional.
- **Custo operacional**: envolve treinamento, manutenção e possível infraestrutura/serviço além do repositório.
- **Lock-in técnico**: médio se integridade criptográfica virar fonte de verdade; baixo se ficar como camada auxiliar documentada.
- **Compatibilidade AGPLv3**: Git/GitHub standards + Sigstore Apache-2.0; confirmar licença de código e termos de serviço antes de incorporar implementação.

## O que precisa para avançar de estado

- Definir POC pequeno, reversível e com dados sintéticos.
- Registrar entrada, saída, custo e rollback no ERP da esteira.
- Comparar contra alternativa mais simples baseada em arquivos/protocolo HBN puro.
- Só avançar de `under-analysis` se o ganho for evidenciado por teste, log ou redução de risco.

## Histórico de transições

| Data | De | Para | Motivo | Decisor |
|---|---|---|---|---|
| 2026-05-02 | n/a | under-analysis | Entrada inicial no bootstrap E1 do Radar | Codex CLI, sob spec Opus |
| 2026-05-02 | under-analysis | under-analysis | Reescrita de conteúdo (E1.1 — Codex análise individual) | Codex CLI |

## Referências

- [Referência oficial/base](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification)

---
Texto público: AGPLv3.
