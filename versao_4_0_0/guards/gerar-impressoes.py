#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Gera somente impressões de termos inteiros lidos da entrada padrão."""
import sys

from verify import Block, whole_term_prints


def main():
    if len(sys.argv) != 1:
        raise Block("use redirecionamento da entrada padrão, sem argumentos")
    terms = sys.stdin.read().splitlines()
    if not terms or any(not term.strip() or term != term.strip() for term in terms):
        raise Block("entrada padrão vazia ou com linha inválida")
    prints = set()
    for term in terms:
        prints.update(whole_term_prints(term))
    sys.stdout.write("".join(value + "\n" for value in sorted(prints)))


if __name__ == "__main__":
    try:
        main()
    except (Block, UnicodeError) as exc:
        print("geração bloqueada: " + str(exc), file=sys.stderr)
        sys.exit(1)
