import folium
from models.marker_model import Marker


# =========================================================
# CREATE MAP HTML
# =========================================================

def create_map_html(markers: list[Marker] | None = None) -> str:
    """ Crea la mappa Folium e restituisce HTML. """
    # =====================================================
    # MAP CONFIG
    # =====================================================
    mappa = folium.Map(
        location=[41.90, 12.49],   # Roma
        zoom_start=6,
        tiles="Cartodb dark_matter"
    )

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

            folium.Marker(
                location=[
                    marker.lat,
                    marker.lon
                ],

                popup=popup_text,

                tooltip=marker.nome

            ).add_to(mappa)

    # =====================================================
    # RETURN HTML
    # =====================================================

    return mappa.get_root().render()
