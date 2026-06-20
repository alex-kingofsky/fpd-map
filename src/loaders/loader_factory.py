
from pathlib import Path

import pandas as pd

from src.loaders.csv_loader import load_csv
from src.loaders.xml_loader import load_xml


# =========================================================
# LOAD FILE
# =========================================================

def load_file(file_name: str) -> pd.DataFrame:
    """
    Carica un file supportato e restituisce un DataFrame pandas.

    La factory seleziona automaticamente il loader corretto
    in base all'estensione del file.

    Formati supportati:
    - .csv
    - .xml

    Parameters
    ----------
    file_name : str
        Percorso del file da caricare.

    Returns
    -------
    pd.DataFrame
        DataFrame contenente i dati caricati.

    Raises
    ------
    ValueError
        Se il formato del file non è supportato.
    """

    file_path = Path(file_name)

    extension = file_path.suffix.lower()

    if extension == ".csv":
        return load_csv(file_name)

    if extension == ".xml":
        return load_xml(file_name)

    raise ValueError(
        f"Formato file non supportato: {extension}"
    )
