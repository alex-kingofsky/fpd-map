from dataclasses import dataclass


@dataclass
class Marker:
    """ Modello dati di un marker geografico. """
    nome: str
    lat: float
    lon: float

    # =====================================================
    # VALIDATION
    # =====================================================

    def is_valid(self) -> bool:
        """ Verifica validità coordinate. """

        return (
            -90 <= self.lat <= 90 and
            -180 <= self.lon <= 180
        )

    # =====================================================
    # SERIALIZATION
    # =====================================================

    def to_dict(self) -> dict:
        """
        Converte il marker in dictionary.
        """

        return {
            "nome": self.nome,
            "lat": self.lat,
            "lon": self.lon
        }

    # =====================================================
    # DISPLAY
    # =====================================================

    def display_name(self) -> str:
        """
        Nome visualizzabile UI.
        """

        return (
            f"{self.nome} "
            f"({self.lat}, {self.lon})"
        )
