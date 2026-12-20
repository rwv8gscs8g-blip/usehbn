+++
title = "Entreviste-me"
template = "page.html"
weight = 11
[extra]
state = "PRONTO"
rail_done = "Texto aprovado pelo autor. Automação em construção."
rail_now = "Usar a entrevista para validar os princípios e módulos."
rail_next = "Conferir o registro e a retomada das decisões."
+++

**Clareza é a linguagem de programação do mundo moderno.**

Você explica o que quer realizar. A IA ajuda a descobrir o que ainda precisa ser decidido, compara caminhos possíveis e usa cada resposta sua para formular a próxima pergunta.

## Como começar no chat

Com o protocolo disponível para a IA, diga **usehbn**. Se já souber por onde começar, inclua o assunto e o módulo na mesma mensagem.

> Utilize o protocolo usehbn para o desenvolvimento do meu site. Sei o que ele precisa fazer, mas não domino segurança, criptografia nem banco de dados.

A IA parte do que você já explicou. Organiza a conversa em **séries de até 50 perguntas**, cada uma sobre um tema que exige uma decisão objetiva. Antes de perguntar, explica o que a resposta vai mudar na solução.

**Entrevistar exaustivamente é esclarecer tudo o que influencia a decisão, para que você possa partir para a prática ou para que a IA possa começar a construção com segurança e sem erros.** Se duas perguntas bastarem, a série termina em duas.

## Uma pergunta, cinco alternativas

Você recebe uma pergunta por vez, com cinco alternativas clicáveis no próprio chat.

- A alternativa **“A”** traz a melhor solução técnica viável na avaliação da IA e o motivo da recomendação.
- **As alternativas “B”, “C” e “D”** apresentam três outros caminhos viáveis para abordar o problema. Cada um traz uma perspectiva diferente e amplia sua visão das possibilidades. A IA explica o ganho e o limite de cada caminho para que você possa tomar uma decisão informada.
- A alternativa **“E”** permite incluir uma ideia nova, combinar soluções ou reconstruir a pergunta. Suas próprias palavras fazem parte da resposta.

Você pode escolher, pedir explicações, mudar de ideia ou interromper a entrevista. Com sua autorização, a IA pode começar a construir com as informações parciais que você já forneceu e deixar as questões em aberto para as próximas séries de perguntas. Você também pode preferir aprofundar a entrevista antes de iniciar a construção.

**A sua intenção é o que realmente importa.** A IA terá sempre como foco captar essa intenção, apresentar a melhor solução viável para o que você quer alcançar e oferecer outras alternativas para você decidir.

Se perceber que falta domínio do tema, a IA oferece **“Apresentar mais explicações sobre o tema”**. Essa ação abre novas perguntas para esclarecer as alternativas. A decisão original continua em aberto.

## Quero desenvolver um site

*Luis Mauricio Junqueira Zanin, autor do useHBN, em depoimento revisto para esta apresentação.*

> Imagine que uma pessoa queira construir um site. Ao conversar sobre segurança, criptografia e bancos de dados, a IA percebe que ela não domina esses assuntos. É aí que a entrevista se aprofunda. A IA faz novas perguntas, esclarece as dúvidas e ajuda a pessoa a analisar as variáveis que influenciam a escolha da melhor solução para o seu problema.
>
> No desenvolvimento de software, por exemplo, o que a pessoa precisa saber sobre criptografia quântica? Qual banco de dados atende melhor ao projeto? Vale a pena adotar uma arquitetura *serverless*?

A IA também procura **antecipar problemas futuros para que você possa tomar decisões informadas e seguras no presente**. Imagine que um cliente encerre um contrato amanhã. O que deve acontecer com o acesso dos funcionários dele aos documentos que estão no seu site?

## “Explique-me mais sobre essas alternativas”

### Exemplo de segurança e criptografia

**“Se eu cancelar um acesso agora, um link enviado hoje cedo ainda vai funcionar?”**

Imagine um link válido por 24 horas, enviado às 9h. Às 11h, a pessoa perde a autorização. Se o site verificar apenas o prazo do link, ainda restarão **22 horas de acesso**. Se o bloqueio precisar ser imediato, o sistema terá de conferir a permissão atual a cada nova solicitação do documento. Revogar o acesso ao site não apaga as cópias já baixadas.

A criptografia resolve uma parte diferente do problema. O **TLS 1.3** protege a comunicação entre o navegador e o site. Cabe ao site decidir se aquela pessoa ainda pode abrir o contrato.

**“E a criptografia quântica?”** A distribuição quântica de chaves exige equipamentos especializados. Já a criptografia pós-quântica pode funcionar em computadores convencionais. Um exemplo é o **ML-KEM**, padronizado pelo NIST para estabelecer uma chave secreta compartilhada. Se os contratos precisarem permanecer sigilosos por dez anos, vale perguntar ao fornecedor quais proteções já oferece e como pretende atualizá-las ao longo desse período.

## Como o useHBN orienta a entrevista

A preencher

## O que funciona hoje

A preencher
