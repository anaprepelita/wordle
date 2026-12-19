from pathlib import Path
from urllib.request import urlopen

URL_BAZA = (
    "https://raw.githubusercontent.com/"
    "en-wl/wordlist-diff/rel-2026.02.25/"
)

FOLDER = Path(__file__).resolve().parent


def descarca(nume_fisier):
    with urlopen(URL_BAZA + nume_fisier, timeout=30) as raspuns:
        return raspuns.read().decode("utf-8")


text = descarca("en_US.txt")
licenta = descarca("Copyright")

cuvinte = set()

for linie in text.splitlines():
    cuvant = linie.strip()

    if (
        len(cuvant) == 5
        and cuvant.isascii()
        and cuvant.isalpha()
        and cuvant.islower()
    ):
        cuvinte.add(cuvant.upper())

if not cuvinte:
    raise RuntimeError("Importul nu a găsit cuvinte valide.")

(FOLDER / "cuvinte_en.txt").write_text(
    "\n".join(sorted(cuvinte)) + "\n",
    encoding="utf-8",
)

(FOLDER / "LICENTA_DICTIONAR.txt").write_text(
    licenta,
    encoding="utf-8",
)

print(f"Au fost importate {len(cuvinte)} cuvinte.")
print("APPLE există:", "APPLE" in cuvinte)
print("ZZZZZ există:", "ZZZZZ" in cuvinte)