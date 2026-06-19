
import pandas as pd


def load_csv(file_name: str) -> pd.DataFrame:
    """
    Carica un file CSV e restituisce un DataFrame pandas.

    Il loader si occupa solo della lettura del file.
    La validazione e la trasformazione dei dati vengono gestite
    dal dataframe_service.

    Parameters
    ----------
    file_name : str
        Percorso del file CSV da caricare.

    Returns
    -------
    pd.DataFrame
        DataFrame contenente i dati letti dal CSV.

    Raises
    ------
    FileNotFoundError
        Se il file non esiste.

    ValueError
        Se il file CSV è vuoto o non leggibile.
    """

    try:
        df = pd.read_csv(file_name)

    except FileNotFoundError:
        raise FileNotFoundError(
            f"File CSV non trovato: {file_name}"
        )

    except pd.errors.EmptyDataError:
        raise ValueError(
            f"Il file CSV è vuoto: {file_name}"
        )

    except pd.errors.ParserError as e:
        raise ValueError(
            f"Errore nel parsing del CSV: {e}"
        )

    return df
