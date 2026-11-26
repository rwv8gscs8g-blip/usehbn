# Dependências e revisão dos scripts de montagem

**EM CONSTRUÇÃO.** Revisão técnica da família OpenAI para J2 J1.4; não é revisão independente de outra família. Fontes: [Cargo.lock](../Cargo.lock), os Cargo.toml normalizados e os scripts dos pacotes locais correspondentes, lidos sem rede. A regra do projeto está no ID J2 de [FONTES.md](FONTES.md).

Foram inventariados **153 pacotes: 2 do workspace e 151 externos**. Todos os 151 pacotes e seus arquivos de distribuição estavam no cache. Há **29 scripts de montagem externos**, todos lidos; 122 pacotes externos não têm script habilitado no manifesto observado. Nenhum pacote necessário a esta inspeção faltou no cache. SHA-256 do Cargo.lock inspecionado: `e48852ad468de1fe6b0c5033c0e3683af9d050d35a38423f61892503c9819d4e`.

Os 151 arquivos `.crate` locais tiveram o SHA-256 comparado com o checksum de Cargo.lock: **151 iguais**. Os 29 scripts extraídos no cache foram comparados byte a byte com os respectivos arquivos dentro desses pacotes: **29 iguais**. Isso confere consistência com este lock, não a confiança na origem nem a segurança integral dos pacotes. Não se dependeu de `.cargo-checksum.json`, ausente em parte do cache.

O alvo da execução principal é `aarch64-apple-darwin`; seus resultados ficam em [VERIFICACAO.md](VERIFICACAO.md). O inventário abaixo cobre **todo o lock**, incluindo alvos que não são Apple. Os oito scripts `windows_*` são de bibliotecas de suporte Windows e não representam execução no host Apple. Os 21 restantes foram examinados como candidatos multialvo; esta leitura estática não afirma que todos os seus ramos ou features foram executados no host.

## Scripts lidos

Cada SHA-256 abaixo é do arquivo indicado dentro do pacote nomeado. Comportamento é leitura do código, não rastreamento dinâmico de cada chamada.

| Pacote e versão | Arquivo | SHA-256 | Comportamento e limite |
|---|---|---|---|
| `crc32fast 1.5.5` | `build.rs` | `deb6052c4a586e8875ef677fe2d9e9dcfafebfa949803455ea8eff6e7dbde436` | Executa `RUSTC --version`; emite configurações de intrínsecos CRC/SIMD conforme versão. Risco: executável definido pelo ambiente. |
| `curve25519-dalek 4.1.3` | `build.rs` | `c479ea95fa9cac8b3374564261c15cfcb110738ddcaa5e0852644b6083bd9189` | Consulta arquitetura, largura e opções; `rustc_version` detecta compilador; escolhe backend serial/SIMD/fiat. Risco: ambiente e helper de montagem. |
| `generic-array 0.14.7` | `build.rs` | `08fa30c4a2c1ad24fe5f987e721dfb20131f45ea5b5dc3e836dcf88a8e33248c` | Usa `version_check` para emitir `relaxed_coherence`. Risco: helper consulta o compilador. |
| `getrandom 0.4.3` | `build.rs` | `662faa06d7b2a9c5bea2c17a127a90e00b9f9b31105b0360da516e47cf816e95` | Lê `CARGO_CFG_SANITIZE` e emite configuração de MemorySanitizer. Não inicia processo no script. |
| `httparse 1.10.1` | `build.rs` | `eba8e341d746a6cf54249c62afe9eb237e7c21fcf9937223e894549e3a34d489` | Executa `RUSTC --version`; lê flags de alvo e emite configurações SIMD. Risco: compilador/ambiente. |
| `icu_normalizer_data 2.4.0` | `build.rs` | `c2d446772e3d766a804963dbf36e51729f910920f91f4b68c0c199fe6ca0853e` | Lê presença de `ICU4X_DATA_DIR`; emite cfg de dados customizados. A origem dos dados customizados não foi auditada. |
| `icu_properties_data 2.4.0` | `build.rs` | `c2d446772e3d766a804963dbf36e51729f910920f91f4b68c0c199fe6ca0853e` | Mesmo script de `icu_normalizer_data`; a presença de `ICU4X_DATA_DIR` altera a configuração. |
| `libc 0.2.189` | `build.rs` | `e47f4a6762799b6e69cefc7acdb3291df828010e4de20609f7378f9c94ea29e6` | Executa compilador e wrapper para obter versão; tenta `emcc -dumpversion`; em modo CI pode chamar `freebsd-version`. Lê opções ABI e emite cfg. Risco: comandos escolhidos pelo ambiente e PATH. |
| `libm 0.2.16` | `build.rs` | `85dfa93693f40e282ecf2d9a3115280d8f508f056063862add9e529b8143b71b` | Carrega `configure.rs`, lê ambiente e features, emite cfg e variáveis Cargo; sem processo explícito nos dois arquivos lidos. |
| `nix 0.31.4` | `build.rs` | `b41a7d4331f46c610c5f2bcb151894b5cf49527677d39174223c634c0d7162ed` | Invoca macro `cfg_aliases` para agrupar sistemas operacionais e emite check-cfg. O corpo completo da dependência macro não foi auditado. |
| `num-bigint-dig 0.8.6` | `build.rs` | `bf1b914225d60b380be17ef123c023549e0a4924a85852e8830fb0d1c7bcbb36` | Emite somente `cargo:rustc-cfg=has_i128`. |
| `num-traits 0.2.19` | `build.rs` | `d3969209fc1c9d201c66ed11820d0b328600d75b3971f8ceebeab04900bc0587` | Usa `autocfg` para compilar uma expressão de teste e emitir cfg; pode gerar arquivos de sonda em OUT_DIR. Helper não auditado integralmente. |
| `proc-macro2 1.0.107` | `build.rs` | `baeb20b52f6b536be8657a566591a507bb2e34a45cf8baa42b135510a0c3c729` | Consulta versão; chama compilador e wrappers para compilar sondas locais. Cria e remove OUT_DIR/probe. Risco: ferramentas/flags e saída de montagem controladas pelo ambiente. |
| `quote 1.0.47` | `build.rs` | `cd6808c02e476b09a520105e2c6f6d325cccb1ecd542cbbcc836a0ae6f6fb0f1` | Executa `RUSTC --version` e seleciona cfg de namespace diagnóstico. Risco: executável de ambiente. |
| `ring 0.17.14` | `build.rs` | `9d1928ffb1d8e15766c1c1b9ead73e4b81a21703dd25f7c27b87842a2e6e9cee` | Compila C/assembly e cria biblioteca estática via `cc`. Pacote normal usa fontes pré-geradas. Modo de manutenção pode executar Perl/NASM, gerar headers e escrever em `pregenerated`; `RING_PREGENERATE_ASM=1` ativa esse ramo. Não auditados compiladores, C/assembly/Perl ou helper `cc` integralmente. |
| `rustix 1.1.6` | `build.rs` | `f7609b919173e7121493266d0f89db724a1e47bb105ebd05397f869639603eec` | Lê configurações de alvo; compila sondas via rustc/wrapper, escreve e remove artefato em OUT_DIR, seleciona backend libc/Linux. Risco: ferramentas e flags do ambiente. |
| `rustls 0.23.46` | `build.rs` | `380b9a051325baa7d4957bd9a4f1a637c27a663610b1b502f9524530f6995f4d` | Script vazio no caminho sem feature `read_buf`; com ela usa atributo `rustversion` e emite cfg apenas em nightly. O helper opcional não está no lock observado. |
| `serde 1.0.228` | `build.rs` | `c99c25e1a11f3e51b61dd8c25bdbfbd090e43e5f1f2014f41f28e214dd8310d5` | Escreve OUT_DIR/private.rs e consulta `RUSTC --version`; emite cfg de compatibilidade. Risco: destino/compilador do ambiente. |
| `serde_core 1.0.228` | `build.rs` | `a5fdacb9913eeede5fc08f39acbd31b2508483fdc20c79d6bc274d74407a1816` | Escreve OUT_DIR/private.rs, consulta compilador e alvo; emite cfg de compatibilidade. Risco: destino/compilador do ambiente. |
| `serde_json 1.0.145` | `build.rs` | `1630d0bbfc936b0975d840cec5cfb5910d861b6afeeeeabe11000a2c202d571d` | Lê arquitetura/largura e emite cfg de aritmética 32/64. Não inicia processo no script. |
| `windows_aarch64_gnullvm 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Lê CARGO_MANIFEST_DIR e emite busca de biblioteca nativa no subdiretório `lib`; sem processo explícito. Alvo Windows; binários nativos fornecidos não auditados. |
| `windows_aarch64_msvc 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Lê CARGO_MANIFEST_DIR e emite busca de biblioteca nativa no subdiretório `lib`; sem processo explícito. Alvo Windows; binários nativos fornecidos não auditados. |
| `windows_i686_gnu 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Lê CARGO_MANIFEST_DIR e emite busca de biblioteca nativa no subdiretório `lib`; sem processo explícito. Alvo Windows; binários nativos fornecidos não auditados. |
| `windows_i686_gnullvm 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Lê CARGO_MANIFEST_DIR e emite busca de biblioteca nativa no subdiretório `lib`; sem processo explícito. Alvo Windows; binários nativos fornecidos não auditados. |
| `windows_i686_msvc 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Lê CARGO_MANIFEST_DIR e emite busca de biblioteca nativa no subdiretório `lib`; sem processo explícito. Alvo Windows; binários nativos fornecidos não auditados. |
| `windows_x86_64_gnu 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Lê CARGO_MANIFEST_DIR e emite busca de biblioteca nativa no subdiretório `lib`; sem processo explícito. Alvo Windows; binários nativos fornecidos não auditados. |
| `windows_x86_64_gnullvm 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Lê CARGO_MANIFEST_DIR e emite busca de biblioteca nativa no subdiretório `lib`; sem processo explícito. Alvo Windows; binários nativos fornecidos não auditados. |
| `windows_x86_64_msvc 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Lê CARGO_MANIFEST_DIR e emite busca de biblioteca nativa no subdiretório `lib`; sem processo explícito. Alvo Windows; binários nativos fornecidos não auditados. |
| `zerocopy 0.8.64` | `build.rs` | `075d31f4f99cf4e42132e9c3652c846de832576e2f18be281b16405235644fcd` | Lê metadados do próprio Cargo.toml e executa `RUSTC --version`; emite cfg por versão. Risco: compilador/manifesto. |

Também foi lido integralmente `libm 0.2.16/configure.rs`, incluído pelo script: SHA-256 `884fa9c05c600d03450b15651665848e88b09cf602f86c843e55e5e1ee0a4772`. Ele lê as variáveis de configuração do Cargo e emite opções de compilação; não há chamada explícita de processo ou rede nesse arquivo.

## Limites e risco restante

Não foi encontrada chamada direta de cliente de rede nos 29 scripts lidos. Alguns executam compiladores, wrappers, arquivadores e helpers; esses processos e todas as suas dependências transitivas não foram auditados integralmente. `--offline --locked` fixa a resolução local, mas não é uma jaula de rede para um script arbitrário. O teste de que os comandos do núcleo não abrem conexão tem escopo separado, registrado em VERIFICACAO.

A inspeção cobre a lógica de cada build.rs e o configure.rs indicado. Não revisa integralmente macros procedurais, bibliotecas de build (`cc`, `autocfg`, `cfg_aliases`, `rustc_version`, `version_check`), arquivos C/assembly/Perl, binários Windows, toolchains ou todos os arquivos dos 151 pacotes. As ramificações de outras plataformas foram lidas nos scripts, mas não executadas. Variáveis como RUSTC, wrappers, OUT_DIR e opções de manutenção mudam ferramentas/destinos; devem continuar sob controle do ambiente de montagem. Não houve busca de vulnerabilidades na internet.

**EM CONSTRUÇÃO — escolha técnica desta entrega:** manter o lock observado e registrar explicitamente esta revisão dos scripts, sem declarar certificação. Qualquer alteração do lock ou do hash de um script invalida a correspondência desta tabela e exige nova revisão antes da próxima montagem. A revisão de pares e o aprovado do titular continuam pendentes.

## Inventário completo do lock externo

“Sem script” significa sem build script habilitado no Cargo.toml local observado; não significa ausência de código executável, macros ou risco.

| Pacote | Versão | Script de montagem |
|---|---|---|
| `autocfg` | `1.5.1` | Sem script |
| `base16ct` | `0.2.0` | Sem script |
| `base64` | `0.22.1` | Sem script |
| `base64ct` | `1.8.3` | Sem script |
| `bitflags` | `2.13.2` | Sem script |
| `block-buffer` | `0.10.4` | Sem script |
| `bytes` | `1.12.2` | Sem script |
| `cc` | `1.11.3` | Sem script |
| `cfg-if` | `1.0.5` | Sem script |
| `cfg_aliases` | `0.2.2` | Sem script |
| `cipher` | `0.4.4` | Sem script |
| `const-oid` | `0.9.6` | Sem script |
| `cpufeatures` | `0.2.17` | Sem script |
| `crc32fast` | `1.5.5` | `build.rs` |
| `crypto-bigint` | `0.5.5` | Sem script |
| `crypto-common` | `0.1.7` | Sem script |
| `curve25519-dalek` | `4.1.3` | `build.rs` |
| `curve25519-dalek-derive` | `0.1.1` | Sem script |
| `der` | `0.7.10` | Sem script |
| `digest` | `0.10.7` | Sem script |
| `displaydoc` | `0.2.7` | Sem script |
| `ecdsa` | `0.16.9` | Sem script |
| `ed25519` | `2.2.3` | Sem script |
| `ed25519-dalek` | `2.2.0` | Sem script |
| `elliptic-curve` | `0.13.8` | Sem script |
| `equivalent` | `1.0.3` | Sem script |
| `errno` | `0.3.15` | Sem script |
| `fastrand` | `2.5.0` | Sem script |
| `ff` | `0.13.1` | Sem script |
| `fiat-crypto` | `0.2.9` | Sem script |
| `find-msvc-tools` | `0.1.15` | Sem script |
| `flate2` | `1.1.11` | Sem script |
| `form_urlencoded` | `1.2.3` | Sem script |
| `generic-array` | `0.14.7` | `build.rs` |
| `getrandom` | `0.2.17` | Sem script |
| `getrandom` | `0.4.3` | `build.rs` |
| `group` | `0.13.0` | Sem script |
| `hashbrown` | `0.17.2` | Sem script |
| `hmac` | `0.12.1` | Sem script |
| `http` | `1.5.0` | Sem script |
| `httparse` | `1.10.1` | `build.rs` |
| `icu_collections` | `2.4.0` | Sem script |
| `icu_locale_core` | `2.4.0` | Sem script |
| `icu_normalizer` | `2.4.0` | Sem script |
| `icu_normalizer_data` | `2.4.0` | `build.rs` |
| `icu_properties` | `2.4.0` | Sem script |
| `icu_properties_data` | `2.4.0` | `build.rs` |
| `icu_provider` | `2.4.0` | Sem script |
| `idna` | `1.1.0` | Sem script |
| `idna_adapter` | `1.2.2` | Sem script |
| `indexmap` | `2.14.2` | Sem script |
| `inout` | `0.1.4` | Sem script |
| `itoa` | `1.0.19` | Sem script |
| `lazy_static` | `1.5.1` | Sem script |
| `libc` | `0.2.189` | `build.rs` |
| `libm` | `0.2.16` | `build.rs` |
| `linux-raw-sys` | `0.12.1` | Sem script |
| `litemap` | `0.8.3` | Sem script |
| `log` | `0.4.35` | Sem script |
| `memchr` | `2.8.3` | Sem script |
| `nix` | `0.31.4` | `build.rs` |
| `num-bigint-dig` | `0.8.6` | `build.rs` |
| `num-integer` | `0.1.47` | Sem script |
| `num-iter` | `0.1.46` | Sem script |
| `num-traits` | `0.2.19` | `build.rs` |
| `once_cell` | `1.21.4` | Sem script |
| `p256` | `0.13.2` | Sem script |
| `p384` | `0.13.1` | Sem script |
| `p521` | `0.13.3` | Sem script |
| `pem-rfc7468` | `0.7.0` | Sem script |
| `percent-encoding` | `2.3.2` | Sem script |
| `pkcs1` | `0.7.5` | Sem script |
| `pkcs8` | `0.10.2` | Sem script |
| `potential_utf` | `0.1.6` | Sem script |
| `ppv-lite86` | `0.2.21` | Sem script |
| `primeorder` | `0.13.6` | Sem script |
| `proc-macro2` | `1.0.107` | `build.rs` |
| `quote` | `1.0.47` | `build.rs` |
| `r-efi` | `6.0.0` | Sem script |
| `rand` | `0.8.8` | Sem script |
| `rand_chacha` | `0.3.1` | Sem script |
| `rand_core` | `0.6.4` | Sem script |
| `rfc6979` | `0.4.0` | Sem script |
| `ring` | `0.17.14` | `build.rs` |
| `rsa` | `0.9.10` | Sem script |
| `rustc_version` | `0.4.1` | Sem script |
| `rustix` | `1.1.6` | `build.rs` |
| `rustls` | `0.23.46` | `build.rs` |
| `rustls-pki-types` | `1.16.0` | Sem script |
| `rustls-webpki` | `0.103.17` | Sem script |
| `ryu` | `1.0.23` | Sem script |
| `sec1` | `0.7.3` | Sem script |
| `semver` | `1.0.28` | Sem script |
| `serde` | `1.0.228` | `build.rs` |
| `serde_core` | `1.0.228` | `build.rs` |
| `serde_derive` | `1.0.228` | Sem script |
| `serde_json` | `1.0.145` | `build.rs` |
| `sha2` | `0.10.9` | Sem script |
| `shlex` | `2.0.1` | Sem script |
| `signature` | `2.2.0` | Sem script |
| `smallvec` | `1.16.6` | Sem script |
| `spin` | `0.9.9` | Sem script |
| `spki` | `0.7.3` | Sem script |
| `ssh-cipher` | `0.2.0` | Sem script |
| `ssh-encoding` | `0.2.0` | Sem script |
| `ssh-key` | `0.6.7` | Sem script |
| `stable_deref_trait` | `1.2.1` | Sem script |
| `subtle` | `2.6.1` | Sem script |
| `syn` | `2.0.119` | Sem script |
| `syn` | `3.0.10` | Sem script |
| `synstructure` | `0.14.0` | Sem script |
| `tempfile` | `3.27.0` | Sem script |
| `tinystr` | `0.8.5` | Sem script |
| `typed-path` | `0.12.4` | Sem script |
| `typenum` | `1.20.1` | Sem script |
| `unicode-ident` | `1.0.27` | Sem script |
| `untrusted` | `0.9.0` | Sem script |
| `ureq` | `3.1.4` | Sem script |
| `ureq-proto` | `0.5.3` | Sem script |
| `url` | `2.5.8` | Sem script |
| `utf-8` | `0.7.6` | Sem script |
| `utf8_iter` | `1.1.0` | Sem script |
| `utf_types` | `1.0.0` | Sem script |
| `version_check` | `0.9.5` | Sem script |
| `wasi` | `0.11.1+wasi-snapshot-preview1` | Sem script |
| `webpki-roots` | `1.0.12` | Sem script |
| `windows-link` | `0.2.1` | Sem script |
| `windows-sys` | `0.52.0` | Sem script |
| `windows-sys` | `0.61.2` | Sem script |
| `windows-targets` | `0.52.6` | Sem script |
| `windows_aarch64_gnullvm` | `0.52.6` | `build.rs` |
| `windows_aarch64_msvc` | `0.52.6` | `build.rs` |
| `windows_i686_gnu` | `0.52.6` | `build.rs` |
| `windows_i686_gnullvm` | `0.52.6` | `build.rs` |
| `windows_i686_msvc` | `0.52.6` | `build.rs` |
| `windows_x86_64_gnu` | `0.52.6` | `build.rs` |
| `windows_x86_64_gnullvm` | `0.52.6` | `build.rs` |
| `windows_x86_64_msvc` | `0.52.6` | `build.rs` |
| `writeable` | `0.6.4` | Sem script |
| `yoke` | `0.8.4` | Sem script |
| `yoke-derive` | `0.8.4` | Sem script |
| `zerocopy` | `0.8.64` | `build.rs` |
| `zerocopy-derive` | `0.8.64` | Sem script |
| `zerofrom` | `0.1.8` | Sem script |
| `zerofrom-derive` | `0.1.8` | Sem script |
| `zeroize` | `1.9.2` | Sem script |
| `zerotrie` | `0.2.5` | Sem script |
| `zerovec` | `0.11.9` | Sem script |
| `zerovec-derive` | `0.11.7` | Sem script |
| `zip` | `9.0.5` | Sem script |
| `zlib-rs` | `0.6.8` | Sem script |
