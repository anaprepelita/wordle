"""Legătura dintre serverul Python și programul C++ compilat."""

import subprocess
from pathlib import Path

MOTOR = Path(__file__).resolve().parent / "build" / "motor_wordle.exe"


def evalueaza(secret, incercare):
    proces = subprocess.run(
        [str(MOTOR), secret, incercare],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
        timeout=5,
    )
    rezultat = proces.stdout.strip()
    if len(rezultat) != 5 or any(cod not in "VG_" for cod in rezultat):
        raise RuntimeError("Motorul C++ a întors un rezultat necunoscut.")
    return rezultat
