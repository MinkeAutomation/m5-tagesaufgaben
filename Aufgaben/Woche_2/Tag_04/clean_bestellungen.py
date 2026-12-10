"""Bereinigung des April-Exports.

Aufruf:   python clean_bestellungen.py
Liest:    data/raw/bestellungen_april_roh.csv    (nur lesen)
Schreibt: data/clean/bestellungen_april_clean.csv
"""
import hashlib
from pathlib import Path

import pandas as pd

# 1 · Parameter oben: alles Feste hat einen Namen
RAW = Path("data/raw/bestellungen_april_roh.csv")
CLEAN = Path("data/clean/bestellungen_april_clean.csv")
ZEITRAUM_VON = pd.Timestamp("2026-04-01")
ZEITRAUM_BIS = pd.Timestamp("2026-04-30")
DATUM_FORMATE = ["%Y-%m-%d", "%d.%m.%Y"]   # beide Schreibweisen der Rohdatei, nie format="mixed"
LAENDER = {"DE": "DE", "de": "DE", "Deutschland": "DE", "AT": "AT", "Österreich": "AT"}
# Die Befunde der Rohdatei, vorab von Hand gezählt (siehe Notebook, Schritt 2)
ERWARTET = {
    "dubletten": 6,
    "datum_deutsch": 17,
    "datum_unlesbar": 0,
    "ausserhalb_zeitraum": 3,
    "preis_mit_komma": 23,
    "rabatt_mit_prozent": 9,
    "land_schreibweisen": 5,
    "email_fehlt": 4,
}


def pruefsumme(pfad: Path) -> str:
    """SHA-256 einer Datei, gelesen als Bytes."""
    return hashlib.sha256(pfad.read_bytes()).hexdigest()


def datum_lesen(serie: pd.Series) -> pd.Series:
    """Liest Text mit beiden Schreibweisen als Datum. Was zu keinem Format passt, bleibt NaT."""
    ergebnis = pd.to_datetime(serie, format=DATUM_FORMATE[0], errors="coerce")
    for muster in DATUM_FORMATE[1:]:
        ergebnis = ergebnis.fillna(pd.to_datetime(serie, format=muster, errors="coerce"))
    return ergebnis


def zaehle_befunde(roh: pd.DataFrame) -> dict[str, int]:
    """Zählt die Befunde an der rohen Tabelle. Verändert nichts."""
    datum = datum_lesen(roh["datum"])
    return {
        "dubletten": int(roh.duplicated().sum()),
        "datum_deutsch": int(roh["datum"].str.fullmatch(r"\d{2}\.\d{2}\.\d{4}").sum()),
        "datum_unlesbar": int(datum.isna().sum()),
        "ausserhalb_zeitraum": int((datum.notna() & ~datum.between(ZEITRAUM_VON, ZEITRAUM_BIS)).sum()),
        "preis_mit_komma": int(roh["preis_eur"].astype(str).str.contains(",", regex=False).sum()),
        "rabatt_mit_prozent": int(roh["rabatt_pct"].astype(str).str.contains("%", regex=False).sum()),
        "land_schreibweisen": int(roh["land"].nunique()),
        "email_fehlt": int(roh["kunde_email"].isna().sum()),
    }


# 2 · Eine Funktion mit Belegen (Befund -> Regel -> Beleg)
def bereinige(roh: pd.DataFrame, erwartet: dict[str, int] = ERWARTET) -> pd.DataFrame:
    df = roh.copy()

    # Belege zuerst: jeder gezählte Befund steht als assert, geprüft an der rohen Tabelle
    befunde = zaehle_befunde(df)
    for name, soll in erwartet.items():
        assert befunde[name] == soll, f"Befund {name}: erwartet {soll}, gezählt {befunde[name]}"

    # Regel 1: vollständig doppelte Zeilen entfernen, die erste bleibt
    df = df.drop_duplicates()
    assert len(df) == len(roh) - erwartet["dubletten"]
    assert df["bestell_id"].is_unique, "Eine Bestellnummer kommt mit abweichendem Inhalt mehrfach vor"

    # Regel 2: Datum in beiden Schreibweisen lesen
    df["datum"] = datum_lesen(df["datum"])
    assert df["datum"].notna().all()

    # Regel 3: nur den festen Zeitraum behalten, ohne Bezug zum heutigen Tag
    df = df[df["datum"].between(ZEITRAUM_VON, ZEITRAUM_BIS)]
    assert len(df) == len(roh) - erwartet["dubletten"] - erwartet["ausserhalb_zeitraum"]

    # Regel 4: Preis mit Dezimalkomma in eine Zahl umwandeln
    df["preis_eur"] = df["preis_eur"].astype(str).str.replace(",", ".", regex=False).astype(float)
    assert df["preis_eur"].notna().all() and (df["preis_eur"] > 0).all()

    # Regel 5: Prozentzeichen am Ende des Rabatts entfernen, der Rabatt wird eine Kommazahl
    df["rabatt_pct"] = df["rabatt_pct"].astype(str).str.removesuffix("%").astype(float)
    assert df["rabatt_pct"].between(0, 100).all()

    # Regel 6: Länder auf DE und AT vereinheitlichen, eine nicht aufgeführte Schreibweise bricht ab
    df["land"] = df["land"].map(LAENDER)
    assert df["land"].notna().all(), "Eine Schreibweise in land fehlt in LAENDER"

    # Regel 7: fehlende E-Mail-Adressen bleiben stehen, es kommen keine dazu
    assert df["kunde_email"].isna().sum() <= erwartet["email_fehlt"]

    # Zum Schluss sortieren: bestell_id ist nach Regel 1 eindeutig
    return df.sort_values("bestell_id").reset_index(drop=True)


# 3 · main(): raw lesen -> clean schreiben -> Beleg und Prüfsumme drucken
def main() -> None:
    roh = pd.read_csv(RAW)
    df = bereinige(roh)

    CLEAN.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN, index=False, encoding="utf-8", lineterminator="\n", float_format="%.2f", date_format="%Y-%m-%d")

    print("Zeilen:", len(roh), "->", len(df))
    vorher = datum_lesen(roh["datum"])
    preis_roh = roh["preis_eur"].astype(str).str.replace(",", ".", regex=False).astype(float)
    print("Zeitraum vorher:", vorher.min().date(), "bis", vorher.max().date(), "| nachher:", df["datum"].min().date(), "bis", df["datum"].max().date())
    print("Umsatz vorher:", round(float((roh["menge"] * preis_roh).sum()), 2), "Euro | nachher:", round(float((df["menge"] * df["preis_eur"]).sum()), 2), "Euro")
    print("land vorher:", dict(sorted(roh["land"].value_counts().items())), "| nachher:", dict(sorted(df["land"].value_counts().items())))
    print("Fehlende E-Mail-Adressen vorher:", int(roh["kunde_email"].isna().sum()), "| nachher:", int(df["kunde_email"].isna().sum()))
    print("SHA-256:", pruefsumme(CLEAN))


if __name__ == "__main__":
    main()
