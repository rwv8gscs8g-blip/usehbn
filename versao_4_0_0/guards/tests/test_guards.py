#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Casos positivos e ataques em repositórios descartáveis, sem rede."""
import base64
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

SOURCE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SOURCE))
import verify as guard_verify

V = "versao_4_0_0"
P = V + "/"
MANIFEST = P + "MANIFESTO-SHA256.txt"
EXUVIA = P + "EXUVIA-AUTORIZADA.md"
AUTH_DIR = P + "01-estado/autorizacoes/"
IDENTITY = P + "guards/identidade-publica.json"
PIN = "SHA256:M7I0BUdYFErvGQjp+tL016D9j89pFQ5wS0qgbi/D6KQ"
HEADER = f"HOT_VERSION: {V} | BOOT: {V}/BOOT.md | CONFIRMACAO_DISCO: SIM"
TEST_NAME = "Pessoa" + " Pública" + " Sintética"
TEST_EMAIL = "publico" + "@" + "example.invalid"


def run(args, cwd=None, data=None, env=None, check=True):
    clean = os.environ.copy()
    for name in list(clean):
        if name.startswith(("GIT_", "HBN_")):
            clean.pop(name)
    clean.update({"GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
                  "GIT_AUTHOR_NAME": TEST_NAME, "GIT_COMMITTER_NAME": TEST_NAME,
                  "GIT_AUTHOR_EMAIL": TEST_EMAIL,
                  "GIT_COMMITTER_EMAIL": TEST_EMAIL})
    clean.update(env or {})
    result = subprocess.run(args, cwd=cwd, input=data, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, env=clean)
    if check and result.returncode:
        raise RuntimeError("comando de fixture falhou: " + args[0] + "\n" + result.stderr.decode())
    return result


def git(repo, *args):
    return run(["git", "-c", "core.hooksPath=/dev/null", *args], cwd=repo).stdout


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write(repo, path, data):
    target = repo / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data if isinstance(data, bytes) else data.encode())


def stage(repo):
    # Repositórios sintéticos; nunca usado na oficina de trabalho.
    git(repo, "add", ".")


def snapshot(repo):
    tree = {}
    for item in git(repo, "ls-files", "--stage", "-z").split(b"\0"):
        if item:
            meta, path = item.split(b"\t", 1)
            mode, oid, _ = meta.decode().split()
            tree[path.decode()] = (mode, git(repo, "cat-file", "blob", oid))
    return tree


def manifest(repo):
    stage(repo)
    tree = snapshot(repo)
    omit = {MANIFEST, EXUVIA, EXUVIA + ".sig"}
    write(repo, MANIFEST, "".join(digest(data) + "  " + path + "\n"
          for path, (_, data) in sorted(tree.items()) if path not in omit))
    stage(repo)


def sign(repo, path, key, namespace="usehbn-exuvia"):
    sig = repo / (path + ".sig")
    if sig.exists():
        sig.unlink()
    run(["ssh-keygen", "-Y", "sign", "-f", str(key), "-n", namespace, str(repo / path)])


def json_doc(obj):
    return "# Autorização de teste\n\n```json\n" + json.dumps(obj, ensure_ascii=False, indent=2) + "\n```\n"


def authorize(repo, key, name="20261123-120000-teste", namespace="usehbn-exuvia", tweak=None):
    stage(repo)
    old = {}
    for item in git(repo, "ls-tree", "-rz", "HEAD").split(b"\0"):
        if item:
            meta, path = item.split(b"\t", 1)
            mode, _, oid = meta.decode().split()
            old[path.decode()] = (mode, git(repo, "cat-file", "blob", oid))
    new = snapshot(repo)
    changes = []
    for path in sorted(old.keys() | new.keys()):
        protected = path in {"AGENTS.md", "CODEOWNERS", ".hbn/active-version"} or path.startswith(
            (P + "guards/", P + "02-regras/", P + "06-arvores/estavel/", ".github/",
             ".hbn/operators/", P + ".hbn/operators/", P + "site/templates/")) or path == P + "site/config.toml"
        if protected and old.get(path) != new.get(path):
            status = "D" if path not in new else "A" if path not in old else "M"
            mode, data = old[path] if status == "D" else new[path]
            changes.append({"path": path, "status": status, "mode": mode, "sha256": digest(data)})
    obj = {"schema": "usehbn-autorizacao-v1", "base_commit": git(repo, "rev-parse", "HEAD").decode().strip(),
           "changes": changes}
    if tweak:
        tweak(obj)
    path = AUTH_DIR + name + ".md"
    write(repo, path, json_doc(obj))
    sign(repo, path, key, namespace)
    manifest(repo)
    return path


def commit(repo, *, env=None, message="fixture"):
    stage(repo)
    run(["git", "-c", "core.hooksPath=/dev/null", "commit", "-q", "-m", message], cwd=repo, env=env)
    return git(repo, "rev-parse", "HEAD").decode().strip()


def main():
    private_prefix = "vm"
    private_suffix = "sintetica-exemplo"
    private_value = private_prefix + "-" + private_suffix
    private_print = guard_verify.fingerprint_window(private_value.replace("-", ""))
    assert private_print == "d07ecd0c8f7a7f2679c87cb7bd4cf4c0c3d304118215133944bf0d496629c0e6"
    assert guard_verify.fingerprint_window(private_value) == "dbd74be3e2bb66a07ea025609e3111c05ed298437b4514a01923dbc02bbfa80f"
    assert private_print in guard_verify.identifying_prints(private_value)
    parent = SOURCE / ".test-tmp"
    if parent.exists():
        raise RuntimeError(".test-tmp já existe; não remover dados desconhecidos")
    parent.mkdir(mode=0o700)
    total = 0
    total += 1
    print(HEADER + " | TESTE OK: vetor fixo de impressões sintéticas")
    try:
        with tempfile.TemporaryDirectory(prefix="suite-", dir=parent) as temp:
            root = Path(temp)
            key = root / "chave-sintetica"
            run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", "", "-f", str(key)])
            pub = key.with_suffix(".pub").read_bytes().strip()
            fp = "SHA256:" + base64.b64encode(hashlib.sha256(base64.b64decode(pub.split()[1])).digest()).decode().rstrip("=")
            template = root / "template"
            template.mkdir()
            git(template, "init", "-q")
            git(template, "config", "--local", "user.name", TEST_NAME)
            git(template, "config", "--local", "user.email", TEST_EMAIL)
            write(template, ".hbn/active-version", V + "\n")
            write(template, ".hbn/operators/titular.pub", pub + b"\n")
            write(template, ".hbn/operators/allowed_signers", b"titular " + pub + b"\n")
            write(template, P + ".hbn/operators/titular.pub", pub + b"\n")
            for source in SOURCE.rglob("*"):
                if source.is_file() and ".test-tmp" not in source.parts and not any(p.startswith(".verify-") for p in source.parts):
                    rel = source.relative_to(SOURCE).as_posix()
                    data = source.read_bytes()
                    if rel == "verify.py":
                        # Só a cópia sintética troca a impressão; produção não tem bypass.
                        data = data.replace(PIN.encode(), fp.encode())
                    elif rel == "privacidade-impressoes.txt":
                        data = (private_print + "\n").encode()
                    write(template, P + "guards/" + rel, data)
            write(template, IDENTITY, json.dumps({"schema": "usehbn-identidade-publica-v1",
                  "nome": TEST_NAME, "email": TEST_EMAIL}, ensure_ascii=False) + "\n")
            sign(template, IDENTITY, key)
            write(template, P + "BOOT.md", "# BOOT de teste\n")
            write(template, P + "texto.md", "texto público\n")
            write(template, "AGENTS.md", "# Entrada\n")
            write(template, "README.md", "# useHBN\n")
            write(template, ".github/ISSUE_TEMPLATE/proposta.md", "# Proposta de teste\n")
            write(template, ".github/ISSUE_TEMPLATE/config.yml", "blank_issues_enabled: false\n")
            write(template, P + "02-regras/regra.md", "Regra de teste.\n")
            write(template, P + "06-arvores/estavel/Cargo.toml", "# teste\n")
            manifest(template)
            write(template, EXUVIA, json_doc({"schema": "usehbn-exuvia-v1",
                 "frase_titular": "O protocolo nasce para o público na V4. Começamos daqui.",
                 "manifesto_sha256": digest((template / MANIFEST).read_bytes())}))
            sign(template, EXUVIA, key)
            stage(template)
            runner = template / P / "guards/hbn-guards-runner.sh"
            ci = template / P / "guards/ci-entry.sh"
            generator = template / P / "guards/gerar-impressoes.py"
            generated = run([sys.executable, "-B", str(generator)],
                            data=(private_value + "\n").encode()).stdout.decode().splitlines()
            assert generated == sorted({private_print, guard_verify.fingerprint_window(private_value)})
            assert not run([sys.executable, "-B", str(generator), private_value],
                           data=b"", check=False).returncode == 0
            assert run([sys.executable, "-B", str(generator)],
                       data=b"um dois tres quatro\n", check=False).returncode != 0
            total += 1
            print(HEADER + " | TESTE OK: gerador lê stdin e publica só termo inteiro")

            def check(name, repo, expected=True, *, ci_mode=False, base=None, extra=None,
                      trusted=template, env=None, reason=None, push_input=None):
                nonlocal total
                args = ["bash", str(ci if ci_mode else runner), "--repo", str(repo)]
                if ci_mode and base:
                    args += ["--trusted-root", str(trusted)]
                args += extra or []
                run_env = {"HBN_DIFF_BASE": base} if base else {}
                run_env.update(env or {})
                result = run(args, cwd=repo, data=push_input, env=run_env, check=False)
                ok = result.returncode == 0
                output = result.stdout.decode() + result.stderr.decode()
                if ok != expected or reason and reason not in output:
                    raise AssertionError(name + "\n" + result.stdout.decode() + result.stderr.decode())
                total += 1
                print(HEADER + " | TESTE OK: " + name)

            check("primeiro índice assinado", template)
            genesis = commit(template)
            check("primeiro CI sem base", template, ci_mode=True)

            def fresh(name):
                repo = root / name
                shutil.copytree(template, repo)
                return repo

            # A política de produção conserva os hashes das três fontes. Para
            # exercitar o mecanismo sem depender dessas fontes no pacote final,
            # cada repositório descartável usa um conteúdo sintético e seu hash.
            sha_cases = {
                P + "06-arvores/estavel/usehbn-nucleo/src/reviews.rs": "ecef81e1b6aa40b433f3210a5a952816c162f4a67e1b62933e42752c5335a3b2",
                P + "06-arvores/estavel/scripts/construir.py": "d2e8b1762c3ccb18ada4fd67251d324563bd013632227f9e6931e3120b0f047c",
                P + "04-radar/fichas/typer.md": "c3ba0b105653e4bcf1f61df66e3cc329a18d439d359a61bfe1e91986b4bd4a09",
            }
            production_rules = json.loads((SOURCE / "privacidade-excecoes.txt").read_text())
            assert not any(rule["kind"] == "sha256" and rule["path"] == "LICENSE"
                           for rule in production_rules)
            assert {rule["path"]: rule["sha256"] for rule in production_rules
                    if rule["kind"] == "sha256" and rule["path"] in sha_cases} == sha_cases
            synthetic_email = b"pessoa" + b"@" + b"example.invalid\n"
            for name, path in (("reviews", P + "06-arvores/estavel/usehbn-nucleo/src/reviews.rs"),
                               ("construir", P + "06-arvores/estavel/scripts/construir.py"),
                               ("typer", P + "04-radar/fichas/typer.md")):
                repo = fresh("excecao-sha-" + name)
                rules = json.loads((repo / P / "guards/privacidade-excecoes.txt").read_text())
                for rule in rules:
                    if rule["kind"] == "sha256" and rule["path"] == path:
                        rule["sha256"] = digest(synthetic_email)
                write(repo, P + "guards/privacidade-excecoes.txt", json.dumps(rules))
                write(repo, path, synthetic_email)
                check("sha256 aceita conteúdo exato " + name, repo, extra=["--privacy-only"])
                write(repo, path, synthetic_email[:-1] + b"!")
                check("sha256 bloqueia um byte alterado " + name, repo, False,
                      extra=["--privacy-only"], reason="e-mail")
                write(repo, path, synthetic_email)
                write(repo, path + ".copia", synthetic_email)
                check("sha256 bloqueia outro caminho " + name, repo, False,
                      extra=["--privacy-only"], reason="e-mail")

            sha_path = P + "06-arvores/estavel/usehbn-nucleo/src/reviews.rs"
            for name, value, environment, reason in (
                ("impressão", private_value, {}, "identificador privado"),
                ("lista local", "termo-local-inventado",
                 {"HBN_PRIVACIDADE_LOCAL": str(root / "sha-termos-locais.txt")},
                 "identificador local"),
            ):
                repo = fresh("sha-nao-suspende-" + name.replace(" ", "-"))
                if environment:
                    (root / "sha-termos-locais.txt").write_text(value + "\n")
                rules = json.loads((repo / P / "guards/privacidade-excecoes.txt").read_text())
                for rule in rules:
                    if rule["kind"] == "sha256" and rule["path"] == sha_path:
                        rule["sha256"] = digest((value + "\n").encode())
                write(repo, P + "guards/privacidade-excecoes.txt", json.dumps(rules))
                write(repo, sha_path, value + "\n")
                check("sha256 mantém " + name, repo, False,
                      extra=["--privacy-only"], env=environment, reason=reason)

            repo = fresh("licenca-sem-excecao")
            write(repo, "LICENSE", "texto público de licença\n")
            manifest(repo)
            check("LICENSE passa sem exceção sha256", repo)

            # A impressão candidata vale no próprio registro. A forma legível
            # é construída de bytes para não aparecer no arquivo desta suíte.
            new_private = bytes.fromhex("6e7576656d2d736f6d6272612d696e76656e74616461").decode()
            new_prints = sorted({private_print, *guard_verify.whole_term_prints(new_private)})
            repo = fresh("impressao-nova-com-arquivo")
            write(repo, P + "guards/privacidade-impressoes.txt", "\n".join(new_prints) + "\n")
            write(repo, P + "texto.md", new_private + "\n")
            authorize(repo, key)
            check("impressão nova bloqueia arquivo no mesmo registro", repo, False,
                  reason="identificador privado em " + P + "texto.md")
            commit(repo)
            check("impressão nova bloqueia arquivo no CI do mesmo registro", repo, False,
                  ci_mode=True, base=genesis,
                  reason="identificador privado em " + P + "texto.md")

            repo = fresh("impressao-nova-com-mensagem")
            write(repo, P + "guards/privacidade-impressoes.txt", "\n".join(new_prints) + "\n")
            authorize(repo, key)
            commit(repo, message=new_private)
            check("impressão nova bloqueia mensagem no mesmo registro", repo, False,
                  ci_mode=True, base=genesis, reason="identificador privado em commit")

            repo = fresh("impressao-nova-com-etiqueta")
            write(repo, P + "guards/privacidade-impressoes.txt", "\n".join(new_prints) + "\n")
            authorize(repo, key)
            commit(repo)
            git(repo, "tag", "-a", "v4.0.0", "-m", new_private)
            check("impressão nova bloqueia mensagem da etiqueta", repo, False,
                  ci_mode=True, base=genesis, reason="identificador privado em tag")

            repo = fresh("impressao-do-pai-removida")
            write(repo, P + "guards/privacidade-impressoes.txt", "\n".join(new_prints) + "\n")
            authorize(repo, key)
            commit(repo)
            write(repo, P + "guards/privacidade-impressoes.txt", private_print + "\n")
            authorize(repo, key, name="20261123-120001-teste")
            commit(repo, message=new_private)
            check("impressão do pai vale na mensagem que a remove", repo, False,
                  ci_mode=True, base=genesis, reason="identificador privado em commit")

            repo = fresh("impressao-do-pai-na-etiqueta")
            write(repo, P + "guards/privacidade-impressoes.txt", "\n".join(new_prints) + "\n")
            authorize(repo, key)
            commit(repo)
            write(repo, P + "guards/privacidade-impressoes.txt", private_print + "\n")
            authorize(repo, key, name="20261123-120001-teste")
            commit(repo)
            git(repo, "tag", "-a", "v4.0.0", "-m", new_private)
            check("impressão do pai vale na etiqueta que aponta o registro", repo, False,
                  ci_mode=True, base=genesis, reason="identificador privado em tag")

            key_path = P + "06-arvores/estavel/usehbn/assets/titular.pub"
            repo = fresh("excecao-chave")
            write(repo, key_path, pub + b"\n")
            check("public-key aceita chave no caminho exato", repo, extra=["--privacy-only"])
            write(repo, key_path, pub + b"!\n")
            check("public-key bloqueia chave alterada", repo, False,
                  extra=["--privacy-only"], reason="cópia exata")
            write(repo, key_path, pub + b"\n")
            write(repo, key_path + ".copia", pub + b"\n")
            check("public-key bloqueia chave em outro caminho", repo, False,
                  extra=["--privacy-only"], reason="chave pública fora do lugar")

            repo = fresh("publico")
            write(repo, P + "texto.md", "alteração pública\n")
            manifest(repo)
            check("alteração pública sem assinatura nova", repo)
            msg = repo / ".git/COMMIT_EDITMSG"
            msg.write_text("mudança\n")
            check("contrato commit-msg", repo, extra=["--commit-msg", str(msg)])
            check("commit-msg ausente bloqueia", repo, False, extra=["--commit-msg", str(msg) + "-ausente"])
            msg.write_text(private_value + "\n")
            check("commit-msg bloqueia impressão em mensagem", repo, False,
                  extra=["--commit-msg", str(msg)], reason="identificador privado")
            commit(repo)
            check("CI com base e confiança separada", repo, ci_mode=True, base=genesis)
            check("pre-push aceita metadados públicos", repo, extra=["--pre-push"])
            other_ref_line = ("refs/heads/outra " + genesis + " refs/heads/outra " + "0" * 40 + "\n").encode()
            check("pre-push recusa ref diferente de HEAD", repo, False,
                  extra=["--pre-push"], push_input=other_ref_line, reason="ponta HEAD")
            check("CI sem base não repete gênese", repo, False, ci_mode=True)
            git(repo, "rm", "-rf", "--cached", ".")
            check("índice vazio não usa worktree", repo, False)

            repo = fresh("autor-sintetico-permitido")
            write(repo, P + "texto.md", "autor público\n")
            manifest(repo)
            commit(repo)
            check("autor e responsável sintéticos permitidos no CI", repo, ci_mode=True, base=genesis)

            repo = fresh("autor-email-alheio")
            write(repo, P + "texto.md", "mudança pública\n")
            manifest(repo)
            commit(repo, env={"GIT_AUTHOR_EMAIL": "outra" + "@" + "example.invalid"})
            check("outro e-mail de autor bloqueia no envio", repo, False,
                  extra=["--pre-push"], reason="fora da lista pública assinada")
            check("outro e-mail de autor bloqueia no CI", repo, False,
                  ci_mode=True, base=genesis, reason="fora da lista pública assinada")

            repo = fresh("responsavel-email-alheio")
            write(repo, P + "texto.md", "mudança pública\n")
            manifest(repo)
            commit(repo, env={"GIT_COMMITTER_EMAIL": "outra" + "@" + "example.invalid"})
            check("outro e-mail do responsável bloqueia no CI", repo, False,
                  ci_mode=True, base=genesis, reason="fora da lista pública assinada")
            check("outro e-mail do responsável bloqueia no pre-push", repo, False,
                  extra=["--pre-push"], reason="fora da lista pública assinada")

            repo = fresh("mensagem-privada")
            write(repo, P + "texto.md", "mudança pública\n")
            manifest(repo)
            commit(repo, message=private_value)
            check("termo barrado na mensagem do registro bloqueia", repo, False,
                  ci_mode=True, base=genesis, reason="identificador privado")
            check("termo barrado na mensagem bloqueia antes do envio", repo, False,
                  extra=["--pre-push"], reason="identificador privado")

            repo = fresh("etiqueta-anotada-permitida")
            git(repo, "tag", "-a", "v4.0.0", "-m", "etiqueta pública")
            check("etiqueta anotada pública passa no CI", repo, ci_mode=True, base=genesis)
            tag_oid = git(repo, "rev-parse", "refs/tags/v4.0.0").decode().strip()
            push_line = ("refs/tags/v4.0.0 " + tag_oid + " refs/tags/v4.0.0 " + "0" * 40 + "\n").encode()
            check("pre-push confere etiqueta anotada do stdin", repo,
                  extra=["--pre-push"], push_input=push_line)

            repo = fresh("etiqueta-mensagem-privada")
            git(repo, "tag", "-a", "v4.0.0", "-m", private_value)
            check("termo barrado na mensagem da etiqueta bloqueia", repo, False,
                  ci_mode=True, base=genesis, reason="identificador privado")
            check("termo barrado na etiqueta bloqueia antes do envio", repo, False,
                  extra=["--pre-push"], reason="identificador privado")

            repo = fresh("etiqueta-responsavel-alheio")
            run(["git", "tag", "-a", "v4.0.0", "-m", "etiqueta pública"], cwd=repo,
                env={"GIT_COMMITTER_EMAIL": "outra" + "@" + "example.invalid"})
            check("outro e-mail do responsável pela etiqueta bloqueia", repo, False,
                  ci_mode=True, base=genesis, reason="fora da lista pública assinada")

            repo = fresh("identidade-nao-preenchida")
            write(repo, IDENTITY, json.dumps({"schema": "usehbn-identidade-publica-v1",
                  "nome": "IDENTIDADE-PUBLICA-A-PREENCHER",
                  "email": "IDENTIDADE-PUBLICA-A-PREENCHER"}) + "\n")
            sign(repo, IDENTITY, key)
            check("marcador da identidade não preenchido bloqueia", repo, False,
                  extra=["--privacy-only"], reason="ainda não preenchida")

            repo = fresh("identidade-sem-assinatura")
            write(repo, IDENTITY, json.dumps({"schema": "usehbn-identidade-publica-v1",
                  "nome": TEST_NAME, "email": "outro" + "@" + "example.invalid"}) + "\n")
            check("identidade pública alterada sem assinatura bloqueia", repo, False,
                  extra=["--privacy-only"], reason="assinatura SSHSIG inválida")

            repo = fresh("identidade-sem-autorizacao")
            write(repo, IDENTITY, json.dumps({"schema": "usehbn-identidade-publica-v1",
                  "nome": "Outra Pessoa", "email": TEST_EMAIL}) + "\n")
            sign(repo, IDENTITY, key)
            manifest(repo)
            check("lista pública assinada ainda exige autorização da mudança", repo, False,
                  reason="mudança protegida exige exatamente uma autorização nova")

            identity_local = root / "nome-publico-local.txt"
            identity_local.write_text(TEST_NAME + "\n")
            repo = fresh("identidade-fora-do-metadado")
            write(repo, P + "texto.md", TEST_NAME + "\n")
            manifest(repo)
            check("nome permitido nos metadados continua barrado no arquivo", repo, False,
                  env={"HBN_PRIVACIDADE_LOCAL": str(identity_local)}, reason="identificador local")

            repo = fresh("sem-assinatura")
            write(repo, P + "02-regras/regra.md", "mudança protegida\n")
            manifest(repo)
            check("regra sem assinatura bloqueia", repo, False)
            authorize(repo, key)
            check("regra assinada passa", repo)
            commit(repo)
            check("regra assinada no CI", repo, ci_mode=True, base=genesis)
            check("base diferente da confiança bloqueia", repo, False, ci_mode=True,
                  base=git(repo, "rev-parse", "HEAD").decode().strip())

            repo = fresh("modelo-issue")
            write(repo, ".github/ISSUE_TEMPLATE/proposta.md", "# Proposta alterada\n")
            manifest(repo)
            check("modelo de issue protegido sem assinatura", repo, False)
            authorize(repo, key)
            check("modelo de issue assinado", repo)

            repo = fresh("github-fora-do-escopo")
            write(repo, ".github/arquivo-solto.md", "fora da estrutura\n")
            authorize(repo, key)
            check("arquivo GitHub fora dos caminhos admitidos bloqueia", repo, False)

            repo = fresh("namespace")
            write(repo, "AGENTS.md", "nova entrada\n")
            authorize(repo, key, namespace="usehbn-pacote")
            check("namespace de pacote não autoriza regra", repo, False)

            repo = fresh("sha-errado")
            write(repo, P + "06-arvores/estavel/Cargo.toml", "mudança\n")
            authorize(repo, key, tweak=lambda x: x["changes"][0].update(sha256="0" * 64))
            check("hash autorizado diferente bloqueia", repo, False)

            for name, path in (
                ("lockfile", "Cargo.lock"),
                ("chave-embutida", "usehbn/assets/titular.pub"),
                ("familias", "usehbn-nucleo/dados/familias.json"),
            ):
                repo = fresh("estavel-" + name)
                write(repo, P + "06-arvores/estavel/" + path, "mudança de teste\n")
                manifest(repo)
                check("árvore estável exige assinatura: " + name, repo, False,
                      reason="mudança protegida exige exatamente uma autorização nova")

            repo = fresh("exploracao")
            write(repo, P + "06-arvores/exploracao/rascunho.md", "rascunho de teste\n")
            manifest(repo)
            check("árvore de exploração não exige assinatura", repo)

            repo = fresh("cobertura")
            write(repo, "AGENTS.md", "entrada nova\n")
            write(repo, P + "02-regras/regra.md", "mudança\n")
            authorize(repo, key, tweak=lambda x: x["changes"].pop())
            check("cobertura parcial bloqueia", repo, False)

            repo = fresh("reuso")
            write(repo, "AGENTS.md", "autorizado\n")
            path = authorize(repo, key)
            commit(repo)
            write(repo, "AGENTS.md", "outra alteração\n")
            manifest(repo)
            check("mesma autorização não vale no próximo registro", repo, False)
            write(repo, path, (repo / path).read_text() + "alteração\n")
            manifest(repo)
            check("registro de autorização imutável", repo, False)

            repo = fresh("chave-trocada")
            other = root / "outra-chave"
            run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", "", "-f", str(other)])
            write(repo, ".hbn/operators/titular.pub", other.with_suffix(".pub").read_bytes())
            authorize(repo, other)
            check("chave candidata não substitui confiança", repo, False)
            commit(repo)
            check("chave candidata rejeitada no CI", repo, False, ci_mode=True, base=genesis)

            repo = fresh("fora")
            write(repo, "fora.md", "fora da raiz mínima\n")
            manifest(repo)
            check("escrita fora da versão bloqueia", repo, False)

            repo = fresh("ponteiro")
            write(repo, ".hbn/active-version", ".\n")
            authorize(repo, key)
            check("ponteiro para raiz bloqueia mesmo assinado", repo, False)

            repo = fresh("manifesto")
            write(repo, P + "texto.md", "sem atualizar manifesto\n")
            stage(repo)
            check("manifesto desatualizado bloqueia", repo, False)
            manifest(repo)
            lines = (repo / MANIFEST).read_text().splitlines(True)
            write(repo, MANIFEST, "".join(lines[1:]))
            stage(repo)
            check("manifesto incompleto bloqueia", repo, False)
            write(repo, MANIFEST, "".join(lines + lines[:1]))
            stage(repo)
            check("manifesto duplicado bloqueia", repo, False)
            write(repo, MANIFEST, "".join(reversed(lines)))
            stage(repo)
            check("manifesto fora de ordem bloqueia", repo, False)

            repo = fresh("indice")
            write(repo, P + "texto.md", "seguro\n")
            manifest(repo)
            write(repo, P + "texto.md", "/" + "Users/privado/arquivo\n")
            check("worktree ruim não substitui índice bom", repo)
            manifest(repo)
            write(repo, P + "texto.md", "seguro no worktree\n")
            check("índice ruim não é escondido por worktree bom", repo, False)

            samples = {
                "email": "pessoa" + "@" + "example.invalid",
                "token": "ghp_" + "A" * 32,
                "privada": "-----BEGIN " + "OPENSSH PRIVATE KEY-----",
                "sessao": "12345678" + "-1234-4123-8123-123456789abc",
                "sessao-v7": "12345678" + "-1234-7123-8123-123456789abc",
                "conta": "account" + ": conta-pessoal",
                "maquina": private_value,
                "caminho": "/" + "Users/privado/arquivo",
            }
            for name, value in samples.items():
                repo = fresh("privacidade-" + name)
                write(repo, P + "texto.md", value + "\n")
                manifest(repo)
                check("privacidade bloqueia " + name, repo, False)

            for name, value in (
                ("maiusculas", private_value.upper()),
                ("sublinhado", private_value.replace("-", "_")),
                ("espacos", private_value.replace("-", " ")),
                ("acento", private_value.replace("sintetica", "sintética")),
            ):
                repo = fresh("impressao-" + name)
                write(repo, P + "texto.md", value + "\n")
                manifest(repo)
                check("impressão bloqueia variante " + name, repo, False,
                      reason="identificador privado")

            for name, value in (("vazia", ""), ("invalida", "nao-e-hexadecimal\n")):
                repo = fresh("lista-" + name)
                write(repo, P + "guards/privacidade-impressoes.txt", value)
                check("lista de impressões " + name + " bloqueia", repo, False,
                      extra=["--privacy-only"], reason="lista de impressões")
            repo = fresh("lista-ausente")
            (repo / P / "guards/privacidade-impressoes.txt").unlink()
            check("lista de impressões ausente bloqueia", repo, False,
                  extra=["--privacy-only"], reason="arquivo obrigatório ausente")

            local_prefix = "termo"
            local_suffix = "local-inventado"
            local_value = local_prefix + "-" + local_suffix
            local_file = root / "lista-local.txt"
            local_file.write_text(local_value.upper() + "\n")
            repo = fresh("lista-local")
            write(repo, P + "texto.md", local_value + "\n")
            manifest(repo)
            check("lista local sintética bloqueia", repo, False,
                  env={"HBN_PRIVACIDADE_LOCAL": str(local_file)}, reason="identificador local")
            for name, value in (("acento", "térmo-local-inventado"),
                                ("sublinhado", "termo_local_inventado"),
                                ("espaco", "termo local inventado")):
                repo = fresh("lista-local-" + name)
                write(repo, P + "texto.md", value + "\n")
                manifest(repo)
                check("lista local bloqueia variante " + name, repo, False,
                      env={"HBN_PRIVACIDADE_LOCAL": str(local_file)}, reason="identificador local")
            coverage_file = root / "cobertura-local.txt"
            coverage_file.write_text(private_value + "\n")
            repo = fresh("cobertura-faltando-forma")
            check("cobertura bloqueia forma inteira ausente", repo, False,
                  extra=["--privacy-coverage"], env={"HBN_PRIVACIDADE_LOCAL": str(coverage_file)},
                  reason="cobertura local incompleta")
            write(repo, P + "guards/privacidade-impressoes.txt", "\n".join(generated) + "\n")
            check("cobertura aceita duas formas inteiras", repo,
                  extra=["--privacy-coverage"], env={"HBN_PRIVACIDADE_LOCAL": str(coverage_file)})
            check("cobertura exige lista local", repo, False,
                  extra=["--privacy-coverage"], reason="HBN_PRIVACIDADE_LOCAL obrigatório")
            coverage_file.write_text(private_value + "\num dois tres quatro\n")
            check("cobertura avisa termo com quatro pedaços sem o retirar", repo,
                  extra=["--privacy-coverage"], env={"HBN_PRIVACIDADE_LOCAL": str(coverage_file)},
                  reason="ficam só na busca local")
            local_only = root / "termos-so-locais.txt"
            local_only.write_text("um dois tres quatro\n")
            coverage_file.write_text(private_value + "\n")
            check("cobertura aceita segundo arquivo só local", repo,
                  extra=["--privacy-coverage"],
                  env={"HBN_PRIVACIDADE_LOCAL": str(coverage_file),
                       "HBN_PRIVACIDADE_SO_LOCAL": str(local_only)},
                  reason="ficam só na busca local")
            repo = fresh("termo-longo-somente-local")
            write(repo, P + "texto.md", "um dois tres quatro\n")
            manifest(repo)
            check("termo longo do segundo arquivo bloqueia localmente", repo, False,
                  env={"HBN_PRIVACIDADE_SO_LOCAL": str(local_only)}, reason="identificador local")
            repo = fresh("lista-local-ausente")
            check("lista local ausente bloqueia", repo, False,
                  env={"HBN_PRIVACIDADE_LOCAL": str(root / "inexistente.txt")},
                  reason="HBN_PRIVACIDADE_LOCAL ausente")
            repo = fresh("lista-local-interna")
            internal = repo / P / "lista-local.txt"
            write(repo, P + "lista-local.txt", local_value)
            check("lista local dentro do repositório bloqueia", repo, False,
                  env={"HBN_PRIVACIDADE_LOCAL": str(internal)},
                  reason="HBN_PRIVACIDADE_LOCAL deve ficar fora")
            external_link = root / "atalho-lista-local.txt"
            external_link.symlink_to(internal)
            check("lista local por symlink para dentro bloqueia", repo, False,
                  env={"HBN_PRIVACIDADE_LOCAL": str(external_link)},
                  reason="HBN_PRIVACIDADE_LOCAL deve ficar fora")

            repo = fresh("site-config")
            write(repo, P + "site/config.toml", 'owner = "' + guard_verify.OWNER + '"\n')
            manifest(repo)
            check("config do site exige assinatura", repo, False,
                  reason="mudança protegida exige exatamente uma autorização nova")
            authorize(repo, key)
            check("conta pública aceita no config assinado do site", repo)
            repo = fresh("site-template")
            write(repo, P + "site/templates/base.html", "<main>público</main>\n")
            manifest(repo)
            check("template do site exige assinatura", repo, False,
                  reason="mudança protegida exige exatamente uma autorização nova")
            authorize(repo, key)
            check("template do site assinado passa", repo)
            repo = fresh("site-pagina")
            write(repo, P + "site/content/conta.md", guard_verify.OWNER + "\n")
            manifest(repo)
            check("conta publicada em página do site bloqueia", repo, False,
                  reason="conta publicada fora do lugar")
            for name, path in (("cargo", P + "06-arvores/estavel/usehbn/Cargo.toml"),
                               ("lib", P + "06-arvores/estavel/usehbn/src/lib.rs"),
                               ("main", P + "06-arvores/estavel/usehbn/src/main.rs")):
                repo = fresh("conta-rust-" + name)
                write(repo, path, guard_verify.OWNER + "\n")
                authorize(repo, key)
                check("conta pública aceita caminho Rust exato " + name, repo)
            for name, path in (("shield", ".github/workflows/hbn-shield.yml"),
                               ("pages", ".github/workflows/pages.yml"),
                               ("release", ".github/workflows/release.yml"),
                               ("citation", "CITATION.cff")):
                repo = fresh("conta-sem-excecao-" + name)
                write(repo, path, guard_verify.OWNER + "\n")
                if name == "citation":
                    manifest(repo)
                else:
                    authorize(repo, key)
                check("conta pública bloqueia exceção retirada " + name, repo, False,
                      reason="conta publicada fora do lugar")

            repo = fresh("symlink")
            (repo / P / "ligacao").symlink_to("texto.md")
            manifest(repo)
            check("symlink bloqueia", repo, False)

            repo = fresh("delete")
            git(repo, "rm", P + "02-regras/regra.md")
            authorize(repo, key)
            check("deleção protegida assinada usa hash anterior", repo)

            repo = fresh("modo")
            os.chmod(repo / P / "02-regras/regra.md", 0o755)
            authorize(repo, key)
            check("modo executável coberto na autorização", repo)
            os.chmod(repo / P / "02-regras/regra.md", 0o644)
            stage(repo)
            check("modo fora da autorização bloqueia", repo, False)

            repo = fresh("duas-mudancas")
            write(repo, "AGENTS.md", "primeira\n")
            authorize(repo, key)
            commit(repo)
            write(repo, "AGENTS.md", "segunda\n")
            authorize(repo, key, name="20261123-120001-teste")
            commit(repo)
            check("CI valida duas autorizações em dois registros", repo, ci_mode=True, base=genesis)

            repo = fresh("merge-sintetico")
            write(repo, "AGENTS.md", "mudança autorizada\n")
            authorize(repo, key)
            tip = commit(repo)
            tree = git(repo, "rev-parse", tip + "^{tree}").decode().strip()
            merged = git(repo, "commit-tree", tree, "-p", genesis, "-p", tip, "-m", "merge sintético").decode().strip()
            git(repo, "update-ref", "HEAD", merged)
            check("merge sintético com pai validado passa", repo, ci_mode=True, base=genesis)

            repo = fresh("merge-rollback")
            write(repo, "AGENTS.md", "nova proteção\n")
            authorize(repo, key)
            baseline = commit(repo)
            trust2 = root / "confianca-nova"
            shutil.copytree(repo, trust2)
            old_tree = git(repo, "rev-parse", genesis + "^{tree}").decode().strip()
            rollback = git(repo, "commit-tree", old_tree, "-p", baseline, "-p", genesis, "-m", "rollback sem autorização").decode().strip()
            git(repo, "update-ref", "HEAD", rollback)
            check("merge com árvore ancestral não burla assinatura", repo, False,
                  ci_mode=True, base=baseline, trusted=trust2)
            signed_tree = git(repo, "rev-parse", baseline + "^{tree}").decode().strip()
            replay = git(repo, "commit-tree", signed_tree, "-p", genesis, "-m", "reaproveita autorização em ramo antigo").decode().strip()
            replay_merge = git(repo, "commit-tree", signed_tree, "-p", baseline, "-p", replay, "-m", "merge com replay lateral").decode().strip()
            git(repo, "update-ref", "HEAD", replay_merge)
            check("ramo anterior à base não reaproveita autorização", repo, False,
                  ci_mode=True, base=baseline, trusted=trust2)

            repo = fresh("politica-candidata")
            write(repo, P + "texto.md", "pessoa" + "@" + "example.invalid\n")
            policy = repo / P / "guards/privacidade-excecoes.txt"
            rules = json.loads(policy.read_bytes())
            rules.append({"kind": "sha256", "path": P + "texto.md", "sha256": digest((repo / P / "texto.md").read_bytes())})
            write(repo, P + "guards/privacidade-excecoes.txt", json.dumps(rules))
            manifest(repo)
            check("lista de exceções candidata sem assinatura bloqueia", repo, False)
            authorize(repo, key)
            check("lista nova não se aplica à própria mudança", repo, False)

            repo = fresh("runner-candidato")
            write(repo, P + "guards/verify.py", "raise SystemExit(0)\n")
            manifest(repo)
            commit(repo)
            check("CI não executa runner candidato adulterado", repo, False, ci_mode=True, base=genesis)

            repo = fresh("transitoria")
            write(repo, "AGENTS.md", "violação transitória\n")
            manifest(repo)
            commit(repo)
            git(repo, "checkout", genesis, "--", "AGENTS.md")
            manifest(repo)
            commit(repo)
            check("CI pega mudança protegida mesmo revertida", repo, False, ci_mode=True, base=genesis)

            repo = fresh("candidato-sem-checkout")
            write(repo, P + "texto.md", "objetos Git\n")
            manifest(repo)
            commit(repo)
            for child in list(repo.iterdir()):
                if child.name != ".git":
                    if child.is_dir():
                        shutil.rmtree(child)
                    else:
                        child.unlink()
            check("CI lê candidato sem checkout", repo, ci_mode=True, base=genesis)

            repo = fresh("privacidade-arvore")
            check("varredura pública antes da assinatura", repo, extra=["--privacy-only"])
            write(repo, P + "nao-rastreado.md", "pessoa" + "@" + "example.invalid\n")
            check("varredura inclui não rastreados", repo, False, extra=["--privacy-only"])

            repo = fresh("genese-invalida")
            git(repo, "update-ref", "-d", "HEAD")
            (repo / (EXUVIA + ".sig")).unlink()
            stage(repo)
            check("primeiro índice sem assinatura bloqueia", repo, False)
            sign(repo, EXUVIA, key, namespace="usehbn-binarios")
            stage(repo)
            check("primeiro índice namespace errado bloqueia", repo, False)

            repo = fresh("genese-marcador-residual")
            git(repo, "update-ref", "-d", "HEAD")
            write(repo, EXUVIA, (repo / EXUVIA).read_bytes() +
                  b"\n__IMPRESSOES_CONTEUDO_TRANSPORTE__\n")
            sign(repo, EXUVIA, key)
            stage(repo)
            check("marcador residual da exúvia bloqueia", repo, False,
                  reason="campo de transporte")

            print(HEADER + f" | RESULTADO: {total} casos passaram; chaves sintéticas e repositórios removidos ao sair.")
    finally:
        shutil.rmtree(parent)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(HEADER + " | FALHA: " + str(exc), file=sys.stderr)
        sys.exit(1)
