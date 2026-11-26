---
titulo: Consent capsules
slug: consent-capsules
categoria: conhecimento-estruturado
estado-na-origem-maio-2026: candidate
data-entrada: 2026-05-02
proxima-revisao-planejada-em-maio: 2026-06-06 (após POC R-A em Python concluído)
licenca-target: usehbn (AGPLv3)
licenca-tecnologia: proposta interna useHBN; conteúdo por cápsula declara license-target individual
hbn-track: knowledge
audiencia: ambos
revisao-humana-pendente-em-maio: false
arvore-historica: development-branch (em transição); alvo: stable-trunk (Rust)
papel-no-protocolo: tecnologia de assinatura, compatibilidade e redução de erros — veículo canônico de promoção entre as 3 árvores
decisao-historica: APROVADA — primeira tecnologia a percorrer fluxo estruturado Python → Rust como demonstração viva do modelo das 3 Árvores
---

> **HISTÓRICO — fonte limpa, não é regra vigente.** Original de maio: sha256 `e0672cc86fb59e1cdc6dbc3cfa57daff5129ffc9228c104cf0ed3b9e480ae3f5`. 27 linha(s) retiradas por privacidade e separação do histórico privado; 5 referência(s) de estado datada(s) para evitar leitura como atual. Veja [AVISO](../AVISO.md).


# Consent capsules

## Por que está no radar




## Resumo da tecnologia


```text
capsule-NNN/
├── lesson.md              # conteúdo (a lição em si)
├── evidence.json          # refs + hashes das evidências locais
├── redaction-map.json     # tokens/strings substituídos antes de promover
├── consent.json           # quem autorizou, quando, escopo da licença
├── license-target.txt     # AGPLv3 (público) ou outro
└── hashes.json            # SHA-256 de cada arquivo (integridade)
```

Princípios da cápsula:
1. **Unidade atômica de transferência** — nada cruza fronteira sem cápsula completa
2. **Auditável individualmente** — cada cápsula é assinatura legível
3. **Modelo viral opt-in** — usuário consente cápsula a cápsula, não acordo blanket
4. **Reversível** — futuro: revogação por hash da cápsula despromove conteúdo
5. **Editor-agnóstica** — JSON + Markdown; ferramenta-neutra

Diferencial vs alternativas:
- vs **commit direto público**: cápsula força explicitação de consentimento, redação e licença
- vs **CLA blanket**: cápsula é granular (cada lição tem decisão própria) e reversível
- vs **SBOM (Software Bill of Materials)**: SBOM é descrição de software; cápsula é descrição de transferência consensual de conhecimento
- vs **Verifiable Credentials W3C**: VC tem foco em credenciais de identidade; cápsula reaproveita o espírito (declaração assinada) para conhecimento operacional


## Convergência com os 10 princípios useHBN

| # | Princípio | Convergência | Justificativa |
|---|---|---|---|
| 2 | Documentar antes de executar | sim | Cada cápsula documenta consentimento, escopo, redação ANTES de qualquer publicação. Não há promoção implícita. |
| 3 | Testar antes de refatorar | sim | Hashes detectam alteração; cápsula é unidade testável (validar schema, completude, redação). `hbn capsule validate` é trivial. |
| 4 | Explicar antes de automatizar | sim | Cápsula é o documento de explicação. Automação só após cápsula validada por humano. P4 satisfeito por design. |
| 6 | Toda evolução deve ser reversível | sim | Cápsula pode ser despromovida (revogação futura); local original nunca foi tocado, então rollback é trivial. |
| 8 | O protocolo importa mais que a ferramenta | sim | Cápsula é spec; pode ser implementada em Python, Rust, manualmente. Ferramenta-agnóstica. Match arquitetural perfeito. |
| 9 | Frameworks são descartáveis; princípios são permanentes | sim | Cápsula é convenção textual (JSON + Markdown); sem framework dependente. Sobrevive a qualquer ferramenta de implementação. |
| 10 | Segurança e não-regressão > velocidade | sim | Deliberadamente lenta — força revisão manual de cada cápsula. Match P10 fundamental: nenhuma promoção rápida. |

**Convergência média: 10/10 sim, 0/10 parcial, 0/10 não.** Encaixe arquitetural perfeito (junto com uv).

## Divergências e riscos

- **Vendor risk**: ZERO — é proposta interna useHBN
- **Velocidade de evolução**: alta enquanto schema está em desenho; depois estabiliza
- **Lock-in técnico**: ZERO — spec textual
- **Risco de privacy leak**: redação incompleta vaza informação. "Esquecer" um valor sensível em prompt embedded no `lesson.md` é falha humana. Mitigação: lista canônica de tokens sensíveis verificada por gate antes de promoção
- **Risco de friction excessivo**: cápsula muito burocrática desincentiva contribuição. Equilíbrio: mínimo viável de campos obrigatórios (consent + redaction + license-target)
- **Compatibilidade AGPLv3**: cada cápsula declara `license-target` — AGPLv3 padrão para promoção pública

## O que precisa para avançar de estado

Para `candidate` (recomendação Opus):
- Spec formal de cada arquivo da cápsula (schemas JSON usando Pydantic; template `lesson.md`)
  - `lesson.md` reescrito sanitizado (sem nomes específicos do projeto)
  - `redaction-map.json` listando substituições feitas
  - `license-target.txt` = `AGPLv3`
  - `hashes.json` calculado
- Definir interface CLI: `hbn capsule create`, `hbn capsule validate`, `hbn capsule promote`
- Definir política de revogação (futura)

Para `phagocytosed`:

## Histórico de transições

| Data | De | Para | Motivo | Decisor |
|---|---|---|---|---|
| 2026-05-02 | n/a | under-analysis | Entrada inicial no bootstrap E1 do Radar | Codex CLI, sob spec Opus |
| 2026-05-02 | under-analysis | under-analysis | Reescrita E1.1 (Codex — análise template) | Codex CLI |
| 2026-05-02 | under-analysis | under-analysis | Análise profunda Opus — recomenda promoção a candidate | Claude Opus 4.7 (Frente 2) |



> "Consent Capsules absolutamente fundamental, aderente à nossa tecnologia, deve ser incorporado como tecnologia do fluxo do useHBN e deve ser o primeiro projeto com fluxo estruturado para conversar para uma modelo em Rust, que evolua da linguagem atual para um repositório que trate as características da segurança. Absolutamente fundamental. Pode ser uma tecnologia de assinatura, de compatibilidade e redução de erros, bem em linha com os objetivos da linguagem de declarar o que está em funcionamento e em controle."

Implicações operacionais:

- **Papel ampliado**: além de "veículo de promoção pública de lições" (escopo original da proposta D), Consent Capsules ganha papel de **infraestrutura de assinatura, compatibilidade e redução de erros** entre componentes do useHBN.
- **Primeiro projeto demonstrador** do modelo das 3 Árvores: começa em Python (Exploração/Desenvolvimento) e migra para Rust (Estável) em fluxo estruturado de 5 fases (R-A a R-E).
- **Conexão com decisão Rust** (2026-05-06 manhã): Consent Capsules é a primeira manifestação concreta da Árvore Estável. Sucesso da migração informa o fluxo de migração das demais tecnologias (incluindo Tree-sitter eventualmente).
- **Conexão com V2 do useHBN**: Consent Capsules entra como núcleo da documentação V2 a ser preparada após análise da última tecnologia (OpenTelemetry).

## Referências

- [W3C Verifiable Credentials Data Model 2.0](https://www.w3.org/TR/vc-data-model-2.0/) — modelo conceitual mais amplo (declaração assinada de propriedade)
- [W3C Privacy Community Group](https://privacycg.github.io/) — patterns de consentimento granular
- [IETF RFC 7515 (JWS — JSON Web Signatures)](https://www.rfc-editor.org/rfc/rfc7515) — base para autenticidade futura de cápsulas
- [SBOM CycloneDX](https://cyclonedx.org/) — referência para schema de inventário (não é cápsula, mas inspira campos)

---
Texto público: AGPLv3.
