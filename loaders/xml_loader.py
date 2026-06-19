
import xml.etree.ElementTree as ET

import pandas as pd


# =========================================================
# AIXM 5.1 NAMESPACES
# =========================================================

NS = {
    "aixm": "http://www.aixm.aero/schema/5.1",
    "gml": "http://www.opengis.net/gml/3.2",
    "xlink": "http://www.w3.org/1999/xlink"
}


# =========================================================
# LOAD XML AIXM 5.1
# =========================================================

def load_xml(file_name: str) -> pd.DataFrame:
    """
    Carica un file XML AIXM 5.1 ed estrae solamente
    le feature aixm:DesignatedPoint.

    Restituisce un DataFrame con colonne standard:
    - nome
    - lat
    - lon

    Parameters
    ----------
    file_name : str
        Percorso del file XML AIXM 5.1.

    Returns
    -------
    pd.DataFrame
        DataFrame contenente i DesignatedPoint estratti.
    """

    try:
        tree = ET.parse(file_name)

    except FileNotFoundError:
        raise FileNotFoundError(
            f"File XML non trovato: {file_name}"
        )

    except ET.ParseError as e:
        raise ValueError(
            f"Errore nel parsing XML: {e}"
        )

    root = tree.getroot()

    data = []

    designated_points = root.findall(
        ".//aixm:DesignatedPoint",
        NS
    )

    for designated_point in designated_points:

        point_data = parse_designated_point(
            designated_point
        )

        if point_data is not None:
            data.append(point_data)

    if not data:
        raise ValueError(
            "Nessun aixm:DesignatedPoint valido trovato nel file XML."
        )

    df = pd.DataFrame(data)

    return df


# =========================================================
# PARSE DESIGNATED POINT
# =========================================================

def parse_designated_point(
    designated_point: ET.Element
) -> dict | None:
    """
    Estrae nome e coordinate da una feature AIXM DesignatedPoint.

    Parameters
    ----------
    designated_point : ET.Element
        Elemento XML aixm:DesignatedPoint.

    Returns
    -------
    dict | None
        Dizionario con nome, lat, lon oppure None.
    """

    time_slice = designated_point.find(
        ".//aixm:DesignatedPointTimeSlice",
        NS
    )

    if time_slice is None:
        return None

    nome = extract_designated_point_name(
        time_slice
    )

    coordinates = extract_designated_point_coordinates(
        time_slice
    )

    if coordinates is None:
        return None

    lat, lon = coordinates

    return {
        "nome": nome,
        "lat": lat,
        "lon": lon
    }


# =========================================================
# EXTRACT DESIGNATED POINT NAME
# =========================================================

def extract_designated_point_name(
    time_slice: ET.Element
) -> str:
    """
    Estrae il nome del DesignatedPoint.

    Priorità:
    1. aixm:designator
    2. aixm:name
    3. UNKNOWN
    """

    designator_element = time_slice.find(
        "aixm:designator",
        NS
    )

    if designator_element is not None and designator_element.text:
        return designator_element.text.strip()

    name_element = time_slice.find(
        "aixm:name",
        NS
    )

    if name_element is not None and name_element.text:
        return name_element.text.strip()

    return "UNKNOWN"


# =========================================================
# EXTRACT DESIGNATED POINT COORDINATES
# =========================================================

def extract_designated_point_coordinates(
    time_slice: ET.Element
) -> tuple[float, float] | None:
    """
    Estrae le coordinate del DesignatedPoint.

    In AIXM la posizione del DesignatedPoint è normalmente
    codificata dentro:

    aixm:location
        aixm:Point
            gml:pos

    Returns
    -------
    tuple[float, float] | None
        Coppia lat, lon oppure None.
    """

    pos_element = time_slice.find(
        ".//aixm:location//aixm:Point//gml:pos",
        NS
    )

    if pos_element is None or not pos_element.text:
        return None

    values = pos_element.text.strip().split()

    if len(values) < 2:
        return None

    try:
        lat = float(values[0])
        lon = float(values[1])

    except ValueError:
        return None

    return lat, lon
