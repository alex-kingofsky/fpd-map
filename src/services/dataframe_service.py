import pandas as pd

from models.marker_model import Marker


# =========================================================
# REQUIRED COLUMNS
# =========================================================

REQUIRED_COLUMNS = [
    "nome",
    "lat",
    "lon"
]


# =========================================================
# VALIDATE DATAFRAME
# =========================================================

def validate_dataframe(df: pd.DataFrame) -> None:
    """
    Valida che il DataFrame contenga le colonne minime richieste.

    Colonne obbligatorie:
    - nome
    - lat
    - lon

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame da validare.

    Raises
    ------
    ValueError
        Se il DataFrame è vuoto o mancano colonne obbligatorie.
    """

    if df is None:
        raise ValueError(
            "Il DataFrame è None."
        )

    if df.empty:
        raise ValueError(
            "Il DataFrame è vuoto."
        )

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            "Colonne mancanti nel DataFrame: "
            + ", ".join(missing_columns)
        )


# =========================================================
# CLEAN DATAFRAME
# =========================================================

def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Pulisce il DataFrame rimuovendo righe non utilizzabili.

    Operazioni:
    - copia del DataFrame originale
    - rimozione righe con nome, lat o lon mancanti
    - conversione lat/lon in numerico
    - rimozione righe con coordinate non convertibili
    - rimozione duplicati

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame originale.

    Returns
    -------
    pd.DataFrame
        DataFrame pulito.
    """

    validate_dataframe(df)

    cleaned_df = df.copy()

    cleaned_df = cleaned_df.dropna(
        subset=REQUIRED_COLUMNS
    )

    cleaned_df["lat"] = pd.to_numeric(
        cleaned_df["lat"],
        errors="coerce"
    )

    cleaned_df["lon"] = pd.to_numeric(
        cleaned_df["lon"],
        errors="coerce"
    )

    cleaned_df = cleaned_df.dropna(
        subset=[
            "lat",
            "lon"
        ]
    )

    cleaned_df["nome"] = cleaned_df["nome"].astype(str)

    cleaned_df["nome"] = cleaned_df["nome"].str.strip()

    cleaned_df = cleaned_df[
        cleaned_df["nome"] != ""
    ]

    cleaned_df = cleaned_df.drop_duplicates(
        subset=REQUIRED_COLUMNS
    )

    return cleaned_df


# =========================================================
# DATAFRAME TO MARKERS
# =========================================================

def dataframe_to_markers(df: pd.DataFrame) -> list[Marker]:
    """
    Converte un DataFrame pandas in una lista di Marker.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame con colonne:
        - nome
        - lat
        - lon

    Returns
    -------
    list[Marker]
        Lista di marker validi.
    """

    cleaned_df = clean_dataframe(df)

    markers = []

    for _, row in cleaned_df.iterrows():

        marker = Marker(
            nome=row["nome"],
            lat=float(row["lat"]),
            lon=float(row["lon"])
        )

        if marker.is_valid():
            markers.append(marker)

    if not markers:
        raise ValueError(
            "Nessun marker valido trovato nel DataFrame."
        )

    return markers
