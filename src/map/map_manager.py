import base64
from pathlib import Path

import folium
import leafmap.foliumap as leafmap

from models.marker_model import Marker
from config.app_config import load_config, resolve_project_path


# =========================================================
# IMAGE TO DATA URI
# =========================================================

def image_to_data_uri(image_path: str | Path) -> str | None:
    """
    Converte una immagine locale in data URI base64.

    Serve perché la mappa viene caricata in QWebEngineView
    tramite setHtml(), quindi incorporare l'immagine nell'HTML
    evita problemi con i path locali.
    """

    path = Path(image_path)

    if not path.exists():
        return None

    suffix = path.suffix.lower()

    if suffix == ".png":
        mime_type = "image/png"

    elif suffix in [".jpg", ".jpeg"]:
        mime_type = "image/jpeg"

    elif suffix == ".svg":
        mime_type = "image/svg+xml"

    else:
        return None

    with open(path, "rb") as image_file:
        encoded_image = base64.b64encode(
            image_file.read()
        ).decode("utf-8")

    return f"data:{mime_type};base64,{encoded_image}"


# =========================================================
# CREATE CUSTOM ICON
# =========================================================

def create_custom_icon(config: dict) -> folium.CustomIcon | None:
    """
    Crea una icona personalizzata per i marker.

    I parametri vengono letti da config/settings.json.
    Se l'icona non esiste o non è supportata, restituisce None.
    """

    marker_config = config["marker"]

    icon_path = resolve_project_path(
        marker_config["icon_path"]
    )

    icon_data = image_to_data_uri(
        icon_path
    )

    if icon_data is None:
        return None

    return folium.CustomIcon(
        icon_image=icon_data,

        icon_size=(
            marker_config["icon_width"],
            marker_config["icon_height"]
        ),

        icon_anchor=(
            marker_config["icon_anchor_x"],
            marker_config["icon_anchor_y"]
        ),

        popup_anchor=(
            marker_config["popup_anchor_x"],
            marker_config["popup_anchor_y"]
        )
    )


# =========================================================
# ADD MARKER TO MAP
# =========================================================

def add_marker_to_map(mappa, marker: Marker, custom_icon: folium.CustomIcon | None = None) -> None:
    """
    Aggiunge un marker alla mappa.

    Marker è il nostro model di dominio.
    folium.Marker è solo la rappresentazione grafica sulla mappa.
    """

    if not marker.is_valid():
        return

    popup_text = f"""
    <b>{marker.nome}</b><br>
    LAT: {marker.lat}<br>
    LON: {marker.lon}
    """

    if custom_icon is not None:

        folium.Marker(
            location=[
                marker.lat,
                marker.lon
            ],
            popup=popup_text,
            tooltip=marker.nome,
            icon=custom_icon
        ).add_to(mappa)

    else:

        folium.Marker(
            location=[
                marker.lat,
                marker.lon
            ],
            popup=popup_text,
            tooltip=marker.nome
        ).add_to(mappa)


# =========================================================
# CREATE MAP HTML
# =========================================================

def create_map_html(markers: list[Marker] | None = None) -> str:
    """
    Crea la mappa Leafmap/Folium e restituisce HTML.

    La configurazione viene letta da:
    config/settings.json
    """

    # =====================================================
    # LOAD CONFIG
    # =====================================================
    config = load_config()
    map_config = config["map"]
    tools_config = config["tools"]

    # =====================================================
    # CREATE MAP
    # =====================================================
    mappa = leafmap.Map(
        center=[
            map_config["center_lat"],
            map_config["center_lon"]
        ],
        zoom=map_config["zoom"],
        # controlli principali
        draw_control=tools_config["draw_control"],
        measure_control=tools_config["measure_control"],
        fullscreen_control=tools_config["fullscreen_control"],
        attribution_control=tools_config["attribution_control"],
        zoom_control=tools_config["zoom_control"],
        scale_control=tools_config["scale_control"]
    )

    # =====================================================
    # BASEMAP
    # =====================================================
    try:
        mappa.add_basemap(
            map_config["basemap"]
        )

    except Exception:
        pass

    # =====================================================
    # MINIMAP
    # =====================================================

    if tools_config["minimap"]:

        try:
            mappa.add_minimap()

        except Exception:
            pass

    # =====================================================
    # CUSTOM ICON
    # =====================================================

    custom_icon = create_custom_icon(
        config
    )

    # =====================================================
    # ADD MARKERS
    # =====================================================

    if markers:

        for marker in markers:

            add_marker_to_map(
                mappa=mappa,
                marker=marker,
                custom_icon=custom_icon
            )

    # =====================================================
    # LAYER CONTROL
    # =====================================================

    if tools_config["layer_control"]:

        try:
            mappa.add_layer_control()

        except Exception:
            pass

    # =====================================================
    # RETURN HTML
    # =====================================================

    return mappa.to_html()
