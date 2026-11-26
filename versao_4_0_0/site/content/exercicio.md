+++
title = "Exercício dos alunos"
template = "page.html"
[extra]
state = "EM CONSTRUÇÃO"
+++

**Estado: DECIDIDO como formato; roteiro EM CONSTRUÇÃO.** Obrigado a quem ajudou a transformar um protocolo de máquina em algo utilizável por pessoas. Este exercício foi pedido pelo titular na série 9, respostas 1–8. Ele é para universitários de qualquer área, com um projeto real de cada aluno, em português ou inglês. A ferramenta `hbn` de verificação ainda não existe. O teste completo com uma pessoa real ainda não foi feito (decisão 0011, item 3).

## Sete partes

1. **Estude a v4.** Leia a porta de entrada, os estados e o Entreviste-me r17. Separe regra aprovada de visão.
2. **Prepare a entrada e configure a conversa.** No lançamento, há instalador para Mac Apple Silicon e Linux ARM: obtenha o binário correspondente no Release, confira o arquivo e rode `usehbn instalar` e `usehbn verificar`. Em Windows e Linux x86_64, use o `.zip` manualmente até a primeira Quarta: confira assinatura e hash e siga o roteiro. Veja o [passo a passo de instalação](/instalar/). Diga o nome e a família da IA, idioma, objetivo e pasta autorizada. No navegador ou celular sem disco, guarde a conversa manualmente. Não entregue dados de terceiros sem autorização.
3. **Faça a entrevista.** Use a variante adequada abaixo. Fale livremente antes das séries. No final, guarde as decisões e o pedido completo de construção.
4. **Construa a primeira versão.** Entregue o pedido completo a uma IA agente construtora, ou à mesma IA com esforço maior, e salve o resultado na pasta escolhida.
5. **Peça avaliação.** Outra IA, com esforço alto e de família diferente da construtora, avalia o material integral e registra achados e limites.
6. **Peça avaliação adversarial e faça a v2.** Uma terceira IA de outra família questiona e melhora a avaliação; depois a construtora recebe um pedido explícito de v2 com os pareceres. Mudanças após os pareceres exigem nova revisão para declarar o novo conteúdo revisado.
7. **Leia e avalie.** Leia a v2, preencha a autoavaliação em arquivo e **envie você mesmo** o material e a proposta à coordenadora pelo canal combinado pela turma. A IA não envia por você.

**Família** é a organização que treinou o modelo da IA; trocar o nome do programa ou escolher outro modelo da mesma organização não cria outra família.

Fontes: série 9, respostas 1–8; Entreviste-me r17 §§2–4, 7b, 9 e 12.2; `usehbn/assets/INICIO.md` da Árvore Estável; decisão 0011, item 3. Os prompts abaixo são **modelos editoriais para o exercício**, não novos textos aprovados do r17.

## Entrada com instalador e registro em disco — variante EM CONSTRUÇÃO

Depois de `usehbn instalar`, abra o arquivo `usehbn/INICIO.md` na pasta do seu projeto e siga o prompt de entrada que ele contém. Essa é a variante de disco derivada do r17; ela traz o aviso do §3.2 para registro em disco **sem a ferramenta `hbn`**. Confirme que a IA conseguiu ler o r17 integral e a `NOTA-DE-ESTADO.md` indicados no arquivo. Se não conseguiu, entregue esses textos à IA e declare o limite. `usehbn verificar` reconfere a instalação local, mas não avalia a entrevista nem os pareceres. O instalador `usehbn` não instala a futura ferramenta de verificação `hbn`.

**EM CONSTRUÇÃO — derivado do r17; não é o texto definitivo para colar do §12.2.** Fonte desta variante: `06-arvores/estavel/usehbn/assets/INICIO.md`.

## Entrada no navegador ou celular — variante EM CONSTRUÇÃO

Antes de colar o bloco, tenha o {{< repositorio config caminho="blob/main/versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md" texto="Entreviste-me r17 integral" />}} à mão. Esta variante adapta o `INICIO.md` para uma conversa sem acesso ao disco. **EM CONSTRUÇÃO — derivado do r17; não é o texto definitivo para colar do §12.2.**

```text
usehbn

Quero usar o Entreviste-me para esclarecer meu projeto. Você é [IA e família]; meu idioma é [PT/EN]. Este é um prompt de entrada derivado e EM CONSTRUÇÃO. A palavra "usehbn" sozinha não carrega o protocolo numa IA comum. Peça que eu cole o Entreviste-me r17 integral (versao_4_0_0/02-regras/protocolo/MODULO-ENTREVISTE-ME-r17.md); diga se conseguiu ler tudo. Se não couber ou não conseguir ler, declare que o protocolo completo não foi carregado.

Não há acesso ao disco nesta conversa. Mantenha um bloco REGISTRO que eu possa copiar; diga que nada foi salvo no meu aparelho. Apresente o aviso do r17 §3.2:
✅ HBN ACTIVE (não verificado — só nesta conversa) — useHBN ativo nesta conversa. Ele organiza e confere, mas não grava nada no seu aparelho: guarde o bloco REGISTRO que vou mostrar. As conferências finais são suas.
Marque qualquer outro símbolo permitido com "(não verificado — só nesta conversa)" e explique seu sentido. Sem a ferramenta hbn, nunca emita 🤝, 🟢 nem 🔵; os nove marcadores sem condição continuam proibidos. Não anuncie biometria, revisão automática nem selo da ferramenta.

Primeiro, peça que eu conte com minhas palavras o que quero fazer e para quem. Guarde minha fala literalmente; não comece série com intenção vazia. Conduza séries de até 50 perguntas, incluindo 2 ou 3 para melhorar a entrevista, no máximo quatro por bloco. Antes de cada bloco, diga em duas linhas o que já foi decidido e o que o bloco decide. Cada pergunta tem A recomendada com motivo, B, C e D viáveis e E livre. Explique efeitos e trocas; não presuma escolha nem aceite silêncio como resposta. Se faltar conhecimento, proponha aprofundamento; posso aceitar, adiar ou pular, e meu risco deve ficar registrado nas minhas palavras. Separe fala literal, interpretação e autorização.

Antes de entregar, prepare a revisão integral da mesma versão por duas outras IAs de famílias diferentes entre si e da construtora. Mostre cada prompt para eu salvar antes do envio; não o sobrescreva. Sem disco, cópia na tela não vira revisão automática. Ao final, entregue decisões, dúvidas e pedido completo de construção, com o que não verificou. Se eu disser "sair do usehbn", encerre o protocolo, mostre o REGISTRO para eu guardar e diga os limites da conversa.
```

## Configuração mínima

Registre na conversa: projeto e público; IA e família; idioma; pasta de trabalho ou ausência de acesso ao disco; três famílias diferentes para construção e as duas revisões; como serão guardados os prompts, versões e pareceres. Trocar o nome de um produto não cria outra família. Fonte: série 9, respostas 2–4 e 7; r17 §9.

## Prompt 1 — construção

```text
Construa a primeira versão do meu projeto com base no pedido completo e nas decisões anexas. Identifique sua família, o que recebeu, o que fez, os arquivos criados e o que não verificou. Não invente decisões. Salve a versão e um relato na pasta combinada; se não puder escrever, entregue o conteúdo para eu salvar. Preserve os dados pessoais do projeto.
```

## Prompt 2 — avaliação

```text
Você é a primeira revisora, de família diferente da construtora. Leia o pedido, as decisões e a versão integral. Aponte o que confere, o que não confere e o que não pôde verificar, com evidência por arquivo ou trecho. Classifique os achados; destaque qualquer falha alta de segurança. Registre sua família e se conferiu os hashes. Não altere a versão construída. Entregue um parecer para o aluno guardar.
```

## Prompt 3 — avaliação adversarial

```text
Você é a segunda revisora, de terceira família. Leia o mesmo pacote integral e o parecer anterior. Questione premissas, procure omissões e casos adversos; registre evidência por arquivo ou trecho, gravidade, limites e se conferiu hashes. Não altere o material. Entregue parecer independente para o aluno guardar.
```

## Prompt para a v2

```text
Leia a v1 e os dois pareceres integrais. Produza uma v2 que responda, ponto por ponto, aos achados, sem apagar decisões do aluno. Mostre o que mudou e o que ficou pendente. Salve em versão separada e diga o que não verificou. A v2 é novo conteúdo: não declare aprovação por pares sem nova revisão dela.
```

## Modelo de autoavaliação do aluno

```text
Projeto e objetivo:
Curso/turma (se eu quiser informar):
IA construtora e família:
IA revisora 1 e família:
IA revisora 2 e família:
Pasta/arquivos entregues:
O que a entrevista esclareceu:
Decisões minhas que a v2 preservou:
O que a v2 melhorou, com evidência:
O que permanece incerto ou não verificado:
Limites éticos, de dados e de segurança observados:
O que eu faria diferente:
Minha proposta de conteúdo e nota, com justificativa:
Data em que eu próprio enviei à coordenadora:
```

**Envio:** o aluno preenche, lê e envia. Fonte: série 9, resposta 8. Licença da v4: AGPLv3.

**Fonte primária:** `versao_4_0_0/08-historia/entrevistas/serie-009.md`; roteiro: `versao_4_0_0/06-exercicio-dos-alunos/EXERCICIO.md`.
