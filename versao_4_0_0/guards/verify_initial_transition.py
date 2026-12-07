#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Verificação excepcional de dados assinados; não aplica a transição."""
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

BASE = "92fb335b19ec707f718d6ec67728eb7def8ce954"
HISTORICAL_COMMIT = BASE
HISTORICAL_MESSAGE_SHA256 = "d24523648bef620c892d721bd24043cf4b9277583a53912d8d2b488303e1667c"
HISTORICAL_EMAIL_SHA256 = "cd29c5ac348a026a3ec5286890908fffb5bf6ab77f20672171be323a70c95026"
PIN = "SHA256:M7I0BUdYFErvGQjp+tL016D9j89pFQ5wS0qgbi/D6KQ"
V = "versao_4_0_0"
P = V + "/"
GUARDS = P + "guards/"
VERIFY = GUARDS + "verify.py"
IDENTITY = GUARDS + "identidade-publica.json"
POLICY = GUARDS + "privacidade-excecoes.txt"
MANIFEST = P + "MANIFESTO-SHA256.txt"
AUTH_DIR = P + "01-estado/autorizacoes/"
VERIFIER = GUARDS + "verify_initial_transition.py"
PREPARER = GUARDS + "prepare_initial_transition.py"
TESTS = GUARDS + "tests/test_initial_transition.py"
DOC = GUARDS + "INITIAL_TRANSITION.md"
RUNNER = GUARDS + "tests/run-guard-tests.sh"
REVIEW_PATHS = tuple(sorted((IDENTITY, IDENTITY + ".sig", POLICY, VERIFY,
                             VERIFIER, PREPARER, TESTS, DOC, RUNNER)))
OWNER_PATHS = (
    "README.md",
    "VALIDACAO.md",
    P + "01-estado/ESTADO.md",
    P + "08-historia/decisoes/0015-exuvia-da-v4-no-repositorio-usehbn.md",
    P + "06-exercicio-dos-alunos/EXERCICIO.md",
    P + "06-exercicio-dos-alunos/EXERCICIO.en.md",
    P + "site/content/prova.md",
    P + "site/content/prova.en.md",
    P + "site/content/exercicio.md",
    P + "site/content/exercicio.en.md",
    P + "site/content/decisoes.md",
    P + "site/content/decisoes.en.md",
    P + "site/content/guards.md",
    P + "site/content/guards.en.md",
    P + "site/content/comece.md",
    P + "site/content/comece.en.md",
    P + "site/content/como-funciona.md",
    P + "site/content/como-funciona.en.md",
    P + "site/content/seguranca.md",
    P + "site/content/seguranca.en.md",
    P + "site/content/modulos/chat-como-abstracao-humana.md",
    P + "site/content/modulos/chat-como-abstracao-humana.en.md",
)
SHA_PATHS = (
    P + "06-arvores/estavel/docs/VERIFICACAO.md",
    P + "06-arvores/estavel/docs/VERIFICACAO.en.md",
    P + "06-arvores/estavel/scripts/test_construir.py",
)
ACT_FIELDS = {
    "schema", "base_commit", "candidate_commit", "manifest_sha256",
    "authorization_path", "authorization_sha256", "verifier_sha256",
    "policy_before_sha256", "policy_after_sha256", "review_bundle_sha256",
    "reviews", "changes", "acknowledges_legacy_ci_rejection",
    "allows_reviewed_transition_verifier_once", "adopts_exact_policy_delta",
    "keeps_history_and_key", "historical_public_email",
    "adopts_exact_historical_public_email",
}
FLAGS = ("acknowledges_legacy_ci_rejection",
         "allows_reviewed_transition_verifier_once",
         "adopts_exact_policy_delta", "keeps_history_and_key",
         "adopts_exact_historical_public_email")
HEADER = f"HOT_VERSION: {V} | BOOT: {V}/BOOT.md | CONFIRMACAO_DISCO: SIM"


class Block(RuntimeError):
    pass


def require(ok, reason):
    if not ok:
        raise Block(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def historical_rule():
    return {"kind": "git-message-public-email", "commit": HISTORICAL_COMMIT,
            "message_sha256": HISTORICAL_MESSAGE_SHA256,
            "email_sha256": HISTORICAL_EMAIL_SHA256}


def historical_policy_rule(rules):
    require(isinstance(rules, list), "lista de exceções deve ser lista")
    selected = []
    for rule in rules:
        require(isinstance(rule, dict), "exceção deve ser objeto")
        if rule.get("kind") == "git-message-public-email":
            require(rule == historical_rule(), "exceção histórica fora do caso fixado")
            selected.append(rule)
    require(len(selected) <= 1, "exceção histórica repetida")
    return dict(selected[0]) if selected else None


def historical_message_generic(kind, oid, message, rule):
    if rule is None:
        return message
    require(isinstance(rule, dict) and rule == historical_rule(),
            "exceção histórica fora do caso fixado")
    if (kind != "commit" or oid != rule["commit"] or
            sha(message.encode("utf-8")) != rule["message_sha256"]):
        return message
    matches = list(re.finditer(
        r"[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9](?:[A-Za-z0-9.-]*[A-Za-z0-9])?\.[A-Za-z]{2,}",
        message))
    require(len(matches) == 1 and
            sha(matches[0].group().encode("utf-8")) == rule["email_sha256"],
            "endereço histórico não corresponde ao caso fixado")
    match = matches[0]
    return message[:match.start()] + message[match.end():]


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "chave JSON repetida")
        result[key] = value
    return result


def json_value(data):
    try:
        return json.loads(data.decode("utf-8"), object_pairs_hook=unique)
    except (UnicodeError, ValueError):
        raise Block("JSON inválido")


def json_block(data):
    try:
        text = data.decode("utf-8")
    except UnicodeError:
        raise Block("ato não UTF-8")
    blocks = re.findall(r"^```json\r?\n(.*?)^```[ \t]*$", text, re.M | re.S)
    require(len(blocks) == 1, "ato exige um único bloco JSON")
    return json_value(blocks[0].encode("utf-8"))


def git_read(repo, *args):
    env = {key: value for key, value in os.environ.items()
           if not key.startswith("GIT_")}
    env.update({"GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
                "GIT_TERMINAL_PROMPT": "0", "GIT_NO_REPLACE_OBJECTS": "1",
                "GIT_OPTIONAL_LOCKS": "0", "GIT_ALLOW_PROTOCOL": "",
                "GIT_NO_LAZY_FETCH": "1"})
    proc = subprocess.run(["git", "-c", "core.fsmonitor=false", *args],
                          cwd=repo, env=env, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE)
    require(proc.returncode == 0, "comando Git de leitura falhou")
    return proc.stdout


def expected_normal_verifier(raw):
    constants = ("HISTORICAL_COMMIT = " + json.dumps(HISTORICAL_COMMIT) + "\n" +
                 "HISTORICAL_MESSAGE_SHA256 = " + json.dumps(HISTORICAL_MESSAGE_SHA256) + "\n" +
                 "HISTORICAL_EMAIL_SHA256 = " + json.dumps(HISTORICAL_EMAIL_SHA256) + "\n\n\n")
    support = constants.encode("utf-8") + b'def historical_rule():\n    return {"kind": "git-message-public-email", "commit": HISTORICAL_COMMIT,\n            "message_sha256": HISTORICAL_MESSAGE_SHA256,\n            "email_sha256": HISTORICAL_EMAIL_SHA256}\n\n\ndef historical_policy_rule(rules):\n    require(isinstance(rules, list), "lista de exce\xc3\xa7\xc3\xb5es deve ser lista")\n    selected = []\n    for rule in rules:\n        require(isinstance(rule, dict), "exce\xc3\xa7\xc3\xa3o deve ser objeto")\n        if rule.get("kind") == "git-message-public-email":\n            require(rule == historical_rule(), "exce\xc3\xa7\xc3\xa3o hist\xc3\xb3rica fora do caso fixado")\n            selected.append(rule)\n    require(len(selected) <= 1, "exce\xc3\xa7\xc3\xa3o hist\xc3\xb3rica repetida")\n    return dict(selected[0]) if selected else None\n\n\ndef historical_message_generic(kind, oid, message, rule):\n    if rule is None:\n        return message\n    require(isinstance(rule, dict) and rule == historical_rule(),\n            "exce\xc3\xa7\xc3\xa3o hist\xc3\xb3rica fora do caso fixado")\n    if (kind != "commit" or oid != rule["commit"] or\n            sha(message.encode("utf-8")) != rule["message_sha256"]):\n        return message\n    matches = list(re.finditer(\n        r"[A-Za-z0-9.!#$%&\'*+/=?^_`{|}~-]+@[A-Za-z0-9](?:[A-Za-z0-9.-]*[A-Za-z0-9])?\\.[A-Za-z]{2,}",\n        message))\n    require(len(matches) == 1 and\n            sha(matches[0].group().encode("utf-8")) == rule["email_sha256"],\n            "endere\xc3\xa7o hist\xc3\xb3rico n\xc3\xa3o corresponde ao caso fixado")\n    match = matches[0]\n    return message[:match.start()] + message[match.end():]\n\n'
    replacements = [
        (b'              "README.en.md", "LICENSE", "NOTICE", "CITATION.cff", "CODEOWNERS"}', b'              "README.en.md", "LICENSE", "NOTICE", "CITATION.cff", "CODEOWNERS", "VALIDACAO.md"}'),
        (b"\ndef privacy_context(", b"\n" + support + b"\n\ndef privacy_context("),
        (b'    by_path = {}\n    for rule in rules:\n', b'    historical_policy_rule(rules)\n    by_path = {}\n    for rule in rules:\n        if rule.get("kind") == "git-message-public-email":\n            continue\n'),
        (b'    privacy_scan(kind + " " + oid + " mensagem", message, patterns, known_prints, local_terms)\n', b'    rule = historical_policy_rule(json.loads(content(trusted, POLICY)))\n    generic = historical_message_generic(kind, oid, message, rule)\n    privacy_scan(kind + " " + oid + " mensagem", message, patterns, known_prints, local_terms,\n                 generic_text=generic)\n'),
    ]
    for old, new in replacements:
        require(raw.count(old) == 1, "base do verificador normal fora do contrato")
        raw = raw.replace(old, new)
    return raw

def expected_runner(raw):
    old = b'exec python3 -B -u "$TESTS_DIR/test_guards.py"\n'
    new = r'''REPO_ROOT="$(cd -- "$TESTS_DIR/../../.." && pwd -P)"
HEADER='HOT_VERSION: versao_4_0_0 | BOOT: versao_4_0_0/BOOT.md | CONFIRMACAO_DISCO: SIM'
ACTIVE="$REPO_ROOT/.hbn/active-version"
if [[ ! -f "$ACTIVE" || -L "$ACTIVE" || -L "$REPO_ROOT/.hbn" ]] ||
   [[ "$(cat "$ACTIVE")" != 'versao_4_0_0' ]]; then
    printf '%s | BLOQUEADO: versão ativa ausente, divergente ou simbólica\n' "$HEADER" >&2
    exit 1
fi
if [[ -L "$REPO_ROOT/_local" ]]; then
    printf '%s | BLOQUEADO: pasta local simbólica\n' "$HEADER" >&2
    exit 1
fi
mkdir -p -- "$REPO_ROOT/_local"
SUITE_TMP="$(mktemp -d "$REPO_ROOT/_local/guards-tests.XXXXXXXX")"
cleanup() {
    local status=$?
    if ! rmdir -- "$SUITE_TMP" 2>/dev/null; then
        printf '%s | BLOQUEADO: temporário próprio não vazio; dados preservados\n' "$HEADER" >&2
        if [[ "$status" -eq 0 ]]; then status=1; fi
    fi
    exit "$status"
}
trap cleanup EXIT
export TMPDIR="$SUITE_TMP"
printf '%s | TEMPORÁRIOS: pasta própria sob _local\n' "$HEADER"
python3 -B -u "$TESTS_DIR/test_guards.py"
python3 -B -u "$TESTS_DIR/test_initial_transition.py"
'''.encode("utf-8")
    require(raw.count(old) == 1, "runner da base fora do contrato")
    return raw.replace(old, new)


def expected_policy(base_tree, guard):
    original = json_value(guard.content(base_tree, POLICY))
    require(isinstance(original, list), "política da base inválida")
    extra = []
    for path in OWNER_PATHS:
        require(path in base_tree, "alvo público previsto ausente na base")
        rule = {"kind": "owner", "path": path, "value": guard.OWNER}
        require(not any(item.get("path") == path for item in original),
                "exceção pública já existente fora do contrato")
        extra.append(rule)
    for path in SHA_PATHS:
        rule = {"kind": "sha256", "path": path,
                "sha256": sha(guard.content(base_tree, path))}
        require(not any(item.get("path") == path for item in original),
                "exceção sintética já existente fora do contrato")
        extra.append(rule)
    require(historical_policy_rule(original) is None,
            "base já contém exceção histórica fora deste preparo")
    rules = original + sorted(extra, key=lambda item: item["path"]) + [historical_rule()]
    return (json.dumps(rules, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def install_historical_metadata(guard, effective):
    require(historical_policy_rule(json_value(guard.content(effective, POLICY))) == historical_rule(),
            "política efetiva não contém a exceção histórica exata")
    original_context = guard.privacy_context
    original_metadata = guard.git_metadata

    def compatible_context(trusted, repo_root, extra_print_trees=()):
        rules = json_value(guard.content(trusted, POLICY))
        rule = historical_policy_rule(rules)
        compatible = trusted
        if rule is not None:
            compatible = dict(trusted)
            filtered = [item for item in rules if item.get("kind") != "git-message-public-email"]
            mode = trusted[POLICY][0]
            compatible[POLICY] = (mode, (json.dumps(filtered, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
        return original_context(compatible, repo_root, extra_print_trees)

    def metadata(repo, oid, kind, trusted, repo_root, *, raw=None, extra_print_trees=()):
        rule = historical_policy_rule(json_value(guard.content(trusted, POLICY)))
        original_scan = guard.privacy_scan

        def scoped_scan(label, text, patterns, known_prints, local_terms, *, generic_text=None):
            if label == "commit " + HISTORICAL_COMMIT + " mensagem":
                generic = historical_message_generic(kind, oid, text, rule)
                require(generic_text is None or generic_text in (text, generic),
                        "texto genérico histórico já alterado fora do contrato")
                generic_text = generic
            return original_scan(label, text, patterns, known_prints, local_terms,
                                 generic_text=generic_text)

        guard.privacy_scan = scoped_scan
        try:
            return original_metadata(repo, oid, kind, trusted, repo_root, raw=raw,
                                     extra_print_trees=extra_print_trees)
        finally:
            guard.privacy_scan = original_scan

    guard.privacy_context = compatible_context
    guard.git_metadata = metadata


def review_bundle_sha256(tree):
    rows = []
    for path in REVIEW_PATHS:
        require(path in tree, "arquivo do pacote de revisão ausente: " + path)
        mode, data = tree[path]
        rows.append({"path": path, "mode": mode, "sha256": sha(data)})
    raw = json.dumps(rows, ensure_ascii=False, sort_keys=True,
                     separators=(",", ":")).encode("utf-8")
    return sha(raw)


def regular_file(path, local):
    absolute = Path(os.path.abspath(path))
    require(absolute.is_relative_to(local), "entrada externa deve ficar em _local")
    for part in (absolute, *absolute.parents):
        if part == local.parent:
            break
        require(not part.is_symlink(), "link simbólico na entrada externa")
    require(absolute.is_file() and absolute.stat().st_size <= 1024 * 1024,
            "entrada externa ausente, grande ou não regular")
    return absolute


def verify_reviews(act, folder, local, bundle):
    reviews = act["reviews"]
    require(isinstance(reviews, list) and len(reviews) == 2,
            "ato exige dois pareceres")
    seen = set()
    for family, entry in zip(("Google", "Anthropic"), reviews):
        require(isinstance(entry, dict) and set(entry) == {"family", "sha256"}
                and entry["family"] == family,
                "famílias ou campos dos pareceres fora do contrato")
        require(isinstance(entry["sha256"], str)
                and re.fullmatch(r"[0-9a-f]{64}", entry["sha256"])
                and entry["sha256"] != "0" * 64
                and entry["sha256"] not in seen,
                "hash do parecer inválido ou repetido")
        seen.add(entry["sha256"])
        path = regular_file(folder / ("review-" + family + ".md"), local)
        raw = path.read_bytes()
        require(sha(raw) == entry["sha256"], "parecer difere do hash assinado")
        try:
            text = raw.decode("utf-8")
        except UnicodeError:
            raise Block("parecer não UTF-8")
        for key, expected in (("FAMILIA", family),
                              ("REVIEW_BUNDLE_SHA256", bundle),
                              ("VEREDITO_TRANSICAO", "APROVA")):
            values = re.findall(r"^" + key + r":[ \t]*([^\r\n]+?)[ \t]*$", text, re.M)
            require(values == [expected], "parecer sem aprovação única do pacote correto")


def _validate(repo_path, candidate_commit, act_path):
    repo_path = Path(repo_path).resolve()
    active_file = repo_path / ".hbn/active-version"
    require(active_file.is_file() and not active_file.is_symlink()
            and active_file.read_bytes() in {V.encode(), (V + "\n").encode()},
            "ponteiro de disco não corresponde à versão desta transição")
    require(re.fullmatch(r"[0-9a-f]{40}", candidate_commit or "") is not None,
            "candidato deve ser SHA completo de commit")
    require(git_read(repo_path, "rev-parse", "--show-toplevel").decode().strip()
            == str(repo_path), "diretório não é a raiz do repositório")
    require(git_read(repo_path, "rev-parse", "HEAD").decode().strip() == BASE,
            "HEAD avançou ou não é a base excepcional")
    local = repo_path / "_local"
    require(local.is_dir() and not local.is_symlink(), "_local ausente ou inseguro")
    act_file = regular_file(act_path, local)
    sig_file = regular_file(str(act_file) + ".sig", local)
    raw_act = act_file.read_bytes()
    act = json_block(raw_act)
    require(isinstance(act, dict) and set(act) == ACT_FIELDS,
            "campos do ato fora do contrato")
    require(act["schema"] == "usehbn-initial-transition-v1"
            and act["base_commit"] == BASE
            and act["candidate_commit"] == candidate_commit,
            "ato vinculado a outra base ou candidato")
    require(all(act[field] is True for field in FLAGS),
            "ato não reconhece expressamente a exceção")
    require(act["historical_public_email"] == historical_rule(),
            "ato não vincula a exceção histórica exata")
    for field in ("manifest_sha256", "authorization_sha256", "verifier_sha256",
                  "policy_before_sha256", "policy_after_sha256", "review_bundle_sha256"):
        require(isinstance(act[field], str) and
                re.fullmatch(r"[0-9a-f]{64}", act[field]) is not None,
                "hash do ato fora do formato")
    source = git_read(repo_path, "show", BASE + ":" + VERIFY)
    guard = types.ModuleType("hbn_fixed_base_guard")
    guard.__file__ = "trusted-base-verify.py"
    exec(compile(source, guard.__file__, "exec"), guard.__dict__)
    require(guard.PIN == PIN, "impressão do código da base diverge")
    base_run = guard.run

    def offline_run(args, **kwargs):
        if args and args[0] == "git":
            # O run da base remove variáveis GIT_. Inserir as duas restrições
            # depois dessa sanitização impede busca preguiçosa e transportes.
            args = ["/usr/bin/env", "GIT_ALLOW_PROTOCOL=", "GIT_NO_LAZY_FETCH=1", *args]
        return base_run(args, **kwargs)

    guard.run = offline_run
    repo = guard.Repo(repo_path)
    base = repo.tree(BASE)
    require(repo.resolve(candidate_commit) == candidate_commit,
            "objeto candidato não é um commit direto")
    parents = repo.git("rev-list", "--parents", "-n", "1", candidate_commit).stdout.decode().split()
    require(parents == [candidate_commit, BASE], "candidato não é filho direto único da base")
    new = repo.tree(candidate_commit)
    guard.active(base)
    guard.active(new)
    _, signers = guard.public_key(base)
    require(IDENTITY + ".sig" not in base, "base já tem assinatura de identidade")
    baseline_identity = json_value(guard.content(base, IDENTITY))
    require(isinstance(baseline_identity, dict)
            and set(baseline_identity) == {"schema", "nome", "email"}
            and baseline_identity["schema"] == "usehbn-identidade-publica-v1"
            and all(isinstance(baseline_identity[k], str) for k in ("nome", "email"))
            and "IDENTIDADE-PUBLICA-A-PREENCHER" in
                (baseline_identity["nome"], baseline_identity["email"]),
            "base não corresponde à inscrição inicial incompleta")
    with tempfile.TemporaryDirectory(prefix="hbn-initial-transition-", dir=local) as temp:
        scratch = Path(temp)
        signers_file = scratch / "allowed_signers"
        signers_file.write_bytes(signers)
        result = guard.run(["ssh-keygen", "-Y", "verify", "-f", str(signers_file),
                            "-I", "titular", "-n", "usehbn-transicao", "-s", str(sig_file)],
                           data=raw_act, check=False)
        require(result.returncode == 0, "assinatura do ato de transição inválida")
        # Apenas o armazenamento temporário é redirecionado. O código e a chave
        # das primitivas de assinatura continuam sendo os da base fixada.
        guard.tempfile = types.SimpleNamespace(TemporaryDirectory=lambda **kw:
            tempfile.TemporaryDirectory(dir=scratch, **kw))
        auth_path = act["authorization_path"]
        require(isinstance(auth_path, str) and re.fullmatch(
            re.escape(AUTH_DIR) + r"[0-9]{8}-[0-9]{6}-[a-z0-9][a-z0-9-]*\.md", auth_path),
            "caminho de autorização fora do contrato")
        required = set(REVIEW_PATHS) | {MANIFEST, auth_path, auth_path + ".sig"}
        changes = guard.delta(base, new)
        require({change["path"] for change in changes} == required,
                "delta não é exatamente o checkpoint mínimo")
        require(act["changes"] == changes, "ato não cobre o delta total exato")
        for change in changes:
            path = change["path"]
            require(change["status"] in {"A", "M"} and path in new,
                    "remoção proibida na transição")
            expected_mode = base[path][0] if path in base else "100644"
            require(new[path][0] == expected_mode, "modo de arquivo fora do contrato")
        require(guard.content(new, VERIFY) == expected_normal_verifier(source),
                "verificador normal alterado além da raiz autorizada")
        require(guard.content(new, RUNNER) == expected_runner(guard.content(base, RUNNER)),
                "runner difere do contrato de suítes e temporários")
        require(guard.content(new, POLICY) == expected_policy(base, guard),
                "política difere das exceções exatas revisadas")
        self_path = Path(__file__)
        require(self_path.is_file() and not self_path.is_symlink(), "verificador executado inseguro")
        running_verifier = self_path.read_bytes()
        require(guard.content(new, VERIFIER) == running_verifier
                and act["verifier_sha256"] == sha(running_verifier),
                "verificador executado não é o vinculado ao candidato e ato")
        require(act["policy_before_sha256"] == sha(guard.content(base, POLICY))
                and act["policy_after_sha256"] == sha(guard.content(new, POLICY))
                and act["authorization_sha256"] == sha(guard.content(new, auth_path))
                and act["manifest_sha256"] == sha(guard.content(new, MANIFEST)),
                "hash de documento diverge do ato")
        bundle = review_bundle_sha256(new)
        require(act["review_bundle_sha256"] == bundle, "pacote de revisão difere do ato")
        verify_reviews(act, act_file.parent, local, bundle)
        name, email = guard.public_identity(new, base)
        for key, current in (("nome", name), ("email", email)):
            require(baseline_identity[key] in {"IDENTIDADE-PUBLICA-A-PREENCHER", current},
                    "identidade já declarada na base foi trocada")
        # A adoção desta política exata é a exceção assinada no ato; não é uma
        # aprovação do guard antigo nem uma política candidata autoaprovada.
        effective = dict(base)
        for path in (IDENTITY, IDENTITY + ".sig", POLICY):
            effective[path] = new[path]
        install_historical_metadata(guard, effective)
        guard.changed(repo, base, new, BASE, effective)
        guard.planned_git_identity(repo, effective)
        for commit in repo.git("rev-list", candidate_commit).stdout.decode().splitlines():
            parents = repo.git("rev-list", "--parents", "-n", "1", commit).stdout.decode().split()[1:]
            guard.git_metadata(repo, commit, "commit", effective, repo.path,
                               extra_print_trees=(repo.tree(commit), *(repo.tree(p) for p in parents)))
        guard.git_tags(repo, effective, (new, base))
        require(repo.resolve("HEAD") == BASE, "HEAD mudou durante a verificação")
        return {"status": "transicao_verificada_sem_aplicacao", "base_commit": BASE,
                "candidate_commit": candidate_commit, "manifest_sha256": act["manifest_sha256"],
                "review_bundle_sha256": bundle, "legacy_ci": "rejeicao_reconhecida_no_ato"}


def validate(repo_path, candidate_commit, act_path):
    try:
        return _validate(repo_path, candidate_commit, act_path)
    except Block:
        raise
    except OSError:
        raise Block("entrada ou ferramenta local indisponível") from None
    except Exception as exc:
        # As primitivas da base usam outra classe Block; seus diagnósticos não
        # contêm termos privados. Outros erros não exibem valores de entrada.
        if exc.__class__.__name__ == "Block":
            raise Block(str(exc)) from None
        raise Block("dados ou código da base incompatíveis com o contrato") from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--candidate", required=True)
    parser.add_argument("--act", required=True)
    args = parser.parse_args()
    return validate(args.repo, args.candidate, args.act)


if __name__ == "__main__":
    print(HEADER, flush=True)
    try:
        result = main()
        print(HEADER + " | " + json.dumps(result, ensure_ascii=False, sort_keys=True))
    except Block as exc:
        print(HEADER + " | BLOQUEADO: " + str(exc), file=sys.stderr)
        sys.exit(1)
