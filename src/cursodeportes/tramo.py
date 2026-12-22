from dataclasses import dataclass
from typing import Final
from cursodeportes.posicion_lv95 import PosicionLV95


MIN_PUNTOS_TRAMO: Final[int] = 2


@dataclass(frozen=True)
class Tramo:
    _puntos: tuple[PosicionLV95, ...]

    def points_from(self, entry_point: PosicionLV95) -> list[PosicionLV95]:
        if self._puntos[0] == entry_point:
            return list(self._puntos)
        if self._puntos[-1] == entry_point:
            return list(reversed(self._puntos))
        raise ValueError("The tramo does not start or end at this point")

    def is_usable(self) -> bool:
        if len(self._puntos) < MIN_PUNTOS_TRAMO:
            return False
        for point in self._puntos:
            if not point.has_altitude():
                return False
        return True