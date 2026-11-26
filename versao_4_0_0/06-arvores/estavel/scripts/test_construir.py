#!/usr/bin/env python3
"""Casos de caminho no executável, sem iniciar uma montagem Cargo."""
from pathlib import Path
import unittest

from construir import contains_local_path


class CaminhosNoExecutavel(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path("/work/usehbn")
        self.home = Path("/private/conta-local")

    def test_padroes_genericos_do_nucleo_sao_aceitos(self) -> None:
        data = b"regras: /users/ /home/ C:\\Users\\ /users/~/"
        self.assertFalse(contains_local_path(data, self.root, self.home))

    def test_caminhos_com_nome_sao_recusados(self) -> None:
        for path in (
            b"/Users/Exemplo/projeto",
            b"C:\\Users\\Exemplo\\projeto",
            b"/home/Exemplo/projeto",
        ):
            with self.subTest(path=path):
                self.assertTrue(contains_local_path(path, self.root, self.home))

    def test_home_e_raiz_exatos_sao_recusados_sem_diferenciar_caixa(self) -> None:
        for path in (b"/WORK/USEHBN/src", b"/PRIVATE/CONTA-LOCAL/projeto"):
            with self.subTest(path=path):
                self.assertTrue(contains_local_path(path, self.root, self.home))


if __name__ == "__main__":
    unittest.main()
