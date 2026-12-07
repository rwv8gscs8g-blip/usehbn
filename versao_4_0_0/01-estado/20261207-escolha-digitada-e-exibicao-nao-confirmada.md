HOT_VERSION: versao_4_0_0 | BOOT: versao_4_0_0/BOOT.md | CONFIRMACAO_DISCO: SIM

# Escolha digitada e exibição de opções não confirmada

## Fato observado

O pedido de escolha estruturada retornou `accepted: true`; o titular relatou que não encontrou botão e respondeu “Alternativa A” pelo chat. A resposta textual foi aceita e autoriza as consultas de desenho Google e Anthropic da pergunta anterior. A aceitação da ferramenta não comprova que um painel foi exibido ao humano.

A lista A–E escrita na mensagem final é texto. A construtora reconheceu o erro de instruir clicar sem comprovar a existência de controles visíveis. Não há motivo para repetir uma decisão já recebida.

## Limite da investigação do aplicativo

Foi consultada a orientação oficial. O [histórico de mudanças de 03/09/2026](https://learn.chatgpt.com/docs/changelog?date=2026-09-03&index=2) descreve perguntas assíncronas estruturadas condicionadas à habilitação no catálogo de modelos no contexto do terminal. Isso não estabelece onde apareceriam botões nesta conversa de desktop nem comprova que foram exibidos.

A tentativa de inspecionar o aplicativo nativo pela ferramenta de uso do computador foi recusada por uma restrição de segurança da própria ferramenta. Nenhuma configuração foi alterada e não se tentou contornar a restrição. Assim, a posição ou a presença de um painel nesta tela não foi verificada.

## Correção aplicada ao candidato

O texto executado pelas IAs deve pedir cliques apenas quando houver confirmação de opções realmente exibidas. Sem essa confirmação, orientar resposta digitada por letra ou texto, mantendo A–E e E livre. Não simular botões com links. As cópias em português e inglês permanecem sincronizadas; testes locais serão registrados separadamente, sem chamá-los de revisão de pares.

Fonte da decisão: [série 16](../08-historia/entrevistas/serie-016.md) e [decisão 0018](../08-historia/decisoes/0018-consultas-autorizadas-e-escolhas-visiveis.md).

Confiança alta na escolha digitada recebida e na ausência de confirmação de exibição. Interface visual do aplicativo não verificada. Não se afirma que esta ou outra aplicação seja universalmente incapaz de mostrar escolhas clicáveis.

## Testes da correção local

Construção Zola, pós-processamento e conferência local retornaram 0: 113 arquivos HTML, 112 páginas no sitemap, 113 faixas, 240 caminhos internos, 128 destinos distintos e 127 links ao código com alvos locais, sem falhas. Nenhum estilo embutido, elemento script, formulário, e-mail ou nota antiga. A busca simples de privacidade passou nas 13 fontes alteradas e na cópia gerada. As cinco cópias do texto por idioma coincidem; a integração completa permanece bloqueada pelos impedimentos anteriores.

Esses testes verificam o conteúdo e a construção local; não provam que outra aplicação exibiu botões nem são pareceres de outras famílias.
