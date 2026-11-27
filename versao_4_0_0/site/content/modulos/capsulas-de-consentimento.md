+++
title = "Cápsulas de Consentimento"
template = "page.html"
weight = 27
[extra]
state = "VISÃO"
rail_done = "Há um modelo histórico, sem esquema ou código vigente."
rail_now = "Decidir com o titular quais dados exigem consentimento."
rail_next = "Provar redação, revogação e licença antes de uso real."
+++

**Estado do módulo: VISÃO.** O original de maio é **HISTÓRICO** e não virou esquema ou código vigente. Ele existe, mas contém exemplos e referências internas de outro projeto; por privacidade, a cópia byte a byte fica no arquivo histórico privado. sha256 do original: 7fdb0845ebf62c815fe4969490a3ffe3c80d93be38c4e9687a6dbd643d149546. Fonte: MAPA-V4-COMPLETA.md, §1 A2, item 2.14, §2 A2, item 2.14 e §4.

## O que existe hoje

O texto CAPSULAS-DE-CONSENTIMENTO.md, §§ “Estrutura da cápsula” e “Ciclo de vida”, propôs uma unidade de transferência com conteúdo, evidência, redação, consentimento, licença e hashes, em quatro estágios. Isso é proposta histórica; o mapa registra expressamente que não há esquema nem código da cápsula (MAPA-V4-COMPLETA.md, §1 A2, item 2.14). O esquema de “HBN Consent Record” da v3 trata de consentimento de contribuição, outro assunto (mapa, §2 A2, item 2.14).

## Como se liga aos outros módulos

Na **VISÃO**, uma cápsula poderia registrar a passagem de resultado público de [Fagocitose](/modulos/fagocitose/), receber candidato do [Radar](/modulos/radar/) e apresentar prova à [Auditoria Cruzada](/modulos/auditoria-cruzada/). [Segurança](/modulos/seguranca/) trataria da fronteira técnica. Fonte histórica: CAPSULAS-DE-CONSENTIMENTO.md, § “Conexão com outros módulos”. O módulo de Marcadores aprovado não deu ao ✅ o mesmo sentido do original das Cápsulas; o conflito está aberto (MAPA-V4-COMPLETA.md, §2 A2, itens 2.02 e 2.14).

## Para onde vai

Um ciclo deve decidir com o titular qual unidade precisa de consentimento e o que pode ser publicado. Outro deve definir um formato mínimo e casos negativos de redação, revogação e licença. Só depois cabem protótipo, testes e uso real. A assinatura e os quatro estágios do texto histórico não são garantias operacionais da v4. A V4 pública usa AGPLv3 conforme série 9, resposta 13; isso não decide licença de material recebido.

## Linha de evolução

1. **Feito:** Há um modelo histórico, sem esquema ou código vigente.
2. **Próxima Quarta:** Decidir com o titular quais dados exigem consentimento.
3. **Depois (VISÃO):** Provar redação, revogação e licença antes de uso real.

## Onde está no código

{{< repositorio config caminho="versao_4_0_0/05-modulos/capsulas-de-consentimento/VISAO.md" texto="Visão do módulo" />}}. Os caminhos de visão não atestam uma ferramenta executável pronta.

## Como contribuir

Cada versão é preparada por uma construtora, revisada por duas famílias diferentes da construtora, submetida ao “aprovado” do titular e observada nas Quartas para melhoria contínua (série 6, respostas 2 e 5; série 9, resposta 12). **Contribuidor:** pode propor um caso público sem dados privados, um esquema simples, teste de vazamento, regra de revogação ou análise de compatibilidade de licença, com fontes e limites (série 9, resposta 15).

*Licença: AGPLv3 para este texto público; fontes históricas conservam sua licença própria.*
