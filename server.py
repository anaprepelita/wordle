import json
import random
import subprocess
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import parse_qs

from motor_cpp import evalueaza

FISIER_CUVINTE = Path(__file__).with_name("cuvinte_en.txt")
CUVINTE_ENGLEZESTI = set(
    FISIER_CUVINTE.read_text(encoding="utf-8").split()
)
# Secretul rămâne pe server și este ales o singură dată la pornire.
SECRET = random.choice(sorted(CUVINTE_ENGLEZESTI))


class CereriWordle(SimpleHTTPRequestHandler):
    def trimite_json(self, cod, valid, mesaj, **date):
        continut = json.dumps(
            {"valid": valid, "mesaj": mesaj, **date},
            ensure_ascii=False,
        ).encode("utf-8")
        self.send_response(cod)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(continut)))
        self.end_headers()
        self.wfile.write(continut)

    def do_POST(self):
        if self.path != "/incercare":
            self.trimite_json(404, False, "Adresă necunoscută.")
            return
        try:
            lungime = int(self.headers.get("Content-Length", "0"))
            if not 0 < lungime <= 1024:
                raise ValueError
            corp = self.rfile.read(lungime).decode("utf-8")
            formular = parse_qs(corp)
        except (ValueError, UnicodeDecodeError):
            self.trimite_json(400, False, "Cerere invalidă.")
            return

        cuvant = formular.get("cuvant", [""])[0].strip()
        if (
            len(cuvant) != 5
            or not cuvant.isascii()
            or not cuvant.isalpha()
        ):
            self.trimite_json(400, False, "Introdu exact cinci litere A-Z.")
            return

        cuvant = cuvant.upper()
        if cuvant not in CUVINTE_ENGLEZESTI:
            self.trimite_json(400, False, "Cuvântul nu este în dicționar.")
            return

        try:
            rezultat = evalueaza(SECRET, cuvant)
        except (OSError, subprocess.SubprocessError, RuntimeError) as eroare:
            self.log_error("Evaluarea C++ a eșuat (%s).", type(eroare).__name__)
            self.trimite_json(500, False, "Verificarea nu a reușit. Încearcă din nou.")
            return

        castigat = rezultat == "VVVVV"
        self.trimite_json(
            200,
            True,
            "Felicitări! Ai ghicit cuvântul." if castigat else "Cuvânt verificat.",
            rezultat=rezultat,
            castigat=castigat,
        )


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8000), CereriWordle)
    print("Server pornit: http://127.0.0.1:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer oprit.")
    finally:
        server.server_close()
