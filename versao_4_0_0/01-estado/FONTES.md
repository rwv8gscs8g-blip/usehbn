# Fontes da estrutura pública

Este registro identifica as fontes lidas para a estrutura pública. **HISTÓRICO** é proveniência; **PRONTO** só designa a regra aprovada no alcance da decisão 0009; os planos registram a construção decidida. Os caminhos abaixo são relativos à raiz do repositório histórico privado. Não são links de arquivos que se prometem públicos. A [ponte](../90-ponte-legado/INDICE.md) delimita o corpus indexado.

| Código | Arquivo de origem | Seção usada | sha256 lido no disco |
|---|---|---|---|
| P3 | `versao_3_0_0/docs/exuvia-v4/hbn/revisoes/exuvia-v4-plano/PLANO-EXUVIA-V4-v3.md` | §§1–8; mantém-se onde P4 não muda | `043b85d468cf311a916cc83151a4bbf246a957d1b4bc68ca642cff3f3fc9e1f9` |
| P4 | `versao_3_0_0/docs/exuvia-v4/hbn/revisoes/exuvia-v4-plano/PLANO-EXUVIA-V4-v4.md` | §§A–I; plano principal | `57af86f10f91acd5f50cc42026fbf01f21aabf3cfb7f30e8cdcd8c45a6560613` |
| R5-A | `versao_3_0_0/docs/exuvia-v4/hbn/revisoes/exuvia-v4-plano/rodada-5/anthropic-claude.md` | M2 e pontos baixos 1–3 | `938c5502a218e1aeffede051356e25fe3584283c064cacd4283b999d1744bc0d` |
| R5-G | `versao_3_0_0/docs/exuvia-v4/hbn/revisoes/exuvia-v4-plano/rodada-5/google-gemini.md` | veredito e confirmação da seção I | `fc645f80413dbb6cb3fc03a3be42d9f5acc75ab9c9872388f25597e46370933e` |
| M | `versao_3_0_0/docs/exuvia-v4/hbn/entregas/exuvia-v4/MAPA-V4-COMPLETA.md` | §1/A1–A5: ids; §2: evidência; §4: privacidade; §5: limites | `6badc4a405396cd57cfa18481b1494a89c89b8d9c2bda468b1ea37454c95a88b` |
| S9 | `versao_3_0_0/docs/exuvia-v4/hbn/entrevistas/serie-009.md` | respostas 1–26; cópia limpa pública em 08-historia | `13681a51999fd742e71fda654e9351d5291a357e835cb6048d9d7b3fb16e7ffa` |
| S9-O | `versao_3_0_0/docs/exuvia-v4/hbn/entrevistas/originais/serie-009-original.json` | respostas brutas; original privado, não copiado | `89c584fe69cff12f260288e004aaa15317d14e415d914942d4231b1f413c7525` |
| D11 | `versao_3_0_0/docs/exuvia-v4/hbn/decisoes/0011-lancamento-23-11-escopo-e-repositorio-novo.md` | §§1–5 e adendo J, sobretudo §3 | `80c43ee76e203bbb52c4571172e6d13cc556e7e1e4f6779fde7453d3163e64f7` |
| T2 | `versao_2_0_0/TRANSICAO.md` | Por que houve exúvia; O que mudou | `066e0497bdd0c7c03bc58be857c38199f8b856f008e3a24c616d5f176583f094` |
| T3 | `versao_3_0_0/TRANSICAO.md` | O fato; A resposta; O que foi preservado | `dbcda7f53220501aea84e716a3b39cfedba39d67148aa904a9e170c52e52317b` |
| MEM3 | `versao_3_0_0/core/07-projetos-membrana.md` | Membrana; Runner project-mode; Regras de fronteira | `d4dd37d3084e07f57797eec17fd78886097430d6da0f0d11f804ce0f4548d58c` |
| RITO03 | `versao_0_3_x/core/start-rite-spec.md` | §§1–2: rito não é comando executável | `37b4ac918acf4a5053b46520ec9866ec12329837a39cadd5d03d1571b4ebfa53` |
| QUARTA03 | `versao_0_3_x/methodology/adr/ADR-001-quarta-de-sanitizacao.md` | §§1–7; história, sem importar horários | `cd04a63c5ad89158834646ca30a1eff28bf797cac000415c7cb996c191c0f73c` |

As [decisões e séries públicas](../08-historia/README.md) têm proveniência própria, com SHA dos originais. Os [quatro aprovados](../02-regras/protocolo/NOTA-DE-ESTADO.md) são cópias byte a byte. A leitura de um original privado não autoriza copiá-lo integralmente para a publicação.

## Licença e chave pública

O LICENSE da raiz e o LICENSE desta versão são cópias byte a byte de `fonte/agpl-3.0.gnu.txt`, fornecido à oficina. A comparação com `fonte/agpl-3.0.spdx.txt` constatou diferença de espaços, quebras e URLs http/https; os textos são iguais após remover espaços e normalizar esse protocolo. O NOTICE conserva o aviso de `fonte/LICENSE-AGPLv3-aviso-06fd36c.txt` e acrescenta o alcance v4 e o histórico privado. O aviso original fica no NOTICE da raiz. O texto integral já está nesta versão e na raiz; a composição e a conferência do pacote ainda dependem do transporte.

- `fonte/agpl-3.0.gnu.txt`: sha256 `0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0`.
- `fonte/agpl-3.0.spdx.txt`: sha256 `d8a6cc31abc16b6748c7a21f21611f5a1ec33f67d22ca23d7da1c19b95496bee`.
- `fonte/LICENSE-AGPLv3-aviso-06fd36c.txt`: sha256 `cbac60d412cbebdb73af29da4035a5c459215c7ff7922c8dcd833b320122350d`.

A chave pública vem de `versao_3_0_0/.hbn/operators/mauricio.pub`, sem comentário. A construção não leu nem assinou com chave privada. A verificação das cópias está no registro de entrega da oficina. Fontes: P3 §3; P4 §B.

AGPLv3 — [licença integral](../LICENSE).
