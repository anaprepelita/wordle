import http.client
import json
import sys
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import server as aplicatie
from motor_cpp import evalueaza


class CereriFaraLog(aplicatie.CereriWordle):
    def log_message(self, *argumente):
        pass


class TestIntegrare(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.secret_initial = aplicatie.SECRET
        aplicatie.SECRET = "APPLE"
        cls.http = aplicatie.ThreadingHTTPServer(("127.0.0.1", 0), CereriFaraLog)
        cls.fir = threading.Thread(target=cls.http.serve_forever, daemon=True)
        cls.fir.start()

    @classmethod
    def tearDownClass(cls):
        cls.http.shutdown()
        cls.http.server_close()
        cls.fir.join(timeout=5)
        aplicatie.SECRET = cls.secret_initial

    def trimite(self, cuvant, path="/incercare"):
        conexiune = http.client.HTTPConnection(
            "127.0.0.1", self.http.server_port, timeout=5
        )
        try:
            conexiune.request(
                "POST",
                path,
                body="cuvant=" + cuvant,
                headers={"Content-Type": "application/x-www-form-urlencoded"},
            )
            raspuns = conexiune.getresponse()
            return raspuns.status, json.loads(raspuns.read())
        finally:
            conexiune.close()

    def test_motor_real_si_litere_repetate(self):
        self.assertEqual(evalueaza("APPLE", "ALLEY"), "VG_G_")
        self.assertEqual(evalueaza("APPLE", "EERIE"), "____V")

    def test_http_cu_motor_cpp_real(self):
        cazuri = [("APPLE", "VVVVV"), ("apple", "VVVVV"), ("ALLEY", "VG_G_")]
        for cuvant, rezultat in cazuri:
            with self.subTest(cuvant=cuvant):
                cod, date = self.trimite(cuvant)
                self.assertEqual(cod, 200)
                self.assertTrue(date["valid"])
                self.assertEqual(date["rezultat"], rezultat)
                self.assertEqual(date["castigat"], rezultat == "VVVVV")
                self.assertNotIn("secret", date)

    def test_invalid_nu_apeleaza_motorul(self):
        with patch("server.evalueaza") as motor:
            for cuvant in ["ZZZZZ", "AB", "12345"]:
                with self.subTest(cuvant=cuvant):
                    cod, date = self.trimite(cuvant)
                    self.assertEqual(cod, 400)
                    self.assertFalse(date["valid"])
                    self.assertNotIn("rezultat", date)
            motor.assert_not_called()

    def test_eroarea_motorului_devine_json(self):
        with patch("server.evalueaza", side_effect=OSError("motor indisponibil")):
            cod, date = self.trimite("APPLE")
        self.assertEqual(cod, 500)
        self.assertFalse(date["valid"])
        self.assertNotIn("rezultat", date)


if __name__ == "__main__":
    unittest.main()
