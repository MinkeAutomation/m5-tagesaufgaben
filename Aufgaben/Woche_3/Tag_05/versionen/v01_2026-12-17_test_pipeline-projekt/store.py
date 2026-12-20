"""Station 3: die Ergebnisse speichern und belegen."""
import hashlib

import config


def pruefsumme(pfad):
    """SHA-256 einer Datei: gleiche Prüfsumme heißt gleiche Bytes."""
    return hashlib.sha256(pfad.read_bytes()).hexdigest()


def speichere(df, je_land):
    """Schreibt Bestellungen (CSV, Parquet) und Report je Land und gibt die Prüfsumme der CSV zurück."""
    config.AUSGABE_ORDNER.mkdir(exist_ok=True)
    df.to_csv(config.CLEAN_CSV, index=False)
    df.to_parquet(config.CLEAN_PARQUET, index=False)
    je_land.to_csv(config.REPORT_JE_LAND, index=False)
    return pruefsumme(config.CLEAN_CSV)
