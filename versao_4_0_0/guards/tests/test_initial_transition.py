#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Transição inicial: fixtures descartáveis, chaves sintéticas e nenhuma rede."""
import base64
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import types

SOURCE = Path(__file__).resolve().parents[1]
V = "versao_4_0_0"
P = V + "/"
REAL_BASE = "92fb335b19ec707f718d6ec67728eb7def8ce954"
REAL_PIN = "SHA256:M7I0BUdYFErvGQjp+tL016D9j89pFQ5wS0qgbi/D6KQ"
REAL_MESSAGE_SHA256 = "d24523648bef620c892d721bd24043cf4b9277583a53912d8d2b488303e1667c"
REAL_EMAIL_SHA256 = "cd29c5ac348a026a3ec5286890908fffb5bf6ab77f20672171be323a70c95026"
HEADER = f"HOT_VERSION: {V} | BOOT: {V}/BOOT.md | CONFIRMACAO_DISCO: SIM"
NAME = "Pessoa Pública Sintética"
EMAIL = "publico" + "@" + "example.invalid"
HISTORICAL_EMAIL = "coautor" + "@" + "empresa.invalid"
HISTORICAL_MESSAGE = ("Base sintética não inscrita\n\nCo-authored-by: Colaborador <" +
                      HISTORICAL_EMAIL + ">\n").encode()
AUTH = P + "01-estado/autorizacoes/20261207-120000-fixture-inicial.md"
IDENTITY = P + "guards/identidade-publica.json"
MANIFEST = P + "MANIFESTO-SHA256.txt"
POLICY = P + "guards/privacidade-excecoes.txt"
EXUVIA = P + "EXUVIA-AUTORIZADA.md"
SYNTHETIC_PATHS = (
    P + "06-arvores/estavel/docs/VERIFICACAO.md",
    P + "06-arvores/estavel/docs/VERIFICACAO.en.md",
    P + "06-arvores/estavel/scripts/test_construir.py",
)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(args, *, cwd=None, data=None, env=None, check=True):
    clean = os.environ.copy()
    for key in list(clean):
        if key.startswith(("GIT_", "HBN_")):
            clean.pop(key)
    clean.update({"GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
                  "GIT_AUTHOR_NAME": NAME, "GIT_COMMITTER_NAME": NAME,
                  "GIT_AUTHOR_EMAIL": EMAIL, "GIT_COMMITTER_EMAIL": EMAIL,
                  "GIT_AUTHOR_DATE": "2026-12-07T12:00:00-03:00",
                  "GIT_COMMITTER_DATE": "2026-12-07T12:00:00-03:00"})
    clean.update(env or {})
    proc = subprocess.run(args, cwd=cwd, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=clean)
    if check and proc.returncode:
        raise RuntimeError("fixture: " + args[0] + "\n" +
                           proc.stdout.decode(errors="replace") +
                           proc.stderr.decode(errors="replace"))
    return proc


def git(repo, *args):
    # Todos os destinos são repositórios sintéticos desta suíte.
    return run(["git", *args], cwd=repo).stdout


def write(repo, path, data, mode=None):
    target = repo / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data if isinstance(data, bytes) else data.encode())
    if mode is not None:
        target.chmod(mode)


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def json_doc(obj):
    return "# Ato sintético\n\n```json\n" + json.dumps(
        obj, ensure_ascii=False, indent=2) + "\n```\n"


def raw_tree(repo, ref=None):
    """Lê inclusive modos inválidos para construir ataques, nunca para aprová-los."""
    data = git(repo, "ls-files", "--stage", "-z") if ref is None else git(
        repo, "ls-tree", "-rz", ref)
    result = {}
    for item in data.split(b"\0"):
        if not item:
            continue
        meta, path = item.split(b"\t", 1)
        mode, middle, last = meta.decode().split()
        oid = middle if ref is None else last
        result[path.decode()] = (mode, git(repo, "cat-file", "blob", oid))
    return result


def sign(path, key, namespace="usehbn-exuvia"):
    signature = Path(str(path) + ".sig")
    if signature.exists():
        signature.unlink()  # somente assinatura sintética criada pela fixture
    run(["ssh-keygen", "-Y", "sign", "-f", str(key), "-n", namespace, str(path)])


def real_blob(path):
    root = SOURCE.parents[1]
    return run(["git", "show", REAL_BASE + ":" + path], cwd=root).stdout


class Fixture:
    def __init__(self, root, key, pin, name, *, base_tweak=None, base_message=None):
        self.repo = root / name
        self.repo.mkdir()
        git(self.repo, "init", "-q")
        git(self.repo, "config", "user.name", NAME)
        git(self.repo, "config", "user.email", EMAIL)
        self.key = key
        self.pin = pin
        self.prod = load(SOURCE / "verify_initial_transition.py", "fixture_contract")
        original = real_blob(P + "guards/verify.py").replace(REAL_PIN.encode(), pin.encode())
        write(self.repo, P + "guards/verify.py", original)
        write(self.repo, P + "guards/hbn-guards-runner.sh",
              real_blob(P + "guards/hbn-guards-runner.sh"), 0o755)
        write(self.repo, P + "guards/tests/run-guard-tests.sh",
              real_blob(P + "guards/tests/run-guard-tests.sh"), 0o755)
        write(self.repo, P + "guards/tests/test_guards.py",
              real_blob(P + "guards/tests/test_guards.py"))
        write(self.repo, POLICY, real_blob(POLICY))
        write(self.repo, P + "guards/privacidade-impressoes.txt", "f" * 64 + "\n")
        write(self.repo, ".gitignore", "_local/\n")
        write(self.repo, ".hbn/active-version", V + "\n")
        pub = key.with_suffix(".pub").read_bytes().strip()
        write(self.repo, ".hbn/operators/titular.pub", pub + b"\n")
        write(self.repo, ".hbn/operators/allowed_signers", b"titular " + pub + b"\n")
        write(self.repo, P + ".hbn/operators/titular.pub", pub + b"\n")
        write(self.repo, "CODEOWNERS", "* titular\n")
        write(self.repo, "AGENTS.md", "# Fixture de entrada\n")
        write(self.repo, ".github/workflows/fixture.yml", "name: fixture\n")
        write(self.repo, EXUVIA, "# Fundação pendente da fixture\n")
        write(self.repo, IDENTITY, json.dumps({"schema": "usehbn-identidade-publica-v1",
              "nome": NAME, "email": "IDENTIDADE-PUBLICA-A-PREENCHER"}, ensure_ascii=False) + "\n")
        owner_paths = self.prod.OWNER_PATHS
        for path in owner_paths:
            write(self.repo, path, "Referência pública: " + "rwv8gscs8g" + "-blip/usehbn\n")
        for path in SYNTHETIC_PATHS:
            write(self.repo, path, "Exemplo genérico: " + "/Use" + "rs/" + "\n")
        if base_tweak:
            base_tweak(self)
        git(self.repo, "add", ".")
        if base_message is None:
            git(self.repo, "commit", "-q", "-m", "base sintética não inscrita")
        else:
            run(["git", "commit", "-q", "-F", "-"], cwd=self.repo, data=base_message)
        self.base = git(self.repo, "rev-parse", "HEAD").decode().strip()
        local = self.repo / "_local"
        local.mkdir()
        self.runtime = local / "runtime" / V / "guards"
        self.runtime.mkdir(parents=True)
        tool_raw = (SOURCE / "verify_initial_transition.py").read_bytes().replace(
            REAL_BASE.encode(), self.base.encode()).replace(REAL_PIN.encode(), pin.encode())
        if base_message is not None:
            # Somente a cópia descartável reconhece a mensagem/e-mail sintéticos.
            tool_raw = tool_raw.replace(REAL_MESSAGE_SHA256.encode(), digest(base_message).encode()).replace(
                REAL_EMAIL_SHA256.encode(), digest(HISTORICAL_EMAIL.encode()).encode())
        write(self.runtime, "verify_initial_transition.py", tool_raw)
        for rel in ("tests/test_initial_transition.py", "INITIAL_TRANSITION.md",
                    "prepare_initial_transition.py"):
            data = (SOURCE / rel).read_bytes()
            if rel == "prepare_initial_transition.py":
                data = data.replace(REAL_BASE.encode(), self.base.encode())
                if base_message is not None:
                    data = data.replace(REAL_MESSAGE_SHA256.encode(), digest(base_message).encode()).replace(
                        REAL_EMAIL_SHA256.encode(), digest(HISTORICAL_EMAIL.encode()).encode())
            write(self.runtime, rel, data)
        self.tool = load(self.runtime / "verify_initial_transition.py", "fixture_tool_" + name.replace("-", "_"))
        self.guard = load(self.repo / P / "guards/verify.py", "fixture_guard_" + name.replace("-", "_"))
        self.base_tree = self.guard.Repo(self.repo).tree(self.base)
        self.act = local / "ato.md"
        for path in self.tool.REVIEW_PATHS:
            if path in {IDENTITY, IDENTITY + ".sig", POLICY, P + "guards/verify.py"}:
                continue
            rel = Path(path).relative_to(P + "guards")
            origin = self.runtime / rel
            if path == self.tool.RUNNER:
                # A fixture histórica deriva o candidato do seu BASE sintético;
                # o runner atual pode evoluir sem mudar o contrato da transição.
                data = self.tool.expected_runner(self.base_tree[self.tool.RUNNER][1])
            else:
                data = origin.read_bytes()
            write(self.repo, path, data, 0o755 if path == self.tool.RUNNER else 0o644)
        write(self.repo, P + "guards/verify.py", self.tool.expected_normal_verifier(original))
        write(self.repo, POLICY, self.tool.expected_policy(self.base_tree, self.guard))
        write(self.repo, IDENTITY, json.dumps({"schema": "usehbn-identidade-publica-v1",
              "nome": NAME, "email": EMAIL}, ensure_ascii=False) + "\n")
        sign(self.repo / IDENTITY, self.key)
        self.build()

    def build(self, *, mutate=None, auth_tweak=None, wrong_manifest=False,
              auth_signature="valid", parents=None, identity_signature="keep"):
        if mutate:
            mutate(self)
        if identity_signature == "wrong-key":
            sign(self.repo / IDENTITY, self.other_key)
        git(self.repo, "add", ".")
        current = raw_tree(self.repo)
        auth = {"schema": "usehbn-autorizacao-v1", "base_commit": self.base,
                "changes": [c for c in self.guard.delta(self.base_tree, current)
                            if self.guard.protected(c["path"])]}
        if auth_tweak:
            auth_tweak(auth)
        write(self.repo, AUTH, json_doc(auth))
        sign(self.repo / AUTH, self.key)
        if auth_signature == "invalid":
            write(self.repo, AUTH + ".sig", "assinatura sintética inválida\n")
        git(self.repo, "add", ".")
        current = raw_tree(self.repo)
        manifest = "".join(digest(data) + "  " + path + "\n"
                           for path, (_, data) in sorted(current.items())
                           if path not in {MANIFEST, EXUVIA, EXUVIA + ".sig"})
        if wrong_manifest:
            manifest = "0" * 64 + manifest[64:]
        write(self.repo, MANIFEST, manifest)
        git(self.repo, "add", ".")
        tree = git(self.repo, "write-tree").decode().strip()
        args = ["commit-tree", tree]
        for parent in ([self.base] if parents is None else parents):
            args += ["-p", parent]
        self.candidate = run(["git", *args], cwd=self.repo, data="checkpoint sintético\n".encode()).stdout.decode().strip()
        self.new_tree = raw_tree(self.repo, self.candidate)
        self.write_act()

    def write_act(self, *, tweak=None, namespace="usehbn-transicao", key=None,
                  authorization_path=AUTH):
        bundle = (self.tool.review_bundle_sha256(self.new_tree)
                  if all(path in self.new_tree for path in self.tool.REVIEW_PATHS)
                  else "f" * 64)  # pacote malformado proposital para teste de recusa
        reviews = []
        for family in ("Google", "Anthropic"):
            path = self.act.parent / ("review-" + family + ".md")
            path.write_text("Parecer sintético para teste, sem revisão real.\nFAMILIA: " + family +
                            "\nREVIEW_BUNDLE_SHA256: " + bundle + "\nVEREDITO_TRANSICAO: APROVA\n")
            reviews.append({"family": family, "sha256": digest(path.read_bytes())})
        obj = {"schema": "usehbn-initial-transition-v1", "base_commit": self.base,
               "candidate_commit": self.candidate,
               "manifest_sha256": digest(self.new_tree[MANIFEST][1]),
               "authorization_path": authorization_path,
               "authorization_sha256": digest(self.new_tree[authorization_path][1]),
               "verifier_sha256": digest(self.new_tree[self.tool.VERIFIER][1]),
               "policy_before_sha256": digest(self.base_tree[POLICY][1]),
               "policy_after_sha256": digest(self.new_tree[POLICY][1]),
               "review_bundle_sha256": bundle, "reviews": reviews,
               "changes": self.guard.delta(self.base_tree, self.new_tree),
               "acknowledges_legacy_ci_rejection": True,
               "allows_reviewed_transition_verifier_once": True,
               "adopts_exact_policy_delta": True, "keeps_history_and_key": True,
               "historical_public_email": self.tool.historical_rule(),
               "adopts_exact_historical_public_email": True}
        if tweak:
            tweak(obj)
        self.act.write_text(json_doc(obj))
        sign(self.act, key or self.key, namespace)

    def validate(self):
        return run([sys.executable, "-I", "-B", str(self.runtime / "verify_initial_transition.py"),
                    "--repo", str(self.repo), "--candidate", self.candidate,
                    "--act", str(self.act)], cwd=self.repo, check=False)


def helper_tests(root, key, pin):
    """Exercita preparo/objeto com chave sintética sem chamar modo humano."""
    total = 0

    def setup(name, *, base_manifest=False, wd_manifest="preserve"):
        tweak = (lambda f: write(f.repo, MANIFEST, "Manifesto histórico sintético.\n")) if base_manifest else None
        fixture = Fixture(root, key, pin, name, base_tweak=tweak)
        if (MANIFEST in fixture.base_tree) != base_manifest:
            raise AssertionError("pré-condição da BASE sintética divergiu")
        # O gerador dos ataques anteriores criou estes dois arquivos próprios;
        # removê-los aqui reproduz a ausência real de autorização na WD.
        for path in (AUTH, AUTH + ".sig"):
            if path in fixture.base_tree:
                raise AssertionError("autorização da fixture já estava na BASE")
            (fixture.repo / path).unlink()
        hot_manifest = fixture.repo / MANIFEST
        if base_manifest:
            hot_manifest.write_bytes(fixture.base_tree[MANIFEST][1])
        elif wd_manifest == "absent":
            hot_manifest.unlink()  # apenas o arquivo sintético recém-criado
        fixture.hot_manifest_before = hot_manifest.read_bytes() if hot_manifest.exists() else None
        helper = load(fixture.runtime / "prepare_initial_transition.py",
                      "fixture_helper_" + name.replace("-", "_"))
        bundle = fixture.repo / "_local" / "preparo"
        index = fixture.repo / ".git/index"
        original_index = index.read_bytes()
        original_head = git(fixture.repo, "rev-parse", "HEAD")
        helper.prepare(fixture.repo, bundle)
        if index.read_bytes() != original_index or git(fixture.repo, "rev-parse", "HEAD") != original_head:
            raise AssertionError("preparo modificou índice ou HEAD da fixture")
        return fixture, helper, bundle, original_index, original_head

    def unchanged(fixture, index_bytes, head):
        if ((fixture.repo / ".git/index").read_bytes() != index_bytes
                or git(fixture.repo, "rev-parse", "HEAD") != head):
            raise AssertionError("helper modificou índice ou HEAD da fixture")
        hot = fixture.repo / MANIFEST
        actual = hot.read_bytes() if hot.exists() else None
        if actual != fixture.hot_manifest_before:
            raise AssertionError("helper modificou o manifesto quente preexistente")
        auth_dir = fixture.repo / P / "01-estado/autorizacoes"
        if any(p.is_file() or p.is_symlink() for p in auth_dir.rglob("*")):
            raise AssertionError("helper gravou autorização ou assinatura em pasta quente")

    fixture, helper, bundle, index_bytes, head = setup("helper-preparo-legitimo", wd_manifest="absent")
    guard, old, new, meta, auth, _ = helper.frozen(fixture.repo, bundle)
    if helper.digest(auth) != meta["authorization_sha256"]:
        raise AssertionError("hash da autorização preparada divergiu")
    total += 1
    print(HEADER + " | TESTE OK: helper-preparo-congelado-sem-alterar-indice-ou-head", flush=True)

    prepared_auth = bundle / "autorizacao-preparada.md"
    sign(prepared_auth, key)
    candidate, tree = helper.candidate_object(fixture.repo, bundle, guard, old, new,
                                             meta, auth, Path(str(prepared_auth) + ".sig"))
    unchanged(fixture, index_bytes, head)
    if (bundle / "MANIFESTO-SHA256.txt").read_bytes() != tree[MANIFEST][1]:
        raise AssertionError("manifesto local não coincide com o objeto candidato")
    fixture.candidate, fixture.new_tree = candidate, tree
    fixture.write_act(authorization_path=meta["authorization_path"])
    result = fixture.validate()
    if result.returncode:
        raise AssertionError("objeto do helper não passa no verificador\n" + result.stdout.decode() + result.stderr.decode())
    total += 1
    print(HEADER + " | TESTE OK: helper-objeto-assinado-sintetico-sem-avancar-ref", flush=True)

    repeated, repeated_tree = helper.candidate_object(
        fixture.repo, bundle, guard, old, new, meta, auth, Path(str(prepared_auth) + ".sig"))
    if repeated != candidate or repeated_tree != tree:
        raise AssertionError("reentrada legítima criou outro objeto")
    unchanged(fixture, index_bytes, head)
    total += 1
    print(HEADER + " | TESTE OK: helper-reentrada-preserva-objeto-e-wd", flush=True)

    for name, base_manifest in (("helper-mf-wd-preexistente", False),
                                ("helper-mf-base-preexistente", True)):
        f, h, b, original_index, original_head = setup(name, base_manifest=base_manifest)
        g, old_tree, selected, m, prepared, _ = h.frozen(f.repo, b)
        if f.hot_manifest_before is None:
            raise AssertionError("a fixture deveria ter manifesto quente preexistente")
        auth_file = b / "autorizacao-preparada.md"
        sign(auth_file, key)
        f.candidate, f.new_tree = h.candidate_object(f.repo, b, g, old_tree, selected,
            m, prepared, Path(str(auth_file) + ".sig"))
        unchanged(f, original_index, original_head)
        f.write_act(authorization_path=m["authorization_path"])
        verified = f.validate()
        if verified.returncode:
            raise AssertionError(name + "\n" + verified.stdout.decode() + verified.stderr.decode())
        total += 1
        print(HEADER + " | TESTE OK: " + name + "-preservado", flush=True)

    f, h, b, original_index, original_head = setup("helper-mf-bundle-divergente")
    g, old_tree, selected, m, prepared, _ = h.frozen(f.repo, b)
    sentinel = b"conteudo local preexistente deve ficar intacto\n"
    (b / "MANIFESTO-SHA256.txt").write_bytes(sentinel)
    auth_file = b / "autorizacao-preparada.md"
    sign(auth_file, key)
    try:
        h.candidate_object(f.repo, b, g, old_tree, selected, m, prepared,
                           Path(str(auth_file) + ".sig"))
    except RuntimeError:
        pass
    else:
        raise AssertionError("manifesto local divergente foi sobrescrito ou aceito")
    unchanged(f, original_index, original_head)
    if (b / "MANIFESTO-SHA256.txt").read_bytes() != sentinel:
        raise AssertionError("manifesto local divergente foi alterado")
    total += 1
    print(HEADER + " | TESTE OK: helper-mf-bundle-divergente-preservado-e-recusado", flush=True)

    f, h, b, original_index, original_head = setup("helper-sig-bundle-divergente")
    g, old_tree, selected, m, prepared, _ = h.frozen(f.repo, b)
    signature = b / "autorizacao-preparada.md.sig"
    signature.write_bytes(sentinel)
    try:
        h.verify_signature(f.repo, b, old_tree, prepared, signature, "usehbn-exuvia")
    except RuntimeError:
        pass
    else:
        raise AssertionError("assinatura local divergente foi aceita")
    unchanged(f, original_index, original_head)
    if signature.read_bytes() != sentinel:
        raise AssertionError("assinatura local divergente foi sobrescrita")
    total += 1
    print(HEADER + " | TESTE OK: helper-sig-bundle-divergente-preservada-e-recusada", flush=True)

    # O recibo cacheado não pode escolher outro commit, mesmo com a mesma árvore.
    receipt_path = bundle / "candidate.json"
    receipt = json.loads(receipt_path.read_text())
    wrong_parent = run(["git", "commit-tree", receipt["tree"]], cwd=fixture.repo,
                       data=b"objeto sem pai sintetico\n").stdout.decode().strip()
    receipt["candidate_commit"] = wrong_parent
    receipt_path.write_text(json.dumps(receipt))
    try:
        helper.candidate_object(fixture.repo, bundle, guard, old, new, meta, auth,
                                Path(str(prepared_auth) + ".sig"))
    except RuntimeError:
        pass
    else:
        raise AssertionError("recibo adulterado com pai errado foi reutilizado")
    total += 1
    print(HEADER + " | TESTE OK: helper-recibo-adulterado-recusado", flush=True)

    attacks = [
        ("arquivo-mudou", lambda f, b: (f.repo / f.tool.DOC).write_bytes(
            (f.repo / f.tool.DOC).read_bytes() + b"\n# alterado\n")),
        ("autorizacao-mudou", lambda f, b: (b / "autorizacao-preparada.md").write_text("# alterada\n")),
        ("json-escopo-adulterado", lambda f, b: (b / "preparo.json").write_text(json.dumps(
            dict(json.loads((b / "preparo.json").read_text()), authorization_path="../indevido.md")))),
        ("json-campo-extra", lambda f, b: (b / "preparo.json").write_text(json.dumps(
            dict(json.loads((b / "preparo.json").read_text()), extra=True)))),
    ]
    for name, mutate in attacks:
        f, h, b, _, _ = setup("helper-" + name)
        mutate(f, b)
        try:
            h.frozen(f.repo, b)
        except RuntimeError:
            pass
        else:
            raise AssertionError("preparo adulterado aceito: " + name)
        total += 1
        print(HEADER + " | TESTE OK: helper-" + name + "-recusado", flush=True)

    f, h, b, _, _ = setup("helper-hash-esperado")
    try:
        h.frozen(f.repo, b, expected_bundle="0" * 64)
    except RuntimeError:
        pass
    else:
        raise AssertionError("hash esperado divergente foi aceito")
    total += 1
    print(HEADER + " | TESTE OK: helper-hash-esperado-divergente-recusado", flush=True)

    f, h, b, _, _ = setup("helper-modulo-nao-executado")
    expected = json.loads((b / "preparo.json").read_text())["review_bundle_sha256"]
    marker = f.repo / "_local/modulo-executado"
    target = f.repo / f.tool.VERIFIER
    target.write_bytes(target.read_bytes() + ("\n__import__('pathlib').Path(" +
                       repr(str(marker)) + ").write_text('executado')\n").encode())
    try:
        h.frozen(f.repo, b, expected_bundle=expected)
    except RuntimeError:
        pass
    else:
        raise AssertionError("módulo alterado foi aceito no preparo")
    if marker.exists():
        raise AssertionError("módulo alterado foi executado antes da conferência")
    total += 1
    print(HEADER + " | TESTE OK: helper-modulo-adulterado-nao-executado", flush=True)

    f, h, b, _, _ = setup("helper-symlink")
    target = f.repo / IDENTITY
    target.unlink()
    target.symlink_to("identidade-publica.json.sig")
    try:
        h.frozen(f.repo, b)
    except RuntimeError:
        pass
    else:
        raise AssertionError("arquivo selecionado simbólico foi aceito")
    total += 1
    print(HEADER + " | TESTE OK: helper-symlink-recusado", flush=True)
    return total


def runner_residue_test(root):
    """Executa o runner real com um Python sintético que deixa resíduo conhecido."""
    probe = root / "runner-residuo"
    probe.mkdir()
    write(probe, ".hbn/active-version", V + "\n")
    runner = probe / P / "guards/tests/run-guard-tests.sh"
    write(probe, P + "guards/tests/run-guard-tests.sh",
          (SOURCE / "tests/run-guard-tests.sh").read_bytes(), 0o755)
    stub_dir = probe / "_local/stubs"
    stub_dir.mkdir(parents=True)
    stub = stub_dir / "python3"
    stub.write_text("#!/bin/bash\nprintf '%s' 'residuo sintetico preservado' > \"$TMPDIR/prova-preservada\"\nexit 0\n")
    stub.chmod(0o755)
    external = root / "tmp-herdado-nao-usar"
    external.mkdir()
    result = run(["bash", str(runner)], cwd=probe, env={
        "PATH": str(stub_dir) + os.pathsep + os.environ.get("PATH", ""),
        "TMPDIR": str(external)}, check=False)
    residues = list((probe / "_local").glob("guards-tests.*"))
    if result.returncode != 1 or len(residues) != 1:
        raise AssertionError("runner não falhou com temporário próprio não vazio")
    residue = residues[0]
    if (residue.is_symlink() or not residue.is_dir()
            or (residue / "prova-preservada").read_text() != "residuo sintetico preservado"
            or any(external.iterdir())):
        raise AssertionError("runner apagou resíduo ou usou TMPDIR herdado")
    return {"returncode": result.returncode, "residue_preserved": True,
            "tempdir_under_local": True, "external_tmpdir_untouched": True,
            "runner_sha256": digest((SOURCE / "tests/run-guard-tests.sh").read_bytes())}


def historical_metadata_tests(root, key, pin):
    """A exceção sintética deve ter a mesma fronteira no normal e no adaptador."""
    fixture = Fixture(root, key, pin, "coautoria-historica", base_message=HISTORICAL_MESSAGE)
    trusted = fixture.new_tree
    raw = git(fixture.repo, "cat-file", "commit", fixture.base)
    if raw.partition(b"\n\n")[2] != HISTORICAL_MESSAGE:
        raise AssertionError("Git alterou a mensagem histórica sintética")
    real_rule = fixture.prod.historical_rule()
    if real_rule != {"kind": "git-message-public-email", "commit": REAL_BASE,
                     "message_sha256": REAL_MESSAGE_SHA256, "email_sha256": REAL_EMAIL_SHA256}:
        raise AssertionError("regra de produção difere dos valores históricos fixados")
    expected = {"kind": "git-message-public-email", "commit": fixture.base,
                "message_sha256": digest(HISTORICAL_MESSAGE),
                "email_sha256": digest(HISTORICAL_EMAIL.encode())}
    if fixture.tool.historical_rule() != expected:
        raise AssertionError("cópia sintética não fixou os três limites históricos")
    total = 0
    serial = 0
    saved = {name: os.environ.get(name) for name in
             ("HBN_PRIVACIDADE_LOCAL", "HBN_PRIVACIDADE_SO_LOCAL")}
    for name in saved:
        os.environ.pop(name, None)

    def module(mode, effective):
        nonlocal serial
        serial += 1
        guard = types.ModuleType("historical_" + mode + "_" + str(serial))
        source = (fixture.base_tree if mode == "adaptador" else trusted)[P + "guards/verify.py"][1]
        exec(compile(source, "verify-" + mode + ".py", "exec"), guard.__dict__)
        if mode == "adaptador":
            fixture.tool.install_historical_metadata(guard, effective)
        return guard

    def check(name, operation, *, accepts=False, effective=None, reason=None):
        nonlocal total
        for mode in ("normal", "adaptador"):
            try:
                guard = module(mode, trusted if effective is None else effective)
                operation(guard, mode)
            except Exception as exc:
                if not isinstance(exc, RuntimeError) and exc.__class__.__name__ != "Block":
                    raise
                if accepts or reason and reason not in str(exc):
                    raise AssertionError(name + " (" + mode + "): " + str(exc)) from exc
            else:
                if not accepts:
                    raise AssertionError(name + " aceito em " + mode)
        total += 1
        print(HEADER + " | TESTE OK: coautoria-" + name, flush=True)

    def metadata(guard, *, oid=None, data=None, kind="commit", effective=None):
        guard.git_metadata(guard.Repo(fixture.repo), fixture.base if oid is None else oid,
                           kind, trusted if effective is None else effective, fixture.repo,
                           raw=raw if data is None else data)

    def policy_tree(rules):
        tree = dict(trusted)
        tree[POLICY] = ("100644", (json.dumps(rules, ensure_ascii=False, indent=2) + "\n").encode())
        return tree

    try:
        check("mensagem-exata", lambda g, _: metadata(g), accepts=True)
        check("outro-commit", lambda g, _: metadata(g, oid="0" * 40), reason="e-mail")
        check("outro-hash-mensagem", lambda g, _: metadata(g, data=raw + b"\n"), reason="e-mail")
        other_email = ("outro" + "@" + "empresa.invalid").encode()
        check("outro-email", lambda g, _: metadata(g, data=raw.replace(
            HISTORICAL_EMAIL.encode(), other_email)), reason="e-mail")
        tag = ("object " + fixture.base + "\ntype commit\ntag fixture\ntagger " + NAME + " <" +
               EMAIL + "> 1796655600 -0300\n\n").encode() + HISTORICAL_MESSAGE
        check("etiqueta-nao-isenta", lambda g, _: metadata(g, kind="tag", data=tag), reason="e-mail")
        header = raw.replace(b"\n\n", b"\nextra " + HISTORICAL_EMAIL.encode() + b"\n\n", 1)
        check("cabecalho-nao-isento", lambda g, _: metadata(g, data=header), reason="e-mail")

        printed = dict(trusted)
        printed[P + "guards/privacidade-impressoes.txt"] = ("100644", (
            fixture.guard.fingerprint_window("coautor") + "\n").encode())
        check("impressoes-leem-original", lambda g, _: metadata(g, effective=printed),
              effective=printed, reason="identificador privado")
        local_terms = root / "coautoria-termos-locais.txt"
        local_terms.write_text("coautor\n")
        os.environ["HBN_PRIVACIDADE_SO_LOCAL"] = str(local_terms)
        try:
            check("lista-local-le-original", lambda g, _: metadata(g), reason="identificador local")
        finally:
            os.environ.pop("HBN_PRIVACIDADE_SO_LOCAL", None)

        rules = json.loads(trusted[POLICY][1])
        without = policy_tree([rule for rule in rules if rule.get("kind") != expected["kind"]])
        check("regra-ausente", lambda g, _: metadata(g, effective=without), effective=without)
        duplicated = policy_tree(rules + [dict(expected)])
        check("regra-duplicada", lambda g, _: metadata(g, effective=duplicated), effective=duplicated)
        changed_rules = [dict(rule) for rule in rules]
        for rule in changed_rules:
            if rule.get("kind") == expected["kind"]:
                rule["email_sha256"] = "0" * 64
        changed = policy_tree(changed_rules)
        check("regra-alterada", lambda g, _: metadata(g, effective=changed), effective=changed)
        artifact = dict(trusted)
        artifact[P + "coautoria-fixture.txt"] = ("100644", HISTORICAL_MESSAGE)
        check("arquivo-nao-isento", lambda g, _: g.privacy(artifact, trusted, fixture.repo), reason="e-mail")

        def pure_copy(mode, before, after):
            source = ((fixture.runtime / "verify_initial_transition.py").read_bytes()
                      if mode == "adaptador" else trusted[P + "guards/verify.py"][1])
            if before.encode() not in source:
                raise AssertionError("constante sintética ausente na cópia do helper puro")
            copied = types.ModuleType("historical_pure_" + mode)
            exec(compile(source.replace(before.encode(), after.encode()),
                         "historical-pure-copy.py", "exec"), copied.__dict__)
            return copied

        def email_gate(guard, mode):
            copied = pure_copy(mode, expected["email_sha256"], "0" * 64)
            copied.historical_message_generic("commit", fixture.base,
                                               HISTORICAL_MESSAGE.decode(), copied.historical_rule())
        check("hash-email-independente", email_gate, reason="endereço histórico")

        def only_email(guard, mode):
            text = HISTORICAL_MESSAGE.decode() + "Exemplo: /Use" + "rs/\n"
            copied = pure_copy(mode, expected["message_sha256"], digest(text.encode()))
            generic = copied.historical_message_generic("commit", fixture.base, text,
                                                         copied.historical_rule())
            if HISTORICAL_EMAIL in generic or "/Use" + "rs/" not in generic:
                raise AssertionError("transformação não se limita ao email reconhecido")
            _, prints, terms, _, patterns = guard.privacy_context(trusted, fixture.repo)
            try:
                guard.privacy_scan("mensagem sintética", text, patterns, prints, terms,
                                   generic_text=generic)
            except Exception as exc:
                if not isinstance(exc, RuntimeError) and exc.__class__.__name__ != "Block":
                    raise
                if "caminho pessoal" not in str(exc):
                    raise
            else:
                raise AssertionError("outro padrão genérico foi silenciado")
        check("outro-padrao-permanece", only_email, accepts=True)

        result = fixture.validate()
        if result.returncode:
            raise AssertionError("transição com mensagem histórica sintética\n" +
                                 result.stdout.decode() + result.stderr.decode())
        total += 1
        print(HEADER + " | TESTE OK: coautoria-transicao-completa", flush=True)
        for name, mutate in (
                ("ato-sem-regra", lambda act: act.pop("historical_public_email")),
                ("ato-sem-adocao", lambda act: act.update(adopts_exact_historical_public_email=False)),
                ("ato-regra-divergente", lambda act: act["historical_public_email"].update(email_sha256="0" * 64))):
            fixture.write_act(tweak=mutate)
            if fixture.validate().returncode == 0:
                raise AssertionError("ato não vinculado à exceção histórica foi aceito")
            total += 1
            print(HEADER + " | TESTE OK: coautoria-" + name, flush=True)
        fixture.write_act()

        helper = load(fixture.runtime / "prepare_initial_transition.py", "historical_helper")
        bundle = fixture.repo / "_local/preparo-coautoria"
        head_before = git(fixture.repo, "rev-parse", "HEAD")
        index_before = (fixture.repo / ".git/index").read_bytes()
        helper.prepare(fixture.repo, bundle)
        helper.frozen(fixture.repo, bundle)
        git(fixture.repo, "config", "user.email", "outro" + "@" + "example.invalid")
        try:
            helper.frozen(fixture.repo, bundle)
        except Exception as exc:
            if not isinstance(exc, RuntimeError) and exc.__class__.__name__ != "Block":
                raise
        else:
            raise AssertionError("preflight deixou identidade planejada divergente passar antes dos pareceres")
        finally:
            git(fixture.repo, "config", "user.email", EMAIL)
        if (git(fixture.repo, "rev-parse", "HEAD") != head_before
                or (fixture.repo / ".git/index").read_bytes() != index_before
                or list(bundle.glob("review-*.md")) or list(bundle.glob("*.sig"))):
            raise AssertionError("preflight mudou índice/HEAD ou exigiu parecer/assinatura na fixture")
        total += 1
        print(HEADER + " | TESTE OK: coautoria-preflight-antes-pareceres-e-assinaturas", flush=True)

        git(fixture.repo, "update-ref", "HEAD", fixture.candidate, fixture.base)
        prepush = run(["bash", str(fixture.repo / P / "guards/hbn-guards-runner.sh"),
                       "--repo", str(fixture.repo), "--pre-push"], cwd=fixture.repo, check=False)
        if prepush.returncode:
            raise AssertionError("guard normal histórico após checkpoint\n" +
                                 prepush.stdout.decode() + prepush.stderr.decode())
        total += 1
        print(HEADER + " | TESTE OK: coautoria-normal-pre-push-apos-checkpoint", flush=True)
    finally:
        for name, value in saved.items():
            if value is None:
                os.environ.pop(name, None)
            else:
                os.environ[name] = value
    return total


def main():
    parent = SOURCE / ".test-initial-transition"
    if parent.exists():
        raise RuntimeError("diretório de testes já existe; dados desconhecidos preservados")
    parent.mkdir(mode=0o700)
    total = 0
    try:
        with tempfile.TemporaryDirectory(prefix="suite-", dir=parent) as temp:
            root = Path(temp)
            key = root / "chave-sintetica"
            other = root / "outra-chave-sintetica"
            for path in (key, other):
                run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", "", "-f", str(path)])
            pub = key.with_suffix(".pub").read_bytes().split()[1]
            pin = "SHA256:" + base64.b64encode(hashlib.sha256(base64.b64decode(pub)).digest()).decode().rstrip("=")

            def case(name, edit=None, *, expected=False, reason=None, base_tweak=None):
                nonlocal total
                fixture = Fixture(root, key, pin, name, base_tweak=base_tweak)
                fixture.other_key = other
                if edit and base_tweak is None:
                    baseline = fixture.validate()
                    if baseline.returncode:
                        raise AssertionError(name + ": pré-condição legítima falhou\n" +
                                             baseline.stdout.decode() + baseline.stderr.decode())
                if edit:
                    edit(fixture)
                result = fixture.validate()
                output = result.stdout.decode(errors="replace") + result.stderr.decode(errors="replace")
                if (result.returncode == 0) != expected or reason and reason not in output:
                    raise AssertionError(name + "\n" + output)
                total += 1
                print(HEADER + " | TESTE OK: " + name, flush=True)
                return fixture

            valid = case("transicao-legitima", expected=True)
            case("ato-ausente", lambda f: f.act.unlink())
            case("ato-assinatura-ausente", lambda f: Path(str(f.act) + ".sig").unlink())
            case("ato-assinatura-invalida", lambda f: Path(str(f.act) + ".sig").write_text("invalida\n"))
            case("ato-outra-chave", lambda f: f.write_act(key=other))
            case("ato-namespace-errado", lambda f: f.write_act(namespace="outro-namespace"))
            case("ato-campo-extra", lambda f: f.write_act(tweak=lambda a: a.update({"extra": True})))
            case("ato-base-errada", lambda f: f.write_act(tweak=lambda a: a.update({"base_commit": "0" * 40})))
            case("ato-candidato-errado", lambda f: f.write_act(tweak=lambda a: a.update({"candidate_commit": f.base})))
            case("ato-omite-delta", lambda f: f.write_act(tweak=lambda a: a.update({"changes": a["changes"][:-1]})))
            case("ato-nao-reconhece-ci", lambda f: f.write_act(tweak=lambda a: a.update({"acknowledges_legacy_ci_rejection": False})))
            case("ato-hash-verificador-errado", lambda f: f.write_act(tweak=lambda a: a.update({"verifier_sha256": "0" * 64})))
            case("ato-bundle-errado", lambda f: f.write_act(tweak=lambda a: a.update({"review_bundle_sha256": "0" * 64})))
            case("parecer-alterado", lambda f: (f.act.parent / "review-Google.md").write_text("FAMILIA: Google\n"))
            case("parecer-reprova", lambda f: (f.act.parent / "review-Google.md").write_text(
                (f.act.parent / "review-Google.md").read_text().replace("APROVA", "REPROVA")))
            case("parecer-mesma-familia", lambda f: f.write_act(tweak=lambda a: a["reviews"][1].update({"family": "Google"})))
            case("candidato-sem-pai", lambda f: f.build(parents=[]))
            def merged_candidate(f):
                tree = git(f.repo, "rev-parse", f.base + "^{tree}").decode().strip()
                other_parent = run(["git", "commit-tree", tree], cwd=f.repo,
                                   data=b"outro pai sintetico\n").stdout.decode().strip()
                f.build(parents=[f.base, other_parent])
            case("candidato-merge", merged_candidate)
            case("head-avancado-replay", lambda f: git(f.repo, "update-ref", "HEAD", f.candidate, f.base))
            case("base-json-malformado", base_tweak=lambda f: write(f.repo, IDENTITY, b"{\n"))
            case("base-assinatura-presente", base_tweak=lambda f: write(f.repo, IDENTITY + ".sig", b"invalida\n"))
            case("base-principal-errado", base_tweak=lambda f: write(f.repo, ".hbn/operators/allowed_signers",
                b"outro " + key.with_suffix(".pub").read_bytes().strip() + b"\n"))
            case("identidade-byte-alterado", lambda f: f.build(mutate=lambda g: write(g.repo, IDENTITY,
                (g.repo / IDENTITY).read_bytes() + b" ")))
            case("identidade-outra-chave", lambda f: f.build(identity_signature="wrong-key"))
            case("identidade-sem-assinatura", lambda f: f.build(mutate=lambda g:
                (g.repo / (IDENTITY + ".sig")).unlink()))
            case("autorizacao-incompleta", lambda f: f.build(auth_tweak=lambda a: a.update({"changes": a["changes"][:-1]})))
            case("autorizacao-base-errada", lambda f: f.build(auth_tweak=lambda a: a.update({"base_commit": "0" * 40})))
            case("autorizacao-assinatura-invalida", lambda f: f.build(auth_signature="invalid"))
            case("manifesto-incorreto", lambda f: f.build(wrong_manifest=True))
            case("politica-excecao-extra", lambda f: f.build(mutate=lambda g: write(g.repo, POLICY,
                json.dumps(json.loads((g.repo / POLICY).read_text()) + [{"kind": "owner", "path": "arquivo-indevido.md", "value": g.guard.OWNER}]))))
            case("politica-regra-antiga-alterada", lambda f: f.build(mutate=lambda g: write(g.repo, POLICY,
                json.dumps(json.loads((g.repo / POLICY).read_text())[1:]))))
            case("chave-trocada", lambda f: f.build(mutate=lambda g: write(g.repo, ".hbn/operators/titular.pub",
                other.with_suffix(".pub").read_bytes())))
            case("signers-trocado", lambda f: f.build(mutate=lambda g: write(g.repo, ".hbn/operators/allowed_signers",
                b"titular " + other.with_suffix(".pub").read_bytes().strip() + b"\n")))
            case("workflow-alterado", lambda f: f.build(mutate=lambda g: write(g.repo, ".github/workflows/fixture.yml", "name: alterado\n")))
            case("readme-alterado", lambda f: f.build(mutate=lambda g: write(g.repo, "README.md", "# alterado\n")))
            case("site-alterado", lambda f: f.build(mutate=lambda g: write(g.repo, P + "site/content/indevido.md", "# indevido\n")))
            case("guard-extra", lambda f: f.build(mutate=lambda g: write(g.repo, P + "guards/indevido.py", "pass\n")))
            case("codigo-candidato-diferente-do-revisado", lambda f: f.build(mutate=lambda g: write(
                g.repo, g.tool.VERIFIER, (g.repo / g.tool.VERIFIER).read_bytes() + b"\n# alterado\n")))
            case("autorizacao-reutilizada", base_tweak=lambda f: (
                write(f.repo, AUTH, "# autorização histórica\n"),
                write(f.repo, AUTH + ".sig", "histórica\n")))
            case("pin-do-verificador-normal-alterado", lambda f: f.build(mutate=lambda g: write(g.repo, P + "guards/verify.py",
                (g.repo / P / "guards/verify.py").read_bytes().replace(pin.encode(), REAL_PIN.encode()))))
            case("modo-identidade-alterado", lambda f: f.build(mutate=lambda g: (g.repo / IDENTITY).chmod(0o755)))

            def symlink_identity(f):
                target = f.repo / IDENTITY
                target.unlink()
                target.symlink_to("identidade-publica.json.sig")
                f.build()
            case("identidade-symlink", symlink_identity)

            # Após a adoção SOMENTE NA FIXTURE, o guard normal usa a base inscrita.
            git(valid.repo, "update-ref", "HEAD", valid.candidate, valid.base)
            normal = run(["bash", str(valid.repo / P / "guards/hbn-guards-runner.sh"),
                          "--repo", str(valid.repo)], cwd=valid.repo, check=False)
            if normal.returncode:
                raise AssertionError("guard normal após checkpoint\n" + normal.stdout.decode() + normal.stderr.decode())
            total += 1
            print(HEADER + " | TESTE OK: guard-normal-apos-checkpoint", flush=True)
            total += helper_tests(root, key, pin)
            total += historical_metadata_tests(root, key, pin)
            runner_residue_test(root)
            total += 1
            print(HEADER + " | TESTE OK: runner-residuo-preservado-retorna-um", flush=True)
    finally:
        parent.rmdir()
    print(HEADER + f" | {total} testes de transição passaram; apenas chaves e repositórios sintéticos.", flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(HEADER + " | TESTE FALHOU: " + str(exc), file=sys.stderr)
        raise
