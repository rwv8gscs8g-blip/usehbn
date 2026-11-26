# Verificação da Árvore Estável

**EM CONSTRUÇÃO.** Evidência local da construtora OpenAI; não é revisão independente. Fonte de requisitos: [FONTES](FONTES.md). A saída detalhada da execução anterior está em [EVIDENCIAS.txt](EVIDENCIAS.txt).

| Conferência | Resultado observado |
|---|---|
| `cargo test --offline --locked` na oficina C6-final em 24/11 | **71 testes passaram**, 0 falhas, 0 ignorados; 22 biblioteca instalador + 2 CLI + 2 integração CLI + 45 núcleo; doc-tests sem casos |
| `python3 -m unittest discover -s scripts -p 'test_construir.py' -v` em C6-final | **3 testes passaram**: padrão genérico aceito, caminhos com nome recusados, raiz e home exatos recusados sem diferenciar caixa |
| `cargo clippy --offline --locked -- -D warnings` na execução anterior | **Exit 0, sem avisos**; não reexecutado nesta atualização |
| `python3 scripts/construir.py build` em C6-final | **Exit 0** após corrigir falso positivo; Mac arm64 (`aarch64-apple-darwin`); SHA-256 do executável `8eafee6fcd1568b302fbb7cafb880cebfacf62b431c5e7e2fccce222c8be9370`; `.tmp/` ausente depois |
| `cargo fmt --all -- --check` na execução anterior | **Exit 0**; não reexecutado nesta atualização |
| Livro do dossiê, somente leitura, execução anterior | **349 registros conferidos pelo Rust**, incluindo 3 alvos/hashes `null`; retrato identificado em EVIDENCIAS |
| Dependências do lock, execução anterior | **Nenhum crate faltou no cache**; 151 externos; 29 scripts de montagem lidos, conforme [DEPENDENCIAS](DEPENDENCIAS.md) |

Na primeira tentativa em C1f, cinco testes do instalador falharam porque o binário reaproveitado em `target/` tinha `CARGO_MANIFEST_DIR` da oficina C1e. Após `cargo clean -p usehbn`, o mesmo comando recompilou o pacote no caminho atual e todos os 71 testes passaram (saída 0). Em C6-final, a primeira montagem compilou, mas recusou o próprio executável por encontrar o texto genérico `/users/~/`; a verificação agora exige um componente de nome e a segunda montagem passou. Ambiente atual: `aarch64-apple-darwin`, `rustc 1.99.0 (b940084d7 2026-09-28)`, `cargo 1.99.0 (5f94df478 2026-08-27)`. Rust 1.89 é o mínimo declarado no manifesto, não uma execução testada. O script [construir.py](../scripts/construir.py) fixa `--offline --locked`, remapeia caminhos de compilação, registra rustc e usa temporários dentro da árvore apenas durante o comando, apagando-os ao terminar mesmo se o comando falhar. `target/` permanece local e deve ser excluído antes de copiar a pasta. Na montagem de release, o script recusa caminhos locais no executável e imprime seu SHA-256.

## O que os negativos cobrem

- R17 §2/4: intenção vazia, ordem da fala, inventário de canais omitido, adesão incompatível, mais de 50 perguntas incluindo melhoria, mais de 4 por bloco, duas linhas obrigatórias, cinco alternativas, A justificada, B–D viáveis declaradas, E vazia, pré-seleção, silêncio, explicação solicitada, explicações técnicas e perguntas finais de melhoria. Confirmação de interpretação é tipada e separada da fala; recusada/correção não avança. Hash preserva espaços e exclui só a quebra final.
- R17 §9.3: parecer ausente/inválido, pacote mudado, famílias repetidas/da construtora/desconhecidas, alto de segurança, médio incompatível com ok, qualquer devolver com duas revisoras, duas aprovações com três sem alto de segurança, autor desconhecido, baixo após três ciclos e recebimento incompleto/inventado de partes.
- J2 J1.2(e): referências falsas de pergunta/resposta, série sem registro, bytes alterados, falta de fonte; a lista organiza dados e não julga mérito técnico.
- J2 J1.4: classes pelo caminho, preservação de prefixo, caminhos de escape, nomes ambíguos, links simbólicos, último elo divergente, corrente adulterada, trava já ocupada, leitores concorrentes durante troca atômica, falha de troca preservando livro e texto recebido que nunca é executado. Numeração usa os arquivos e o livro; não reutiliza lacuna ainda conhecida no histórico.
- J2 J1.3: saídas normais e de erro de todos os comandos do núcleo têm o aviso obrigatório e não reproduzem marcadores reservados recebidos nos dados.
- Instalador: pacote sintético com README da Estável instala; sem ele ou apenas com caminhos antigos, nada fica instalado. O teste cruza os links relativos de `INICIO.md` com os documentos exigidos e os de `INICIO.en.md` com os destinos esperados; detecta alteração de um byte no arquivo instalado. `INICIO.en.md` ainda não é instalado: seu `README.en.md` exige inclusão em `ENTRY_DOCUMENTS` antes disso. A NOTA é citada por frase literal em `INICIO.md`, sem link Markdown; mudar essa frase exige ajustar o teste. O caminho público `verificar` ainda depende de pacote real assinado pelo titular.
- Caminhos do núcleo: `hbn/` em pasta temporária absoluta funciona mesmo sob um ancestral que seja link; link em `hbn/` ou abaixo é recusado com o componente indicado.

O teste `absolute_system_temp_directory_is_accepted` foi exercitado por `cargo test` direto. `construir.py test` define `TMPDIR` dentro da árvore e, no macOS, não percorre o caminho `/var` para `/private/var` desse caso.

## Prova dinâmica de ausência de rede

`usehbn/tests/core_commands.rs` executa entrevista, pedidos, pareceres e conferir-pasta, com sucesso e recusas, sob uma biblioteca que intercepta `socket`, `connect`, `sendto`, `sendmsg` e `getaddrinfo`. Cinco controles negativos chamam essas APIs e cada um termina com código 97; os comandos do núcleo terminam conforme o esperado sem disparar o monitor. O teste passou no Mac deste ensaio. A biblioteca não faz uma conexão real para testar o bloqueio.

É evidência dos fluxos executados e das APIs instrumentadas. Não cobre chamadas diretas ao sistema, todo código futuro, Windows ou execução real no Linux. No Windows, a suíte desse monitor falha explicitamente por ausência de implementação. O instalador usa rede quando `instalar` é chamado; não foi chamado com rede nesta entrega. A revisão dos scripts de dependências tem escopo distinto da ausência de rede durante comandos do núcleo.

## Limites que permanecem

Não executados: revisão por Google/Anthropic desta correção; aprovado do titular; publicação, Release, assinaturas/notarização; instalação real por HTTPS ou com ZIP real assinado; montagem e assinatura do binário Linux ARM; ensaios Windows/Linux; usuário real; integração do guard (b) na árvore final; garantias A–G da ferramenta; ataques concorrentes de outra conta/processo trocando diretórios ancestrais; recuperação após desligamento físico; auditoria integral de código transitivo/toolchain; busca online de vulnerabilidades. A prova Linux ARM depende do transporte pelo titular; [EVIDENCIAS.txt](EVIDENCIAS.txt) registra apenas uma montagem Mac anterior. A revisão de dependências foi local, sem rede.

As alternativas viáveis, clareza dos exemplos, metadados de canais, origem e autoria permanecem declarações para revisão, não fatos autenticados. Referências a uma nova versão do módulo e seu pedido de revisão são campos obrigatórios, mas o núcleo não comprova que esses arquivos externos foram construídos. Livro e entregas não formam uma transação única. A varredura de privacidade é heurística. A corrente pode ser refeita por quem puder escrever toda a pasta.

Confiança: alta nos resultados locais descritos; limitada para segurança fora dessas condições e para promoção. Estado permanece **EM CONSTRUÇÃO**; critério em [ESTADO](../ESTADO.md). [English](VERIFICACAO.en.md).

## Conferência da entrega

Na execução anterior, 182 links locais e 12 links dos modelos de instalação resolveram na sobreposição de leitura. Não foi feita consolidação real nem validação automática de âncoras. Todos os textos PT têm par EN. Na correção atual, a busca por caminhos pessoais fora de `target/` não encontrou ocorrências. O binário não integra esta entrega de fontes.
