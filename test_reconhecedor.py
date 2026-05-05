import unittest

from reconhecedor import analisar_entrada


class TestReconhecedor(unittest.TestCase):
    def test_exemplos_do_pdf(self):
        entrada = """
ababcdede +dedede ccc

ababde   bca     ccdddeee
de
     / abababc**   dedec

ababababde
                                                        cabab

               834aad      xxxycde
"""

        self.assertEqual(
            analisar_entrada(entrada),
            [
                "sentença válida:   ababcdede",
                "operador aritmético:   +",
                "sentença válida:   dedede",
                "sentença válida:   ccc",
                "sentença válida:   ababde",
                "ERRO: sentença inválida:   bca",
                "ERRO: sentença inválida:   ccdddeee",
                "sentença válida:   de",
                "operador aritmético:   /",
                "ERRO: sentença inválida:   abababc",
                "operador aritmético:   *",
                "operador aritmético:   *",
                "ERRO: sentença inválida:   dedec",
                "sentença válida:   ababababde",
                "ERRO: sentença inválida:   cabab",
                "ERRO: símbolo(s) inválido(s): 834aad",
                "ERRO: símbolo(s) inválido(s): xxxycde",
            ],
        )

    def test_entrada_vazia(self):
        self.assertEqual(analisar_entrada(" \n\t "), [])

    def test_operadores_sem_espaco(self):
        self.assertEqual(
            analisar_entrada("ccc+de/ababde"),
            [
                "sentença válida:   ccc",
                "operador aritmético:   +",
                "sentença válida:   de",
                "operador aritmético:   /",
                "sentença válida:   ababde",
            ],
        )

    def test_sentencas_invalidas_de_fronteira(self):
        self.assertEqual(
            analisar_entrada("ab abab abc d ded"),
            [
                "ERRO: sentença inválida:   ab",
                "ERRO: sentença inválida:   abab",
                "ERRO: sentença inválida:   abc",
                "ERRO: sentença inválida:   d",
                "ERRO: sentença inválida:   ded",
            ],
        )


if __name__ == "__main__":
    unittest.main()
