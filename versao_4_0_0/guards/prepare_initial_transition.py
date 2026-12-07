#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Prepara o checkpoint; apenas o titular executa --assinar num terminal."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import types
from datetime import datetime
from zoneinfo import ZoneInfo

BASE = "92fb335b19ec707f718d6ec67728eb7def8ce954"
VERSION = "versao_4_0_0"
PREFIX = VERSION + "/"
GUARDS = PREFIX + "guards/"
HEADER = f"HOT_VERSION: {VERSION} | BOOT: {VERSION}/BOOT.md | CONFIRMACAO_DISCO: SIM"
SELECTED = (
    GUARDS + "identidade-publica.json",
    GUARDS + "identidade-publica.json.sig",
    GUARDS + "privacidade-excecoes.txt",
    GUARDS + "verify.py",
    GUARDS + "verify_initial_transition.py",
    GUARDS + "prepare_initial_transition.py",
    GUARDS + "tests/test_initial_transition.py",
    GUARDS + "INITIAL_TRANSITION.md",
    GUARDS + "tests/run-guard-tests.sh",
)


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "chave JSON repetida")
        result[key] = value
    return result


def read_json(path):
    require(path.is_file() and not path.is_symlink(), "JSON ausente ou não regular")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def json_bytes(obj):
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def document(title, obj):
    return (HEADER + "\n\n# " + title + "\n\n```json\n").encode() + json_bytes(obj) + b"```\n"


def regular(path):
    require(path.is_file() and not path.is_symlink(), "arquivo ausente ou não regular")
    for parent in path.parents:
        require(not parent.is_symlink(), "componente de caminho é link simbólico")
    return path.read_bytes()


def git(root, *args, data=None, extra=None):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update({"GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
                "GIT_TERMINAL_PROMPT": "0", "GIT_NO_REPLACE_OBJECTS": "1",
                "GIT_ALLOW_PROTOCOL": "", "GIT_NO_LAZY_FETCH": "1"})
    env.update(extra or {})
    result = subprocess.run(["git", "-c", "core.fsmonitor=false", *args], cwd=root,
                            input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    require(result.returncode == 0, "comando Git local falhou: " + args[0])
    return result.stdout


def local_path(root, value):
    path = Path(value).absolute()
    require(not path.is_symlink(), "pasta local é link simbólico")
    require(path.resolve().is_relative_to((root / "_local").resolve()),
            "o pacote deve ficar sob _local")
    for parent in path.parents:
        require(not parent.is_symlink(), "componente local é link simbólico")
    return path


def context(root):
    require(regular(root / ".hbn/active-version").strip() == VERSION.encode(),
            "versão ativa mudou")
    require(git(root, "rev-parse", "HEAD").decode().strip() == BASE,
            "a base avançou; não reutilizar este preparo")
    raw = git(root, "show", BASE + ":" + GUARDS + "verify.py")
    guard = types.ModuleType("hbn_base_reviewed")
    # Somente código da base fixa; nenhum módulo do candidato é executado aqui.
    exec(compile(raw, "verify.py@" + BASE, "exec"), guard.__dict__)
    base_run = guard.run
    def offline_run(args, **kwargs):
        if args and args[0] == "git":
            args = ["/usr/bin/env", "GIT_ALLOW_PROTOCOL=", "GIT_NO_LAZY_FETCH=1", *args]
        return base_run(args, **kwargs)
    guard.run = offline_run
    repo = guard.Repo(root)
    old = repo.tree(BASE)
    guard.public_key(old)
    for name in (guard.PUB, guard.SIGNERS, ".hbn/active-version"):
        require(regular(root / name) == old[name][1], "confiança pública diverge da base")
    return guard, old


def transition_module(root, raw):
    path = root / GUARDS / "verify_initial_transition.py"
    module = types.ModuleType("hbn_transition_reviewed")
    module.__file__ = str(path)
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


def bundle_hash(tree):
    rows = [{"path": name, "mode": tree[name][0], "sha256": digest(tree[name][1])}
            for name in sorted(SELECTED)]
    return digest(json.dumps(rows, ensure_ascii=False, sort_keys=True,
                             separators=(",", ":")).encode())


def selected_tree(root, old):
    tree = dict(old)
    records = []
    for name in SELECTED:
        path = root / name
        raw = regular(path)
        mode = "100755" if path.stat().st_mode & 0o111 else "100644"
        require(mode == old.get(name, ("100644", b""))[0], "modo inesperado em " + name)
        tree[name] = (mode, raw)
        records.append({"path": name, "mode": mode, "sha256": digest(raw)})
    return tree, records


def exclusive_or_same(path, data):
    require(not path.is_symlink(), "destino é link simbólico")
    for parent in path.parents:
        require(not parent.is_symlink(), "componente do destino é link simbólico")
    if path.exists():
        require(regular(path) == data, "destino existente tem outros bytes; não será sobrescrito")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(data)


def prepare(root, bundle):
    require(not bundle.exists(), "pasta de preparo já existe; use uma nova")
    bundle.mkdir(parents=True)
    (bundle / "tmp").mkdir()
    tempfile.tempdir = str(bundle / "tmp")
    guard, old = context(root)
    new, records = selected_tree(root, old)
    transition = transition_module(root, new[GUARDS + "verify_initial_transition.py"][1])
    require(new[guard.POLICY][1] ==
            transition.expected_policy(old, guard), "política proposta não é a lista exata")
    guard.public_identity(new, old)
    changes = [item for item in guard.delta(old, new) if guard.protected(item["path"])]
    stamp = datetime.now(ZoneInfo("America/Sao_Paulo")).strftime("%Y%m%d-%H%M%S")
    auth_path = guard.AUTH_DIR + stamp + "-inscricao-inicial.md"
    auth = document("Autorização das mudanças do checkpoint inicial", {
        "schema": "usehbn-autorizacao-v1", "base_commit": BASE, "changes": changes,
    })
    exclusive_or_same(bundle / "autorizacao-preparada.md", auth)
    meta = {"schema": "usehbn-initial-preparation-v1", "base_commit": BASE,
            "selected": records, "authorization_path": auth_path,
            "authorization_sha256": digest(auth),
            "review_bundle_sha256": bundle_hash(new)}
    require(bundle_hash(new) == transition.review_bundle_sha256(new),
            "contrato do pacote de revisão divergente")
    exclusive_or_same(bundle / "preparo.json", json_bytes(meta))
    print("Preparo congelado. Nenhuma assinatura, alteração de ramo ou publicação.")
    print("Pacote para revisão: " + meta["review_bundle_sha256"])


def preflight(root, guard, old, new, transition):
    """Confere a proposta sem assinatura, referências ou publicação."""
    effective = dict(old)
    for path in (guard.IDENTITY, guard.IDENTITY + ".sig", guard.POLICY):
        effective[path] = new[path]
    # O adaptador é código próprio revisável, não importado do candidato Git.
    # Esta execução é diagnóstico da proposta; a adoção exige o ato assinado.
    transition.install_historical_metadata(guard, effective)
    repo = guard.Repo(root)
    guard.planned_git_identity(repo, effective)
    commits = repo.git("rev-list", BASE).stdout.decode().splitlines()
    for commit in commits:
        parents = repo.git("rev-list", "--parents", "-n", "1", commit).stdout.decode().split()[1:]
        guard.git_metadata(repo, commit, "commit", effective, repo.path,
            extra_print_trees=(repo.tree(commit), *(repo.tree(p) for p in parents)))
    guard.git_tags(repo, effective, (new, old))
    guard.privacy(new, effective, root, previous=(old,))
    if os.environ.get("HBN_PRIVACIDADE_LOCAL") is not None:
        guard.privacy_coverage(root)
    require(repo.resolve("HEAD") == BASE, "HEAD mudou durante a conferência preliminar")
    return {"status": "proposta_conferida_sem_assinatura",
            "commits_historicos": len(commits),
            "listas_locais_configuradas": bool(os.environ.get("HBN_PRIVACIDADE_LOCAL")),
            "legacy_ci": "continua_rejeitando_a_base_sem_identidade_assinada"}


def frozen(root, bundle, expected_bundle=None):
    tempfile.tempdir = str(bundle / "tmp")
    require((bundle / "tmp").is_dir() and not (bundle / "tmp").is_symlink(),
            "pasta temporária do preparo ausente")
    meta = read_json(bundle / "preparo.json")
    require(isinstance(meta, dict) and set(meta) == {"schema", "base_commit", "selected", "authorization_path",
                          "authorization_sha256", "review_bundle_sha256"} and
            meta["schema"] == "usehbn-initial-preparation-v1" and meta["base_commit"] == BASE,
            "preparo fora do esquema")
    guard, old = context(root)
    new, records = selected_tree(root, old)
    require(records == meta["selected"], "arquivos mudaram depois do preparo; pare e revise")
    actual_bundle = bundle_hash(new)
    require(actual_bundle == meta["review_bundle_sha256"],
            "pacote diverge do preparo")
    if expected_bundle is not None:
        require(re.fullmatch(r"[0-9a-f]{64}", expected_bundle) is not None
                and actual_bundle == expected_bundle,
                "pacote diverge do hash informado no chat")
    transition = transition_module(root, new[GUARDS + "verify_initial_transition.py"][1])
    require(actual_bundle == transition.review_bundle_sha256(new),
            "contrato do pacote de revisão divergente")
    require(new[guard.POLICY][1] ==
            transition.expected_policy(old, guard), "política deixou de ser exata")
    guard.public_identity(new, old)
    path = meta["authorization_path"]
    require(isinstance(path, str) and re.fullmatch(re.escape(guard.AUTH_DIR) +
            r"[0-9]{8}-[0-9]{6}-inscricao-inicial\.md", path), "caminho de autorização inválido")
    auth = regular(bundle / "autorizacao-preparada.md")
    require(digest(auth) == meta["authorization_sha256"], "autorização preparada mudou")
    require(guard.json_block(auth) == {"schema": "usehbn-autorizacao-v1", "base_commit": BASE,
            "changes": [item for item in guard.delta(old, new) if guard.protected(item["path"])]},
            "autorização não cobre os bytes congelados")
    preflight(root, guard, old, new, transition)
    return guard, old, new, meta, auth, transition


def review_records(bundle, bundle_hash):
    records = []
    for family in ("Google", "Anthropic"):
        raw = regular(bundle / ("review-" + family + ".md"))
        text = raw.decode("utf-8")
        for field, expected in (("FAMILIA", family), ("REVIEW_BUNDLE_SHA256", bundle_hash),
                                ("VEREDITO_TRANSICAO", "APROVA")):
            require(re.findall(r"^" + field + r": ([^\r\n]+)\r?$", text, re.M) == [expected],
                    "parecer ausente, divergente ou não aprovador: " + family)
        records.append({"family": family, "sha256": digest(raw)})
    return records


def verify_signature(root, bundle, old, data, signature, namespace):
    signers = bundle / "tmp/base-allowed-signers"
    exclusive_or_same(signers, old[".hbn/operators/allowed_signers"][1])
    result = subprocess.run(["ssh-keygen", "-Y", "verify", "-f", str(signers), "-I", "titular",
                             "-n", namespace, "-s", str(signature)], input=data,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    require(result.returncode == 0, "assinatura inválida para o documento e namespace exatos")


def sign_by_holder(root, bundle, old, path, namespace):
    signature = path.with_name(path.name + ".sig")
    require(not signature.is_symlink(), "assinatura não pode ser link")
    if not signature.exists():
        # Exclusivamente na execução interativa do próprio titular.
        key = Path.home() / ".ssh" / "hbn_assinatura"
        subprocess.run(["ssh-keygen", "-Y", "sign", "-f", str(key), "-n", namespace,
                        str(path)], check=True)
    verify_signature(root, bundle, old, regular(path), signature, namespace)
    return signature


def candidate_object(root, bundle, guard, old, new, meta, auth, auth_sig):
    index = bundle / "candidate.index"
    require(not index.is_symlink(), "índice alternativo não pode ser link")
    env = {"GIT_INDEX_FILE": str(index)}
    git(root, "read-tree", BASE, extra=env)
    new = dict(new)
    new[meta["authorization_path"]] = ("100644", auth)
    new[meta["authorization_path"] + ".sig"] = ("100644", regular(auth_sig))
    manifest = "".join(digest(raw) + "  " + path + "\n" for path, (_, raw) in sorted(new.items())
                       if path not in guard.EXCLUDED).encode()
    new[guard.MANIFEST] = ("100644", manifest)
    exclusive_or_same(bundle / "MANIFESTO-SHA256.txt", manifest)
    for item in guard.delta(old, new):
        require(item["status"] != "D", "preparo não remove arquivos")
        path = item["path"]
        mode, raw = new[path]
        oid = git(root, "hash-object", "-w", "--stdin", data=raw).decode().strip()
        git(root, "update-index", "--add", "--cacheinfo", mode + "," + oid + "," + path, extra=env)
    tree = git(root, "write-tree", extra=env).decode().strip()
    receipt_path = bundle / "candidate.json"
    if receipt_path.exists():
        receipt = read_json(receipt_path)
        require(isinstance(receipt, dict) and set(receipt) == {
            "schema", "base_commit", "candidate_commit", "tree", "created_at"}
            and receipt["schema"] == "usehbn-candidate-object-v1"
            and receipt["tree"] == tree and receipt["base_commit"] == BASE,
                "objeto local anterior diverge do preparo")
        candidate = receipt.get("candidate_commit", "")
        require(isinstance(candidate, str) and re.fullmatch(r"[0-9a-f]{40}", candidate) is not None,
                "objeto anterior inválido")
        require(git(root, "show", "-s", "--format=%T", candidate).decode().strip() == tree,
                "árvore do objeto anterior diverge")
        require(git(root, "rev-list", "--parents", "-n", "1", candidate).decode().split()
                == [candidate, BASE], "pai do objeto anterior diverge")
        require(isinstance(receipt["created_at"], str), "hora do objeto anterior inválida")
        created = datetime.fromisoformat(receipt["created_at"])
        require(created.tzinfo is not None and created.utcoffset().total_seconds() == -10800,
                "hora do objeto anterior inválida")
        name, email = guard.public_identity(new, old)
        expected_identity = f"{name} <{email}> {int(created.timestamp())} -0300"
        fields, message = guard.git_object_fields(git(root, "cat-file", "commit", candidate), "commit")
        require(len(fields) == 4 and dict(fields) == {
            "tree": tree, "parent": BASE, "author": expected_identity,
            "committer": expected_identity}
            and message == "Regulariza inscrição inicial assinada\n",
                "metadados do objeto anterior divergem")
        return candidate, new
    name, email = guard.public_identity(new, old)
    now = datetime.now(ZoneInfo("America/Sao_Paulo")).isoformat(timespec="seconds")
    identity = {"GIT_AUTHOR_NAME": name, "GIT_COMMITTER_NAME": name,
                "GIT_AUTHOR_EMAIL": email, "GIT_COMMITTER_EMAIL": email,
                "GIT_AUTHOR_DATE": now, "GIT_COMMITTER_DATE": now}
    candidate = git(root, "commit-tree", tree, "-p", BASE,
                    data="Regulariza inscrição inicial assinada\n".encode(), extra=identity).decode().strip()
    exclusive_or_same(receipt_path, json_bytes({"schema": "usehbn-candidate-object-v1",
        "base_commit": BASE, "candidate_commit": candidate, "tree": tree, "created_at": now}))
    return candidate, new


def sign(root, bundle, expected_bundle):
    require(sys.stdin.isatty() and sys.stdout.isatty(),
            "--assinar é exclusivo do titular em terminal interativo")
    guard, old, new, meta, auth, transition = frozen(root, bundle, expected_bundle)
    reviews = review_records(bundle, meta["review_bundle_sha256"])
    print("Você assina dois documentos: as mudanças exatas e o ato excepcional desta única entrada.", flush=True)
    print("A verificação antiga continuará recusando esta passagem; a nova verificação será registrada separadamente.", flush=True)
    print("Este comando prepara assinaturas e objetos locais. Não avança o ramo nem envia ou publica nada.", flush=True)
    auth_path = bundle / "autorizacao-preparada.md"
    exclusive_or_same(auth_path, auth)
    auth_sig = sign_by_holder(root, bundle, old, auth_path, "usehbn-exuvia")
    candidate, new = candidate_object(root, bundle, guard, old, new, meta, auth, auth_sig)
    act = {"schema": "usehbn-initial-transition-v1", "base_commit": BASE,
           "candidate_commit": candidate, "manifest_sha256": digest(new[guard.MANIFEST][1]),
           "authorization_path": meta["authorization_path"], "authorization_sha256": digest(auth),
           "verifier_sha256": digest(new[GUARDS + "verify_initial_transition.py"][1]),
           "policy_before_sha256": digest(old[guard.POLICY][1]),
           "policy_after_sha256": digest(new[guard.POLICY][1]),
           "review_bundle_sha256": meta["review_bundle_sha256"], "reviews": reviews,
           "changes": guard.delta(old, new), "acknowledges_legacy_ci_rejection": True,
           "allows_reviewed_transition_verifier_once": True, "adopts_exact_policy_delta": True,
           "keeps_history_and_key": True,
           "historical_public_email": transition.historical_rule(),
           "adopts_exact_historical_public_email": True}
    act_path = bundle / "ATO-TRANSICAO.md"
    title = (
        "Ato excepcional da inscrição inicial\n\n"
        "Ao assinar, o titular autoriza conferir esta única passagem pelo verificador revisado "
        "e adotar exatamente o candidate_commit abaixo no ramo main, por avanço direto a partir "
        "do base_commit, somente depois de todas as verificações deste ato passarem. "
        "Reconhece que o verificador e a integração antigos rejeitam a passagem; essa rejeição "
        "será preservada, sem ser chamada de verde. A autorização não permite envio forçado, "
        "reescrita de história, mudança da chave, desativação genérica de proteção nem adoção "
        "de outros arquivos. As permissões remotas existentes continuam precisando ser respeitadas. "
        "O titular adota também a exceção histórica exata declarada em historical_public_email: "
        "somente o endereço público de coautoria da mensagem identificada por commit e SHA256, "
        "mantendo impressões e listas privadas sobre o texto original. "
        "O preparador não aplica esta autorização: apenas cria assinaturas e objetos locais."
    )
    exclusive_or_same(act_path, document(title, act))
    sign_by_holder(root, bundle, old, act_path, "usehbn-transicao")
    result = transition.validate(root, candidate, act_path)
    require(git(root, "rev-parse", "HEAD").decode().strip() == BASE, "o ramo foi alterado")
    exclusive_or_same(bundle / "resultado-assinatura.json", json_bytes(result))
    print("Assinaturas e checkpoint conferidos. O ramo continua intacto e nada foi enviado.")
    print("Volte ao chat e diga: assinei a transição.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--prepare", metavar="PASTA_NOVA")
    modes.add_argument("--assinar", metavar="PACOTE_REVISADO")
    modes.add_argument("--check", metavar="PACOTE_REVISADO")
    parser.add_argument("--expected-bundle", metavar="SHA256_INFORMADO_NO_CHAT")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    bundle = local_path(root, args.prepare or args.assinar or args.check)
    print(HEADER, flush=True)
    if args.prepare:
        require(args.expected_bundle is None, "preparo não recebe hash posterior de revisão")
        prepare(root, bundle)
    elif args.assinar:
        require(args.expected_bundle is not None, "assinatura exige o hash do pacote informado no chat")
        sign(root, bundle, args.expected_bundle)
    else:
        require(args.expected_bundle is not None, "conferência exige o hash do pacote informado no chat")
        _, _, _, meta, _, _ = frozen(root, bundle, args.expected_bundle)
        review_records(bundle, meta["review_bundle_sha256"])
        print("Bytes e pareceres conferidos; nenhuma assinatura ou adoção executada.")


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as exc:
        print(HEADER + " | BLOQUEADO: " + str(exc), file=sys.stderr)
        sys.exit(1)
    except Exception as exc:
        reason = str(exc) if exc.__class__.__name__ == "Block" else "dados ou ferramenta incompatíveis com o preparo"
        print(HEADER + " | BLOQUEADO: " + reason, file=sys.stderr)
        sys.exit(1)
