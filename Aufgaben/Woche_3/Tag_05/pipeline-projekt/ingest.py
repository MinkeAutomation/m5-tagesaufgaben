"""Station 1: die Tagesexporte abholen."""
import logging

import pandas as pd

log = logging.getLogger("pipeline")


def lade_tagesexporte(pfade):
    """Liest alle Tagesexport-CSVs und hängt sie aneinander."""
    tabellen = []
    for nr, pfad in enumerate(pfade, start=1):
        df = pd.read_csv(pfad)
        log.info("Tag %d gelesen: %d Zeilen", nr, len(df))
        tabellen.append(df)
    return pd.concat(tabellen, ignore_index=True)
