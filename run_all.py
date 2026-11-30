"""Exécute toutes les étapes du TD dans l'ordre : python run_all.py"""
import os
import subprocess
import sys
from pathlib import Path

ETAPES = [
    ["first_etl.py"],
    ["first_elt.py"],
    ["parquet_files.py"],
    ["nested_json_files.py"],
    ["logging_manipulation.py", "DEBUG"],
    ["logging_manipulation.py", "INFO"],
    ["logging_manipulation.py", "DEBUG", "monitoring_pipeline.log"],
    ["end_to_end_testing.py"],
    ["assertion.py"],
    ["-m", "pytest", "-v"],
]

# Les scripts utilisent des chemins relatifs : on se place dans leur dossier
dossier = Path(__file__).resolve().parent
env = {**os.environ, "PYTHONIOENCODING": "utf-8"}  # accents sous Windows

bilan = []
for etape in ETAPES:
    nom = " ".join(etape)
    print(f"\n{'=' * 60}\n{nom}\n{'=' * 60}", flush=True)
    # sys.executable : même Python (donc même .venv) que run_all.py
    code = subprocess.run([sys.executable, *etape], cwd=dossier, env=env).returncode
    bilan.append((nom, code == 0))

print(f"\n{'=' * 60}\nBILAN\n{'=' * 60}")
for nom, ok in bilan:
    print(f"{'OK    ' if ok else 'ÉCHEC '} {nom}")

sys.exit(0 if all(ok for _, ok in bilan) else 1)
