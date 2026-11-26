---
titulo: Como se usa o useHBN — explicação para apresentar
tipo: explicacao
versao: revisão 11
status: aguardando revisão do ciclo 014
data: 2026-11-23
autor: gpt-6-astra (família OpenAI), construtora
autor_versoes_anteriores: GPT-6 (família OpenAI), revisões 6 a 10; claude-opus-5-5 (família Anthropic), versões anteriores
fonte_da_ideia: titular, série 3, resposta 1 ("a pessoa possa dar um comando de terminal, baixar o aplicativo e começar a usar ou ter um processo que possa ir aderindo... Melhor será utilizar nas ferramentas baixadas ou fazer um plugin"); fala dos 22 temas, tema 02 ("algo como 'get usehbn' no Linux permitiria baixar o protocolo e começar a utilizá-lo")
fontes_desta_revisao: decisão 0004 (confirmação resumida na série 6, resposta 1); ciclo 008, G3.3 e G4.1; decisões 0006 e 0007; hbn/entrevistas/originais/serie-001-original.json a serie-007-original.json; ciclo 009, G9-4, A009-10, A009-11, A009-21, A009-22, A009-23 e A009-24; ciclo 010, G10-4, A010-4, A010-5, A010-6 e A010-9; ciclo 011, G11-3/A011-5 e G11-4; ciclo 012, G12-3, G12-4, A012-1, A012-5, A012-6 e A012-7; série 7, respostas 1 a 10, incluindo as perguntas 9 e 10 refeitas; ciclo 013, G13-1, G13-3, A013-1, A013-2, A013-4 e A013-5
---

# Como se usa o useHBN

## Em uma frase

O useHBN foi pensado para qualquer computador ou celular e para qualquer conteúdo: um site, um trabalho de aluno, um plano, um contrato, uma decisão. Está previsto funcionar com internet ou num lugar isolado, com IAs instaladas no próprio computador; **o modo isolado e a integração do useHBN com IAs locais ainda não existem**. Quem instalar o useHBN com **um comando**, quando esse caminho existir, terá registro em disco e as proteções da ferramenta disponíveis no seu sistema; quem não puder instalar usará o texto para colar na IA, também ainda não pronto, e guardará o registro num bloco da conversa. A partir daí, basta escrever **"usehbn"** em qualquer ponto da conversa: a IA passa a te entrevistar para deixar claro o que você quer, registra tudo com as suas palavras e manda o resultado para duas outras IAs revisarem antes de qualquer entrega. A frase **"sair do usehbn"** encerra o protocolo e prevalece sobre essa ativação, inclusive no plugin.

A fonte do requisito de verificação local é a fala literal do titular: **"A solução deve se resolver localmente."** (série 5, resposta 6; fonte no mapa ao final). No desenho da ferramenta, **nenhuma verificação depende de site ou serviço externo**: as conferências devem ocorrer no próprio computador, inclusive quando as IAs forem acessadas pela internet. Isso é requisito, ainda não uma garantia em funcionamento; a expressão "ou serviço externo" continua sendo leitura da orquestradora, não confirmação palavra por palavra da decisão 0004.

As escolhas da série 7 descritas abaixo ainda aguardam a revisão do módulo e o seu novo **"aprovado"**. A pergunta 1 confirmou os itens de forma; o programa Claude à parte na prática, a hora do relógio e as listas de comandos terão perguntas próprias numa série seguinte. As perguntas, alternativas escolhidas e textos literais estão nas [fontes da série 7](../../MODULO-ENTREVISTE-ME-RASCUNHO.md#13-fontes-literais-da-série-7).

## O caminho principal: instalar

> **Atenção: este caminho ainda não existe.** O comando, o programa e os plugins abaixo são o desenho aprovado, não algo que já se possa instalar.

### 1. Um comando

Com internet, no Terminal (Mac ou Linux) — **exemplo do que será**, ainda não disponível:

```
curl -fsSL https://usehbn.org/instalar | sh
```

(ou, no Mac, `brew install usehbn`; no Windows, um instalador). [o endereço e os nomes são exemplos]

Em computador isolado, a instalação deverá usar um pacote previamente levado ao computador, sem baixar pela internet durante a instalação. Esse pacote ainda não existe.

O comando:

1. instala o programa **hbn**, a ferramenta de verificação, assinada e notarizada;
2. procura as IAs já instaladas no computador e verifica, para cada uma, se há **canal direto** (o useHBN consegue chamá-la sozinho) ou se será **cópia na tela**; mostra isso para você;
3. instala em cada uma o **plugin useHBN**: o pedaço que ensina aquela IA a reconhecer "usehbn", conduzir o Entreviste-me e chamar a ferramenta;
4. mostra o que instalou e onde, e como desinstalar.

### 2. Entrar num projeto

Na pasta do projeto:

```
hbn iniciar
```

Isso cria a pasta visível `hbn/` (LEIA-PRIMEIRO, estado, livro-razão, entrevistas, decisões, revisões, entregas) e pergunta a quais partes do protocolo o projeto adere.

### 3. Usar no dia a dia

Na IA que você já usa, aberta na pasta, você escreve, por exemplo:

> "usehbn: quero fazer o site da minha clínica"

E acontece:

1. **✅ protocolo ativo**, com o aviso de que é um auxílio e de que a conferência final é sua.
2. **Fala livre**: a IA pede que você conte com as suas palavras o que quer.
3. **Séries de perguntas** (A recomendada, B a D, E livre), 4 por vez, explicando cada consequência; com botões quando a IA oferece botões, numa lista numerada quando não oferece.
4. Se faltar conhecimento num tema (segurança, por exemplo), a IA **avisa e propõe** uma série de aprofundamento.
5. Tudo fica gravado em `hbn/`, com as suas palavras.
6. No fim, duas IAs de outras empresas revisam **o texto integral**: pelo canal direto, o **hbn** chama sozinho; senão, mostra na tela "abra a IA X e cole este texto". Todo texto enviado é salvo antes. Você vê os dois pareceres por link, no chat.
7. Ato que não se desfaz (publicar, enviar ao GitHub público, apagar) só com o seu "aprovado": no Mac, com **Touch ID**, e a tela mostra exatamente o que você está aprovando; em Windows e Linux, você executa o ato (ou usa chave física, quando houver); no celular e no navegador, você sempre executa o ato.
8. As proteções valem quando a IA roda dentro de uma barreira que a impede de escrever fora do plano; sem essa barreira, a tela avisa: "a garantia cobre só o que passa pelo hbn".

### 4. Aderir aos poucos

Ninguém precisa adotar tudo no primeiro dia. **A validação de pares antes de qualquer entrega vale desde o primeiro dia**; o que vem aos poucos é a automação dela e as camadas extras:

| Etapa | O que a pessoa ganha | Comando (exemplo) |
|---|---|---|
| 1 | Entreviste-me, com validação de pares por cópia na tela | `hbn aderir entreviste-me` |
| 2 | Validação de pares automática pelo canal direto | `hbn aderir revisao-automatica` |
| 3 | Membrana: as IAs só escrevem nos caminhos autorizados pelo plano, com as áreas protegidas da ferramenta preservadas | `hbn aderir membrana` |
| 4 | Aprovação com biometria para atos sem volta (Mac) | `hbn aderir aprovado` |
| 5 | Evolução semanal (quartas) e os demais módulos | `hbn aderir evolucao` |

### Guardar as chaves, reencontrar livros e publicar

Cada chave pública — a ficha que permite conferir sua assinatura — entra no livro com seu "aprovado", com cópia no GitHub privado. No cadastro, a janela do sistema mostra a impressão digital da chave, e você a anota em papel; em caso de dúvida, vale o seu papel. Nenhuma IA escreve essa referência. É a alternativa **escolhida pelo titular na série 7, pergunta 3**.

Na troca planejada de Mac, inclusive antes de mandar o Mac ao conserto, você confere o código da chave nova nas duas telas, e o Mac antigo assina a nova com seu Touch ID. Se o Mac for perdido, a chave nova só entra com sua confirmação na janela do sistema do Mac novo, e o livro guarda para sempre a marca **"chave nova sem assinatura da anterior"**. Essa exceção à regra aprovada foi **escolhida pelo titular na série 7, pergunta 4**, e sua incorporação depende do novo "aprovado" do módulo. Se o Mac voltar do conserto sem passagem da chave, o caminho ainda vai ao titular: o preparo cita esse caso, mas a alternativa registrada no original não o explicita.

Se dois livros do mesmo projeto avançarem separados em duas máquinas, a ferramenta para, não junta nada e mostra onde se separaram. Com seu "aprovado", você escolhe qual continua; o outro fica guardado intacto. O que dele ainda valer entra no livro escolhido como registro novo, revisado. É a alternativa **escolhida pelo titular na série 7, pergunta 6**. A escolha é assinada pela chave da máquina em que você está decidindo, desde que esteja na ficha do livro escolhido, com assinatura da chave anterior ou com a marca **"chave nova sem assinatura da anterior"**; a ferramenta mostra qual chave está assinando. Isso foi **escolhido pelo titular na série 7, resposta 10**, repetida com cinco alternativas. Se essa chave não estiver na ficha do livro escolhido, a escolha fica bloqueada e vai ao titular; as respostas ainda não dizem como sair desse caso. O caso de livros que avançaram separados entre a máquina e o repositório continua pendente; a pergunta 6 tratou de duas máquinas.

Se uma quarta passar sem internet, o repositório privado recebe os ciclos quando a conexão voltar. O público espera a quarta seguinte: sai uma publicação só, com seu "aprovado" naquela quarta e a nota **"inclui a semana de [data], não publicada por falta de conexão"**. É a alternativa **escolhida pelo titular na série 7, pergunta 5**. Se a conexão voltar numa quarta, a publicação pendente sai nessa mesma quarta, com seu "aprovado", conforme a **resposta 9 da série 7**, repetida com cinco alternativas.

## O caminho sem instalar: para experimentar, para a aula e no celular

Para quem não pode instalar nada (um aluno no celular, alguém num computador da empresa):

- A pessoa abre uma IA comum no navegador ou no celular (ChatGPT, Gemini, Claude) e **cola o texto do Entreviste-me** (ainda não existe: é item de lançamento), ou usa uma versão já configurada (um GPT, um Gem, um Projeto do Claude chamado useHBN).
- Funciona a entrevista: fala livre, séries A a E, aprofundamento.
- O registro fica num bloco que a pessoa copia e guarda, porque nada é gravado no computador.
- A revisão de pares é obrigatória também aqui: a IA monta um **pacote com o conteúdo integral** (nunca um resumo) e as regras da revisão; a pessoa cola em duas outras IAs e cola de volta as respostas, que ficam no bloco REGISTRO. Se a colagem for cortada ou a revisora avisar que não consegue ler tudo, o pacote vai em **"parte 1 de N"** e assim por diante, com nome, versão, número e tamanho na identificação de cada parte, sem entregar a primeira e a última frase. Quem envia guarda uma cópia dessas frases num registro separado para comparar depois; esse registro não vai no pacote nem na lista de identificação enviada à revisora. Sem disco, quem envia guarda a cópia na própria conversa, num bloco separado marcado **"não colar na revisora"**. A IA construtora mostra à pessoa a comparação das frases devolvidas com essa cópia e declara que está conferindo o próprio envio. Essa conferência não é uma revisão independente. Cada parte termina com **"fim da parte k de N"**. A revisora só dá o parecer depois da última e repete a primeira e a última frase obtidas do conteúdo de cada parte e sua linha de fecho; se errar ou faltar uma delas, o parecer não vale. Isso mantém o conteúdo integral, mas não prova que ela leu o miolo; dividir não resolve se o pacote passar da memória total da IA. A divisão integral foi **escolhida pelo titular na série 7, pergunta 8**; a correção dos detalhes da conferência está indicada no mapa ao final.
- Com internet, a IA calcula a impressão digital com a ferramenta de execução de código que tiver: esse caminho roda na nuvem e depende de serviço externo; a disponibilidade em cada IA e plano não foi verificada. Em qualquer computador sem hbn, a IA que tem terminal pode usar o comando de impressão digital do sistema, localmente e sem nuvem. O parecer deve dizer **"conferido pelo comando do sistema, não pela ferramenta hbn"**. Como é a própria IA que roda o comando, isso não é prova forte: continua sem 🤝 e sem ato sem volta. É a alternativa **escolhida pelo titular na série 7, pergunta 7**.
- Sem o programa **hbn**, para autor conhecido, o resultado é **"revisado sem a ferramenta hbn (não verificado — só nesta conversa)"**, quando os pareceres atendem aos critérios do Entreviste-me, seção 9.3.2b; vale também quando as duas IAs conferiram as impressões digitais pela ferramenta de código, quando só uma conferiu ou quando nenhuma conferiu. A revisão serve para lapidar e decidir, sempre sem 🤝 e sem destravar ato sem volta. Com autor desconhecido, usa "revisado por duas famílias (autor desconhecido)" com o mesmo rótulo e limites.
- Os marcadores permitidos levam **"(não verificado — só nesta conversa)"**. 🤝, 🟢 e 🔵 nunca aparecem sem o programa **hbn**, e os nove marcadores sem condição escrita continuam proibidos; ✅ significa apenas **HBN ACTIVE**, não aprovação.

Em computador isolado, sem internet e sem o programa **hbn**, também vale o comando do sistema descrito acima, com a declaração no parecer. Se nenhum comando ou ferramenta calcular as impressões digitais, o pacote vai identificado com **`HASHES: não conferidos por ferramenta`**. O registro em disco leva **"(não verificado — sem a ferramenta hbn)"**; se ficar só no chat, leva **"(não verificado — só nesta conversa)"**. Continuam os limites: sem 🤝 e sem destravar ato sem volta.

Quando há hbn, o alcance do resultado "revisado por duas famílias (autor desconhecido)", além de nunca 🤝, ainda depende de decisão do titular em uma série seguinte; a série 7 não decidiu esse alcance; nenhuma consequência adicional é adotada aqui.

É a porta de entrada, não o caminho principal. Quem quiser a segurança real (registro em disco, conferência mecânica, Touch ID) instala.

## O que existe hoje e o que falta (com honestidade)

| Peça | Hoje |
|---|---|
| Entreviste-me como texto e regra | rascunho 10 revisado no ciclo 006, congelado em [aprovado-ciclo-006](aprovado-ciclo-006/MODULO-ENTREVISTE-ME-aprovado.md) e aprovado pelo titular na decisão 0006; rascunho 17 aguardando revisão do ciclo 014 |
| Marcadores como texto e regra | [rascunho 1 aprovado](aprovado-ciclo-007/MODULO-MARCADORES-aprovado.md) pelo titular na decisão 0006; rascunho 7 aguardando revisão do ciclo 014 |
| Entreviste-me com botões no Claude Code | uso registrado nas séries 1 a 7 deste dossiê, em `hbn/entrevistas/originais/serie-001-original.json` a `serie-007-original.json` |
| Texto do Entreviste-me para colar (navegador, celular) | não existe |
| Especificação de segurança da ferramenta | rascunho 4 aprovado pelas revisoras no ciclo 006, congelado; não nomeado no aprovado do titular; rascunho 11 aguardando revisão do ciclo 014 |
| Pasta `hbn/` e livro-razão com corrente | funcionando neste dossiê, escritos à mão por script, sem a ferramenta |
| Canais e papéis de OpenAI, Google e Anthropic | três famílias com canal direto registradas na série 6, resposta 2: neste dossiê, a partir do ciclo 009, a Anthropic entrevista e planeja, a OpenAI constrói, e Google e Claude novo revisam. A troca aceita foi: "Troca: a família de quem planejou revisa a execução do próprio plano." Estender esse arranjo a todo projeto não está decidido e segue para o titular em uma série seguinte; a série 7 não decidiu essa extensão. A partir do ciclo 010, para a revisão Anthropic, a decisão 0007 exige um programa `claude` separado, sem a conversa da orquestradora nem a memória da conta; não é uma nova verificação operacional dos canais |
| Construção na oficina | a construtora escreve na oficina com os caminhos do lugar final; a orquestradora copia sem mudar nenhuma letra, grava no livro a impressão digital antes e depois e confere os links no lugar final. Se algo mudar, para e avisa. É a alternativa escolhida pelo titular na série 7, pergunta 2 |
| Programa `hbn` (ferramenta de verificação) | não existe; será o primeiro código em Rust |
| Modo isolado e integração do useHBN com IAs locais de três famílias | não existem; previstos na decisão 0004 |
| Plugins para cada IA | não existem [não verificado: quais IAs aceitam plugins hoje e como] |
| Instalador de um comando | não existe |
| Touch ID com a tela mostrando o que se assina | não existe |

## Referências de auditoria e fontes

Este mapa guarda a rastreabilidade fora do texto de apresentação, como pede G11-4. As citações da série 7 são textos das alternativas escolhidas ou seus rótulos, não falas livres do titular; os originais preservam também as perguntas e as respostas. Os pontos escolhidos que antes eram propostas sem fonte anterior estão identificados acima por pergunta ([original da série 7](../entrevistas/originais/serie-007-original.json); [fontes literais no Entreviste-me](../../MODULO-ENTREVISTE-ME-RASCUNHO.md#13-fontes-literais-da-série-7); [preparo da série 7](preparo-serie-007/PREPARO-SERIE-007.md)).

| Trecho | Fonte e achado atendido |
|---|---|
| Em uma frase; entrada e saída; instalar; aderir aos poucos | Decisão 0002; série 3, resposta 1; série 4, resposta 11; ciclo 008, G3.3; ciclo 009, A009-24. Regras já descritas no [Entreviste-me aprovado](aprovado-ciclo-006/MODULO-ENTREVISTE-ME-aprovado.md), seções 1, 2 e 3. Os exemplos de instalação continuam indisponíveis. |
| Verificação local e fala literal | [Decisão 0004](../decisoes/0004-funcionamento-isolado-e-ias-locais.md), nota “Precisão”; [série 5 original](../entrevistas/originais/serie-005-original.json), resposta 6; ciclo 010, A010-5. “Ou serviço externo” continua leitura da orquestradora. |
| Escolhas novas e três perguntas pendentes | Série 7, pergunta 1, alternativa A; [decisão 0006](../decisoes/0006-aprovado-do-titular-entreviste-me-e-marcadores.md); série 6, resposta 5. Os itens 4, 6 e 10 do preparo não foram decididos nesta construção; a numeração interna saiu do corpo do guia (G12-4). |
| Guardar as chaves, reencontrar livros e publicar | Série 7, perguntas 3, 4, 6 e 5 e respostas 9 e 10, alternativas A; A009-12, A009-19, A012-5, A012-6, A012-7, A013-1, A013-2 e G13-1/A013-4. O [preparo, pergunta 4](preparo-serie-007/PREPARO-SERIE-007.md), alternativa A, diz **"Troca planejada"** e **"(vale também antes de mandar o Mac ao conserto)"**. Esse trecho fundamenta o caso antes do conserto; o original da resposta abreviou a alternativa. O preparo também cita **"Mac perdido, ou consertado sem passagem:"**, mas o original da alternativa não explicita o segundo caso; esse alcance vai ao titular, sem acrescentar senha. O bloqueio por chave ausente da ficha não ganha saída sem fonte: vai ao titular. A confirmação por janela e a marca de perda não são tratadas como já implementadas; o caso entre máquina e repositório continua pendente. |
| Pacote integral em partes | Série 7, pergunta 8, alternativa A; A009-25, A010-4, A012-1 e A013-5. Identificação sem as frases, registro separado de quem envia e linha de fecho seguem a correção de A012-1. A013-5 fundamenta o bloco **"não colar na revisora"** na conversa de quem envia, a comparação mostrada à pessoa e a declaração de que a construtora confere o próprio envio; isso não é revisão independente. A unidade do tamanho não foi definida nas fontes; o achado aponta essa dúvida, sem escolher uma unidade. A conferência não prova leitura do miolo. |
| Comando do sistema sem hbn e computador isolado | Série 7, pergunta 7, alternativa A; A009-18, A010-4 e G10-4. O comando não substitui a ferramenta hbn nem autoriza ato sem volta. |
| Código na nuvem, rótulos e limites sem ferramenta | Série 4, resposta 9; série 5, resposta 2; série 6, resposta 12; ciclo 009, G9-4, A009-10, A009-11, A009-22 e A009-23; [Entreviste-me r17](../../MODULO-ENTREVISTE-ME-RASCUNHO.md), seções 3.1, 7b.5 e 9.3. |
| Autor desconhecido e extensão do arranjo do dossiê | Série 6, respostas 12 e 2; A010-6 e A010-9. A série 7 não respondeu a esses dois pontos; seguem para série posterior, sem decisão nova. A troca citada é literal da [série 6 original](../entrevistas/originais/serie-006-original.json), resposta 2. |
| O que existe hoje; versões e canais | Decisões 0004, 0006 e [0007](../decisoes/0007-canal-da-revisora-claude.md); séries 1 a 7 nos originais; série 2, resposta 6; ciclo 008, G3.3/G4.1; ciclo 009, A009-21; G11-3/A011-5; pedido do ciclo 014. “A partir do ciclo 010” corrige o alcance temporal do canal, sem refazer teste operacional. |
| Oficina e cópia com prova | Série 7, pergunta 2, alternativa A; G9-1/A009-7. A cópia e a prova de transporte cabem à orquestradora; o estado transitório da construção fica nos registros do ciclo (G12-3). |
| Limpeza dos códigos no texto de apresentação | [Consolidação do ciclo 011](../revisoes/ciclo-011/CONSOLIDACAO-PROPOSTA.md), G11-4; G12-4 no [parecer Google do ciclo 012](../revisoes/ciclo-012/google-gemini.md); G13-3 no [parecer Google do ciclo 013](../revisoes/ciclo-013/google-gemini.md) troca "manifesto" por "lista de identificação enviada à revisora"; fontes mantidas neste mapa. |

**Fontes literais do complemento refeito da série 7 (A012-7 e A013-1):** as perguntas 9 e 10 foram feitas primeiro com 2 e 3 alternativas, contra a regra 4.3, e refeitas com cinco alternativas, com as mesmas respostas ([registro da série 7, “Perguntas 9 e 10 refeitas”](../entrevistas/serie-007.md#perguntas-9-e-10-refeitas-achado-a013-1-do-ciclo-013)). O [original](../entrevistas/originais/serie-007-original.json), bloco da linha bruta 5825 e respostas na 5826, registra a resposta 9 **"A A mesma quarta (Recomendado)"** e o texto da alternativa: **"Voltou na quarta: a publicação pendente sai nesse mesmo dia, com o seu aprovado. Simples; o público não espera mais uma semana. Troca: menos tempo para conferir o que acumulou."** Registra também a resposta 10 **"A A da máquina onde está (Recomendado)"** e o texto da alternativa: **"Assina a chave da máquina em que você decide, desde que ela esteja na ficha do livro escolhido (com assinatura da anterior ou com a marca "chave nova sem assinatura da anterior"); a ferramenta mostra qual chave assina. Uma máquina basta."** As alternativas não escolhidas e o campo livre E estão descritos na [seção 13 do Entreviste-me](../../MODULO-ENTREVISTE-ME-RASCUNHO.md#13-fontes-literais-da-série-7).

Os achados aplicados nesta revisão estão na [consolidação do ciclo 013 para a construção 014](../revisoes/ciclo-013/CONSOLIDACAO-PROPOSTA.md) e nos pareceres [Google](../revisoes/ciclo-013/google-gemini.md) e [Anthropic](../revisoes/ciclo-013/anthropic-claude.md).
