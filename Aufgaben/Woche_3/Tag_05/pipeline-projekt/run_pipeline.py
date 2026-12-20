"""Einstiegspunkt der Pipeline. Start: python run_pipeline.py"""
import logging

import clean
import config
import ingest
import store

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("pipeline")


def main():
    """Ein Lauf: abholen, bereinigen, speichern, Prüfsumme melden."""
    roh = ingest.lade_tagesexporte(config.EINGANGS_DATEIEN)
    df = clean.bereinige(roh)
    je_land = clean.umsatz_je_land(df)
    log.info("Alle drei Tage: %d Zeilen", len(df))
    log.info("Umsatz brutto gesamt: %.2f", df["umsatz_brutto"].sum())
    log.info("Umsatz netto gesamt: %.2f", df["umsatz_netto"].sum())
    summe = store.speichere(df, je_land)
    log.info("Prüfsumme bestellungen_clean.csv: %s", summe)


if __name__ == "__main__":
    main()
