import leafmap.foliumap as leafmap
from src.models.marker_model import Marker

# =========================================================
# CREATE MAP HTML
# =========================================================

def create_map_html(markers: list[Marker] | None = None) -> str:
    """ Crea la mappa Folium e restituisce HTML. """
    # =====================================================
    # CREATE MAP
    # =====================================================
    mappa = leafmap.Map(
        center=[41.90, 12.49],   # Roma
        zoom=6,
        # controlli principali
        draw_control=True,
        measure_control=True,
        fullscreen_control=True,
        attribution_control=True,
        scale_control=True

    )

    # =====================================================
    # BASEMAP DARK
    # =====================================================
    # Leafmap supporta diversi basemap.
    # Se il basemap non fosse disponibile nella tua versione,
    # la mappa rimane comunque funzionante con quello di default.

    try:
        mappa.add_basemap(
            "CartoDB.DarkMatter"
        )
    except Exception:
        pass

    # =====================================================
    # ADD MARKERS
    # =====================================================

    if markers:

        for marker in markers:

            # validazione coordinate
            if not marker.is_valid():
                continue

            popup_text = f"""
            <b>{marker.nome}</b><br>
            LAT: {marker.lat}<br>
            LON: {marker.lon}
            """

            mappa.add_marker(
                location=[
                    marker.lat,
                    marker.lon
                ],
                popup=popup_text,
                tooltip=marker.nome
            )

    # =====================================================
    # RETURN HTML
    # =====================================================

    return mappa.to_html()
