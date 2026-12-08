"""Teste local da logica, sem usar o tenant SaaS.
Executar: python -m unittest discover -s tests -v
"""
import unittest
from tools.consultar_status import consultar_status_solicitacao


class TesteConsulta(unittest.TestCase):
    def test_existente(self):
        resultado = consultar_status_solicitacao(" nuc-1001 ")
        self.assertTrue(resultado["encontrado"])
        self.assertEqual(resultado["status"], "Em analise")

    def test_inexistente(self):
        resultado = consultar_status_solicitacao("NUC-9999")
        self.assertFalse(resultado["encontrado"])


if __name__ == "__main__":
    unittest.main()
