import json
from pathlib import Path


# =========================================================
# PROJECT ROOT
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]


# =========================================================
# CONFIG PATH
# =========================================================

CONFIG_PATH = PROJECT_ROOT / "config" / "settings.json"


# =========================================================
# DEFAULT CONFIG
# =========================================================

DEFAULT_CONFIG = {
    "map": {
        "center_lat": 41.90,
        "center_lon": 12.49,
        "zoom": 6,
        "basemap": "CartoDB.DarkMatter"
    },
    "marker": {
        "icon_path": "assets/icons/marker.svg",
        "icon_width": 32,
        "icon_height": 32,
        "icon_anchor_x": 32,
        "icon_anchor_y": 32,
        "popup_anchor_x": 0,
        "popup_anchor_y": -32
    },
    "tools": {
        "draw_control": False,
        "measure_control": False,
        "fullscreen_control": False,
        "zoom_control": False,
        "scale_control": False,
        "attribution_control": False,
        "minimap": False,
        "layer_control": False
    }
}


# =========================================================
# LOAD CONFIG
# =========================================================

def load_config() -> dict:
    """
    Carica la configurazione applicativa dal file config/settings.json.

    Se il file non esiste o contiene errori, viene restituita
    la configurazione di default.
    """

    if not CONFIG_PATH.exists():
        return DEFAULT_CONFIG

    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as file:
            user_config = json.load(file)

    except Exception:
        return DEFAULT_CONFIG

    return merge_config(
        DEFAULT_CONFIG,
        user_config
    )


# =========================================================
# MERGE CONFIG
# =========================================================

def merge_config(
    default_config: dict,
    user_config: dict
) -> dict:
    """
    Unisce la configurazione di default con quella utente.

    Se nel file settings.json manca qualche chiave,
    viene usato il valore di default.
    """

    merged = default_config.copy()

    for section, values in user_config.items():

        if section in merged and isinstance(values, dict):

            merged[section] = {
                **merged[section],
                **values
            }

        else:

            merged[section] = values

    return merged


# =========================================================
# RESOLVE PROJECT PATH
# =========================================================

def resolve_project_path(
    path_value: str
) -> Path:
    """
    Risolve un path relativo alla root del progetto.

    Esempio:
    assets/icons/marker.svg

    diventa:
    fpd-map/assets/icons/marker.svg
    """

    path = Path(path_value)

    if path.is_absolute():
        return path

    return PROJECT_ROOT / path
