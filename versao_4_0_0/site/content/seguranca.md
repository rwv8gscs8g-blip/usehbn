+++
title = "Segurança em degraus, do jeito que você precisar"
template = "page.html"
[extra]
state = "EM CONSTRUÇÃO"
+++

Comece só conversando. Depois, quando houver um repositório, acrescente registro, revisão e travas em etapas. Cada degrau mostra seu alcance e seu limite.

**Guards da v4: EM CONSTRUÇÃO. Escada: proposta editorial.** Estes controles foram desenhados para o repositório v4. Outro projeto precisa adaptá-los e testá-los antes do uso. Fonte: [manual dos guards](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/guards/README.md).

**EM CONSTRUÇÃO.** A implementação técnica é `versao_4_0_0/guards/`; esta página a explica e não substitui sua regra. Os testes internos da construção dos guards não equivalem à revisão por duas famílias ou à assinatura do titular. Fonte: `guards/README.md`, abertura e “Testes e limites”; `05-modulos/seguranca/VISAO.md`.

## Controles da v4 · em construção

| Guarda | Protege | Ligado por padrão? | Como habilitar no repositório v4 |
|---|---|---|---|
| Escopo da versão quente · **EM CONSTRUÇÃO** | Recusa escrita Git fora da v4 e caminhos inseguros | No runner, quando o hook ou CI o executa | Instale os hooks locais e execute `bash versao_4_0_0/guards/hbn-guards-runner.sh` no pre-commit. |
| Mudanças protegidas · **EM CONSTRUÇÃO** | Exige autorização nova assinada para regras, guards e outros caminhos protegidos | No runner, quando executado | Configure o hook de commit e o CI confiável conforme `guards/README.md`; a assinatura é feita pelo titular. |
| Manifesto · **EM CONSTRUÇÃO** | Confere caminhos e SHA-256 do conjunto Git | No runner, quando executado | Gere o manifesto no transporte; o runner o confere. |
| Privacidade · **EM CONSTRUÇÃO** | Procura padrões de caminho pessoal, e-mail, token, chave e sessão | No runner; também há modo de conferência anterior à assinatura | Use `bash versao_4_0_0/guards/hbn-guards-runner.sh --privacy-only --repo .` na árvore final. O titular confere o resultado. |

## Proteção de nomes

**Decisão 0012, itens 5–6:** o titular mantém no repositório as impressões SHA-256 assinadas e guarda uma lista legível só na sua máquina, fora do repositório. A cobertura inclui **todas as máquinas, todas as máquinas virtuais, o usuário local e a conta pessoal**. Nenhum nome é registrado aqui. A lista local serve também à busca de termos que a lista de impressões não cobre. Fonte: `guards/README.md`, “O que é conferido”.

O arquivo de impressões já contém as impressões SHA-256 geradas pelo titular na própria máquina, com cobertura conferida contra a lista legível local. Essa lista fica fora do repositório. Antes de assinar, o titular ainda executa `--privacy-coverage` com a lista local e `--privacy-only` na árvore final. As impressões não usam segredo: quem já tem um palpite pode calcular seu SHA-256 e confirmar se está na lista pública. O titular aceitou esse limite na série 10, pergunta 5. Padrões e impressões não atestam a ausência de todo identificador; veja o {{< repositorio config caminho="versao_4_0_0/guards/README.md" texto="manual dos guards" />}}.

## Gabarito da v3 (HISTÓRICO)

| Guarda | Protege | Ligado por padrão? | Como habilitar na v4 |
|---|---|---|---|
| Suíte e baterias da v3 (`run-guard-tests`, `adversarial-battery`, `jaula-adversarial-battery`) | O inventário histórico registra 391 casos (K~) e 94 burlas; não houve nova execução dessas cópias. | Não | Não se habilita na v4. As cópias limpas estão em `guards/origem-v3/`. |

O portão de CI da v3 **nunca ficou verde**. Os números históricos não comprovam os guards da v4. Fontes: mapa do estado, itens 3.02–3.05; `guards/origem-v3/README.md`.

**Limite:** o hook local depende da instalação; o CI confiável repete as verificações. A busca por padrões não prova ausência de todo segredo. Estes guards foram desenhados para o repositório v4; outro projeto precisa adaptar e testar sua própria política, sem afirmar proteção automática. Fonte: `guards/README.md`, “Uso”, “O que é conferido” e “Verificação antes da assinatura”.

## Escada proposta de segurança progressiva

Esta organização em níveis é **proposta editorial**, não uma regra aprovada. Fontes: briefing de design, acréscimo 1; `guards/README.md`; Entreviste-me r17 §§3, 7b e 9; especificação de segurança r11, “Estado”.

| Nível | O que se faz | Alcance e limite |
|---|---|---|
| 0 — modo consultivo | Entrevista no navegador ou celular, sem disco local | A pessoa ganha clareza, mas precisa guardar o registro e colar o pedido integral em duas outras IAs, de outras empresas, para a revisão. Afirmações são “não verificadas” fora da conversa. |
| 1 — registro e pares | Guarda pedido, versão e dois pareceres de famílias diferentes | Há rastreabilidade humana; sem a ferramenta `hbn`, o resultado é “revisado sem a ferramenta hbn”, sem selo mecânico. |
| 2 — guards em construção | Prepara hooks e CI confiável do repositório v4 | Quando executados, barram as classes de alteração programadas no commit/CI; não provam que todo comportamento de IA foi correto. Outro projeto precisa adaptar. |
| 3 — assinatura em construção | Titular assina atos protegidos e pacote no rito previsto | Acrescenta autorização criptográfica nos caminhos definidos; não substitui revisão nem conferência humana. |
| 4 — ferramenta futura | `hbn` com autoria verificável, barreira, bastão e confirmação biométrica | **DESTINO:** ainda não existe; as garantias A–G da especificação r11 não estão em vigor. |

## Como evoluir

Uma proposta de guard traz falha reproduzível, teste negativo, caso legítimo aceito e limite declarado. Passa por duas famílias revisoras diferentes da construtora e pelo titular; as Quartas apresentam o que foi feito e o que segue pendente. Fonte: `CONTRIBUA.md`, “Proponha uma trava”; série 9, resposta 12. A primeira Quarta e o teste completo com pessoa real ainda precisam de prova (decisão 0011, item 3).

## Segurança deste site

Sem fonte, CDN, análise ou script externo. A CSP é enviada por meta: `default-src 'self'; script-src 'none'; style-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'self'; form-action 'none'`. No GitHub Pages, esta página não controla cabeçalhos HTTP; `frame-ancestors` não funciona em meta. Fonte: plano J2, §J2.5. A CSP reduz superfície de carregamento; não é uma garantia sobre o código do protocolo.
