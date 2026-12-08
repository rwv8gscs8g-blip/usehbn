#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Verificador v4: objetos Git são dados; nenhum código candidato é executado."""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile
import unicodedata

VERSION = "versao_4_0_0"
PREFIX = VERSION + "/"
GUARDS = PREFIX + "guards/"
MANIFEST = PREFIX + "MANIFESTO-SHA256.txt"
EXUVIA = PREFIX + "EXUVIA-AUTORIZADA.md"
AUTH_DIR = PREFIX + "01-estado/autorizacoes/"
POLICY = GUARDS + "privacidade-excecoes.txt"
PRINTS = GUARDS + "privacidade-impressoes.txt"
IDENTITY = GUARDS + "identidade-publica.json"
PUB = ".hbn/operators/titular.pub"
SIGNERS = ".hbn/operators/allowed_signers"
PIN = "SHA256:M7I0BUdYFErvGQjp+tL016D9j89pFQ5wS0qgbi/D6KQ"
OWNER = "rwv8gscs8g-blip"
LITERAL = "O protocolo nasce para o público na V4. Começamos daqui."
ROOT_FILES = {".gitignore", ".hbn/active-version", "AGENTS.md", "README.md",
              "README.en.md", "LICENSE", "NOTICE", "CITATION.cff", "CODEOWNERS", "VALIDACAO.md"}
EXCLUDED = {MANIFEST, EXUVIA, EXUVIA + ".sig"}
EMAIL_PATTERN = re.compile(
    r"[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9](?:[A-Za-z0-9.-]*[A-Za-z0-9])?\.[A-Za-z]{2,}")
PUBLIC_EMAIL_PATHS = frozenset(
    PREFIX + path for path in (
        "06-exercicio-dos-alunos/EXERCICIO.md",
        "06-exercicio-dos-alunos/EXERCICIO.en.md",
        "06-exercicio-dos-alunos/COLE-NO-CODEX.md",
        "06-exercicio-dos-alunos/COLE-NO-CODEX.en.md",
        "site/content/exercicio.md",
        "site/content/exercicio.en.md",
    ))


class Block(Exception):
    pass


def require(ok, why):
    if not ok:
        raise Block(why)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def run(args, *, cwd=None, data=None, check=True):
    env = os.environ.copy()
    # O candidato não escolhe configuração, alternates, hooks nem diretório Git.
    for key in list(env):
        if key.startswith("GIT_"):
            env.pop(key)
    env.update({"GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
                "GIT_TERMINAL_PROMPT": "0", "GIT_NO_REPLACE_OBJECTS": "1"})
    proc = subprocess.run(args, cwd=cwd, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=env)
    if check and proc.returncode:
        raise Block("comando de leitura/verificação falhou: " + args[0])
    return proc


class Repo:
    def __init__(self, path):
        self.path = Path(path).resolve()
        self.git("rev-parse", "--git-dir")

    def git(self, *args, check=True):
        return run(["git", "-c", "core.hooksPath=/dev/null", "-c",
                    "core.fsmonitor=false", *args], cwd=self.path, check=check)

    def resolve(self, ref):
        require(bool(re.fullmatch(r"[0-9a-fA-F]{40,64}|HEAD", ref)), "referência Git inválida")
        return self.git("rev-parse", "--verify", ref + "^{commit}").stdout.decode().strip()

    def tree(self, ref=None):
        entries = {}
        if ref is None:
            raw = self.git("ls-files", "--stage", "-z").stdout
        else:
            raw = self.git("ls-tree", "-rz", "--full-tree", ref).stdout
        for item in raw.split(b"\0"):
            if not item:
                continue
            meta, raw_path = item.split(b"\t", 1)
            try:
                path = raw_path.decode("utf-8")
            except UnicodeDecodeError:
                raise Block("caminho Git não UTF-8")
            safe_path(path)
            bits = meta.decode("ascii").split()
            if ref is None:
                mode, oid, stage = bits
                require(stage == "0", "índice com conflito")
            else:
                mode, kind, oid = bits
                require(kind == "blob", "submódulo ou objeto não regular: " + path)
            require(mode in {"100644", "100755"}, "link simbólico ou modo não regular: " + path)
            require(path not in entries, "caminho repetido")
            entries[path] = (mode, self.git("cat-file", "blob", oid).stdout)
        return entries

    def annotated_tags(self):
        raw = self.git("for-each-ref", "--format=%(refname)%00%(objectname)%00%(objecttype)",
                       "refs/tags").stdout
        tags = []
        for line in raw.splitlines():
            if not line:
                continue
            fields = line.split(b"\0")
            require(len(fields) == 3, "referência de etiqueta inválida")
            ref, oid, kind = fields
            require(ref.startswith(b"refs/tags/") and bool(ref[len(b"refs/tags/"):]),
                    "referência de etiqueta inválida")
            try:
                ref_text, oid_text = ref.decode("utf-8"), oid.decode("ascii")
            except UnicodeError:
                raise Block("referência de etiqueta não UTF-8")
            if kind == b"tag":
                tags.append((ref_text, self.git("cat-file", "tag", oid_text).stdout))
            else:
                require(kind == b"commit", "etiqueta leve fora de registro")
        return tags


def safe_path(path):
    require(path and not path.startswith("/") and "\\" not in path,
            "caminho absoluto ou separador inválido")
    require(all(p not in {"", ".", "..", ".git"} for p in path.split("/")),
            "caminho inseguro")
    require(not any(ord(c) < 32 or ord(c) == 127 for c in path), "controle em caminho")


def content(tree, path):
    require(path in tree, "arquivo obrigatório ausente: " + path)
    return tree[path][1]


def active(tree):
    value = content(tree, ".hbn/active-version")
    require(value in {(VERSION + "\n").encode(), VERSION.encode()},
            "ponteiro ativo diferente da v4; nova exúvia exige novo contrato")
    return VERSION


def protected(path):
    return path in {".hbn/active-version", "AGENTS.md", "CODEOWNERS"} or path.startswith(
        (GUARDS, PREFIX + "02-regras/", PREFIX + "06-arvores/estavel/", ".github/",
         ".hbn/operators/", PREFIX + ".hbn/operators/", PREFIX + "site/templates/")) or path == PREFIX + "site/config.toml"


def scope(path):
    return path.startswith(PREFIX) or path in ROOT_FILES or path.startswith(
        (".github/workflows/", ".github/ISSUE_TEMPLATE/", ".hbn/operators/"))


def delta(old, new):
    result = []
    for path in sorted(old.keys() | new.keys()):
        if old.get(path) == new.get(path):
            continue
        status = "D" if path not in new else "A" if path not in old else "M"
        mode, data = old[path] if status == "D" else new[path]
        result.append({"path": path, "status": status, "mode": mode, "sha256": sha(data)})
    return result


def json_block(data):
    try:
        text = data.decode("utf-8")
        blocks = re.findall(r"^```json\r?\n(.*?)^```[ \t]*$", text, re.M | re.S)
        require(len(blocks) == 1, "autorização exige um único bloco JSON")
        def unique(pairs):
            result = {}
            for k, v in pairs:
                require(k not in result, "chave JSON repetida")
                result[k] = v
            return result
        return json.loads(blocks[0], object_pairs_hook=unique)
    except (ValueError, UnicodeError):
        raise Block("JSON de autorização inválido")


def public_key(trusted):
    pub = content(trusted, PUB).strip()
    fields = pub.split()
    require(len(fields) == 2 and fields[0] == b"ssh-ed25519", "chave pública com tipo/comentário inválido")
    try:
        blob = base64.b64decode(fields[1], validate=True)
    except ValueError:
        raise Block("chave pública inválida")
    fingerprint = "SHA256:" + base64.b64encode(hashlib.sha256(blob).digest()).decode().rstrip("=")
    require(fingerprint == PIN, "chave fora da impressão digital fixada")
    signers = content(trusted, SIGNERS)
    require(signers == b"titular " + pub + b"\n", "allowed_signers deve conter somente principal titular e chave fixada")
    return pub, signers


def signature(data, sig, trusted):
    _, signers = public_key(trusted)
    # Temporários do sistema, fora de guards/ e do checkout candidato.
    with tempfile.TemporaryDirectory(prefix="hbn-verify-") as tmp:
        signers_path = Path(tmp) / "allowed_signers"
        sig_path = Path(tmp) / "autorizacao.sig"
        signers_path.write_bytes(signers)
        sig_path.write_bytes(sig)
        proc = run(["ssh-keygen", "-Y", "verify", "-f", str(signers_path),
                    "-I", "titular", "-n", "usehbn-exuvia", "-s", str(sig_path)],
                   data=data, check=False)
        require(proc.returncode == 0, "assinatura SSHSIG inválida para titular/usehbn-exuvia")


def public_identity(tree, trusted):
    raw = content(tree, IDENTITY)
    signature(raw, content(tree, IDENTITY + ".sig"), trusted)
    try:
        def unique(pairs):
            result = {}
            for key, value in pairs:
                require(key not in result, "chave repetida na identidade pública")
                result[key] = value
            return result
        obj = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    except (ValueError, UnicodeError):
        raise Block("identidade pública inválida")
    require(isinstance(obj, dict) and set(obj) == {"schema", "nome", "email"} and
            obj["schema"] == "usehbn-identidade-publica-v1", "identidade pública fora do esquema")
    name, email = obj["nome"], obj["email"]
    marker = "IDENTIDADE-PUBLICA-A-PREENCHER"
    require(isinstance(name, str) and isinstance(email, str) and
            name and email and marker not in name and marker not in email,
            "identidade pública ainda não preenchida")
    require(name == name.strip() and email == email.strip() and
            not any(ord(char) < 32 or ord(char) == 127 for char in name + email) and
            "<" not in name and ">" not in name and
            re.fullmatch(r"[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9](?:[A-Za-z0-9.-]*[A-Za-z0-9])?\.[A-Za-z]{2,}", email),
            "nome ou e-mail público inválido")
    return name, email


def manifest(tree):
    raw = content(tree, MANIFEST)
    try:
        text = raw.decode("utf-8")
    except UnicodeError:
        raise Block("manifesto não UTF-8")
    listed = {}
    for line in text.splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        require(match is not None, "linha inválida no manifesto")
        digest, path = match.groups()
        safe_path(path)
        require(path not in listed, "caminho duplicado no manifesto")
        require(path in tree and path not in EXCLUDED, "caminho extra/ausente no manifesto: " + path)
        require(sha(tree[path][1]) == digest, "sha256 divergente: " + path)
        listed[path] = digest
    require(set(listed) == set(tree) - EXCLUDED, "manifesto incompleto: faltam arquivos ou sobram entradas")
    require(list(listed) == sorted(listed), "manifesto fora da ordem de caminhos")
    return sha(raw)


def fingerprint_window(window):
    return sha(("usehbn-priv-v1:" + window).encode("ascii"))


def privacy_parts(value):
    normalized = unicodedata.normalize("NFKD", value)
    normalized = "".join(char for char in normalized if not unicodedata.combining(char)).lower()
    return normalized, re.findall(r"[a-z0-9]+", normalized)


def whole_term_prints(value):
    _, parts = privacy_parts(value)
    require(1 <= len(parts) <= 3, "termo local precisa ter de um a três pedaços ASCII")
    return {fingerprint_window(candidate) for candidate in ("".join(parts), "-".join(parts))}


def contained_in_spans(start, end, spans):
    return any(left <= start and end <= right for left, right in spans)


def normalized_identifying_prints(normalized, ignored_spans=()):
    tokens = list(re.finditer(r"[a-z0-9]+", normalized))
    result = set()
    for start in range(len(tokens)):
        for width in range(1, min(3, len(tokens) - start) + 1):
            selected = tokens[start:start + width]
            if contained_in_spans(selected[0].start(), selected[-1].end(), ignored_spans):
                continue
            window = [token.group() for token in selected]
            for candidate in ("".join(window), "-".join(window)):
                result.add(fingerprint_window(candidate))
    return result


def identifying_prints(value):
    normalized, _ = privacy_parts(value)
    return normalized_identifying_prints(normalized)


def configured_local_terms(repo_root, name):
    configured = os.environ.get(name)
    if configured is None:
        return []
    require(bool(configured), name + " definido sem arquivo")
    submitted = Path(os.path.abspath(configured))
    location = submitted.resolve()
    require(all(path != repo_root and repo_root not in path.parents for path in (submitted, location)),
            name + " deve ficar fora do repositório")
    require(location.is_file(), name + " ausente ou não regular")
    try:
        terms = location.read_text(encoding="utf-8").splitlines()
    except UnicodeError:
        raise Block(name + " não UTF-8")
    require(terms and all(term.strip() and term == term.strip() for term in terms),
            name + " vazio ou com linha inválida")
    require(all(privacy_parts(term)[1] for term in terms),
            name + " contém termo sem pedaço ASCII")
    return terms


def local_privacy_terms(repo_root):
    return (configured_local_terms(repo_root, "HBN_PRIVACIDADE_LOCAL") +
            configured_local_terms(repo_root, "HBN_PRIVACIDADE_SO_LOCAL"))


def published_prints(tree):
    try:
        prints = content(tree, PRINTS).decode("ascii").splitlines()
    except UnicodeError:
        raise Block("lista de impressões não ASCII")
    require(prints and all(re.fullmatch(r"[0-9a-f]{64}", line) for line in prints),
            "lista de impressões ausente, vazia ou inválida")
    return set(prints)


def privacy_coverage(root):
    root = Path(root).resolve()
    terms = configured_local_terms(root, "HBN_PRIVACIDADE_LOCAL")
    require(terms, "HBN_PRIVACIDADE_LOCAL obrigatório para cobertura")
    local_only = configured_local_terms(root, "HBN_PRIVACIDADE_SO_LOCAL")
    short = [term for term in terms if len(privacy_parts(term)[1]) <= 3]
    long_count = len(terms) - len(short) + sum(len(privacy_parts(term)[1]) > 3 for term in local_only)
    if long_count:
        print(f"aviso: {long_count} termo(s) com mais de três pedaços ficam só na busca local", file=sys.stderr)
    path = root / PRINTS
    require(path.is_file() and not path.is_symlink(), "lista de impressões ausente")
    known = published_prints({PRINTS: ("100644", path.read_bytes())})
    require(all(whole_term_prints(term) <= known for term in short),
            "cobertura local incompleta: falta impressão de termo")


def local_term_found(term, normalized, joined):
    term_normalized, term_parts = privacy_parts(term)
    return term_normalized in normalized or "".join(term_parts) in joined


def occurrence_outside_spans(needle, haystack, ignored_spans, positions=None):
    """Examina todas as ocorrências, inclusive sobrepostas e após uma isenta."""
    require(bool(needle), "termo local sem conteúdo normalizado")
    start = haystack.find(needle)
    while start >= 0:
        end = start + len(needle)
        left = start if positions is None else positions[start]
        right = end if positions is None else positions[end - 1] + 1
        if not contained_in_spans(left, right, ignored_spans):
            return True
        start = haystack.find(needle, start + 1)
    return False


def local_term_found_outside(term, normalized, joined, positions, ignored_spans):
    term_normalized, term_parts = privacy_parts(term)
    return (occurrence_outside_spans(term_normalized, normalized, ignored_spans) or
            occurrence_outside_spans("".join(term_parts), joined, ignored_spans, positions))


def privacy_patterns():
    # O mesmo conjunto é usado em arquivos, mensagens e metadados Git.
    return [
        ("caminho pessoal", re.compile(r"/" + r"Users/|/home/[A-Za-z0-9_.-]+/|[A-Za-z]:\\(?:Users|Documents and Settings)\\", re.I)),
        ("e-mail", EMAIL_PATTERN),
        ("chave privada", re.compile(r"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----")),
        ("token", re.compile(r"(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-(?:proj-)?[A-Za-z0-9_-]{20,}|xox[baprs]-[A-Za-z0-9-]{16,}|AKIA[A-Z0-9]{16})")),
        ("credencial atribuída", re.compile(r"(?i)\b(?:api[_-]?key|access[_-]?token|secret|password|senha)\s*[:=]\s*[\"']?[A-Za-z0-9_+/=-]{12,}")),
        ("identificador de sessão", re.compile(r"(?i)\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\b(?:session|sess[aã]o)[_-]?(?:id|uuid|number|n[uú]mero)\s*[:=]\s*[^\s,;]+")),
        ("conta ou máquina", re.compile(r"(?i)\b(?:account|conta|username|nome[_ -]de[_ -]usu[aá]rio|vm[_ -]?name|nome[_ -]da[_ -]m[aá]quina|hostname)\s*[:=]\s*[\"']?[A-Za-z0-9][A-Za-z0-9_.@-]{2,}")),
        ("chave pública fora do lugar", re.compile(r"\bssh-(?:ed25519|rsa)\s+[A-Za-z0-9+/=]{30,}")),
        ("conta publicada fora do lugar", re.compile(re.escape(OWNER))),
    ]


HISTORICAL_COMMIT = "92fb335b19ec707f718d6ec67728eb7def8ce954"
HISTORICAL_MESSAGE_SHA256 = "d24523648bef620c892d721bd24043cf4b9277583a53912d8d2b488303e1667c"
HISTORICAL_EMAIL_SHA256 = "cd29c5ac348a026a3ec5286890908fffb5bf6ab77f20672171be323a70c95026"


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



def public_email_policy(rules):
    """Valida exceções por caminho e digest, inclusive para arquivos ausentes."""
    require(isinstance(rules, list), "lista de exceções deve ser lista")
    selected = {}
    for rule in rules:
        require(isinstance(rule, dict), "exceção deve ser objeto")
        if rule.get("kind") != "public-email":
            continue
        require(set(rule) == {"kind", "path", "email_sha256"},
                "exceção de e-mail público malformada")
        path, digest = rule["path"], rule["email_sha256"]
        require(isinstance(path, str) and path in PUBLIC_EMAIL_PATHS,
                "caminho de e-mail público fora da lista exata")
        require(isinstance(digest, str) and re.fullmatch(r"[0-9a-f]{64}", digest) is not None,
                "digest de e-mail público inválido")
        require(path not in selected, "exceção de e-mail público repetida")
        selected[path] = digest
    return selected


def public_email_boundary(char):
    """Átomos e caracteres Unicode identificáveis não delimitam um endereço."""
    category = unicodedata.category(char)
    return (char in ".!#$%&'*+/=?^_`{|}~@-" or
            category[0] in {"L", "N", "M"} or category in {"Cf", "Cn", "Co"} or
            re.search(r"[A-Za-z0-9]", unicodedata.normalize("NFKD", char)) is not None)


def public_email_spans(path, text, rules):
    """Intervalos raw exatos autorizados pelas regras da base confiável."""
    digest = public_email_policy(rules).get(path)
    if digest is None:
        return []
    spans = []
    for match in EMAIL_PATTERN.finditer(text):
        if (sha(match.group().encode("utf-8")) != digest or
                (match.start() and public_email_boundary(text[match.start() - 1])) or
                (match.end() < len(text) and public_email_boundary(text[match.end()]))):
            continue
        spans.append((match.start(), match.end()))
    return spans


def mask_public_email(path, text, rules):
    """Retorna (texto mascarado para regex, ocorrências); exige regras confiáveis.

    Impressões e termos locais devem examinar o texto original, passando os
    intervalos de public_email_spans a privacy_scan, nunca o texto mascarado.
    """
    spans = public_email_spans(path, text, rules)
    result, start = [], 0
    for left, right in spans:
        result.extend((text[start:left], " " * (right - left)))
        start = right
    result.append(text[start:])
    return "".join(result), len(spans)


def normalized_public_email_spans(text, spans):
    result, previous = [], 0
    for left, right in spans:
        require(type(left) is int and type(right) is int and
                previous <= left < right <= len(text) and
                EMAIL_PATTERN.fullmatch(text[left:right]) is not None,
                "intervalo de e-mail público inválido")
        normalized_left = len(privacy_parts(text[:left])[0])
        # O regex de e-mail aceita somente ASCII: NFKD e lower preservam tamanho.
        result.append((normalized_left, normalized_left + right - left))
        previous = right
    return result


def privacy_context(trusted, repo_root, extra_print_trees=()):
    try:
        def unique(pairs):
            obj = {}
            for key, value in pairs:
                require(key not in obj, "chave repetida na lista de exceções")
                obj[key] = value
            return obj
        rules = json.loads(content(trusted, POLICY), object_pairs_hook=unique)
    except (ValueError, UnicodeError):
        raise Block("lista fixa de exceções inválida")
    require(isinstance(rules, list), "lista de exceções deve ser lista")
    historical_policy_rule(rules)
    public_email_policy(rules)
    by_path = {}
    for rule in rules:
        if rule.get("kind") == "git-message-public-email":
            continue
        require(isinstance(rule, dict) and rule.get("kind") in {"sha256", "owner", "public-key", "public-email"}, "tipo de exceção inválido")
        safe_path(rule.get("path", ""))
        by_path.setdefault(rule["path"], []).append(rule)
    known_prints = published_prints(trusted)
    for tree in extra_print_trees:
        known_prints.update(published_prints(tree))
    local_terms = local_privacy_terms(repo_root)
    pub, _ = public_key(trusted)
    return by_path, known_prints, local_terms, pub, privacy_patterns()


def privacy_scan(label, text, patterns, known_prints, local_terms, *, generic_text=None,
                 public_email_spans=()):
    generic_text = text if generic_text is None else generic_text
    for reason, pattern in patterns:
        require(not pattern.search(label) and not pattern.search(generic_text),
                "privacidade: " + reason + " em " + label)
    label_norm, label_parts = privacy_parts(label)
    text_norm, text_parts = privacy_parts(text)
    ignored = normalized_public_email_spans(text, public_email_spans)
    require(not (normalized_identifying_prints(label_norm) |
                 normalized_identifying_prints(text_norm, ignored)) & known_prints,
            "privacidade: identificador privado em " + label)
    label_joined, text_joined = "".join(label_parts), "".join(text_parts)
    positions = [index for index, char in enumerate(text_norm)
                 if "a" <= char <= "z" or "0" <= char <= "9"] if ignored else []
    require(not any(local_term_found(term, label_norm, label_joined) or
                    (local_term_found_outside(term, text_norm, text_joined, positions, ignored)
                     if ignored else local_term_found(term, text_norm, text_joined))
                    for term in local_terms),
            "privacidade: identificador local em " + label)


def privacy(tree, trusted, repo_root, previous=()):
    by_path, known_prints, local_terms, pub, patterns = privacy_context(
        trusted, repo_root, (tree, *previous))
    # A própria declaração assinada contém os dois valores públicos. Só esses
    # dois valores, nesse arquivo exato, são retirados da busca do conteúdo.
    name, email = public_identity(tree, trusted)
    for path, (_, raw) in tree.items():
        try:
            text = raw.decode("utf-8")
        except UnicodeError:
            text = raw.decode("latin1")  # também examina strings em artefatos binários
        private_text = text
        generic_text = text
        if path == IDENTITY:
            private_text = private_text.replace(name, "IDENTIDADE_PUBLICA").replace(email, "IDENTIDADE_PUBLICA")
            generic_text = private_text
        spans = public_email_spans(path, private_text, by_path.get(path, []))
        generic_text, _ = mask_public_email(path, generic_text, by_path.get(path, []))
        for rule in by_path.get(path, []):
            if rule["kind"] == "sha256":
                require(set(rule) == {"kind", "path", "sha256"}, "exceção sha256 malformada")
                if sha(raw) == rule["sha256"]:
                    generic_text = ""
            elif rule["kind"] == "owner":
                require(set(rule) == {"kind", "path", "value"} and rule["value"] == OWNER,
                        "exceção de conta fora do valor fixado")
                generic_text = generic_text.replace(OWNER, "DONO_PUBLICO")
            elif rule["kind"] == "public-email":
                # Regex usa máscara; impressões e termos usam o original e spans.
                continue
            else:
                require(set(rule) == {"kind", "path"}, "exceção de chave malformada")
                expected = (b"titular " if path == SIGNERS else b"") + pub + b"\n"
                require(raw == expected, "arquivo de chave pública não é a cópia exata sem comentário: " + path)
                generic_text = ""
        privacy_scan(path, private_text, patterns, known_prints, local_terms,
                     generic_text=generic_text, public_email_spans=spans)


def git_object_fields(raw, kind):
    require(b"\0" not in raw, "byte nulo nos metadados Git")
    try:
        text = raw.decode("utf-8")
    except UnicodeError:
        raise Block("metadados Git não UTF-8: " + kind)
    headers, separator, message = text.partition("\n\n")
    require(separator and message.strip(), "mensagem ausente em " + kind)
    fields = []
    for line in headers.split("\n"):
        if line.startswith(" "):
            require(bool(fields), "continuação de cabeçalho sem campo em " + kind)
            key, value = fields[-1]
            fields[-1] = (key, value + "\n" + line)
            continue
        key, space, value = line.partition(" ")
        require(space and re.fullmatch(r"[a-z][a-z0-9-]*", key) is not None,
                "cabeçalho Git inválido em " + kind)
        fields.append((key, value))
    return fields, message


def git_identity(value, expected, label):
    match = re.fullmatch(r"(.*) <([^<>]*)> (-?[0-9]+) ([+-][0-9]{4})", value)
    require(match is not None, "identidade Git malformada em " + label)
    require(match.group(1) == expected[0] and match.group(2) == expected[1],
            "identidade Git fora da lista pública assinada em " + label)


def git_metadata(repo, oid, kind, trusted, repo_root, *, raw=None, extra_print_trees=()):
    expected = public_identity(trusted, trusted)
    _, known_prints, local_terms, _, patterns = privacy_context(
        trusted, repo_root, extra_print_trees)
    if raw is None:
        raw = repo.git("cat-file", kind, oid).stdout
    fields, message = git_object_fields(raw, kind)
    identity_key = "tagger" if kind == "tag" else "author"
    needed = {identity_key} if kind == "tag" else {"author", "committer"}
    require(all(sum(key == field for key, _ in fields) == 1 for field in needed),
            "autor ou responsável ausente/repetido em " + kind)
    if kind == "tag":
        require(sum(key == "type" for key, _ in fields) == 1 and
                next(value for key, value in fields if key == "type") == "commit",
                "etiqueta anotada deve apontar para registro")
    for key, value in fields:
        label = kind + " " + oid + " " + key
        if key in needed:
            git_identity(value, expected, label)
        else:
            privacy_scan(label, value, patterns, known_prints, local_terms)
    rule = historical_policy_rule(json.loads(content(trusted, POLICY)))
    generic = historical_message_generic(kind, oid, message, rule)
    privacy_scan(kind + " " + oid + " mensagem", message, patterns, known_prints, local_terms,
                 generic_text=generic)


def git_tags(repo, trusted, extra_print_trees=()):
    targets = []
    for ref, raw in repo.annotated_tags():
        target = repo.resolve(repo.git("rev-parse", "--verify", ref + "^{commit}").stdout.decode().strip())
        parents = repo.git("rev-list", "--parents", "-n", "1", target).stdout.decode().split()[1:]
        print_trees = (*extra_print_trees, repo.tree(target),
                       *(repo.tree(parent) for parent in parents))
        _, known_prints, local_terms, _, patterns = privacy_context(
            trusted, repo.path, print_trees)
        privacy_scan(ref, "", patterns, known_prints, local_terms)
        git_metadata(repo, ref, "tag", trusted, repo.path, raw=raw,
                     extra_print_trees=print_trees)
        targets.append(target)
    return targets


def planned_git_identity(repo, trusted):
    expected = public_identity(trusted, trusted)
    for key, wanted in (("user.name", expected[0]), ("user.email", expected[1])):
        actual = repo.git("config", "--local", "--get", key, check=False)
        require(actual.returncode == 0 and actual.stdout.decode("utf-8").rstrip("\n") == wanted,
                "configure " + key + " local com a identidade pública assinada antes do registro")


def push_roots(repo):
    raw = b"" if sys.stdin.isatty() else sys.stdin.buffer.read()
    head = repo.resolve("HEAD")
    if not raw:
        return [head]
    roots = []
    try:
        lines = raw.decode("ascii").splitlines()
    except UnicodeError:
        raise Block("refs do pre-push não ASCII")
    for line in lines:
        parts = line.split()
        require(len(parts) == 4, "linha do pre-push inválida")
        local_ref, local_oid, remote_ref, remote_oid = parts
        require(local_ref == "HEAD" or local_ref.startswith(("refs/heads/", "refs/tags/")) or
                re.fullmatch(r"[0-9a-fA-F]{40,64}", local_ref) is not None,
                "ref local do pre-push inválida")
        require(remote_ref.startswith(("refs/heads/", "refs/tags/")) and
                re.fullmatch(r"[0-9a-fA-F]{40,64}", local_oid) is not None and
                re.fullmatch(r"[0-9a-fA-F]{40,64}", remote_oid) is not None,
                "ref ou objeto do pre-push inválido; exclusão recusada")
        require(remote_ref.startswith("refs/tags/") == local_ref.startswith("refs/tags/"),
                "envio de etiqueta exige ref local de etiqueta")
        target = repo.resolve(local_oid)
        require(target == head, "pre-push exige ref enviada na ponta HEAD; selecione o ramo antes do envio")
        roots.append(target)
    require(roots, "pre-push sem ref local")
    return roots


def initial(tree, trusted, repo_root):
    active(tree)
    require(all(scope(p) for p in tree), "arquivo fora da raiz mínima/versão quente")
    digest = manifest(tree)
    authorization = content(tree, EXUVIA)
    require(re.search(rb"__[A-Z_]*TRANSPORTE__", authorization) is None,
            "autorização fundadora ainda contém campo de transporte")
    obj = json_block(authorization)
    require(obj == {"schema": "usehbn-exuvia-v1", "frase_titular": LITERAL,
                    "manifesto_sha256": digest}, "exúvia sem frase literal ou hash exato do manifesto")
    signature(authorization, content(tree, EXUVIA + ".sig"), trusted)
    privacy(tree, trusted, repo_root)


def changed(repo, old, new, parent, trusted):
    active(new)
    changes = delta(old, new)
    require(all(scope(x["path"]) for x in changes), "escrita fora da raiz mínima/versão quente")
    protected_changes = [x for x in changes if protected(x["path"])]
    for change in changes:
        path = change["path"]
        if path.startswith(AUTH_DIR) and path in old:
            raise Block("autorização anterior é imutável: " + path)
        require(path not in {EXUVIA, EXUVIA + ".sig"}, "autorização fundadora é imutável")
    auths = [x["path"] for x in changes if x["path"].startswith(AUTH_DIR) and x["path"].endswith(".md")]
    if protected_changes:
        require(len(auths) == 1, "mudança protegida exige exatamente uma autorização nova")
        path = auths[0]
        require(re.fullmatch(re.escape(AUTH_DIR) + r"[0-9]{8}-[0-9]{6}-[a-z0-9][a-z0-9-]*\.md", path) is not None,
                "nome de autorização fora da convenção")
        history = repo.git("log", "-1", "--format=%H", parent, "--", path).stdout.strip()
        require(not history, "autorização reaproveitada de registro anterior")
        require(path not in old and path + ".sig" not in old, "autorização e assinatura devem ser novas")
        obj = json_block(content(new, path))
        expected = {"schema": "usehbn-autorizacao-v1", "base_commit": parent,
                    "changes": protected_changes}
        require(obj == expected, "autorização não cobre exatamente base, caminhos, ações, modos e sha256 protegidos")
        signature(content(new, path), content(new, path + ".sig"), trusted)
    else:
        require(not auths, "autorização nova sem mudança protegida")
    sigs = [x["path"] for x in changes if x["path"].startswith(AUTH_DIR) and x["path"].endswith(".sig")]
    require(sigs == [p + ".sig" for p in auths], "assinatura órfã ou ausente em autorizações")
    manifest(new)
    privacy(new, trusted, repo.path, (old,))


def read_trust(repo, args, head):
    if args.trusted_root:
        trusted_repo = Repo(args.trusted_root)
        trusted_head = trusted_repo.resolve("HEAD")
        if args.ci and os.environ.get("HBN_DIFF_BASE"):
            require(trusted_head == repo.resolve(os.environ["HBN_DIFF_BASE"]),
                    "checkout de confiança não corresponde ao HBN_DIFF_BASE")
        return trusted_repo.tree(trusted_head)
    require(not args.ci or not os.environ.get("HBN_DIFF_BASE"),
            "CI com base exige checkout confiável separado")
    return repo.tree(head) if head else repo.tree()


def privacy_worktree(root):
    root = Path(root).resolve()
    tree = {}
    for directory, dirs, files in os.walk(root, followlinks=False):
        if Path(directory) == root:
            dirs[:] = [d for d in dirs if d != ".git"]
        for name in dirs + files:
            path = Path(directory) / name
            require(not path.is_symlink(), "link simbólico na varredura de privacidade")
        for name in files:
            path = Path(directory) / name
            rel = path.relative_to(root).as_posix()
            safe_path(rel)
            tree[rel] = ("100644", path.read_bytes())
    active(tree)
    privacy(tree, tree, root)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=".")
    parser.add_argument("--trusted-root")
    parser.add_argument("--commit-msg")
    parser.add_argument("--ci", action="store_true")
    parser.add_argument("--pre-push", action="store_true")
    parser.add_argument("--privacy-only", action="store_true")
    parser.add_argument("--privacy-coverage", action="store_true")
    args = parser.parse_args()
    if args.privacy_coverage:
        require(not args.privacy_only and not args.ci and not args.pre_push and
                not args.commit_msg and not args.trusted_root,
                "modos incompatíveis")
        privacy_coverage(args.repo)
        return "cobertura local das impressões conferida"
    if args.privacy_only:
        require(not args.ci and not args.pre_push and not args.commit_msg, "modos incompatíveis")
        privacy_worktree(args.repo)
        return "privacidade conferida na árvore de trabalho; não equivale a autorização"
    repo = Repo(args.repo)
    head_probe = repo.git("rev-parse", "--verify", "HEAD^{commit}", check=False)
    head = head_probe.stdout.decode().strip() if head_probe.returncode == 0 else None
    trusted = read_trust(repo, args, head)
    public_key(trusted)
    if args.pre_push:
        require(not args.ci and not args.commit_msg and not args.trusted_root and head is not None,
                "modo pre-push incompatível ou sem primeiro registro")
        roots = push_roots(repo) + git_tags(repo, trusted, (repo.tree(head),))
        commits = repo.git("rev-list", "--topo-order", *roots).stdout.decode().splitlines()
        require(commits, "pre-push sem registros")
        for commit in commits:
            parents = repo.git("rev-list", "--parents", "-n", "1", commit).stdout.decode().split()[1:]
            git_metadata(repo, commit, "commit", trusted, repo.path,
                         extra_print_trees=(repo.tree(commit), *(repo.tree(parent) for parent in parents)))
        return f"pre-push: metadados de {len(commits)} registro(s) e etiquetas anotadas conferidos"
    if args.commit_msg:
        msg = Path(args.commit_msg)
        require(msg.is_file() and not msg.is_symlink(), "arquivo de mensagem ausente ou não regular")
        data = msg.read_bytes()
        require(data.strip() and b"\0" not in data, "mensagem vazia ou inválida")
        try:
            message = data.decode("utf-8")
        except UnicodeError:
            raise Block("mensagem do registro não UTF-8")
        _, known_prints, local_terms, _, patterns = privacy_context(
            trusted, repo.path, (repo.tree(),))
        privacy_scan("mensagem do próximo registro", message, patterns, known_prints, local_terms)
    if args.ci:
        require(head is not None, "CI sem registro candidato")
        base_arg = os.environ.get("HBN_DIFF_BASE", "")
        if not base_arg:
            count = repo.git("rev-list", "--count", head).stdout.strip()
            require(count == b"1", "sem HBN_DIFF_BASE só se aceita o primeiro registro")
            head_tree = repo.tree(head)
            initial(head_tree, trusted, repo.path)
            git_metadata(repo, head, "commit", trusted, repo.path,
                         extra_print_trees=(head_tree,))
            git_tags(repo, trusted, (head_tree,))
            return "primeiro registro: assinatura, manifesto, escopo e privacidade conferidos"
        base = repo.resolve(base_arg)
        require(repo.git("merge-base", "--is-ancestor", base, head, check=False).returncode == 0,
                "base confiável não é ancestral; atualize a proposta")
        commits = repo.git("rev-list", "--reverse", "--topo-order", base + ".." + head).stdout.decode().splitlines()
        checked = {base}
        for commit in commits:
            require(repo.git("merge-base", "--is-ancestor", base, commit, check=False).returncode == 0,
                    "registro lateral não descende da base confiável; atualize a proposta")
            parents = repo.git("rev-list", "--parents", "-n", "1", commit).stdout.decode().split()[1:]
            require(parents, "raiz adicional na proposta")
            new = repo.tree(commit)
            parent_trees = tuple(repo.tree(parent) for parent in parents)
            git_metadata(repo, commit, "commit", trusted, repo.path,
                         extra_print_trees=(new, *parent_trees))
            if len(parents) > 1:
                require(any(parent in checked and new == old for parent, old in zip(parents, parent_trees)),
                        "merge introduz árvore nova: reapresente mudanças em registro com autorização própria")
                manifest(new)
                privacy(new, trusted, repo.path, parent_trees)
            else:
                changed(repo, parent_trees[0], new, parents[0], trusted)
            checked.add(commit)
        if not commits:
            head_tree = repo.tree(head)
            git_metadata(repo, head, "commit", trusted, repo.path,
                         extra_print_trees=(head_tree,))
            manifest(head_tree)
            privacy(head_tree, trusted, repo.path)
        git_tags(repo, trusted, (repo.tree(head),))
        return f"CI: {len(commits)} registro(s) conferido(s) com código e chave da base"
    current = repo.tree()
    planned_git_identity(repo, trusted)
    if head:
        git_metadata(repo, head, "commit", trusted, repo.path,
                     extra_print_trees=(repo.tree(head),))
    git_tags(repo, trusted, (current,))
    if head:
        changed(repo, repo.tree(head), current, head, trusted)
    else:
        initial(current, trusted, repo.path)
    return "índice: escopo, autorização, manifesto e privacidade conferidos"


if __name__ == "__main__":
    header = f"HOT_VERSION: {VERSION} | BOOT: {VERSION}/BOOT.md | CONFIRMACAO_DISCO: SIM"
    try:
        result = main()
        print(header + " | OK: " + result)
    except (Block, OSError) as exc:
        print(header + " | BLOQUEADO: " + str(exc), file=sys.stderr)
        sys.exit(1)
