from html import escape
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import parse_qs


class CereriWordle(SimpleHTTPRequestHandler):
    def do_POST(self):
        # Citim corpul cererii și extragem câmpurile formularului.
        try:
            lungime = int(self.headers.get("Content-Length", "0"))
            if not 0 <= lungime <= 1024:
                self.send_error(400)
                return
            corp = self.rfile.read(lungime).decode("utf-8")
        except (ValueError, UnicodeDecodeError):
            self.send_error(400)
            return

        if self.path != "/incercare":
            self.send_error(404)
            return

        formular = parse_qs(corp)
        cuvant = formular.get("cuvant", [""])[0].strip().upper()

        # Validăm și pe server: cererile pot veni și din afara formularului.
        if len(cuvant) != 5 or not cuvant.isalpha():
            cod = 400
            titlu = "Cuvânt invalid"
            mesaj = "Introdu un cuvânt format din exact cinci litere."
        else:
            cod = 200
            titlu = "Cuvânt primit"
            mesaj = f"Cuvânt primit: {cuvant}"

        # Construim o pagină de răspuns și o trimitem browserului ca octeți.
        pagina = f"""<!DOCTYPE html>
<html lang="ro">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{titlu} — Wordle</title>
    <link rel="stylesheet" href="/style.css">
</head>
<body>
    <h1>{titlu}</h1>
    <p>{escape(mesaj)}</p>
    <a href="/">Înapoi la formular</a>
</body>
</html>
"""
        continut = pagina.encode("utf-8")
        self.send_response(cod)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(continut)))
        self.end_headers()
        self.wfile.write(continut)


if __name__ == "__main__":
    adresa = ("127.0.0.1", 8000)
    server = HTTPServer(adresa, CereriWordle)

    print("Server pornit: http://127.0.0.1:8000")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer oprit.")
    finally:
        server.server_close()
