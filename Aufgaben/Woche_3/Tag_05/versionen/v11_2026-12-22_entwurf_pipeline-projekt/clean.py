"""Station 2: die Bestellungen bereinigen und den Umsatz rechnen."""
from config import MWST_SATZ


def repariere_preis(df):
    """Macht aus dem Preis mit Dezimalkomma eine Zahl."""
    # Steht in keinem Export ein Komma, liest pandas die Spalte schon als Zahl; .str gibt es aber nur für Text.
    if df["preis_eur"].dtype.kind in "if":
        raise ValueError(f"Abbruch, die Preise wurden als Zahl gelesen statt als Text mit Dezimalkomma, betroffen: {len(df)} Zeilen. Export mit Dezimalkomma anfordern.")
    preis = df["preis_eur"].str.replace(",", ".", regex=False).astype(float)
    # .str wirkt nur auf Text: Steht ein Preis schon als Zahl in der Spalte (Export mit Punkt), wird er hier leer.
    verloren = int((df["preis_eur"].notna() & preis.isna()).sum())
    if verloren:
        raise ValueError(f"Abbruch, beim Umwandeln würden gefüllte Preise leer: {verloren}. Export mit Dezimalkomma anfordern.")
    df["preis_eur"] = preis
    return df


def vereinheitliche_land(df):
    """Entfernt Leerzeichen und schreibt das Land groß."""
    df["land"] = df["land"].str.strip().str.upper()
    return df


def rechne_umsatz(df):
    """Rechnet brutto und netto je Bestellung, netto auf 2 Stellen gerundet."""
    df["umsatz_brutto"] = df["menge"] * df["preis_eur"]
    df["umsatz_netto"] = (df["umsatz_brutto"] / (1 + MWST_SATZ)).round(2)
    return df


def bereinige(roh):
    """Repariert Preise, entfernt Dubletten, vereinheitlicht das Land, rechnet den Umsatz und sortiert nach bestell_id."""
    df = repariere_preis(roh.copy())
    df = df.drop_duplicates()
    df = vereinheitliche_land(df)
    df = rechne_umsatz(df)
    return df.sort_values("bestell_id")


def umsatz_je_land(df):
    """Summiert den Nettoumsatz je Land und rechnet die Mehrwertsteuer je Land."""
    je_land = df.groupby("land")["umsatz_netto"].sum().round(2).reset_index()
    je_land["mwst_eur"] = (je_land["umsatz_netto"] * MWST_SATZ).round(2)
    return je_land
