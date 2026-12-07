# Da fundação à quarta exúvia

**HISTÓRICO** para v0.3, v2 e v3. **DECIDIDO / EM CONSTRUÇÃO** para a transição pública da v4. A seção "Nascimento em 07/12/2026" registra os atos feitos; as demais descrevem o plano e não afirmam que os outros atos no GitHub aconteceram.


## Nascimento em 07/12/2026: a exúvia feita no lugar certo

**O que o titular pediu (07/12/2026, literal):**
> "A primeira coisa é lançarmos a versão no local certo para que possa nascer certo e sair dos erros."
> "As IAS só podem escrever onde é autorizado. Existe um conjunto de módulos, existe protocolo de livro razão tudo. ATEN:CAO IA você evolua o protocolo e submeta-se a ele."
> "Realize a exúvia e mande-me a nova versão em usehbn.org com todas as atualizações e controle do github."

**O que é a exúvia, pelo conceito do protocolo:** a versão nova nasce numa pasta própria que contém tudo. O ponteiro `.hbn/active-version` indica qual pasta vale. A casca anterior nunca é apagada: vira história. O objetivo é **captar tudo de bom das versões anteriores e melhorar a si mesma, com o humano no controle**.

**O erro que esta entrada corrige:** de novembro até 07/12, a v4 foi construída **dentro** da pasta da v3 (`versao_3_0_0/docs/`), em oficinas espalhadas, e nunca nasceu como versão ativa. Era o mesmo erro que a v3 tinha registrado: escrever fora da versão ativa e deixar uma exúvia pendurada.

**O que foi feito, com o "aprovado" do titular para cada ato público:**

| Ato | Resultado |
|---|---|
| Cópia antes de mover | O repositório anterior foi copiado inteiro, verificado e guardado no Glacier. |
| usehbn.org | Passou a servir o site da v4, com a faixa "Versão em validação" em todas as páginas. |
| Repositório anterior | Renomeado para `usehbn-historico`, **intacto**: v0.3, v2 e v3 preservadas como história. |
| Repositório da v4 | O repositório da validação passou a se chamar `usehbn`. Este é o repositório ativo, e `.hbn/active-version` aponta para `versao_4_0_0`. |
| Links do site | O site e o código passaram a ser lidos no mesmo lugar: os links do site apontam para este repositório. |

**O que ainda falta para o lançamento v4.0.0:** a seção "Sequência consolidada de transporte e publicação", abaixo, continua valendo para os passos não feitos:
- a assinatura do titular nesta autorização;
- o manifesto;
- as regras de proteção do `main` e o HBN Shield ligado;
- o pacote, os binários e o Release;
- tornar o histórico privado e arquivado, depois de avisar o projeto que o usa.

As frases abaixo que dizem "repositório novo" passam a significar este repositório.

## O que cada exúvia trouxe

| Versão | Contribuição e lição | Fonte histórica |
|---|---|---|
| v0.3 — Honest Foundation | Reuniu princípios, papéis, guards, testes e revisão entre famílias. A entrada cresceu e passou a consumir contexto demais; a transição seguinte registra esse diagnóstico, sem que esta construção repita as medições. | `versao_2_0_0/TRANSICAO.md`, “Por que houve exúvia” e “O que mudou”. |
| v2 | Consolidou especificações e propôs BOOT curto, resumo de estado e orçamento de entrada. Nunca foi ativada; deixar a mudança pendurada produziu superfícies concorrentes. | `versao_2_0_0/TRANSICAO.md`, “O que mudou”; `versao_3_0_0/TRANSICAO.md`, “O fato”. |
| v3 | Acrescentou trava de versão quente, BOOT-LOCK, bloqueio de exúvia pendente e contrato explícito da membrana. A existência do mecanismo não prova por si só que toda a bateria ou todo o CI funcionava. | `versao_3_0_0/TRANSICAO.md`, “A resposta”; mapa de origem §1/A3, 3.04–3.12. |
| v4 | Nasce num repositório novo, com Entreviste-me como porta humana, os quatro textos aprovados intactos, visões dos demais módulos, mapa de estados, história limpa, licença AGPL-3.0-only e guards próprios. Recuperar não promove código antigo sem prova. | Plano v3 §§1–4, 6–7; plano v4 §§D, H–I; decisões 0009, 0011 e 0012. |

As fontes e suas impressões digitais estão em [FONTES](01-estado/FONTES.md) e na [ponte](90-ponte-legado/INDICE.md). Os caminhos da tabela identificam o repositório histórico privado; não são dependências locais da v4.

## O que fica verificável em público

O repositório anterior ficará **privado e arquivado**. O aviso no About serve apenas ao titular. Em público ficam os trechos internalizados: [NOTICE](../NOTICE), derivado do aviso de 06fd36c e atualizado para AGPL-3.0-only pela decisão 0012; quatro textos da decisão 0009; decisões e séries limpas em [08-historia](08-historia/README.md); e os sha256 da ponte. O hash permite comparar bytes quando se tem uma cópia; não dá acesso ao original privado e não prova sozinho sua autoria. Fontes: plano v4 §I, M2; série 9, resposta 24; decisão 0012, item 4.

Forks públicos antigos, se existirem, não são controlados por este repositório. A consulta de leitura para saber se existem precisa acontecer **antes de tornar o antigo privado**; não foi feita nesta construção. Fonte: plano v4 §I e parecer Anthropic da rodada 5, M2.

## Ponto de verificação do Credenciamento

**PENDENTE — não verificado nesta construção.** Antes de trocar o endereço, o titular avisa o outro chat sobre os links que passarão a apontar para a v4. Esse chat confirma se a adaptação evita rupturas e travamentos. A publicação do protocolo não altera o `.usehbn-snapshot/` do projeto. O nome Credenciamento aparece como o primeiro resultado do uso objetivo do protocolo; nenhum conteúdo interno é publicado aqui. Fontes: série 9, respostas 14 e 25; plano v3 §4; plano v4 §§A.1 e I, N6.

## Sequência consolidada de transporte e publicação

1. Conferir o ponto acima; consultar forks; inventariar as cópias conhecidas. A busca anterior de remotos citada no plano vale só para o Credenciamento; não prova o estado de todas as cópias.
2. Retirar o domínio do Pages antigo, trocar o remoto da cópia local antiga, renomear o repositório, **torná-lo privado e depois arquivá-lo**. Nenhum arquivo é escrito no antigo para acrescentar aviso.
3. Transportar as entregas aprovadas ao novo repositório, conferindo hashes antes e depois. Gerar o manifesto, preencher a autorização, executar a busca de privacidade em toda a v4 e mostrar o resultado ao titular. Ele confere e assina.
4. Fazer o primeiro envio assinado, incluindo `.github/` e o modelo de issue protegido. Logo depois, antes de Release ou Pages, aplicar o ruleset ativo do `main`: pull request obrigatório, check `HBN Shield / conferir` exigido, zero aprovações de conta, sem envio direto, com **Restrict deletions** e **Block force pushes**, sem lista de contorno. Configurar a regra de nomes de ramos para `main` e `quarta/*`; o Shield confere o prefixo do ramo de origem do PR. Ensaiar que outro ramo é recusado e que tentativas de apagar `main` e de envio forçado falham. O administrador ainda pode desligar a regra; esse ato precisa de registro.
5. Montar uma única vez o pacote reprodutível. O titular assina o pacote e as somas dos binários; a publicação usa esses bytes. Publicar o Release, ligar Pages e o domínio, conferir o que está no ar e ativar HTTPS assim que o certificado estiver pronto.

Fontes: plano v4 §§A–C, G–I; rodada 5, Anthropic, pontos baixos 1–3. A sequência acima aplica H e I sobre as frases antigas de A: não há arquivo público do histórico, nem proteção adiada até depois do Release. O ensaio e os atos remotos não foram executados nesta construção.

**Conta única, decisão 0012.** O titular cria um ramo `quarta/*`, abre pull request e o mescla após Shield verde, pareceres exigidos e autorização assinada. O ruleset exige zero aprovações de conta; a assinatura do titular faz o papel da revisão. No primeiro envio, o candidato confere a si mesmo; apagar e recriar `main` reabre esse limite. O ensaio deve incluir um envio que altera `hbn-shield.yml` e outro workflow chamado “HBN Shield”; a conferência no envio detecta, mas só a proteção no servidor com assinatura impede a entrada. Configuração e ensaio remoto não ocorreram nesta oficina. [Contrato dos workflows](../.github/workflows/CONTRATO.md).

## Assinaturas e continuidade

O titular assina no próprio terminal, sem agente com a chave carregada; a IA não lê nem usa sua chave privada. A raiz mantém `.hbn/operators/titular.pub` e `allowed_signers`, principal `titular`. A cópia em `.hbn/operators/` desta versão é proveniência; a confiança operacional parte da raiz e do `main` confiável. Fontes: plano v3 §3; plano v4 §§B–C.

| Objeto | Namespace SSHSIG |
|---|---|
| Autorização da exúvia e mudanças protegidas | `usehbn-exuvia` |
| `usehbn-v4.0.0.zip` | `usehbn-pacote` |
| `SHA256SUMS` dos instaladores | `usehbn-binarios` |

A impressão digital pública é `SHA256:M7I0BUdYFErvGQjp+tL016D9j89pFQ5wS0qgbi/D6KQ`. O canal externo de conferência previsto é o LinkedIn; o site vindo do mesmo GitHub não é um canal independente. Ainda não se declara que essa publicação externa ocorreu. Fonte: plano v4 §§B e I.

Troca planejada de chave: a antiga assina a nova. Sem a antiga, o desenho conserva uma marca permanente de ruptura; não se inventa continuidade. Perda, vazamento e recuperação ainda exigem o rito humano aplicável, sem uma IA substituir a chave sozinha. Os procedimentos completos da futura ferramenta não estão implementados pelos guards desta entrega. Fontes: plano v4 §B; [série 7, respostas 3 e 4](08-historia/entrevistas/serie-007.md); especificação r11, D.6–D.7.

AGPL-3.0-only — [licença integral](LICENSE); o histórico mantém a licença com que foi publicado.
