import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from eletricidade_segura.core import analisar, demo, formatar, grafico_svg
from eletricidade_segura.server import criar_servidor


class TestNucleo(unittest.TestCase):
    def test_demo_chuveiro(self):
        a = demo()
        self.assertEqual(a["potencia_w"], 7040)
        self.assertEqual(a["carga_disjuntor_pct"], 80)
        self.assertEqual(a["bitola_referencia_mm2"], 6.0)
        self.assertEqual(a["disjuntor_referencia_a"], 40)
        self.assertEqual(a["risco"], "baixo")

    def test_sobrecarga_critica(self):
        a = analisar({"circuito": "tomadas", "tensao_v": 127, "corrente_a": 25,
                      "disjuntor_a": 20, "ambiente": "seco", "tem_dr": False})
        self.assertEqual(a["risco"], "crítico")
        self.assertTrue(any("fusível" in x for x in a["alertas"]))

    def test_umido_sem_dr(self):
        a = analisar({"circuito": "cozinha", "tensao_v": 127, "corrente_a": 10,
                      "disjuntor_a": 20, "ambiente": "umido", "tem_dr": False})
        self.assertEqual(a["risco"], "alto")
        self.assertTrue(any("DR" in x for x in a["alertas"]))

    def test_ressalva_sempre_presente(self):
        self.assertIn("eletricista habilitado", demo()["ressalva"])
        self.assertIn("NBR 5410", formatar(demo()))

    def test_validacoes(self):
        for pedido in (
            {"circuito": "x", "tensao_v": 220, "corrente_a": 10, "disjuntor_a": 20},
            {"circuito": "tomadas", "tensao_v": 999, "corrente_a": 10, "disjuntor_a": 20},
            {"circuito": "tomadas", "tensao_v": 220, "corrente_a": 0, "disjuntor_a": 20},
            {"circuito": "tomadas", "tensao_v": 220, "corrente_a": 10, "disjuntor_a": 20, "ambiente": "molhado"},
        ):
            with self.assertRaises(ValueError):
                analisar(pedido)

    def test_grafico_deterministico(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("#facc15", grafico_svg())
        self.assertIn("chuveiro", grafico_svg())


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(0)
        cls.porta = cls.servidor.server_address[1]
        cls.thread = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, caminho):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{caminho}") as r:
            return r.status, r.read().decode("utf-8")

    def test_health(self):
        _, corpo = self._get("/api/health")
        self.assertEqual(json.loads(corpo), {"ok": True, "agente": "ara182", "porta": 1820})

    def test_demo_endpoint(self):
        _, corpo = self._get("/api/demo")
        self.assertEqual(json.loads(corpo)["potencia_w"], 7040)

    def test_post_analisar(self):
        pedido = json.dumps({"circuito": "iluminacao", "tensao_v": 127,
                             "corrente_a": 5, "disjuntor_a": 10,
                             "ambiente": "seco", "tem_dr": False}).encode()
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/analisar", data=pedido,
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            corpo = json.loads(r.read())
        self.assertEqual(corpo["potencia_w"], 635)
        self.assertEqual(corpo["risco"], "baixo")

    def test_pagina_com_ressalva(self):
        _, html = self._get("/")
        self.assertIn("Eletricidade Segura", html)
        self.assertIn("Ressalva de segurança", html)
        self.assertIn("#facc15", html)


if __name__ == "__main__":
    unittest.main()
