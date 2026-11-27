+++
title = "Prova e limites"
description = "O que o useHBN já fez, o que vale hoje e o que ainda precisa de teste."
template = "page.html"
+++

## O useHBN já foi usado para escrever as próprias regras

Os ciclos 001 a 014 registram a lapidação de textos do protocolo. Isto é **evidência documental**, não prova de desempenho em uso real. [Fonte pública: 08-historia/RELATORIO-DOS-CICLOS.md](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/RELATORIO-DOS-CICLOS.md).

| Número | O que significa | Fonte pública |
|---|---|---|
| **27 pareceres · 18 devolveram** | Soma dos pareceres e vereditos dos ciclos 001 a 014; o ciclo 002 teve só um parecer. “Devolver” levou a correção ou nova rodada, não a uma medida de qualidade em usuários. | [Relatório dos ciclos, tabela 001–014](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/RELATORIO-DOS-CICLOS.md) |
| **6 ciclos completos** | Os ciclos 009 a 014 tiveram construção por outra família e dois pareceres documentados. O 015 está aberto, sem dois pareceres nem aprovado neste recorte. | [Relatório dos ciclos, 009–015](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/RELATORIO-DOS-CICLOS.md) |
| **3 famílias de IA** | Uma construiu e duas outras revisaram no arranjo documentado; a distinção é pela empresa que treinou o modelo. | [Entreviste-me r17, §9](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md) e [relatório, ciclo 009](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/RELATORIO-DOS-CICLOS.md) |
| **4 textos valem como regra** | Entreviste-me r17, Marcadores r7, Segurança r11 como gabarito e Como se usa r11, nos bytes aprovados e apenas no alcance do texto. | [Nota de estado](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md) |

**Data de referência: 27/11/2026.** A contagem acima é uma leitura editorial do relatório público. O livro de trabalho anterior é privado; o [livro público da v4](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/01-estado/livro-razao.jsonl) ainda não oferece uma âncora pública para essa contagem. Não apresentamos aqui um número privado como prova pública. Fontes: [relatório dos ciclos](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/RELATORIO-DOS-CICLOS.md) e [índice único, tema 08](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/05-modulos/INDICE-UNICO.md).

## O que vale hoje

O **Entreviste-me r17** organiza a fala livre, perguntas, pedido, revisão e limites. O procedimento de resposta a erro exige quatro itens quando a pessoa aponta uma divergência; os Marcadores r7 dizem que aviso pode ser usado. A especificação de segurança r11 vale **como gabarito**: aprovar seu texto não ativa as garantias da ferramenta que ela descreve. Fontes: [nota de estado](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md), [r17, §§4, 6 e 9](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md).

O **Credenciamento** é citado como primeiro resultado do uso objetivo do protocolo, conforme a [série 9, resposta 14](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/entrevistas/serie-009.md) e a [decisão 0012, item 7](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/decisoes/0012-serie-10-lancamento-da-v4.md). Seu conteúdo interno não está publicado aqui. Esta menção não é uma auditoria independente do projeto.

## O que está em obra e o que ainda não existe

- **Em construção:** o instalador usehbn e o núcleo em Rust, sem revisão por duas famílias nem aprovado da implementação. [Fonte: estado da Árvore Estável](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/06-arvores/estavel/ESTADO.md).
- **Em construção:** os guards da v4. Eles foram desenhados para este repositório; outro projeto precisa adaptá-los e testá-los. [Fonte: manual dos guards](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/guards/README.md).
- **Ainda não existe:** a ferramenta de verificação hbn, com autoria verificável, barreira, bastão e confirmação biométrica. Nenhuma garantia dela está em vigor. [Fonte: nota de estado](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md).
- **Ainda não demonstrados:** o teste completo com uma pessoa real e a primeira Quarta. [Fontes: nota de estado](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md) e [Entreviste-me r17, §2](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md).
- **Destinos, ainda sem operação demonstrada:** painel humano, radar validado, modo isolado com IAs locais, “dormir” e consolidar e exportação segura de lições. [Fonte: índice único dos 22 temas](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/05-modulos/INDICE-UNICO.md).
- **Ainda não publicado neste recorte:** o Release v4.0.0. A palavra “usehbn” sozinha não instala o protocolo numa IA comum; o texto definitivo curto para colar ainda falta. [Fontes: página de instalação](/instalar/), [r17, §§2 e 12](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md).

## O que cada caminho garante

| Caminho | Ajuda a fazer | Limite |
|---|---|---|
| Conversa no navegador, “modo consultivo” | Esclarecer intenção e preparar registro e revisão | Você guarda o registro e cola o conteúdo integral em duas outras IAs; não há conferência local automática. |
| Pasta com pedido, versões e pareceres | Deixar uma trilha que uma pessoa pode inspecionar | Sem hbn, o resultado declara “revisado sem a ferramenta hbn”; não recebe selo mecânico. |
| Guards da v4 no hook e no CI confiável | Barrar classes definidas de alteração no caminho normal do repositório | São em construção; o hook depende de instalação e quem tem acesso ao shell pode contorná-lo localmente. |
| Ferramenta hbn prevista | Conferir autoria, bastão e atos protegidos nos limites da especificação | É destino, sem garantias em vigor hoje. |

Fontes: [r17, §§2, 7b, 9 e 10](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md), [manual dos guards](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/guards/README.md) e [nota de estado](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/NOTA-DE-ESTADO.md).

O relatório público diz expressamente que os resultados das revisoras são **documentais**: não houve reprodução dos testes históricos, entrevista completa com pessoa real ou medição de tempo, custo e incidentes. [Leia os limites do relatório](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/RELATORIO-DOS-CICLOS.md).

[Lista completa do estado](/estado/) · [Como funciona](/como-funciona/) · [Segurança em degraus](/seguranca/) · [Experimente agora](/comece/)
