# Dependencies and build-script review

**EM CONSTRUÇÃO (UNDER CONSTRUCTION).** OpenAI technical review for J2 J1.4; this is not an independent review by another family. Sources: [Cargo.lock](../Cargo.lock), normalized Cargo.toml files and scripts in the corresponding local cached packages, read without network access. The project rule is source ID J2 in [FONTES.md](FONTES.md).

The inventory contains **153 packages: 2 workspace and 151 external**. All 151 external packages and distribution archives were cached. There are **29 external build scripts**, all read; 122 external packages have no enabled script in the inspected manifest. No package needed for this inspection was missing. Inspected Cargo.lock SHA-256: `e48852ad468de1fe6b0c5033c0e3683af9d050d35a38423f61892503c9819d4e`.

All 151 local `.crate` archive hashes were compared against Cargo.lock checksums: **151 matched**. All 29 extracted scripts were compared byte for byte against their corresponding archive entries: **29 matched**. This proves consistency with this lock, not trustworthy provenance or complete package safety. The inspection did not rely on `.cargo-checksum.json`, which was absent from part of the cache.

The main execution target is `aarch64-apple-darwin`; results belong to [VERIFICACAO.md](VERIFICACAO.md). The inventory covers **the entire lock**, including non-Apple targets. The eight `windows_*` scripts belong to Windows support libraries and do not imply execution on the Apple host. The other 21 were inspected as cross-target candidates; this static review does not claim every branch or feature ran on that host.

## Reviewed scripts

Each SHA-256 identifies the named file within its package. Behavior is inferred from the inspected source, not a dynamic trace of every invocation.

| Package and version | File | SHA-256 | Behavior and limit |
|---|---|---|---|
| `crc32fast 1.5.5` | `build.rs` | `deb6052c4a586e8875ef677fe2d9e9dcfafebfa949803455ea8eff6e7dbde436` | Runs `RUSTC --version`; emits CRC/SIMD intrinsic configuration by compiler version. Risk: environment-selected executable. |
| `curve25519-dalek 4.1.3` | `build.rs` | `c479ea95fa9cac8b3374564261c15cfcb110738ddcaa5e0852644b6083bd9189` | Reads architecture, width and options; `rustc_version` probes the compiler; selects serial/SIMD/fiat backend. Risk: environment and build helper. |
| `generic-array 0.14.7` | `build.rs` | `08fa30c4a2c1ad24fe5f987e721dfb20131f45ea5b5dc3e836dcf88a8e33248c` | Uses `version_check` to emit `relaxed_coherence`. Risk: helper probes compiler. |
| `getrandom 0.4.3` | `build.rs` | `662faa06d7b2a9c5bea2c17a127a90e00b9f9b31105b0360da516e47cf816e95` | Reads `CARGO_CFG_SANITIZE` and emits MemorySanitizer configuration. No process launch in the script. |
| `httparse 1.10.1` | `build.rs` | `eba8e341d746a6cf54249c62afe9eb237e7c21fcf9937223e894549e3a34d489` | Runs `RUSTC --version`; reads target flags and emits SIMD configuration. Risk: compiler/environment. |
| `icu_normalizer_data 2.4.0` | `build.rs` | `c2d446772e3d766a804963dbf36e51729f910920f91f4b68c0c199fe6ca0853e` | Checks `ICU4X_DATA_DIR`; emits custom-data cfg. Custom data provenance was not audited. |
| `icu_properties_data 2.4.0` | `build.rs` | `c2d446772e3d766a804963dbf36e51729f910920f91f4b68c0c199fe6ca0853e` | Same script as `icu_normalizer_data`; presence of `ICU4X_DATA_DIR` changes configuration. |
| `libc 0.2.189` | `build.rs` | `e47f4a6762799b6e69cefc7acdb3291df828010e4de20609f7378f9c94ea29e6` | Runs compiler and wrapper for version detection; tries `emcc -dumpversion`; CI may call `freebsd-version`. Reads ABI options and emits cfg. Risk: environment/PATH-selected commands. |
| `libm 0.2.16` | `build.rs` | `85dfa93693f40e282ecf2d9a3115280d8f508f056063862add9e529b8143b71b` | Loads `configure.rs`, reads environment/features and emits cfg and Cargo variables; neither inspected file explicitly launches a process. |
| `nix 0.31.4` | `build.rs` | `b41a7d4331f46c610c5f2bcb151894b5cf49527677d39174223c634c0d7162ed` | Invokes `cfg_aliases` to group operating systems and emits check-cfg. The macro dependency body was not fully audited. |
| `num-bigint-dig 0.8.6` | `build.rs` | `bf1b914225d60b380be17ef123c023549e0a4924a85852e8830fb0d1c7bcbb36` | Only emits `cargo:rustc-cfg=has_i128`. |
| `num-traits 0.2.19` | `build.rs` | `d3969209fc1c9d201c66ed11820d0b328600d75b3971f8ceebeab04900bc0587` | Uses `autocfg` to compile a probe expression and emit cfg; may write probe artifacts in OUT_DIR. The helper was not fully audited. |
| `proc-macro2 1.0.107` | `build.rs` | `baeb20b52f6b536be8657a566591a507bb2e34a45cf8baa42b135510a0c3c729` | Probes version; invokes compiler/wrappers for local probes. Creates/removes OUT_DIR/probe. Risk: environment-controlled tools, flags and output directory. |
| `quote 1.0.47` | `build.rs` | `cd6808c02e476b09a520105e2c6f6d325cccb1ecd542cbbcc836a0ae6f6fb0f1` | Runs `RUSTC --version` and selects diagnostic-namespace cfg. Risk: environment-selected executable. |
| `ring 0.17.14` | `build.rs` | `9d1928ffb1d8e15766c1c1b9ead73e4b81a21703dd25f7c27b87842a2e6e9cee` | Compiles C/assembly and archives a static library through `cc`. Normal packaged builds use pregenerated sources. Maintenance mode may run Perl/NASM, generate headers and write `pregenerated`; `RING_PREGENERATE_ASM=1` enables that branch. Compilers, C/assembly/Perl and the full `cc` helper were not audited. |
| `rustix 1.1.6` | `build.rs` | `f7609b919173e7121493266d0f89db724a1e47bb105ebd05397f869639603eec` | Reads target configuration; compiles probes through rustc/wrapper, writes/removes an OUT_DIR artifact, selects libc/Linux backend. Risk: environment-selected tools and flags. |
| `rustls 0.23.46` | `build.rs` | `380b9a051325baa7d4957bd9a4f1a637c27a663610b1b502f9524530f6995f4d` | Empty without `read_buf`; with that feature, uses `rustversion` attributes and emits cfg only on nightly. The optional helper is absent from the observed lock. |
| `serde 1.0.228` | `build.rs` | `c99c25e1a11f3e51b61dd8c25bdbfbd090e43e5f1f2014f41f28e214dd8310d5` | Writes OUT_DIR/private.rs and invokes `RUSTC --version`; emits compatibility cfg. Risk: environment-selected output/compiler. |
| `serde_core 1.0.228` | `build.rs` | `a5fdacb9913eeede5fc08f39acbd31b2508483fdc20c79d6bc274d74407a1816` | Writes OUT_DIR/private.rs, probes compiler/target and emits compatibility cfg. Risk: environment-selected output/compiler. |
| `serde_json 1.0.145` | `build.rs` | `1630d0bbfc936b0975d840cec5cfb5910d861b6afeeeeabe11000a2c202d571d` | Reads architecture/width and emits 32/64-bit arithmetic cfg. No process launch in the script. |
| `windows_aarch64_gnullvm 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Reads CARGO_MANIFEST_DIR and emits a native-library search path for `lib`; no explicit process launch. Windows target; shipped native binaries were not audited. |
| `windows_aarch64_msvc 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Reads CARGO_MANIFEST_DIR and emits a native-library search path for `lib`; no explicit process launch. Windows target; shipped native binaries were not audited. |
| `windows_i686_gnu 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Reads CARGO_MANIFEST_DIR and emits a native-library search path for `lib`; no explicit process launch. Windows target; shipped native binaries were not audited. |
| `windows_i686_gnullvm 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Reads CARGO_MANIFEST_DIR and emits a native-library search path for `lib`; no explicit process launch. Windows target; shipped native binaries were not audited. |
| `windows_i686_msvc 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Reads CARGO_MANIFEST_DIR and emits a native-library search path for `lib`; no explicit process launch. Windows target; shipped native binaries were not audited. |
| `windows_x86_64_gnu 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Reads CARGO_MANIFEST_DIR and emits a native-library search path for `lib`; no explicit process launch. Windows target; shipped native binaries were not audited. |
| `windows_x86_64_gnullvm 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Reads CARGO_MANIFEST_DIR and emits a native-library search path for `lib`; no explicit process launch. Windows target; shipped native binaries were not audited. |
| `windows_x86_64_msvc 0.52.6` | `build.rs` | `6d40bd2c0ed4cbea5126dfcd89d72f229c7d986540cbf0dc34acc1017f1de20f` | Reads CARGO_MANIFEST_DIR and emits a native-library search path for `lib`; no explicit process launch. Windows target; shipped native binaries were not audited. |
| `zerocopy 0.8.64` | `build.rs` | `075d31f4f99cf4e42132e9c3652c846de832576e2f18be281b16405235644fcd` | Reads its Cargo.toml metadata and invokes `RUSTC --version`; emits version-based cfg. Risk: compiler/manifest. |

`libm 0.2.16/configure.rs`, included by its script, was also read in full: SHA-256 `884fa9c05c600d03450b15651665848e88b09cf602f86c843e55e5e1ee0a4772`. It reads Cargo configuration variables and emits compiler options; it contains no explicit process or network call.

## Limits and remaining risk

No direct network-client call was found in the 29 reviewed scripts. Some invoke compilers, wrappers, archivers and helper libraries; those processes and all their transitive dependencies were not fully audited. `--offline --locked` fixes local dependency resolution but does not sandbox an arbitrary script's network access. The test that core commands do not open a connection is a separate scope reported in VERIFICACAO.

This inspection covers each build.rs and the configure.rs named above. It does not fully review procedural macros, build libraries (`cc`, `autocfg`, `cfg_aliases`, `rustc_version`, `version_check`), C/assembly/Perl, Windows binaries, toolchains or every file in the 151 packages. Other-platform script branches were read but not executed. RUSTC, wrappers, OUT_DIR and maintenance options can select tools/output locations; the build environment must retain control over them. No online vulnerability search was performed.

**EM CONSTRUÇÃO (UNDER CONSTRUCTION — technical choice for this delivery):** keep the observed lock and record this script review without claiming certification. Any lock change or script-hash change invalidates this table's correspondence and requires another review before the next build. Peer review and holder approval remain pending.

## Complete external lock inventory

“No script” means no enabled build script in the inspected local Cargo.toml; it does not mean no executable code, macros or risk.

| Package | Version | Build script |
|---|---|---|
| `autocfg` | `1.5.1` | No script |
| `base16ct` | `0.2.0` | No script |
| `base64` | `0.22.1` | No script |
| `base64ct` | `1.8.3` | No script |
| `bitflags` | `2.13.2` | No script |
| `block-buffer` | `0.10.4` | No script |
| `bytes` | `1.12.2` | No script |
| `cc` | `1.11.3` | No script |
| `cfg-if` | `1.0.5` | No script |
| `cfg_aliases` | `0.2.2` | No script |
| `cipher` | `0.4.4` | No script |
| `const-oid` | `0.9.6` | No script |
| `cpufeatures` | `0.2.17` | No script |
| `crc32fast` | `1.5.5` | `build.rs` |
| `crypto-bigint` | `0.5.5` | No script |
| `crypto-common` | `0.1.7` | No script |
| `curve25519-dalek` | `4.1.3` | `build.rs` |
| `curve25519-dalek-derive` | `0.1.1` | No script |
| `der` | `0.7.10` | No script |
| `digest` | `0.10.7` | No script |
| `displaydoc` | `0.2.7` | No script |
| `ecdsa` | `0.16.9` | No script |
| `ed25519` | `2.2.3` | No script |
| `ed25519-dalek` | `2.2.0` | No script |
| `elliptic-curve` | `0.13.8` | No script |
| `equivalent` | `1.0.3` | No script |
| `errno` | `0.3.15` | No script |
| `fastrand` | `2.5.0` | No script |
| `ff` | `0.13.1` | No script |
| `fiat-crypto` | `0.2.9` | No script |
| `find-msvc-tools` | `0.1.15` | No script |
| `flate2` | `1.1.11` | No script |
| `form_urlencoded` | `1.2.3` | No script |
| `generic-array` | `0.14.7` | `build.rs` |
| `getrandom` | `0.2.17` | No script |
| `getrandom` | `0.4.3` | `build.rs` |
| `group` | `0.13.0` | No script |
| `hashbrown` | `0.17.2` | No script |
| `hmac` | `0.12.1` | No script |
| `http` | `1.5.0` | No script |
| `httparse` | `1.10.1` | `build.rs` |
| `icu_collections` | `2.4.0` | No script |
| `icu_locale_core` | `2.4.0` | No script |
| `icu_normalizer` | `2.4.0` | No script |
| `icu_normalizer_data` | `2.4.0` | `build.rs` |
| `icu_properties` | `2.4.0` | No script |
| `icu_properties_data` | `2.4.0` | `build.rs` |
| `icu_provider` | `2.4.0` | No script |
| `idna` | `1.1.0` | No script |
| `idna_adapter` | `1.2.2` | No script |
| `indexmap` | `2.14.2` | No script |
| `inout` | `0.1.4` | No script |
| `itoa` | `1.0.19` | No script |
| `lazy_static` | `1.5.1` | No script |
| `libc` | `0.2.189` | `build.rs` |
| `libm` | `0.2.16` | `build.rs` |
| `linux-raw-sys` | `0.12.1` | No script |
| `litemap` | `0.8.3` | No script |
| `log` | `0.4.35` | No script |
| `memchr` | `2.8.3` | No script |
| `nix` | `0.31.4` | `build.rs` |
| `num-bigint-dig` | `0.8.6` | `build.rs` |
| `num-integer` | `0.1.47` | No script |
| `num-iter` | `0.1.46` | No script |
| `num-traits` | `0.2.19` | `build.rs` |
| `once_cell` | `1.21.4` | No script |
| `p256` | `0.13.2` | No script |
| `p384` | `0.13.1` | No script |
| `p521` | `0.13.3` | No script |
| `pem-rfc7468` | `0.7.0` | No script |
| `percent-encoding` | `2.3.2` | No script |
| `pkcs1` | `0.7.5` | No script |
| `pkcs8` | `0.10.2` | No script |
| `potential_utf` | `0.1.6` | No script |
| `ppv-lite86` | `0.2.21` | No script |
| `primeorder` | `0.13.6` | No script |
| `proc-macro2` | `1.0.107` | `build.rs` |
| `quote` | `1.0.47` | `build.rs` |
| `r-efi` | `6.0.0` | No script |
| `rand` | `0.8.8` | No script |
| `rand_chacha` | `0.3.1` | No script |
| `rand_core` | `0.6.4` | No script |
| `rfc6979` | `0.4.0` | No script |
| `ring` | `0.17.14` | `build.rs` |
| `rsa` | `0.9.10` | No script |
| `rustc_version` | `0.4.1` | No script |
| `rustix` | `1.1.6` | `build.rs` |
| `rustls` | `0.23.46` | `build.rs` |
| `rustls-pki-types` | `1.16.0` | No script |
| `rustls-webpki` | `0.103.17` | No script |
| `ryu` | `1.0.23` | No script |
| `sec1` | `0.7.3` | No script |
| `semver` | `1.0.28` | No script |
| `serde` | `1.0.228` | `build.rs` |
| `serde_core` | `1.0.228` | `build.rs` |
| `serde_derive` | `1.0.228` | No script |
| `serde_json` | `1.0.145` | `build.rs` |
| `sha2` | `0.10.9` | No script |
| `shlex` | `2.0.1` | No script |
| `signature` | `2.2.0` | No script |
| `smallvec` | `1.16.6` | No script |
| `spin` | `0.9.9` | No script |
| `spki` | `0.7.3` | No script |
| `ssh-cipher` | `0.2.0` | No script |
| `ssh-encoding` | `0.2.0` | No script |
| `ssh-key` | `0.6.7` | No script |
| `stable_deref_trait` | `1.2.1` | No script |
| `subtle` | `2.6.1` | No script |
| `syn` | `2.0.119` | No script |
| `syn` | `3.0.10` | No script |
| `synstructure` | `0.14.0` | No script |
| `tempfile` | `3.27.0` | No script |
| `tinystr` | `0.8.5` | No script |
| `typed-path` | `0.12.4` | No script |
| `typenum` | `1.20.1` | No script |
| `unicode-ident` | `1.0.27` | No script |
| `untrusted` | `0.9.0` | No script |
| `ureq` | `3.1.4` | No script |
| `ureq-proto` | `0.5.3` | No script |
| `url` | `2.5.8` | No script |
| `utf-8` | `0.7.6` | No script |
| `utf8_iter` | `1.1.0` | No script |
| `utf_types` | `1.0.0` | No script |
| `version_check` | `0.9.5` | No script |
| `wasi` | `0.11.1+wasi-snapshot-preview1` | No script |
| `webpki-roots` | `1.0.12` | No script |
| `windows-link` | `0.2.1` | No script |
| `windows-sys` | `0.52.0` | No script |
| `windows-sys` | `0.61.2` | No script |
| `windows-targets` | `0.52.6` | No script |
| `windows_aarch64_gnullvm` | `0.52.6` | `build.rs` |
| `windows_aarch64_msvc` | `0.52.6` | `build.rs` |
| `windows_i686_gnu` | `0.52.6` | `build.rs` |
| `windows_i686_gnullvm` | `0.52.6` | `build.rs` |
| `windows_i686_msvc` | `0.52.6` | `build.rs` |
| `windows_x86_64_gnu` | `0.52.6` | `build.rs` |
| `windows_x86_64_gnullvm` | `0.52.6` | `build.rs` |
| `windows_x86_64_msvc` | `0.52.6` | `build.rs` |
| `writeable` | `0.6.4` | No script |
| `yoke` | `0.8.4` | No script |
| `yoke-derive` | `0.8.4` | No script |
| `zerocopy` | `0.8.64` | `build.rs` |
| `zerocopy-derive` | `0.8.64` | No script |
| `zerofrom` | `0.1.8` | No script |
| `zerofrom-derive` | `0.1.8` | No script |
| `zeroize` | `1.9.2` | No script |
| `zerotrie` | `0.2.5` | No script |
| `zerovec` | `0.11.9` | No script |
| `zerovec-derive` | `0.11.7` | No script |
| `zip` | `9.0.5` | No script |
| `zlib-rs` | `0.6.8` | No script |
