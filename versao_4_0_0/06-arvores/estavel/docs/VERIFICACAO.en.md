# Stable Tree Verification

**EM CONSTRUÇÃO (UNDER CONSTRUCTION).** Local evidence from the OpenAI constructor; not independent review. Requirements: [FONTES](FONTES.en.md). Detailed output from the earlier run is in [EVIDENCIAS.txt](EVIDENCIAS.txt).

| Check | Observed result |
|---|---|
| `cargo test --offline --locked` in the C6-final workshop on 2026-11-24 | **71 tests passed**, 0 failed, 0 ignored: 22 installer library + 2 CLI + 2 CLI integration + 45 core; no doc-test cases |
| `python3 -m unittest discover -s scripts -p 'test_construir.py' -v` in C6-final | **3 tests passed**: generic pattern accepted, named paths rejected, exact root and home rejected without case sensitivity |
| `cargo clippy --offline --locked -- -D warnings` in an earlier run | **Exit 0, no warnings**; not rerun for this update |
| `python3 scripts/construir.py build` in C6-final | **Exit 0** after fixing a false positive; Mac arm64 (`aarch64-apple-darwin`); executable SHA-256 `8eafee6fcd1568b302fbb7cafb880cebfacf62b431c5e7e2fccce222c8be9370`; `.tmp/` absent afterward |
| `cargo fmt --all -- --check` in an earlier run | **Exit 0**; not rerun for this update |
| Dossier ledger, read only, earlier run | **349 records verified by Rust**, including 3 null targets/hashes; snapshot identified in EVIDENCIAS |
| Locked dependencies, earlier run | **No crate missing from cache**; 151 external packages; 29 build scripts read, documented in [DEPENDENCIAS](DEPENDENCIAS.en.md) |

The first C1f attempt failed five installer tests because the reused `target/` binary had `CARGO_MANIFEST_DIR` from the C1e workshop. After `cargo clean -p usehbn`, the same command recompiled the package at the current path and all 71 tests passed (exit 0). In C6-final, the first build compiled but rejected its own executable because of the generic text `/users/~/`; the check now requires a name component, and the second build passed. Current environment: `aarch64-apple-darwin`, `rustc 1.99.0 (b940084d7 2026-09-28)`, `cargo 1.99.0 (5f94df478 2026-08-27)`. Rust 1.89 is the declared manifest minimum, not a tested toolchain. [construir.py](../scripts/construir.py) fixes `--offline --locked`, remaps compilation paths, records rustc, and keeps temporary files inside the tree only while the command runs, removing them even if the command fails. `target/` remains local and must be excluded before copying the folder. For release builds, the script rejects local paths in the executable and prints its SHA-256.

## Negative coverage

- R17 §2/4: empty intent, free-speech ordering, omitted channel inventory, incompatible enrollment, more than 50 questions including improvements, blocks over 4, both required pre-block lines, five options, justified A, declared viable B–D, empty E, preselection, silence, requests for explanation, technical explanations and final improvement questions. Interpretation confirmation is typed and separate from speech; rejection/correction cannot advance. Line hashing preserves spaces and removes only the final newline.
- R17 §9.3: missing/invalid reviews, changed package, duplicate/constructor/unknown families, high security findings, medium findings incompatible with ok, any return with two reviewers, two ok among three without high security, unknown authors, low findings after three cycles, and incomplete/invented part receipts.
- J2 J1.2(e): false question/answer references, unrecorded series, changed bytes and missing sources; checklists organize evidence without judging technical merit.
- J2 J1.4: path classes, preserved prefixes, escapes, ambiguous names, symbolic links, stale last link, tampered chain, busy lock, concurrent readers during atomic replacement, failed replacement preserving the ledger, and input text never executed. Numbering uses files and the ledger and does not reuse gaps still known in history.
- J2 J1.3: normal/error output from every core command carries the required warning and does not reproduce reserved markers received in data.
- Installer: a synthetic package with the Stable Tree README installs; without it, or with only the old paths, no installation remains. The test checks relative links in `INICIO.md` against required documents and those in `INICIO.en.md` against expected destinations; it detects a byte change in the installed file. `INICIO.en.md` is not installed yet: its `README.en.md` must join `ENTRY_DOCUMENTS` before that happens. The NOTE is cited by a literal phrase in `INICIO.md`, without a Markdown link; changing the phrase requires updating the test. The public `verificar` command still needs a real holder-signed package.
- Core paths: `hbn/` under an absolute system temporary directory works even when an ancestor is a link; a link at or below `hbn/` is rejected with the component named.

The `absolute_system_temp_directory_is_accepted` test ran through direct `cargo test`. `construir.py test` sets `TMPDIR` inside this tree and does not cover the `/var` to `/private/var` path on macOS.

## Dynamic no-network evidence

`usehbn/tests/core_commands.rs` runs interview, requests, reviews and folder checking, with success and refusals, under a library intercepting `socket`, `connect`, `sendto`, `sendmsg` and `getaddrinfo`. Five negative controls call those APIs; each exits 97. Core commands finish as expected without triggering the monitor. This passed on the Mac used here. The blocking test does not make a real connection.

This is evidence for the executed flows and instrumented APIs. It does not cover direct system calls, all future code, Windows or an actual Linux run. The monitor test explicitly fails on Windows because its implementation is absent. The installer uses network access when installation is requested; no online installation ran here. Dependency build-script review has a different scope from no-network core command testing.

## Remaining limits

Not performed: Google/Anthropic review of this correction; holder approval; publishing, Release, signing/notarization; real HTTPS installation or installation with a real holder-signed ZIP; Linux ARM binary build and signature; Windows/Linux runs; a real user trial; guard (b) integration into the final tree; hbn guarantees A–G; concurrent hostile replacement of ancestor directories; physical power-loss recovery; comprehensive transitive/toolchain audit; online vulnerability research. Linux ARM proof depends on transport by the holder; [EVIDENCIAS.txt](EVIDENCIAS.txt) only records an earlier Mac build. Dependency review was local and offline.

Viability of alternatives, explanation quality, channel metadata, origins and authorship remain declarations to review, not authenticated facts. New module version/review-request references are mandatory fields, but the core does not establish that those external artifacts were built. Ledger and delivery files are not one transaction. Privacy scanning is heuristic. Anyone able to rewrite the whole directory can rebuild the chain.

Confidence: high in the stated local results; limited for security beyond those conditions and for promotion. State remains **EM CONSTRUÇÃO**; criteria in [ESTADO](../ESTADO.en.md). [Português](VERIFICACAO.md).

## Delivery checks

In the earlier run, 182 local links and 12 installation-template links resolved against the read-only overlay. No real consolidation or automatic heading-anchor validation was performed. Every PT text has an EN counterpart. In this correction, a scan for personal paths outside `target/` found none. The binary is not included in this source delivery.
