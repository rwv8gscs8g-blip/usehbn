HOT_VERSION: versao_4_0_0 | BOOT: versao_4_0_0/BOOT.md | CONFIRMACAO_DISCO: SIM

# Proposta de tratamento da coautoria histórica

**IMPLEMENTAÇÃO LOCAL — não adotada.** O titular autorizou esta rodada pela [decisão 0020](../08-historia/decisoes/0020-rodada-corretiva-coautoria-e-teste-humano.md). A checagem real, antes da assinatura, recusou a mensagem de `92fb335b19ec707f718d6ec67728eb7def8ce954`. São 147 bytes, SHA256 `d24523648bef620c892d721bd24043cf4b9277583a53912d8d2b488303e1667c`, com um endereço de coautoria do domínio da Anthropic. Nenhum endereço pessoal foi encontrado nesse gatilho. Os três outros registros históricos, a identidade Git planejada, as etiquetas e a configuração local passaram nas mesmas primitivas da base.

## Mudança proposta para análise

Preservar a mensagem e o identificador do commit. Admitir somente o endereço de coautoria dessa mensagem exata, ligado simultaneamente ao commit acima e ao hash integral da mensagem. A redução deve atingir só a detecção genérica desse endereço público: impressões e listas privadas continuam examinando o texto original. Outra mensagem, outro commit, outro endereço ou byte divergente não recebe a exceção. Autor e committer continuam exigindo a identidade pública assinada.

O verificador normal e o da transição precisam aplicar o mesmo contrato, para a verificação futura de toda a história continuar funcional. A política proposta, o ato humano e os testes devem vincular expressamente essa exceção. Nenhuma exceção geral para mensagens, empresas, domínios ou e-mails. Não reescrever a história, não trocar chave, não esconder a rejeição antiga.

## Verificação exigida antes de assinatura

Testar aceitação do caso exato, recusa de mensagem/hash/commit/endereço diferente, preservação de impressões/listas locais e funcionamento da verificação normal depois do checkpoint. Conferir os metadados reais antes de consultar os pares. Se houver código novo, ele necessita dois novos pareceres integrais dos mesmos bytes e assinatura humana final. Os pareceres09/10 do pacote04 não se transferem.

O pedido original, Ciclo3, diz “Corrija no máximo uma rodada e publique”. Uma rodada de correção já foi feita nesta preparação. Nenhuma nova correção ou consulta foi executada após a descoberta; a próxima ação deve esclarecer a ampliação necessária. O preparo04 e seu comando não estão liberados para assinatura, pois a checagem real falha.

## Rodada autorizada em execução

A autorização expressa posterior ampliou o limite para esta rodada. Foram construídos o tratamento normal, o adaptador das primitivas antigas, a regra fechada na política, os campos no ato e o preflight do preparador antes da primeira assinatura. O texto original permanece sujeito às impressões e listas privadas. Os helpers puros normal e separado foram comparados; não se importa código candidato.

A primeira conferência real contida da proposta passou nos quatro commits históricos, identidade planejada, etiquetas, privacidade da árvore e cobertura com ambas as listas locais. O foco de 20 casos passou, incluindo pre-push normal depois do checkpoint. A bateria integral e os pareceres dos novos bytes ainda estão pendentes; não há adoção ou assinatura final.

## Resultado da rodada autorizada

Implementação local concluída e congelada no pacote05 `bd3cda123e53ce04dc7eb06c3090621326f7cec8a9e981c567b277f976fd16bb`. Passaram 213 testes e a conferência dos quatro commits reais, ambas listas locais e exportação limpa. Google 13 e Anthropic 12 aprovaram os mesmos nove arquivos integrais, sem altos/médios. O reenvio Google corrigiu só o transporte, sem código novo. A linha de assinatura passou em modo --check; --assinar fica exclusivamente para o titular. Adoção e nova publicação ainda não ocorreram.
