#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""E-mail público por digest: privacidade real e duas etapas sintéticas, sem rede."""
import base64
import copy
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import types

SOURCE = Path(__file__).resolve().parents[1]
HEADER = "HOT_VERSION: versao_4_0_0 | BOOT: versao_4_0_0/BOOT.md | CONFIRMACAO_DISCO: SIM"
EMAIL = "coletor" + "@" + "fixture.invalid"
IDENTITY_EMAIL = "identidade" + "@" + "fixture.invalid"
NAME = "Pessoa Pública Sintética"
TOTAL = 0


def command(args, *, cwd=None, data=None):
    result = subprocess.run(args, cwd=cwd, input=data, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE)
    if result.returncode:
        raise RuntimeError("comando de fixture falhou: " + args[0])
    return result.stdout


def ok(label, operation):
    global TOTAL
    operation()
    TOTAL += 1
    print(HEADER + " | TESTE OK: " + label)


def blocked(guard, label, operation, expected=None):
    def check():
        try:
            operation()
        except guard.Block as exc:
            if expected is not None:
                assert expected in str(exc), "bloqueio por motivo diferente: " + label
            return
        raise AssertionError("violação aceita: " + label)
    ok(label, check)


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))


def main():
    real_email = os.environ.get("HBN_PUBLIC_EMAIL_TEST")
    saved = {key: value for key, value in os.environ.items()
             if key.startswith(("GIT_", "HBN_"))}
    for key in saved:
        os.environ.pop(key)
    os.environ.update({"GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
                       "GIT_AUTHOR_NAME": NAME, "GIT_COMMITTER_NAME": NAME,
                       "GIT_AUTHOR_EMAIL": IDENTITY_EMAIL,
                       "GIT_COMMITTER_EMAIL": IDENTITY_EMAIL})
    try:
        with tempfile.TemporaryDirectory(prefix="public-email-tests-") as temporary:
            root = Path(temporary)
            key = root / "chave-sintetica"
            command(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", "", "-f", str(key)])
            pub = key.with_suffix(".pub").read_bytes().strip()
            pin = "SHA256:" + base64.b64encode(hashlib.sha256(
                base64.b64decode(pub.split()[1])).digest()).decode().rstrip("=")
            # Apenas a cópia em memória da fixture recebe a chave sintética.
            guard = types.ModuleType("public_email_fixture")
            guard.__file__ = str(SOURCE / "verify.py")
            exec(compile((SOURCE / "verify.py").read_bytes(), guard.__file__, "exec"), guard.__dict__)
            guard.PIN = pin
            paths = sorted(guard.PUBLIC_EMAIL_PATHS)
            address_digest = guard.sha(EMAIL.encode())
            rules = [{"kind": "public-email", "path": path,
                      "email_sha256": address_digest} for path in paths]
            base_rules = [{"kind": "public-key", "path": guard.PUB},
                          {"kind": "public-key", "path": guard.SIGNERS}]
            identity = json.dumps({"schema": "usehbn-identidade-publica-v1",
                "nome": NAME, "email": IDENTITY_EMAIL}, ensure_ascii=False).encode()
            identity_file = root / "identidade.json"
            write(identity_file, identity)
            command(["ssh-keygen", "-Y", "sign", "-f", str(key), "-n", "usehbn-exuvia", str(identity_file)])
            identity_sig = Path(str(identity_file) + ".sig").read_bytes()

            def tree(policy=rules, prints=None):
                known = prints or {"0" * 64}
                return {
                    guard.PUB: ("100644", pub + b"\n"),
                    guard.SIGNERS: ("100644", b"titular " + pub + b"\n"),
                    guard.POLICY: ("100644", (json.dumps(base_rules + policy) + "\n").encode()),
                    guard.PRINTS: ("100644", ("\n".join(sorted(known)) + "\n").encode()),
                    guard.IDENTITY: ("100644", identity),
                    guard.IDENTITY + ".sig": ("100644", identity_sig),
                }

            def check_text(text, *, path=paths[0], policy=rules, prints=None, trusted=None):
                current = tree(policy, prints)
                current[path] = ("100644", text.encode("utf-8"))
                guard.privacy(current, current if trusted is None else trusted, root / "repo")

            def mask_check(text, count=1):
                result, actual = guard.mask_public_email(paths[0], text, rules)
                assert actual == count and len(result) == len(text)
                assert EMAIL not in result

            known = guard.identifying_prints(EMAIL) | guard.whole_term_prints(EMAIL.split("@")[0])
            for n, path in enumerate(paths, 1):
                ok("endereço exato no caminho autorizado " + str(n),
                   lambda path=path: check_text("Contato <" + EMAIL + ">\n", path=path, prints=known))
            for n, text in enumerate([EMAIL, " " + EMAIL + "\n", "<" + EMAIL + ">",
                                      "mailto:" + EMAIL, "[" + EMAIL + "]", EMAIL + ","], 1):
                ok("delimitador válido " + str(n), lambda text=text: mask_check(text))
            ok("duas ocorrências exatas", lambda: mask_check(EMAIL + "\n" + EMAIL, 2))
            ok("máscara conserva tamanho e contexto", lambda: (
                assert_mask(guard, paths[0], "antes <" + EMAIL + "> depois", rules,
                            "antes <" + " " * len(EMAIL) + "> depois")))
            for n, char in enumerate(["a", "0", "_", ".", "-", "+", "@", "'", "/", "=",
                                      "é", "Ж", "字", "١", "²", "\u0301", "\u200b", "\u2060",
                                      "Ⓐ", "⒜", "🄰", "™", "℡", "\u0378", "\ue000"], 1):
                ok("afixo anterior não recebe intervalo " + str(n),
                   lambda char=char: assert_no_mask(guard, paths[0], char + EMAIL, rules))
                ok("afixo posterior não recebe intervalo " + str(n),
                   lambda char=char: assert_no_mask(guard, paths[0], EMAIL + char, rules))
                blocked(guard, "afixo anterior recusado " + str(n),
                        lambda char=char: check_text(char + EMAIL), "privacidade: e-mail")
                blocked(guard, "afixo posterior recusado " + str(n),
                        lambda char=char: check_text(EMAIL + char), "privacidade: e-mail")
            blocked(guard, "endereço com caixa diferente", lambda: check_text(EMAIL.upper()))
            blocked(guard, "outro endereço no mesmo caminho",
                    lambda: check_text("outro" + "@" + "fixture.invalid"))
            blocked(guard, "endereço permitido fora do caminho",
                    lambda: check_text(EMAIL, path=guard.PREFIX + "outro.md"))
            blocked(guard, "segundo endereço não autorizado no conteúdo",
                    lambda: check_text(EMAIL + " outro" + "@" + "fixture.invalid"))
            blocked(guard, "nome de arquivo continua examinado",
                    lambda: check_text("texto", path=guard.PREFIX + EMAIL + ".md"))
            blocked(guard, "caminho com impressão privada continua examinado",
                    lambda: check_text("texto", path=guard.PREFIX + "sigilo.md",
                                       prints=guard.whole_term_prints("sigilo")))
            blocked(guard, "termo isolado continua barrado no mesmo conteúdo",
                    lambda: check_text(EMAIL + "\n" + EMAIL.split("@")[0], prints=known))
            blocked(guard, "outro segredo continua barrado",
                    lambda: check_text(EMAIL + "\n" + "gh" + "p_" + "a" * 25))
            blocked(guard, "caminho pessoal continua barrado",
                    lambda: check_text(EMAIL + "\n/" + "Users" + "/pessoa/"))
            blocked(guard, "credencial atribuída continua barrada",
                    lambda: check_text(EMAIL + "\n" + "sen" + "ha=" + "x" * 15))
            blocked(guard, "metadados não recebem máscara", lambda: guard.privacy_scan(
                "mensagem de registro", EMAIL, guard.privacy_patterns(), known, []))
            blocked(guard, "rótulo original não recebe máscara", lambda: guard.privacy_scan(
                paths[0] + " " + EMAIL, "texto", guard.privacy_patterns(), known, []))

            for label, text, term in [
                ("esquerda", "Maria <" + EMAIL + ">", "Maria coletor"),
                ("direita", "<" + EMAIL + "> Silva", "invalid Silva"),
                ("três pedaços", "Maria <" + EMAIL + ">", "Maria coletor fixture"),
                ("prefixo NFKD expandido", "ﬃ <" + EMAIL + ">", "ffi coletor"),
            ]:
                blocked(guard, "janela privada atravessa fronteira " + label,
                        lambda text=text, term=term: check_text(text, prints=guard.whole_term_prints(term)),
                        "privacidade: identificador privado")
            ok("intervalo normalizado após prefixo NFKD expandido",
               lambda: check_text("ﬃ <" + EMAIL + ">", prints=known))
            blocked(guard, "termo privado dentro e fora do endereço", lambda: check_text(
                "<" + EMAIL + "> coletor", prints=guard.whole_term_prints("coletor")),
                "privacidade: identificador privado")

            local_file = root / "termos-locais.txt"
            write(local_file, EMAIL.split("@")[0] + "\n")
            os.environ["HBN_PRIVACIDADE_SO_LOCAL"] = str(local_file)
            try:
                ok("ocorrência local inteiramente contida é ignorada", lambda: check_text(EMAIL))
                blocked(guard, "termo local isolado continua barrado",
                        lambda: check_text(EMAIL + "\n" + EMAIL.split("@")[0]),
                        "privacidade: identificador local")
                for label, text, term in [
                    ("literal à esquerda", "Maria <" + EMAIL + ">", "maria <coletor"),
                    ("literal à direita", "<" + EMAIL + "> Silva", "invalid> Silva"),
                    ("concatenado à esquerda", "Maria <" + EMAIL + ">", "Maria coletor"),
                    ("concatenado à direita", "<" + EMAIL + ">Silva", "invalid Silva"),
                    ("literal após ocorrência isenta", "<" + EMAIL + "> coletor", "coletor"),
                    ("concatenado após ocorrência isenta", "<" + EMAIL + "> coletor_fixture", "coletor fixture"),
                    ("normalização antes da fronteira", "ﬃ <" + EMAIL + ">", "ffi coletor"),
                ]:
                    write(local_file, term + "\n")
                    blocked(guard, "termo local cruza intervalo " + label,
                            lambda text=text: check_text(text), "privacidade: identificador local")
                for label, term in [("literal", "coletor"), ("concatenado", "coletor fixture"),
                                    ("endereço completo", EMAIL)]:
                    write(local_file, term + "\n")
                    ok("termo local somente dentro do intervalo " + label, lambda: check_text(EMAIL))
            finally:
                os.environ.pop("HBN_PRIVACIDADE_SO_LOCAL")

            invalid = [
                [{**rules[0], "extra": True}],
                [{key: value for key, value in rules[0].items() if key != "path"}],
                [{**rules[0], "email_sha256": "A" * 64}],
                [{**rules[0], "email_sha256": "0" * 63}],
                [{**rules[0], "email_sha256": 12}],
                [{**rules[0], "email_sha256": "0" * 64 + "\n"}],
                [{**rules[0], "path": guard.PREFIX + "site/content/*"}],
                [{**rules[0], "path": guard.PREFIX + "site/content/"}],
                [{**rules[0], "path": "README.md"}],
                [{**rules[0], "path": paths[0] + "/../outro.md"}],
                [rules[0], copy.deepcopy(rules[0])],
                [rules[0], {**rules[0], "email_sha256": "1" * 64}],
                [None],
            ]
            for n, policy in enumerate(invalid, 1):
                blocked(guard, "política inválida mesmo sem alvo presente " + str(n),
                        lambda policy=policy: guard.privacy_context(tree(policy), root / "repo"))
            repeated_key = tree()
            repeated_key[guard.POLICY] = ("100644", ('[{"kind":"public-email","path":' +
                json.dumps(paths[0]) + ',"path":' + json.dumps(paths[1]) +
                ',"email_sha256":"' + address_digest + '"}]').encode())
            blocked(guard, "chave JSON repetida", lambda: guard.privacy_context(repeated_key, root / "repo"))
            blocked(guard, "candidata não autoriza a própria exceção", lambda: check_text(
                EMAIL, trusted=tree([])))

            exercise_two_commits(guard, root, key, tree([], known), tree(prints=known), paths[0])

            production = json.loads((SOURCE / "privacidade-excecoes.txt").read_bytes())
            selected = guard.public_email_policy(production)
            ok("política de produção possui somente seis caminhos exatos", lambda: assert_true(
                set(selected) == set(paths) and len(set(selected.values())) == 1))
            if real_email is not None:
                actual_digest = guard.sha(real_email.encode("utf-8"))
                assert all(value == actual_digest for value in selected.values()), "vetor real difere da política"
                real_rules = [r for r in production if r.get("kind") == "public-email"]
                real_known = guard.identifying_prints(real_email)
                for n, path in enumerate(paths, 1):
                    ok("vetor real por ambiente no caminho " + str(n), lambda path=path: check_text(
                        "<" + real_email + ">", path=path, policy=real_rules, prints=real_known))
            print(HEADER + " | TOTAL: " + str(TOTAL) + " testes de e-mail público passaram")
    finally:
        for name in list(os.environ):
            if name.startswith(("GIT_", "HBN_")):
                os.environ.pop(name)
        os.environ.update(saved)


def assert_true(value):
    assert value


def assert_mask(guard, path, text, rules, expected):
    assert guard.mask_public_email(path, text, rules) == (expected, 1)


def assert_no_mask(guard, path, text, rules):
    assert guard.public_email_spans(path, text, rules) == []
    assert guard.mask_public_email(path, text, rules) == (text, 0)


def exercise_two_commits(guard, root, key, old_tree, new_trust, path):
    repo_path = root / "repo-duas-etapas"
    repo_path.mkdir()

    def git(*args):
        return command(["git", "-c", "core.hooksPath=/dev/null", *args], cwd=repo_path)

    git("init", "-q")
    for name, value in (("user.name", NAME), ("user.email", IDENTITY_EMAIL)):
        git("config", "--local", name, value)
    for name, (_, data) in old_tree.items():
        write(repo_path / name, data)
    write(repo_path / ".hbn/active-version", guard.VERSION + "\n")
    write(repo_path / (guard.PREFIX + "BOOT.md"), "# Ensaio sintético\n")
    repo = guard.Repo(repo_path)

    def manifest():
        git("add", ".")
        entries = repo.tree()
        write(repo_path / guard.MANIFEST, "".join(guard.sha(data) + "  " + name + "\n"
              for name, (_, data) in sorted(entries.items()) if name not in guard.EXCLUDED))
        git("add", ".")

    def commit(message="Registro sintético"):
        git("-c", "commit.gpgsign=false", "commit", "--allow-empty", "-q", "-m", message)
        return git("rev-parse", "HEAD").decode().strip()

    manifest()
    parent = commit()
    before = repo.tree(parent)
    write(repo_path / guard.POLICY, new_trust[guard.POLICY][1])
    write(repo_path / path, "Contato <" + EMAIL + ">\n")
    authorization_path = guard.AUTH_DIR + "20261208-120000-email-publico-ensaio.md"

    def authorize():
        git("add", ".")
        changes = [change for change in guard.delta(before, repo.tree()) if guard.protected(change["path"])]
        obj = {"schema": "usehbn-autorizacao-v1", "base_commit": parent, "changes": changes}
        write(repo_path / authorization_path, "# Ato sintético\n\n```json\n" +
              json.dumps(obj, ensure_ascii=False) + "\n```\n")
        sig = repo_path / (authorization_path + ".sig")
        if sig.exists():
            sig.unlink()  # apenas a assinatura sintética desta fixture
        command(["ssh-keygen", "-Y", "sign", "-f", str(key), "-n", "usehbn-exuvia",
                 str(repo_path / authorization_path)])
        manifest()

    authorize()
    blocked(guard, "C1 não pode publicar e autorizar endereço simultaneamente", lambda: guard.changed(
        repo, before, repo.tree(), parent, before), "privacidade: e-mail")
    (repo_path / path).unlink()  # apenas conteúdo sintético da tentativa recusada
    authorize()
    ok("C1 permite só política assinada sem endereço legível", lambda: guard.changed(
        repo, before, repo.tree(), parent, before))
    c1 = commit()
    trusted = repo.tree(c1)
    write(repo_path / path, "Contato <" + EMAIL + ">\n")
    manifest()
    ok("C2 usa somente política já adotada em C1", lambda: guard.changed(
        repo, trusted, repo.tree(), c1, trusted))
    commit()

    def ci(base):
        trusted_path = root / ("confianca-" + base)
        command(["git", "clone", "-q", "--no-hardlinks", str(repo_path), str(trusted_path)])
        command(["git", "-c", "core.hooksPath=/dev/null", "checkout", "-q", "--detach", base], cwd=trusted_path)
        saved_argv = sys.argv
        old_base = os.environ.get("HBN_DIFF_BASE")
        try:
            sys.argv = ["verify.py", "--ci", "--repo", str(repo_path), "--trusted-root", str(trusted_path)]
            os.environ["HBN_DIFF_BASE"] = base
            return guard.main()
        finally:
            sys.argv = saved_argv
            if old_base is None:
                os.environ.pop("HBN_DIFF_BASE", None)
            else:
                os.environ["HBN_DIFF_BASE"] = old_base

    blocked(guard, "CI recusa C1 e C2 no mesmo intervalo de confiança",
            lambda: ci(parent), "privacidade: e-mail")
    ok("CI aceita C2 com trusted-root em C1", lambda: assert_true("CI: 1 registro(s)" in ci(c1)))
    metadata = commit("Contato <" + EMAIL + ">")
    blocked(guard, "git_metadata recusa endereço em mensagem real de commit",
            lambda: guard.git_metadata(repo, metadata, "commit", trusted, repo_path), "privacidade: e-mail")


if __name__ == "__main__":
    main()
