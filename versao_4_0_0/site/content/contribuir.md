+++
title = "Contribua"
template = "page.html"
+++

Uma contribuição começa por {{< proposta config texto="abrir uma issue de proposta" />}}. Diga para quem serve, o que acontece hoje, o que deveria mudar e que evidência sustenta a proposta. Pode ser texto, exemplo de uso, tradução, visão de módulo ou código. Issues em branco ficam desativadas. Fonte: decisão 0012, item 9; série 9, respostas 9 e 15; Entreviste-me r17 §§1, 4 e 9.

## Da proposta à adoção

1. Registre a intenção e as fontes. Separe fala literal, interpretação, hipótese e decisão. Não publique dados do seu projeto ou de terceiros sem autorização. Use os estados do mapa.
2. Prepare um plano com arquivos e efeito esperado. Quem planeja não implementa o próprio desenho. A construtora escreve em oficina com os caminhos finais e declara o que verificou.
3. Duas famílias de IA diferentes entre si e da construtora revisam o conteúdo integral da mesma versão. A família é a de quem treinou o modelo, conferida no registro; trocar o nome do programa não cria outra família.
4. Guarde os dois pareceres integrais. “Ok” significa sem achado alto ou médio. Baixos vão para a próxima versão; baixo aberto por três ciclos chega ao titular. Mudança depois dos pareceres exige nova revisão dos novos bytes.
5. O titular decide a adoção e autoriza o ato protegido. Seu aprovado não substitui parecer faltante. Sem a ferramenta `hbn`, declare “revisado sem a ferramenta hbn”; não emita selo mecânico de aprovação.

Fontes: r17 §§4, 7b.8, 9 e 14; decisão 0009. O arranjo de uma família que planeja, outra que constrói e duas revisoras de outras famílias foi decidido para este dossiê; sua extensão a todo projeto não foi decidida (r17 §9.1).

## Proponha uma trava que possa ser conferida

Para um guard, mostre uma mudança legítima aceita e uma violação recusada em repositório de teste, sem dados reais. Declare os limites. A regra técnica está em guards; o módulo de Segurança remete a ela. Mudanças nas áreas protegidas exigem autorização nova do titular com caminhos e hashes exatos, assinada no namespace `usehbn-exuvia`. Uma autorização usada não serve de novo. Fontes: plano v3 §3; plano v4 §§B, D e G.

Depois da issue, mudanças destinadas ao `main` usam ramos `quarta/*` e entram somente por pull request. O ruleset do `main` deve exigir o check **HBN Shield** para o SHA do PR, impedir envio direto, exclusão e envio forçado, e exigir **zero aprovações** de conta GitHub. A assinatura do titular cobre a autorização humana da mudança e faz o papel da revisão de conta; os dois pareceres de famílias diferentes continuam exigidos pelo rito acima. O ruleset de criação de ramos deve permitir apenas `main` e `quarta/*`, sem lista de contorno. Os arquivos em `.github/`, inclusive o modelo de issue, são protegidos e entram no primeiro registro assinado. Configuração e ensaio no GitHub ainda não foram feitos. Fonte: decisão 0012, itens 3 e 9; {{< repositorio config caminho=".github/workflows/CONTRATO.md" texto="contrato dos workflows" />}}.

Consulte o {{< repositorio config texto="repositório do useHBN" />}} para conhecer o projeto. Para contribuir, {{< proposta config texto="abra uma issue de proposta" />}} no repositório.

## A Quarta

**DECIDIDO:** evolução e versões todas as quartas. O ciclo reúne pendências, lições, peso sobre o titular e uso de recursos. A primeira tarefa é o teste completo com pessoa real, ainda não feito. O módulo detalhado da Quarta continua **VISÃO**, e o antigo rito com horários fixos é **HISTÓRICO**. Fontes: série 9, resposta 12; decisões 0010 e 0011; mapa de origem §§1/A1, 1.33–1.36.

{{< proposta config texto="Abra uma issue de proposta" />}} com fontes e limites claros. O titular continua responsável pela autorização de publicar. A licença da v4 é AGPL-3.0-only; o histórico anterior conserva sua licença e fica privado e arquivado. Fontes: decisão 0012, itens 4 e 9; série 9, respostas 13, 18 e 24; plano v4 §I.

AGPL-3.0-only — [licença integral](@/licenca.md).


**Fonte:** `versao_4_0_0/CONTRIBUA.md`.
