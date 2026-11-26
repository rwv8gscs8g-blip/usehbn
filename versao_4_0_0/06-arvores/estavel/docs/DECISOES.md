# Decisões de implementação

**EM CONSTRUÇÃO.** Escolhas da construtora dentro do contrato [J2/R17](FONTES.md), sem criar novas regras humanas.

| Escolha | Motivo e alternativa | Consequência e evidência |
|---|---|---|
| Dois crates; cliente HTTPS só no instalador | Separar regras locais de transporte; alternativa: um único crate | Teste dinâmico chama todos os comandos do núcleo com APIs de rede bloqueadas; `usehbn/tests/core_commands.rs` |
| JSON de entrada estrito | Preservar todos os campos e recusar desconhecidos; alternativa: interpretar texto livre automaticamente | Não julga qualidade semântica nem autentica fala; `series.rs`, `reviews.rs`, `core_cli.rs` |
| Livro JSONL compatível com Python | Manter registros do dossiê; alternativa SQLite exigiria migração não prevista em J2 | Trava estável separada, corrente inteira verificada e troca atômica; `storage.rs`; sem transação conjunta com entregas |
| `quando` e identidades explícitos | Não transformar relógio e nomes declarados em autenticação | Não implementa assinatura/âncora externa; compatibilidade com campos existentes |
| Criação exclusiva e nomes simples | Evitar sobrescrita e ambiguidades entre sistemas; alternativa permitir nomes arbitrários | ASCII, sem caminhos pessoais/absolutos/recuos; 32 MiB por arquivo/livro é limite técnico desta entrega |
| Tabela de modelos em dados | Família depende da origem, não do programa | Localização sob árvore protegida pelo guard (b); a aplicação desse guard depende da integração da árvore |
| Varredura heurística antes do pacote | Parar suspeitas, sem mandar dados à rede | Pode recusar texto inocente e deixar passar dado sensível não reconhecido; não é atestado de privacidade |
| Hash do pacote sobre manifesto de nomes, tamanhos e hashes | Identificar bytes integrais sem circularidade | Pareceres usam pacote atual; alterações exigem nova revisão; prompts mantêm cópia integral |
| Sem recuperação destrutiva automática | Arquivo órfão é evidência após queda entre entrega e livro | Retomar por leitura e comparação; nunca apagar ou sobrescrever revisões para reutilizar numeração |

Testes podem refutar cada comportamento. Eles não substituem revisão externa, ensaio em outro sistema ou decisão humana. Licença: [AGPLv3](../LICENSE).
