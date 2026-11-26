---
titulo: Canal de comunicação direto ou cópia na tela; prompts sempre salvos
tipo: registro-de-decisao
data: 2026-11-23
origem: mensagem do titular no chat; extrato original preservado no histórico privado [caminho e identificador de sessão retirados]
registrado_por: claude-opus-5-5 (orquestrador)
aplica_em: módulo Entreviste-me, rascunho 7 (depois do ciclo 002, para não mudar os bytes em revisão)
---
> **HISTÓRICO — cópia pública limpa.** Fonte: `versao_3_0_0/docs/exuvia-v4/hbn/decisoes/0002-canal-de-comunicacao-e-prompts-salvos-20261123.md`, documento completo. O histórico anterior é privado e arquivado; os registros brutos citados abaixo não estão publicados. Esta cópia não é byte a byte: recebeu esta nota, rodapé e limpeza editorial. As falas do titular conservadas mantêm a grafia original. Referências sem link são localizadores do acervo privado, não arquivos prometidos na v4. O estado vigente deve ser consultado na [nota dos quatro textos aprovados](../../02-regras/protocolo/NOTA-DE-ESTADO.md).

> Limpeza específica: metadados privados da origem retirados. Impressão digital do original: [PROVENIENCIA.tsv](../PROVENIENCIA.tsv).


# Fala literal

> "O processo tem de funcionar em qualquer computador ou qualquer celular, logo precisa verificar se já possui o canal de comunicação direto via usehbn ou se vai fazer copiar e colar na tela. Salvando sempre os prompts nos locais certos."

# [interpretação, a confirmar na próxima série]

1. **Qualquer computador ou celular.** O módulo não pode depender de um sistema específico (Mac, Touch ID, terminal). O que exige esses recursos vira camada extra, nunca condição para usar.
2. **Verificação do canal, no início e antes de cada revisão.** Para cada IA que vai participar (as duas revisoras, por exemplo), o protocolo verifica e mostra na tela:
   - **canal direto**: o useHBN consegue chamar aquela IA sozinho (programa instalado, integração, plugin);
   - **cópia na tela**: não consegue; então mostra a instrução exata ("abra a IA X, na pasta Y se houver, e cole este texto") e espera a resposta colada de volta.
3. **Prompts sempre salvos no lugar certo.** Todo texto enviado a outra IA, pelo canal direto ou para cópia, é salvo antes do envio no lugar fixo do ciclo (`hbn/revisoes/<ciclo>/PROMPT-<familia>.md`), com a impressão digital registrada no livro-razão. No celular, sem disco, o texto aparece num bloco para a pessoa guardar, e o registro diz que não foi gravado.

# Atualização (23/11/2026)
- A leitura acima foi **confirmada pelo titular** na série 4, resposta 3 ("A Confirmo as três").
- O nome dos prompts passou a ser **um arquivo por envio, numerado e nunca sobrescrito**: `hbn/revisoes/<ciclo>/PROMPT-<familia>-NN.md` (achado S5 da OpenAI, ciclo 003).
- O incidente 0003 acrescentou: testar todos os programas conhecidos de cada família, fixar o modelo da revisora e confirmar a entrega na cópia na tela.
Texto original acima preservado.

---
*AGPLv3 a partir da v4; o histórico mantém a licença de sua publicação.*
