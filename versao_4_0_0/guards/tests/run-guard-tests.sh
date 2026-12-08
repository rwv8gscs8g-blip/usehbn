#!/usr/bin/env bash
# SPDX-License-Identifier: AGPL-3.0-only
set -euo pipefail
TESTS_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
REPO_ROOT="$(cd -- "$TESTS_DIR/../../.." && pwd -P)"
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
python3 -B -u "$TESTS_DIR/test_public_email.py"
