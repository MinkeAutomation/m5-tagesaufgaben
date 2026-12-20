"""Alle Pfade und Parameter der Pipeline an einem Ort."""
import os
from pathlib import Path

DATEN_ORDNER = Path("daten")
EINGANGS_DATEIEN = [
    DATEN_ORDNER / "bestellungen_2026-03-16.csv",
    DATEN_ORDNER / "bestellungen_2026-03-17.csv",
    DATEN_ORDNER / "bestellungen_2026-03-18.csv",
]

AUSGABE_ORDNER = Path("ausgabe")
CLEAN_CSV = AUSGABE_ORDNER / "bestellungen_clean.csv"
CLEAN_PARQUET = AUSGABE_ORDNER / "bestellungen_clean.parquet"
REPORT_JE_LAND = AUSGABE_ORDNER / "umsatz_je_land.csv"

MWST_SATZ = 0.19

API_KEY = os.environ.get("SHOP_API_KEY", "")
