---
titulo: Model Context Protocol (MCP)
slug: model-context-protocol-mcp
categoria: conhecimento-estruturado
estado-na-origem-maio-2026: convergence-mapped
data-entrada: 2026-05-02
proxima-revisao-planejada-em-maio: 2026-06-02
licenca-target: usehbn (AGPLv3)
licenca-tecnologia: MIT (especificação) + MIT (SDKs oficiais)
hbn-track: knowledge
audiencia: ambos
revisao-humana-pendente-em-maio: false
---

> **HISTÓRICO — fonte limpa, não é regra vigente.** Original de maio: sha256 `aa823bae3cfaac0f02460fe697e0a68b80e91bf9aa542f085400f63a10fb6a53`. 13 linha(s) retiradas por privacidade e separação do histórico privado; 3 referência(s) de estado datada(s) para evitar leitura como atual. Veja [AVISO](../AVISO.md).


# Model Context Protocol (MCP)

## Por que está no radar


## Resumo da tecnologia

MCP (Model Context Protocol) é um **protocolo aberto** publicado pela Anthropic em novembro/2024 para padronizar como modelos de linguagem se conectam a fontes externas de contexto (arquivos, APIs, bancos de dados, ferramentas).

Arquitetura cliente-servidor:
- **Servidor MCP**: expõe três tipos de capacidade — `resources` (dados read-only com URI), `tools` (funções invocáveis com side-effect), `prompts` (templates parametrizados).
- **Cliente MCP**: aplicação host (Claude Desktop, Claude Code, IDEs com MCP support) que descobre servidores via configuração e roteia chamadas.
- **Transporte**: stdio (processo local) ou SSE/HTTP (remoto).

SDKs oficiais em Python, TypeScript, Java, Kotlin, C#. Adotado por Claude Desktop, Claude Code, Cline, Continue.dev, Zed; ecossistema com ~200 servidores em 2026 (filesystem, git, databases, GitHub, Slack, etc.).


Licença: especificação MIT, SDKs MIT.

## Convergência com os 10 princípios useHBN

| # | Princípio | Convergência | Justificativa |
|---|---|---|---|
| 1 | Preservar antes de transformar | sim | MCP é leitura sobre dados existentes; não força reescrita do underlying. Servidor MCP expõe os arquivos `.md` e `.json` do useHBN sem alterá-los. |
| 2 | Documentar antes de executar | sim | Recursos MCP têm `description` obrigatória; tools têm schema JSON. Auto-documentação por design. |
| 3 | Testar antes de refatorar | sim | Servidores MCP são processos isoláveis testáveis com mock client; SDK Python tem `MCPInspector` para debug interativo. |
| 4 | Explicar antes de automatizar | sim | Modo `resources` é inerentemente read-only — IA explica/responde com base em contexto, não age. Encaixe direto. |
| 5 | Humano no controle por padrão | sim | Cliente MCP precisa **autorização explícita** para conectar a servidor; cada `tool call` pode exigir aprovação. Match perfeito com workflow Cowork. |
| 6 | Toda evolução deve ser reversível | sim | Servidor MCP pode ser desligado sem afetar dados subjacentes. Versionamento da especificação é semântico. |
| 7 | Nenhuma tecnologia fagocitada perde sua identidade | sim | MCP é camada *sobre* dados — VBA continua VBA, Markdown continua Markdown, expostos via URI. Identidade intacta. |
| 8 | O protocolo importa mais que a ferramenta | sim | MCP **é protocolo**, não framework. Múltiplas implementações concorrem; padrão aberto. Encaixe arquitetural ideal. |
| 9 | Frameworks são descartáveis; princípios são permanentes | sim | Implementação trocável (SDK Python, TS, etc.); especificação estável. Lock-in baixo. |
| 10 | Segurança e não-regressão > velocidade | parcial | Modelo de segurança ainda em maturação: validação de servidor, sandbox de tools, escopos de permissão são responsabilidade do cliente. Risco se host não implementar bem. |

**Convergência média: 9/10 sim, 1/10 parcial, 0/10 não.** Uma das tecnologias com encaixe mais forte da matriz inteira.

## Divergências e riscos

- **Maturidade do modelo de segurança**: especificação delega muito ao cliente; servidor mal-escrito pode vazar dados sensíveis (contexto integral de arquivo, p.ex.).
- **Dependência da Anthropic** como mantenedora primária da especificação (mitigado por adoção multi-vendor crescente).
- **Performance em recursos grandes**: ler arquivo de 10MB via MCP cria context bloat; precisa estratégia de paginação/projeção.
- **Ecossistema jovem**: ~200 servidores em 2026, mas qualidade variável; auditar antes de adotar.

## O que precisa para avançar de estado

Para `convergence-mapped`:
- Testar em Claude Desktop (cliente MCP nativo) e validar latência + isolamento
- Definir política de redação: nenhum servidor MCP pode expor `.hbn/readbacks/` sem consentimento explícito (proposta D — capsule fields)

Para `candidate`:

Para `phagocytosed`:

## Histórico de transições

| Data | De | Para | Motivo | Decisor |
|---|---|---|---|---|
| 2026-05-02 | under-analysis | under-analysis | Reescrita de conteúdo (Opus análise individual) | Claude Opus 4.7 (Frente 2) |

## Referências

- [Especificação oficial](https://modelcontextprotocol.io/) — protocolo, schemas, exemplos
- [Repositório GitHub (specification)](https://github.com/modelcontextprotocol/specification) — MIT License
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)
- [Anúncio Anthropic (nov/2024)](https://www.anthropic.com/news/model-context-protocol)
- [Lista de servidores](https://github.com/modelcontextprotocol/servers) — ~200 implementações
- [MCP Inspector (debug tool)](https://github.com/modelcontextprotocol/inspector)

---
Texto público: AGPLv3.
