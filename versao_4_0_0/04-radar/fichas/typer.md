---
titulo: Typer
slug: typer
categoria: outros
estado-na-origem-maio-2026: archived
data-entrada: 2026-05-02
proxima-revisao-planejada-em-maio: 2027-05-06
licenca-target: usehbn (AGPLv3)
licenca-tecnologia: MIT
motivo-arquivamento: purista-anti-dependencias-pro-compilacao
pode-reentrar-se: filosofia mudar OU surgir variante zero-deps compatível OU IAs pararem de mediar interface
hbn-track: knowledge
audiencia: ambos
revisao-humana-pendente-em-maio: false
decisao-historica: ARQUIVADA — sem promoção a candidate
---

> **HISTÓRICO — fonte limpa, não é regra vigente.** Original de maio: sha256 `fc547c20aad79cdc89b715c41fe6c3691564888bb2cb98b24fa708c4831705e4`. 14 linha(s) retiradas por privacidade e separação do histórico privado; 4 referência(s) de estado datada(s) para evitar leitura como atual. Veja [AVISO](../AVISO.md).


# Typer

## Por que está no radar



## Resumo da tecnologia

Typer é framework Python para construir CLIs usando type hints, criado por Sebastián Ramírez (também criador do FastAPI). Construído sobre Click (a biblioteca CLI Python clássica), Typer adiciona type-driven development: tipos das funções viram argumentos validados automaticamente.

Núcleo técnico:
- Type hints `int`, `str`, `bool`, `Path`, `Optional[X]` definem argumentos e opções da CLI
- Subcommands aninhados via `app.add_typer(sub_app, name="radar")`
- Help auto-gerado de docstrings (suporta Markdown via Rich)
- Autocompletion para shells (bash, zsh, fish, PowerShell) — `--install-completion`
- Rich integrado para output formatado (tabelas, progress bars, syntax highlighting)
- Test runner próprio (`CliRunner`) — testar comando sem subprocess
- Suporta `Annotated[X, typer.Option(...)]` para metadados ricos sem perder type hint

Diferencial vs alternativas:
- vs **argparse**: dispensa boilerplate; type hints viram fonte de verdade
- vs **Click puro**: Typer é Click + type hints + validação Pydantic-style
- vs **fire** (Google): mais explícito, melhor tooling, validação real
- vs **cyclopts**: mais maduro, ecossistema maior

Licença: MIT. Mantenedor: Sebastián Ramírez (tiangolo) + comunidade. Maturidade: estável v0.12+ em maio 2026; breaking changes raros.

## Convergência com os 10 princípios useHBN

| # | Princípio | Convergência | Justificativa |
|---|---|---|---|
| 1 | Preservar antes de transformar | sim | CLI é interface de leitura/comando; lê estado do `usehbn` sem alterar arquivos a não ser quando comando explícito for invocado. |
| 2 | Documentar antes de executar | sim | `--help` automático em cada comando + docstrings = documentação intrínseca. Match P2 quase perfeito. |
| 3 | Testar antes de refatorar | sim | `CliRunner` permite testar comandos sem subprocess; integração natural com pytest. Cobertura facilitada. |
| 4 | Explicar antes de automatizar | sim | Convenção Typer: flag `--dry-run` é trivial de adicionar; output Rich torna efeitos planejados visíveis antes de aplicar. |
| 5 | Humano no controle por padrão | sim | CLI é interface humana por excelência. Cada comando é invocação consciente. Match P5 fundamental. |
| 6 | Toda evolução deve ser reversível | parcial | Framework em si é reversível, mas comandos podem ter side-effects irreversíveis. Responsabilidade do desenho dos comandos (escrita ou leitura), não do framework. |
| 7 | Nenhuma tecnologia fagocitada perde sua identidade | sim | CLI invoca scripts/APIs sem alterar o que invoca. Comandos são thin wrappers. |
| 8 | O protocolo importa mais que a ferramenta | parcial | Lógica de comandos pode viver fora dos decorators Typer (em funções puras testáveis); decoradores `@app.command()` são específicos. Migração para argparse + lógica preservada é factível em horas. |
| 9 | Frameworks são descartáveis; princípios são permanentes | sim | Lock-in baixo. Click sob Typer é Python clássico; substituir Typer por argparse + decoradores próprios é factível em 1-2 dias. |
| 10 | Segurança e não-regressão > velocidade | sim | Type hints capturam erros em parse-time; testes via CliRunner são rápidos; sem surpresas em runtime que não tenham sido capturadas em CI. |

**Convergência média: 8/10 sim, 2/10 parcial, 0/10 não.**

## Divergências e riscos

- **Vendor risk**: BAIXO — Sebastián Ramírez é mantenedor consistente (FastAPI, SQLModel, Typer); sponsored projects via GitHub Sponsors com receita estável
- **Velocidade de evolução**: estável; v0.12+ em 2026, releases trimestrais, breaking changes raros (semver respeitado)
- **Lock-in técnico**: BAIXO (Click underneath, Python type hints standard, pode-se separar lógica em funções puras)
- **Compatibilidade AGPLv3**: MIT é compatível (sublicenciável em AGPLv3)
- **Adoção alternativa emergente**: `cyclopts` é mais novo e tem features interessantes (positional vars, melhor error messages); revisitar em 12 meses

## O que precisa para avançar de estado

Para `candidate` (programado 2026-05-04):
- POC: comando `hbn baton status` lendo `.hbn/relay/INDEX.md` e exibindo dono atual + esteira ativa por frente (1h de implementação)
- Avaliar instalação combinada uv + Typer (deve ser `uv add typer[all]`)
- Definir convenção de subcommands: `hbn baton`, `hbn radar`, `hbn drift`, `hbn weekly-review`

Para `phagocytosed`:
- 5+ comandos implementados e testados
- Distribuído via `uv tool install hbn` (futuro)

## Histórico de transições

| Data | De | Para | Motivo | Decisor |
|---|---|---|---|---|
| 2026-05-02 | n/a | under-analysis | Entrada inicial no bootstrap E1 do Radar | Codex CLI, sob spec Opus |
| 2026-05-02 | under-analysis | under-analysis | Reescrita E1.1 (Codex — análise template) | Codex CLI |
| 2026-05-02 | under-analysis | under-analysis | Análise profunda Opus — recomenda promoção a candidate em 2026-05-04 | Claude Opus 4.7 (Frente 2) |



> "O risco de dependências é grande e a queda de performance pode ser concreta em sistemas concretos. Desenvolvedores puristas desistiriam de usar o useHBN pelo simples preconceito de estar acumulando dependências. A ideia é retirar dependências e compilar. Enquanto a primeira (Tree-sitter) trabalhar com Rust e código otimizado, isso (Typer) pode virar uma caixa de pandora. As próprias IAs vão entregar tecnologia e visualização rica sem os custos de colocar isso no projeto. As IAs vão ler código puro, não precisam de coisas ricas. Logo, limpar o ambiente e focar em melhorias incrementais sucessivas, mesmo nos microssegundos, será fundamental para a sustentação da tecnologia. Precisamos de uma base sólida, robusta, auditável, sem perdas estéticas que farão a saída ao usuário final ser mediada pela própria IA como interface, não precisando isso no terminal."


**Implicação técnica para CLI hbn**: usar `argparse` (stdlib, zero deps) ou Click puro (1 dep, BSD-3, zero transitivas) em vez de Typer. Decisão final fica para o prompt unificado ao Codex após análise das 5 tecnologias.

**Reentrada permitida** se: (a) filosofia evoluir; (b) surgir variante zero-deps de Typer compatível com type hints; (c) o paradigma de IA-como-interface for invalidado e terminal voltar a precisar de output rico.

## Referências

- [Documentação oficial](https://typer.tiangolo.com/) — tutorial, exemplos, conceitos
- [Repositório GitHub](https://github.com/fastapi/typer) — MIT License
- [Click (base de Typer)](https://click.palletsprojects.com/) — entender fundamentos
- [Sebastián Ramírez (tiangolo)](https://github.com/tiangolo) — perfil do mantenedor
- [Comparativo CLI Python (2024-2026)](https://realpython.com/comparing-python-command-line-parsing-libraries-argparse-docopt-click/) — argparse vs click vs typer
- [Cyclopts (alternativa emergente)](https://github.com/BrianPugh/cyclopts) — para revisão futura

---
Texto público: AGPLv3.
