import subprocess
import unittest
from pathlib import Path


MOTOR = Path(__file__).resolve().parents[1] / "build" / "motor_wordle.exe"


class TestMotorWordle(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not MOTOR.is_file():
            raise RuntimeError("Ruleaza .\\compileaza.cmd inaintea testelor.")

    def ruleaza(self, *argumente):
        return subprocess.run(
            [str(MOTOR), *argumente],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=5,
        )

    def test_culori_si_litere_repetate(self):
        cazuri = [
            ("CARTE", "CARTE", "VVVVV"),
            ("CARTE", "ZILOS", "_____"),
            ("CARTE", "PARTE", "_VVVV"),
            ("CARTE", "TAREA", "GVVG_"),
            ("CARTE", "AAAAA", "_V___"),
            ("RARIT", "TARAR", "GVV_G"),
            ("CAPAC", "AACCA", "GVGG_"),
            ("BANAL", "AAAAA", "_V_V_"),
        ]
        for secret, incercare, asteptat in cazuri:
            with self.subTest(secret=secret, incercare=incercare):
                rezultat = self.ruleaza(secret, incercare)
                self.assertEqual(rezultat.returncode, 0, rezultat.stderr)
                self.assertEqual(rezultat.stdout.strip(), asteptat)

    def test_format_invalid(self):
        cazuri = [
            ("CARTE", "CAR"),
            ("CARTE", "COPACI"),
            ("CARTE", "12345"),
            ("CARTE", "carte"),
            ("CARTE", "AB CD"),
            ("SCURT!", "CARTE"),
            ("", "CARTE"),
        ]
        for secret, incercare in cazuri:
            with self.subTest(secret=secret, incercare=incercare):
                rezultat = self.ruleaza(secret, incercare)
                self.assertEqual(rezultat.returncode, 2)
                self.assertEqual(rezultat.stdout, "")
                self.assertIn("cinci litere mari A-Z", rezultat.stderr)

    def test_argumente_lipsa(self):
        for argumente in [(), ("CARTE",), ("CARTE", "PARTE", "EXTRA")]:
            with self.subTest(argumente=argumente):
                rezultat = self.ruleaza(*argumente)
                self.assertEqual(rezultat.returncode, 1)
                self.assertIn("Utilizare", rezultat.stderr)


if __name__ == "__main__":
    unittest.main()
