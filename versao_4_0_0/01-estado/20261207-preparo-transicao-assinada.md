HOT_VERSION: versao_4_0_0 | BOOT: versao_4_0_0/BOOT.md | CONFIRMACAO_DISCO: SIM

# Preparo da transição assinada — candidato local

Fonte humana: [decisão 0019](../08-historia/decisoes/0019-preparo-da-transicao-excepcional.md). Autoriza construir, testar e obter novas revisões; não autoriza aplicar a exceção antes da assinatura final.

## Desenho implementado

Um verificador separado examina somente um filho direto de `92fb335b19ec707f718d6ec67728eb7def8ce954`, enquanto HEAD continua nessa base. Não há fallback automático no verificador normal. A alteração normal é somente permitir `VALIDACAO.md` literalmente na lista da raiz.

O checkpoint contém nove arquivos revisados: identidade e sua assinatura, política, verificador normal com essa única alteração, verificador separado, preparador humano, suíte nova, documento do procedimento e integração da suíte no runner. Manifesto e uma autorização padrão nova, com sua assinatura, completam a árvore. Os demais trabalhos do site ficam preservados fora desse checkpoint mínimo.

Chave, impressão fixada, workflows, operadores, ponteiro, regras de acesso e autorização fundadora permanecem iguais à base. Não há remoção de arquivos, mudança de modo ou reescrita de histórico. O programa de conferência não assina, muda referências ou publica; lê objetos Git e executa primitivas do código antigo da base fixada, sem executar o código candidato extraído do Git.

## Privacidade estrita

A proposta preserva as regras anteriores e acrescenta 22 exceções da conta pública por caminho e três hashes dos bytes antigos de exemplos sintéticos. Dois desses caminhos públicos só apareceram na exportação histórica da base: o novo exercício já havia retirado essas referências. Foram mantidos os textos antigos, em vez de alterá-los para destravar o teste.

A exportação histórica com identidade assinada e essa política proposta passou na conferência completa de privacidade. Isso é teste da proposta, não aprovação pela política antiga. O ato excepcional precisa reconhecer e autorizar essa adoção exata; não há exceções livres ou de pastas inteiras.

## Revisão e assinatura

O pacote de revisão vincula caminhos, modos e hashes dos nove arquivos, incluindo o preparador que será executado pelo titular. Cada parecer deve identificar sua família, o mesmo hash de pacote e um veredito único; parecer reprovador, repetido ou de outro pacote é recusado. A origem real das consultas permanece nas evidências, sem afirmar que o parser certifica um modelo remoto.

O preparador congela os bytes e exige o hash comunicado no chat antes do modo de assinatura. Somente o titular, em terminal interativo, executa esse modo. O único comando humano prepara duas assinaturas: autorização padrão das mudanças e ato excepcional. Ele cria o objeto Git local e o manifesto sem avançar HEAD ou enviar algo.

O ato fica fora da candidata para evitar referência circular; vincula candidato, manifesto, autorização, política, verificador, delta integral e dois pareceres. A assinatura da identidade já existente não é reutilizada como autorização dessas mudanças. A rejeição do verificador antigo é declarada expressamente; não será chamada de verde.

## Estado do preparo

Implementação local em testes sintéticos; revisões dos novos bytes ainda pendentes nesta entrada inicial. Nenhuma chave privada foi usada pela IA, nenhum ato final foi assinado, nenhuma referência foi avançada e nada foi publicado. Resultados de testes e pareceres serão acrescentados antes do comando final de assinatura.

## Testes de desenvolvimento e correção da contenção

A suíte nova concluiu 53 casos e a anterior concluiu 134, ambas com saída 0. Entretanto, seus wrappers herdaram o diretório temporário do sistema em chamadas antigas de verificação de assinatura. Os arquivos externos eram listas de signatários e assinaturas públicas; as chaves sintéticas permaneceram nas pastas próprias e nenhuma chave humana foi acessada. Isso foi uma falha de contenção, não será omitido nem usado como prova de isolamento correto.

O iniciador das duas suítes está sendo corrigido para forçar TMPDIR sob `_local/`, validar a versão antes de criar a pasta e remover somente sua pasta temporária vazia. O conjunto inteiro será repetido nesse iniciador. O primeiro congelamento local foi preservado, mas ficou obsoleto; nenhum prompt 07/08 foi enviado sobre esses bytes.

## Execução final contida e pacote para revisão

O iniciador corrigido concluiu 134 casos anteriores e 53 novos, total 187, com saída 0. Forçou TMPDIR sob _local e sua pasta temporária própria foi removida ao terminar. As pastas de fixtures sintéticas também foram removidas. Três provas auxiliares confirmaram recusa de ponteiro inválido antes de criar a pasta, recusa de _local simbólico sem tocar seu alvo e sobrescrita de TMPDIR externo no caminho legítimo.

O log integral da execução final tem SHA256 `4319eb78309ca4c1b45cbdffcab2de3cceb486381c2eb6f1463accc34fb3b0f9`. A prosa final de sign() é revisão estática; o modo de assinatura humana não foi executado pela IA. Os testes não demonstram assinatura humana de produção.

Pacote final 03: `2aa1fe46af90091acb09a4919424fd62f59d8ae52aa605682c0154f1470d2c92`. A exportação BASE+nove arquivos desses bytes passou na privacidade completa da proposta. Os congelamentos 01 e 02 ficam preservados como intermediários não enviados.

Prompts 07/08 salvos com corpo idêntico de 158675 bytes e SHA256 `cf1da1910093fa5382350ff077ad8ff2c7ed0db97974cd1fac849911a38e58fe`. Eles contêm nove arquivos integrais, diferença exata do código comum, autorização preparada, três exemplos de hash integrais, contextos das referências públicas e testes. Os caminhos locais do comando humano foram omitidos do material enviado.

A consulta Anthropic 08 começou uma vez em execução textual isolada, sem ferramentas, MCP, memória de sessão ou contexto automático de projeto, pelo wrapper local novo; o original permaneceu intacto. Google 07 ainda não foi enviado: está sendo confirmada a configuração de bloqueio de ferramentas no mesmo fornecedor. Não houve substituição de serviço, instalação ou compra.

## Parecer Anthropic 08

A consulta textual isolada concluiu com sucesso e um turno, modelo claude-opus-5-5. A resposta integral tem SHA256 `7364e388640d75e2df7e1aa3d57e196f7d2f5a0ede6d2db6cb825dfad4f7da12`, declara APROVA e vincula exatamente o pacote03 e seu recibo final. Não há alto ou médio; foram apontados nove baixos. A revisão é estática: não executou testes nem verificou assinatura.

Baixos preservados: fixação adicional do hash da fonte antiga antes de exec; vínculo fundador legado ainda pendente; localização/recuperação de fixtures sintéticas; propagação de falha no cleanup; preflight de arquivos gerados no worktree; objeto Git ainda sem referência; versão/rede em auxiliares de testes; diferença de tolerância a espaço nos parsers; namespace legado compartilhado. Não foram usados como autorização para editar o pacote já aprovado.

Uma prova local adicional do runner confirmou saída 1 quando restou um arquivo público sintético na pasta temporária, preservando o arquivo; portanto a falha de limpeza propaga neste bash instalado. A fonte antiga atual também confere com o hash recebido pela revisora. Isso não elimina toda possibilidade de corrupção posterior do banco Git. As fixtures sintéticas ficam sob a versão quente, que também é escopo autorizado; os temporários de verificação ficam sob _local.

Google07 ainda não foi enviado. A documentação comprova agente principal sem ferramentas; foi necessário verificar configuração real, pois existem plugins automáticos com hooks e servidores. Está em preparo uma sessão local isolada que bloqueia leitura desses plugins e não altera configuração global. Uma aprovação isolada ainda não é quórum. Nenhum comando humano de assinatura foi encaminhado ou executado nesta etapa.

## Google 07 e única rodada de correção

Google07 concluiu com status SUCCESS, um turno e 163,526 segundos. O wrapper antigo encerrou com 2 apenas ao procurar o campo result; a resposta existente foi extraída integralmente de response, sem nova consulta. Parecer de 8120 bytes, SHA256 `a335dcbd549ea4154ebc1bb9f7798ac0cc28384090345921787c5af308564721`, com REPROVA para o pacote03. Apontou um alto (manifesto preexistente impediria a preparação) e um médio (return no trap não propagaria falha), além de quatro baixos. A revisão foi estática, sem executar testes ou recalcular hashes.

As duas premissas materiais divergem das provas locais: o manifesto está ausente tanto na árvore Git da BASE literal quanto no worktree; o runner03 retornou 1 no ensaio real com resíduo e o preservou. A reprovação integral continua guardada, sem ser convertida em aprovação pela construtora.

Será usada a única rodada de correção/revisão autorizada: preparar autorização, assinatura e manifesto somente no pacote local e em objetos Git, preservando qualquer manifesto do worktree; trocar o retorno do cleanup por exit explícito. A suíte cobrirá bases com e sem manifesto e preservação do worktree. Não serão incorporadas outras mudanças baixas nesta rodada. Novos bytes exigem novos pareceres Google09/Anthropic10; a aprovação Anthropic08 não migra para eles.

Antes dessa alteração, a exportação03 também passou com as duas listas privadas locais reais: cobertura das impressões e privacidade completa retornaram 0. Um termo com mais de três pedaços permanece apenas na busca local, conforme o contrato. Os termos não foram exibidos ou enviados aos revisores. O comando humano foi conferido em modo --check, a partir da pasta pessoal no zsh, sem assinatura; sua variante com aspas legíveis tem a mesma AST e é uma única linha.

## Correção concluída e pacote04

A rodada final modificou somente a preparação local do manifesto/autorização, o exit explícito do cleanup e os documentos/testes correspondentes. Os nove arquivos atuais conferem com o congelamento04: `e843c39ccedf3b296d27f824b431947ad8464acf7b053c891e73f2aa8364a5c2`. O pacote03 e seus comandos permanecem como história obsoleta, sem assinatura ou adoção.

Bateria final: **134 + 59 = 193 casos passaram**, saída 0. Log integral SHA256 `c8cc7f779efa000d6f62c081f2ba816bde2d1114ebf9b4bede170fffd8bdebee`. As pastas temporárias próprias foram removidas. O runner real com resíduo retornou 1 e preservou o arquivo; a prova foi copiada ao pacote04. Os novos casos cobrem manifesto ausente e preexistente na BASE/WD, preservação do worktree, cópia local divergente, reentrada, assinatura divergente e resíduo. A BASE real continua sem manifesto; o caso com manifesto é deliberadamente sintético.

A exportação04 passou em cobertura e privacidade completa com ambas as listas locais reais, sem exposição dos termos. Prompts09/10 salvos, corpo idêntico de 183208 bytes, SHA256 `aca5b42cfa6106dcc8c070595222f0070cbd491a4e55dbaf06c6c6e0edeaaf4a`. Incluem os nove arquivos integrais, reconstrução exata do código antigo, os dois pareceres históricos integrais e provas das premissas, sem tratá-los como aprovação dos novos bytes. A execução das duas consultas foi autorizada à agente revisora sobre esses hashes; resultados ainda pendentes neste registro.

O comando humano04 foi gerado, sem execução: uma linha física, bootstrap igual à entrada revisada e SHA256 externo do preparador `1bb4d2989eec2c8752399ea8b81a64ae3f26a94b25e14ff6c7dc8588c27e3ba9`. Nenhuma assinatura final, manifesto quente, autorização quente, avanço de ramo ou envio ocorreu.

## Pareceres09/10 e bloqueio real antes da assinatura

Google09 e Anthropic10 aprovaram exatamente o pacote04, sem achados altos ou médios. Google: 6426 bytes, SHA256 `da2b77cdfe5c56a9aef8d515fbf54b08dbc830038f423fda110f5f8089aa3e41`, cinco baixos. Anthropic: 10045 bytes, SHA256 `52fd668e8acba3631c8cc970f602258ee4a368d672d7a4de2d33ed1620e5d036`, dez baixos. Ambas concluíram um turno, sem retry; textos integrais conferidos contra os JSONs, marcadores únicos e FIM corretos, copiados sem alterações para o pacote04. São aprovações estáticas, sem testes ou assinatura executados pelas revisoras. O --check de bytes e pareceres retornou 0.

Baixos preservados: fixtures dentro da pasta quente e resíduo após interrupção; pré-condições tardias antes da assinatura; divergência de regex; symlink do diretório .hbn; hash literal da fonte antiga antes de exec; corrida local entre leitura e assinatura; vínculo fundador legado pendente; objeto sem ref e coleta Git; configuração local de commit-tree; preparo da construtora antes de hash revisado; lacunas do fluxo humano e modos/rede de fixtures. Nenhum desses pareceres foi usado como prova de assinatura humana ou integração.

A conferência real adicional expôs um impedimento material: git_metadata recusou e-mail na mensagem do commit BASE. Classificação local identificou um endereço público de coautoria da Anthropic; mensagem de 147 bytes, SHA256 `d24523648bef620c892d721bd24043cf4b9277583a53912d8d2b488303e1667c`. Os outros três commits passaram. Identidade Git planejada, etiquetas e configuração de commit-tree também passaram. A chave pública não tem restrição de namespace. HEAD permanece na BASE, manifesto e autorizações quentes continuam ausentes.

Portanto **pacote04 revisado, mas inapto à assinatura/aplicação real**. As provas ficam em precondicoes-finais-sem-assinar.log e diagnostico-mensagens-historicas.log sob o pacote local. Não foi enviado o comando ao titular, nem executada assinatura final. A construtora deveria ter conferido as mensagens históricas antes das consultas; as duas aprovações e os 193 testes sintéticos não substituem essa pré-condição real.

A [proposta restrita para o caso](20261207-proposta-coautoria-historica.md) preserva história e exige ligação ao commit/hash exatos e manutenção das listas privadas. Não está implementada. O limite original de uma rodada já foi consumido; nenhuma nova consulta foi iniciada após o bloqueio.

## Rodada adicional autorizada — implementação05

O titular autorizou expressamente a rodada corretiva e pediu teste humano para relatar ajustes. Fonte: decisão 0020 e série 18. O texto local para colar foi disponibilizado no chat; o teste humano continua sem resultado presumido.

A política adiciona uma regra `git-message-public-email` com commit, SHA256 da mensagem e SHA256 do único endereço público. O verificador normal aplica o helper puro; o adaptador da base filtra apenas a regra nova para as primitivas antigas, envolve a leitura de metadados por chamada e restaura o scanner em finally. Impressões e listas privadas continuam sobre o original. O ato exige `historical_public_email` exato e `adopts_exact_historical_public_email: true`. O preparador passou a conferir a história da BASE, identidade planejada, etiquetas e privacidade antes da primeira assinatura.

A conferência real da coordenação passou nos quatro commits, com ambas as listas locais e temporários forçados por tempfile.tempdir global e TMPDIR antes de qualquer chamada. Resultado: proposta conferida sem assinatura, não aprovação do verificador antigo. O foco de 20 casos passou; incluiu normal --pre-push sobre toda a história após o checkpoint sintético. O caso anterior verificava somente o índice, razão pela qual não revelou o bloqueio da mensagem real.

Um probe funcional auxiliar do construtor alterou o dict devolvido por runpy, que pode não ser o namespace das funções; temporários públicos de assinatura podem ter usado o diretório do sistema. Essa execução foi marcada CONTENCAO-INVALIDADA e não é prova de isolamento. Não usou chave privada humana, assinatura real ou avanço de ref. A prova da coordenação forçou o diretório global e prevalece. A nova execução integral também usa o runner contido; não houve repetição integral ainda.

Pacote05 congelado: `bd3cda123e53ce04dc7eb06c3090621326f7cec8a9e981c567b277f976fd16bb`. Os nove arquivos conferem com o preparo. Bateria integral 134+79 em andamento; a previsão não é resultado final. Nenhuma consulta 11/12 foi iniciada nesta entrada; elas aguardam o resultado completo e novo preflight dos bytes congelados. Pacotes anteriores e seus pareceres ficam preservados, sem migração de aprovação.

## Resultado integral05 e novas consultas11/12

A bateria final concluiu 134+79=213 casos, saída 0, incluindo 20 regressões novas. Log integral SHA256 `50ce5e3693866b059e937a1566970cc4f3d4e8afae6847d57640006244054bd3`. As pastas temporárias próprias foram removidas; os nove hashes e modos continuam iguais ao pacote05. Não houve repetição integral ou alteração posterior desses bytes.

Antes de criar os novos prompts, o montador executou frozen com preflight dos mesmos bytes, com tempfile.tempdir global e TMPDIR sob o pacote. Os quatro commits reais, identidade planejada, etiquetas, árvore proposta e cobertura das duas listas locais passaram. A exportação limpa também passou na privacidade completa com ambas as listas. O verificador antigo continua rejeitando a base sem identidade assinada; não foi declarado verde.

Prompts 11/12 salvos: corpo idêntico de 220184 bytes, SHA256 `0c05d3e358ff4614310eeec77b94347bb0f18741d12ae387adb8911a32520a6c`. Além dos nove arquivos integrais e todas as diferenças exatas da BASE, incluem os quatro objetos históricos de commit completos, os pareceres 09/10 históricos integrais e os resultados reais antes/depois da correção. Os termos privados e os caminhos reais da máquina não foram enviados. Buscas locais dos prompts passaram. A decisão 0020 autoriza uma consulta por serviço; execução encaminhada, resultados ainda pendentes neste registro.

A entrada humana 05 tem uma linha física e AST equivalente à entrada fornecida para revisão. Configura ambas as listas locais existentes, verifica o SHA externo do preparador antes de executar seus bytes e exige o hash do pacote. Preparador SHA256 `825fc5040644f0ce5aa6494856dbf3e7bd5027d4c874f80c47fb197015f8ab37`. O comando não foi executado pela IA ou entregue ao titular. Nenhuma nova assinatura, candidato real, avanço de ramo ou publicação ocorreu.

## Anthropic 12 aprova; Google 11 relata corte — reenvio só de transporte

Anthropic 12 APROVA o pacote05 exato, sem altos/médios e com 11 baixos; resposta integral 8446 bytes, SHA256 `971ed762c3d3268b730a1a78e9fb57c587463a64ec79b6ffba7efb8972adc0e4`. CLI sem erro, um turno, modelo claude-opus-5-5. Texto conferido contra JSON e quatro marcadores únicos, copiado sem alteração ao pacote. Revisão estática, sem testes/hashes/assinaturas independentes.

Google 11 REPROVA por integridade da entrada: declarou `<truncated 28604 bytes>` e recibo final ausente. Parecer 6990 bytes, SHA256 `758335f234c3ff2560485f79b32cfaa2c7ccc2236bea58731fa5107e9b3e7e70`. Não identificou alto/médio de código nos trechos recebidos, mas isso não vale como aprovação integral. O arquivo local de 220184 bytes tinha hash esperado e marcador final; não contém esse aviso de truncamento. A origem exata do corte não foi provada separadamente. O parecer e seu recibo inválido ficam íntegros; não há quórum nesta etapa.

Para concluir a mesma revisão autorizada, sem alterar qualquer dos nove bytes/caminhos/modos, foi salvo Google 13: corpo 180515 bytes, SHA256 `252489757b9b986f8713ead16b4def692975a793a7367059b475549644df9c54`. A versão anterior de 183208 bytes havia chegado completa. Foram condensados somente históricos, contextos repetidos e enumeração auxiliar dos testes. Nove fontes, diferença integral da BASE, autorização preparada, três arquivos de hash, quatro commits históricos e provas reais continuam integrais, com presença conferida. Limites dos 22 arquivos owner não fornecidos integralmente são declarados. Busca privada passou e caminhos reais da máquina continuam ausentes.

Somente Google foi encaminhado outra vez; nenhuma consulta Anthropic adicional ou mudança de código. Os corpos auxiliares 12/13 diferem, mas a versão integral dos nove arquivos e o hash do pacote são idênticos. A aprovação 12 continua válida para esses bytes; o reenvio de transporte não é nova correção de código nem migração de aprovação. Nenhuma assinatura final, avanço ou publicação ocorreu.

## Pacote05 revisado e pronto para a assinatura humana

Google 13 APROVA com recibo completo para `bd3cda123e53ce04dc7eb06c3090621326f7cec8a9e981c567b277f976fd16bb`, sem altos/médios e com três baixos. Resposta 4389 bytes, SHA256 `1b056aac1d9deea44de1f2ef0a140f2695d81ad848a4646dc176fcf433a5dff0`. CLI 0/API SUCCESS, um turno, 106,349 segundos. Texto integral conferido contra JSON.response e quatro marcadores únicos, copiado sem alteração ao pacote. Anthropic 12 válido permanece com o mesmo hash dos nove arquivos. Google 11 cortado continua preservado e não foi contado.

Há duas aprovações estáticas dos MESMOS nove arquivos integrais, com contextos auxiliares diferentes no reenvio de transporte. Não são execução independente dos 213 testes nem assinatura humana. Baixos permanecem registrados para evolução posterior: regex dos pareceres, parse de política herdado, temporários sintéticos em guards e interrupção abrupta, corrida local ao assinar, hash literal da fonte antiga, configuração de commit-tree, symlink .hbn, variáveis locais preexistentes, alcance por caminho das regras owner, exúvia fundadora pendente, objeto sem ref e lacunas do teste humano. Não houve alteração dos nove bytes depois desses pareceres.

A linha humana final foi executada em zsh a partir da pasta pessoal APENAS trocando --assinar por --check. O bootstrap autenticou o preparador, configurou as listas e executou frozen/preflight/pareceres; retornou 0. Log verificacao-comando-humano-sem-assinar.log preservado sob pacote05. História real, privacidade e pareceres passaram antes da primeira assinatura. O modo humano --assinar NÃO foi executado pela IA.

Próxima dependência real: o titular executar a única linha preparada. Ela autentica o programa antes do exec, prepara duas assinaturas e um commit local sem avançar o ramo ou publicar. O ato preserva a rejeição antiga e vincula a exceção histórica exata. Depois da resposta humana, conferir as duas assinaturas, o objeto e o ato antes de adotar. O teste do diálogo solicitado pelo titular continua em aberto; texto local foi disponibilizado, sem presumir resultado.
