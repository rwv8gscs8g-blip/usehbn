+++
title = "Exercício dos alunos"
description = "Da ideia inicial à versão entregue: entrevista, construção, duas revisões e autoavaliação."
template = "page.html"
[extra]
state = "DECIDIDO"
+++

**Tempo estimado:** 6 a 10 horas, em 2 ou 3 dias. É uma estimativa. Para universitários de qualquer área, com um projeto de fim de semestre. O texto de entrada está **EM CONSTRUÇÃO** e pode mudar em turmas futuras.

## Mapa de papéis

Use modelos de **três empresas diferentes**. Família é a empresa que treinou o modelo, não o nome do aplicativo. Você pode usar contas gratuitas.[1]

| Papel | Empresa (família) | Conversa |
|---|---|---|
| Entrevista | [empresa da revisora 1] | Nova conversa; aqui fica o REGISTRO. |
| Construtora | [empresa da construtora], diferente da entrevista | Nova conversa; recebe o PEDIDO FINAL, as decisões e o projeto inicial. |
| Revisora 1 | [empresa da revisora 1], a mesma da entrevista | Outra conversa nova, **sem colar a entrevista, o REGISTRO ou o contexto do plano**. Declare a troca: a família que entrevistou revisa, mas não constrói.[2] |
| Revisora 2 | [empresa da revisora 2], terceira empresa | Nova conversa; recebe o mesmo pacote integral da revisora 1. |

| Aplicativo | Empresa (família do modelo) |
|---|---|
| ChatGPT | OpenAI |
| Gemini | Google |
| Claude | Anthropic |
| Meta AI | Meta |
| DeepSeek | DeepSeek |
| Grok | xAI |
| Copilot (Microsoft), Perplexity e Poe | Depende do modelo escolhido. Confira a empresa que o treinou; se não souber, não use para revisar. |

## Antes da Etapa 1

**Preencha agora a coluna “início” da autoavaliação** abaixo e guarde-a sem mudar. Separe sua fala inicial, a descrição do projeto e a versão inicial, se houver. Se não havia versão inicial, registre “não havia” na parte 1 do arquivo de envio.[3]

**Não cole casos reais.** Descreva situações em termos gerais. Antes de **digitar a fala livre**, colar ou anexar material, retire nomes, documentos e contatos de terceiros, endereços, números de processo ou prontuário, leito, datas e idades exatas, locais, empresas, dados de saúde, valores e fotos que possam identificar alguém. No código, retire arquivos .env, chaves, tokens, dados reais de usuários, localização e nomes no histórico; envie só os arquivos necessários. Remova também autor, comentários, controle de alterações e outros metadados dos arquivos. Confira cada anexo antes de enviar à IA. Quando houver dados de pacientes ou assistidos, confirme com quem orienta o aval do campo, do comitê ou as exigências de sigilo profissional.[4]

Em contas gratuitas, o conteúdo da conversa pode ser usado para treino conforme as configurações do serviço. Verifique essas configurações antes de compartilhar. Você decide o que enviar. Guarde o material em lugar sob seu controle; a conversa não salva um arquivo no seu aparelho por si só.

Baixe o [arquivo bruto do Entreviste-me r17](https://raw.githubusercontent.com/rwv8gscs8g-blip/usehbn/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md): abra o link, use “Salvar página como…” ou “Baixar arquivo vinculado” e salve-o com extensão .md. O arquivo tem **613 linhas, cerca de 69 KB, e existe só em português**. **Anexe o arquivo** à conversa da entrevista; não cole seu texto. No navegador, valem os §§1–7b.5 e 9, na coluna “sem instalar”. Não se aplicam os §§8, 10, 11 e 12. Se a IA não conseguir ler o r17 inteiro, **pare e troque de IA**; não aceite o aviso ✅ nem comece a entrevista.[5]

## Etapa 1 — Entrevista

Abra a conversa da entrevista e anexe o r17. Depois, cole o texto de entrada. A fala livre vem antes das perguntas. Logo após a fala, a IA oferece um diagnóstico curto do projeto inicial, se houver, para orientar as perguntas; você escolhe colar, anexar ou não enviar. Esse diagnóstico não reescreve o projeto. Responda às séries sem deixar a IA escolher por você. Guarde o **REGISTRO final**, as decisões e o **PEDIDO FINAL**; não precisa copiar a conversa inteira.[6]

## Etapa 2 — Construção

Em conversa nova com [empresa da construtora], envie o PEDIDO FINAL, as decisões e o projeto inicial, se houver. Peça a **versão 1**. Para código, a IA propõe as mudanças; **você aplica e testa**. Confira as fontes de fatos técnicos antes de usá-los.[7]

## Etapa 3 — Duas revisões

Abra uma conversa nova para cada revisora. Envie às duas o mesmo PEDIDO FINAL, as mesmas decisões e a **versão 1 integral**. À revisora 1, **não envie** a entrevista, o REGISTRO nem o contexto do plano. Ela é da família da entrevista, mas não recebeu esse contexto: essa é a troca declarada. Nenhuma revisora pode ser da família construtora. Guarde os dois pareceres. Sem a ferramenta hbn, não há selo mecânico de aprovação.[2]

Se o pacote não couber, envie “parte 1 de N”, “parte 2 de N” etc., sem cortar frases. Identifique nome, versão, número e tamanho; termine cada parte com “fim da parte k de N”. **Para código, use um arquivo por parte, com o nome do arquivo.** Guarde separadamente, sem enviar às revisoras, a primeira e a última frase de cada parte; para código, a primeira e a última linha do arquivo. A revisora só dá parecer depois da última parte e começa repetindo esses trechos e cada linha de fecho. Compare a repetição com sua cópia. Se faltar parte, a repetição falhar ou a IA não mantiver tudo, o parecer não vale. Isso não prova a leitura do conteúdo entre os trechos.[8]

**Hashes** são códigos calculados a partir de arquivos para comparar versões. Neste exercício, os pareceres declaram “HASHES: não conferidos por ferramenta”; ninguém inventa um código.

## Etapa 4 — Ajuste e fechamento

Leia os dois pareceres. Se a versão 1 teve dois “ok” sobre o mesmo pacote, sem achado alto ou médio e sem falha de segurança aberta, ela pode ser a versão entregue; leve os achados baixos para a lista de pendentes. Se precisar ajustar, peça à construtora a **versão 2**. Se os pareceres discordarem, ela pergunta a você antes de mudar; você decide. Faça **no máximo uma nova rodada**, com as duas revisoras, sobre a versão 2 integral. Dois “ok” sobre a mesma versão, sem achado alto ou médio e sem falha de segurança aberta, fecham a revisão; achados baixos ficam registrados e não impedem “ok”. Se depois dessa rodada ainda houver achado alto ou médio, **pare**.[9]

A **versão entregue** é a última versão que tem os dois pareceres, ou a versão 2 identificada como **“ajustada, não revisada”**, junto com os pendentes. Associe cada parecer à versão que ele examinou. Não chame uma alteração posterior de revisada. Só com esses dois “ok” sobre a mesma versão, sem achado alto ou médio e sem falha de segurança aberta, registre: “revisado sem a ferramenta hbn (não verificado — só nesta conversa)”.[9]

## Autoavaliação — início e final

A coluna **início** é preenchida **antes da Etapa 1** e guardada sem mudar. Preencha a coluna **final** depois do trabalho. Para cada ponto, dê nota de 1 a 5 e escreva uma frase de evidência. Régua: **1 = vago; 3 = razoável; 5 = claro e com evidência**. Para “Qualidade da entrega” no início, avalie a versão inicial ou registre “não havia”.[3]

| Ponto | Início: nota 1–5 + evidência | Final: nota 1–5 + evidência |
|---|---|---|
| Clareza do problema |  |  |
| Público |  |  |
| Escopo |  |  |
| Decisões |  |  |
| Qualidade da entrega |  |  |
| Confiança para apresentar |  |  |

**O que mudou:** um parágrafo comparando início e final.

**Minha nota:** dê a si mesmo uma nota e justifique-a.

## Envio

Envie **você mesmo um arquivo único, no formato que escolher**. Só estas quatro partes são obrigatórias, nesta ordem:

1. Fala inicial e versão inicial; se não havia versão inicial, escreva “não havia”.
2. REGISTRO final da entrevista.
3. Versão entregue, com os dois pareceres correspondentes e a lista de pendentes; identifique as três empresas e qual versão cada parecer examinou.
4. Autoavaliação com início preservado, final, parágrafo e nota justificada.

**Linha de autoria recomendada:** “O que é meu: ___; o que foi produzido pela IA: ___”.[10]

**Assunto:** “[useHBN] Projeto final — Nome — Turma”. Exemplo preenchido: “[useHBN] Projeto final — Aluno 01 — TURMA-01”. Envie ao endereço da coordenação, com cópia para o professor, conforme as instruções da coordenação; prazo e turma vêm dela. A IA não envia por você.

## Prompts para copiar

### Texto de entrada

~~~text
EM CONSTRUÇÃO — texto de entrada do exercício, derivado do Entreviste-me r17.

Quero fazer o exercício do Entreviste-me. Anexei o arquivo r17. Siga estes passos, nesta ordem:

1. Leia o r17 anexado inteiro e diga se conseguiu. Se não leu inteiro, não mostre ✅, diga o limite e pare; trocarei de IA. Se leu, repita a primeira e a última linha do r17 para eu comparar com o arquivo. No navegador, valem os §§1–7b.5 e 9, na coluna “sem instalar”. Não se aplicam os §§8, 10, 11 e 12. O REGISTRO fica nesta conversa, não no meu aparelho.

2. Só depois de ler tudo, mostre exatamente este aviso: “✅ HBN ACTIVE (não verificado — só nesta conversa) — useHBN ativo nesta conversa. Ele organiza e confere, mas não grava nada no seu aparelho: guarde o bloco REGISTRO que vou mostrar. As conferências finais são suas.”

3. Comece cada resposta com “✅ HBN ACTIVE (não verificado — só nesta conversa) · Entreviste-me · série N, perguntas X–Y de Z”. Siga todos os avisos e marcadores dos §§3.2–3.3 do r17: os marcadores permitidos levam “(não verificado — só nesta conversa)”; nunca emita 🤝, 🟢, 🔵 nem os nove marcadores sem condição. Não alegue verificação automática. Ao sair, mostre “useHBN encerrado (não verificado — só nesta conversa). Ele foi um mecanismo de auxílio e validação; as conferências finais são suas. Copie o bloco REGISTRO abaixo: é a única cópia.”

4. Antes da minha fala livre, lembre-me de anonimizar dados pessoais de terceiros e informação sigilosa também no que eu digitar. Peça: “Conte com as suas palavras o que você quer fazer e para quem.” Guarde minha fala literalmente; se estiver vazia, peça de novo.

5. Logo depois da fala livre, ofereça um diagnóstico curto do meu projeto inicial, se houver, só para orientar as perguntas. Não reescreva o projeto. Repita o lembrete de anonimizar antes do anexo ou da colagem. Deixe-me escolher entre colar, anexar ou não enviar. Não presuma autorização. Neste exercício, essa oferta ocupa o lugar da pergunta de adesão do r17 §2: sigo com entrevista nova e revisão de pares.

6. Conduza uma série de até 50 perguntas, terminando com 2 ou 3 sobre a própria entrevista, com no máximo quatro por bloco. Antes de cada bloco, diga em duas linhas o que já foi decidido e o que o bloco decide. Cada pergunta traz A recomendada e explicada, B, C e D viáveis, e E livre, com efeito, exemplo, ganho e troca. Não pré-selecione; silêncio e “explique antes” não são escolhas. Separe minhas palavras, sua interpretação e minha autorização; confirme comigo as interpretações pendentes antes de encerrar.

7. Proponha encerrar quando objetivo, público, escopo, formato e critérios de aceite estiverem claros. Só eu encerro, escrevendo “encerrar”. Se eu escrever “pausa”, mostre o REGISTRO para eu guardar; para retomar, abrirei conversa nova, anexarei o r17, colarei este texto de entrada e o REGISTRO. Mostre o REGISTRO ao fim da série e no encerramento. Ele contém minha fala literal; para cada pergunta, enunciado, alternativas A–E como apareceram e minha resposta; e, separadas, suas interpretações das respostas E. Não invente hash nem número de linha que não calculou.

8. No encerramento, entregue decisões numeradas, dúvidas abertas e PEDIDO FINAL com: objetivo; público; escopo e fora de escopo; formato da entrega; critérios de aceite; decisões numeradas; dúvidas abertas com a instrução “a construtora pergunta, não decide”; material de partida. Mostre também o REGISTRO e o aviso de saída.
~~~

### Prompt de construção

~~~text
Você é a IA construtora, da família [empresa da construtora], diferente da entrevista e das duas revisoras. Leia tudo abaixo e construa a versão 1 a partir do projeto inicial, se houver, sem descartar material ou inventar decisões. Se houver dúvida aberta, pergunte-me; não decida por mim. Cite a fonte de fatos técnicos e marque o que não conferiu. Para código, proponha arquivos e mudanças; eu aplico e testo. Diga o que recebeu, o que fez e o que não verificou. Entregue a versão 1 integral para eu guardar. Não envie nada por mim.

=== COLE AQUI O PEDIDO FINAL ===
=== COLE AQUI AS DECISÕES ===
=== COLE AQUI O PROJETO INICIAL (ou escreva “não havia”) ===
~~~

### Prompt da revisora 1

~~~text
Você é a revisora 1, da família [empresa da revisora 1], a mesma empresa da entrevista, mas em conversa nova, sem entrevista, REGISTRO, contexto do plano ou memória persistente. Essa é a troca declarada. A construtora é [empresa da construtora] e a outra revisora é [empresa da revisora 2]. Leia o pacote integral; se faltar algo ou não conseguir manter tudo, diga isso e não dê parecer válido. Se vier em partes, depois da última repita a primeira e a última frase de cada parte (para código, primeira e última linha de cada arquivo) e “fim da parte k de N”. Confira aderência ao pedido, decisões e fatos técnicos com fontes. Não altere a versão. Abra com “VEREDITO: ok|devolver”. Classifique cada achado como alto, médio ou baixo; se for de segurança, diga “segurança”. “ok” exige nenhum alto ou médio. Diga o que verificou e seus limites. Escreva “HASHES: não conferidos por ferramenta”. Feche com “parecer sem a ferramenta hbn (não verificado — só nesta conversa)”.

=== COLE AQUI O PEDIDO FINAL ===
=== COLE AQUI AS DECISÕES ===
=== COLE AQUI A VERSÃO 1 INTEGRAL (ou partes numeradas) ===
~~~

### Prompt da revisora 2

~~~text
Você é a revisora 2, da família [empresa da revisora 2], diferente da construtora [empresa da construtora] e da revisora 1 [empresa da revisora 1]. Esta é uma conversa nova. Leia o mesmo pacote integral; se faltar algo ou não conseguir manter tudo, diga isso e não dê parecer válido. Se vier em partes, depois da última repita a primeira e a última frase de cada parte (para código, primeira e última linha de cada arquivo) e “fim da parte k de N”. Procure omissões, questione premissas e confira fatos técnicos com fontes. Não altere a versão. Abra com “VEREDITO: ok|devolver”. Classifique cada achado como alto, médio ou baixo; se for de segurança, diga “segurança”. “ok” exige nenhum alto ou médio. Diga o que verificou e seus limites. Escreva “HASHES: não conferidos por ferramenta”. Feche com “parecer sem a ferramenta hbn (não verificado — só nesta conversa)”.

=== COLE AQUI O PEDIDO FINAL ===
=== COLE AQUI AS DECISÕES ===
=== COLE AQUI A VERSÃO 1 INTEGRAL (ou partes numeradas) ===
~~~

### Prompt de ajuste

~~~text
Você é a IA construtora da família [empresa da construtora]. Leia a versão 1 e os dois pareceres integrais. Responda a cada achado e produza a versão 2 integral, sem apagar minhas decisões. Se os pareceres discordarem, pergunte-me antes de mudar; não consolide sozinha. Mostre as mudanças e os pendentes. Eu levarei a versão 2 a no máximo uma nova rodada das mesmas duas famílias. Não chame de revisada uma versão alterada sem dois pareceres sobre ela.

=== COLE AQUI A VERSÃO 1 INTEGRAL ===
=== COLE AQUI O PARECER DA REVISORA 1 ===
=== COLE AQUI O PARECER DA REVISORA 2 ===
~~~

Para a nova rodada, reutilize os prompts das revisoras, trocando “VERSÃO 1” por “VERSÃO 2” nos marcadores e enviando a versão 2 integral.

## Notas editoriais

[1] Contas gratuitas são uma possibilidade prática, não uma condição da decisão 0014; a cautela sobre treino orienta a escolha do que compartilhar.

[2] A decisão 0014, item 6, aplica ao exercício a troca de papéis descrita no r17 §9.1. A nova conversa da revisora 1 não recebe a entrevista.

[3] A decisão 0014, itens 9 e 10, fixa o início antes da entrevista e permite formato livre; “não havia” explicita a ausência de versão inicial sem inventá-la.

[4] A lista por área concretiza a anonimização exigida no item 3 da decisão 0014. Confirme exigências do campo, do comitê ou do sigilo profissional quando couber.

[5] O anexo e a parada quando a IA não lê todo o r17 vêm do item 8. Compare a primeira e a última linha repetidas pela IA com o arquivo; isso não prova que ela leu o meio. O roteiro no navegador aplica as seções indicadas do r17 sem simular instalação ou ferramenta.

[6] A oferta de diagnóstico curto ocupa, neste exercício, o lugar da pergunta de adesão do r17 §2; a fala livre continua primeiro.

[7] “Versão 1” nomeia a saída da construtora. Para código, a aplicação e o teste cabem ao aluno.

[8] A regra curta de partes adapta o r17 §7b.4 ao envio manual e ao código; a repetição das pontas não comprova a leitura do miolo.

[9] O item 7 da decisão 0014 limita a uma nova rodada. O r17 §9.3 exige dois “ok” sobre o mesmo conteúdo para o rótulo de revisão sem ferramenta.

[10] A linha de autoria é recomendada, não obrigatória; o item 9 da decisão 0014 exige apenas as quatro partes.

Fontes: [decisão 0014](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/decisoes/0014-exercicio-dos-alunos-com-o-entreviste-me.md), [série 12](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/08-historia/entrevistas/serie-012.md) e [Entreviste-me r17](https://github.com/rwv8gscs8g-blip/usehbn/blob/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md).
