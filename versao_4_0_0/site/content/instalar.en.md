+++
title = "Install and start"
template = "page.html"
[extra]
state = "UNDER CONSTRUCTION"
+++

This is the detailed reference for the path **with local files**. [See the ways to start first](/en/comece/).

**UNDER CONSTRUCTION.** Release `v4.0.0` still needs assembly, review and signing; this page does not claim it is published. For launch, the holder builds locally and signs binaries for **Mac Apple Silicon** and **Linux ARM**, plus the **`.zip`** package. **Windows** and **Linux x86_64** binaries come on the first Wednesday; use the manual `.zip` path on those systems at launch. There are two paths: use the `usehbn` program to place the package in your project, or download and verify the `.zip` yourself. The future `hbn` verification tool does not exist yet. Sources: decision 0012, item 10; v4 plan §§B, D, G, I; J2 plan §§J1.2–J1.5.

## Before you start

When Release `v4.0.0` is published, look for `usehbn-v4.0.0.zip`, `usehbn-v4.0.0.zip.sig`, `SHA256SUMS` and `SHA256SUMS.sig`. The signed `SHA256SUMS` contains hashes for the `.zip` and published binaries. The launch binaries are `usehbn-macos-arm64` for **Mac Apple Silicon** and `usehbn-linux-arm64` for **Linux ARM**. On Windows or Linux x86_64, follow [the manual `.zip` path](#without-the-installer-verify-the-package-yourself). Keep downloaded files together in a verification folder.

Open {{< repositorio config caminho="blob/main/versao_4_0_0/.hbn/operators/titular.pub" texto="the public titular.pub file in the repository" />}}, click **Raw**, and save it as `titular.pub` in that folder. This page does not paste the key. Its expected fingerprint is `SHA256:M7I0BUdYFErvGQjp+tL016D9j89pFQ5wS0qgbi/D6KQ`; also compare the holder's publication through a **separate channel**. A key downloaded from the package's own source is not independent proof without that comparison.

An AI **family** is the organization that trained the model. A new program name or another model from that organization is still the same family. A builder and two reviewers must come from three different families for a reviewed delivery.

## Verify the signed hash list

`allowed_signers` is a local file containing the identity `titular` and its public key. A **namespace** labels the purpose of a signature: `usehbn-binarios` is for the hash list, and `usehbn-pacote` is for the `.zip`. It prevents using a signature made for one purpose as proof of another.

On macOS or Linux, open a terminal in the verification folder:

```sh
ssh-keygen -lf titular.pub
printf 'titular %s\n' "$(cat titular.pub)" > allowed_signers
ssh-keygen -Y verify -f allowed_signers -I titular -n usehbn-binarios -s SHA256SUMS.sig < SHA256SUMS
```

On Windows, open PowerShell in the verification folder:

```powershell
ssh-keygen -lf .\titular.pub
$key = (Get-Content -Raw .\titular.pub).Trim()
"titular $key" | Set-Content -Encoding ascii .\allowed_signers
cmd /c "ssh-keygen -Y verify -f allowed_signers -I titular -n usehbn-binarios -s SHA256SUMS.sig < SHA256SUMS"
```

Compare the `ssh-keygen -lf` fingerprint with this page **and** the holder's separate publication. Signature verification must say `Good "usehbn-binarios" signature for titular`. On any error or mismatch, **do not use the package**.

## Use the installer on your system

After verifying the signed list, check the hash **of the binary you downloaded**. Use its exact Release name. The output must say `OK` for that file. The signed `SHA256SUMS` is the hash reference.

### Mac Apple Silicon — launch

```sh
shasum -a 256 -c SHA256SUMS --ignore-missing
```

After seeing `OK` for the binary, replace these two placeholders with your actual paths. These correspond to `usehbn instalar` and `usehbn verificar` without assuming the published file's name:

```sh
BINARIO="ABSOLUTE_PATH_TO_VERIFIED_BINARY"
PROJETO="ABSOLUTE_PATH_TO_PROJECT_FOLDER"
chmod +x "$BINARIO"
cd "$PROJETO"
"$BINARIO" instalar
"$BINARIO" verificar
```

The program verifies the package signature and SHA-256 using its embedded key and **does not execute package contents**.

### Linux ARM — launch

```sh
sha256sum -c SHA256SUMS --ignore-missing
```

After seeing `OK` for the ARM binary, use the same execution commands as on macOS, with the actual binary and project paths. Run `instalar` and `verificar` from that project folder. On Linux x86_64, use the manual `.zip` until the first Wednesday.

### Windows — binary planned for the first Wednesday

At the v4.0.0 launch, use the manual `.zip` described below. When the Windows binary ships on the first Wednesday, replace these paths in PowerShell with the binary listed in the Release and your project folder:

```powershell
$binary = "ABSOLUTE_PATH_TO_VERIFIED_BINARY"
$project = "ABSOLUTE_PATH_TO_PROJECT_FOLDER"
certutil -hashfile "$binary" SHA256
Set-Location $project
& $binary instalar
& $binary verificar
```

Compare the `certutil` hash with that file's line in the **authenticated** `SHA256SUMS`. Run the binary only after they match. The last two commands correspond to `usehbn instalar` and `usehbn verificar`.

**Operating system warning:** these binaries have no operating system code signature yet. Gatekeeper on macOS and SmartScreen on Windows may warn. If you proceed, allow **only the file you verified**, after comparing its signature and hash. Do not disable protection for the whole system. Real Release installation trials remain open.

## Without the installer: verify the package yourself

Download `usehbn-v4.0.0.zip` and `usehbn-v4.0.0.zip.sig` from the same Release. After checking the key and signed `SHA256SUMS`, compare the `.zip` hash with its line in that signed list. On macOS or Linux, the hash command above also checks the `.zip` if it is in the same folder; look for `usehbn-v4.0.0.zip: OK`. On Windows, use:

```powershell
certutil -hashfile .\usehbn-v4.0.0.zip SHA256
```

Compare the result with the `.zip` line in `SHA256SUMS`. Then verify the **zip's own signature**. On macOS or Linux:

```sh
ssh-keygen -Y verify -f allowed_signers -I titular -n usehbn-pacote -s usehbn-v4.0.0.zip.sig < usehbn-v4.0.0.zip
```

On Windows PowerShell:

```powershell
cmd /c "ssh-keygen -Y verify -f allowed_signers -I titular -n usehbn-pacote -s usehbn-v4.0.0.zip.sig < usehbn-v4.0.0.zip"
```

The correct result is `Good "usehbn-pacote" signature for titular`. With any other result, a wrong hash or missing file, **do not use the package**. After verification, extract the `.zip`, open `00-LEIA-PRIMEIRO.md`, and follow the [student exercise](/en/exercicio/). In a browser or on a phone, paste its browser variant and keep the conversation record yourself. Saying “usehbn” alone to an AI without the documents does not install the protocol.

## What the program does and its limits

The `usehbn instalar`, `usehbn verificar`, `entrevista`, `pedidos`, `pareceres` and `conferir-pasta` commands belong to the Rust workspace in `06-arvores/estavel/`, **UNDER CONSTRUCTION**. Technical validation is done by peer reviewers; the core only organizes and shows traceability. It does not authenticate people or reports, issue a `hbn` tool seal or authorize irreversible acts. A consistent chain without an external anchor can be rewritten by someone controlling the whole folder. Sources: J2 §§J1.2(e), J1.3; `06-arvores/estavel/README.md` and `ESTADO.md`.
