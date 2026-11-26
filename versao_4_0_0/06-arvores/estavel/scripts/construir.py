#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Montagem local, sem rede, com lock e caminhos remapeados. Não publica."""
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

root = Path(__file__).resolve().parent.parent
commands = {
    "test": ["cargo", "test", "--offline", "--locked"],
    "clippy": ["cargo", "clippy", "--offline", "--locked", "--", "-D", "warnings"],
    "build": ["cargo", "build", "--offline", "--locked", "--release"],
}
def contains_local_path(data: bytes, workspace: Path, home: Path) -> bool:
    """Recusa caminhos pessoais completos, não o texto genérico dos guards."""
    normalized = data.lower().replace(b"\\", b"/")
    exact = (os.fsencode(workspace), os.fsencode(home))
    if any(path.lower().replace(b"\\", b"/") in normalized for path in exact):
        return True
    # Exige um componente de nome após Users/home. O próprio núcleo contém
    # as cadeias genéricas /users/ e /home/ como regras de entrada.
    return re.search(rb"/(?:users|home)/[a-z0-9_][a-z0-9._-]*/", normalized) is not None


def main() -> None:
    if len(sys.argv) != 2 or sys.argv[1] not in commands:
        raise SystemExit("Uso: python3 scripts/construir.py test|clippy|build")
    temporary = root / ".tmp"
    if temporary.exists() or temporary.is_symlink():
        raise SystemExit("Recusado: .tmp já existe; confira seu conteúdo antes de remover.")
    temporary.mkdir()
    try:
        environment = os.environ.copy()
        for name in ("TMPDIR", "TMP", "TEMP"):
            environment[name] = str(temporary)
        environment["CARGO_TARGET_DIR"] = str(root / "target")
        # Não preserva flags externas: o separador ASCII 31 conserva cada argumento.
        environment.pop("RUSTFLAGS", None)
        environment["CARGO_ENCODED_RUSTFLAGS"] = "\x1f".join(
            (
                f"--remap-path-prefix={Path.home()}=/source",
                f"--remap-path-prefix={root}=/usehbn",
            )
        )
        environment["USEHBN_RUSTC_VERSION"] = subprocess.check_output(
            ["rustc", "--version"], text=True, cwd=root
        ).strip()
        result = subprocess.call(commands[sys.argv[1]], cwd=root, env=environment)
        if result:
            raise SystemExit(result)

        if sys.argv[1] == "build":
            executable = root / "target" / "release" / (
                "usehbn.exe" if os.name == "nt" else "usehbn"
            )
            if not executable.is_file():
                raise SystemExit("Recusado: executável de release não encontrado.")
            data = executable.read_bytes()
            if contains_local_path(data, root, Path.home()):
                raise SystemExit("Recusado: executável contém caminho local.")
            print(f"SHA-256 usehbn: {hashlib.sha256(data).hexdigest()}")
    finally:
        shutil.rmtree(temporary)


if __name__ == "__main__":
    main()
