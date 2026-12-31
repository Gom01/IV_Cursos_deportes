from dataclasses import dataclass
from typing import Final
from cursodeportes.posicion_lv95 import PosicionLV95
from cursodeportes.tramo import Tramo


MIN_TRAMOS_RECORRIDO: Final[int] = 1


@dataclass(frozen=True, eq=True)
class Recorrido:
    _tramos_recorrido: tuple[Tramo, ...]
    _inicio: PosicionLV95

    def __post_init__(self) -> None:
        if len(self._tramos_recorrido) < MIN_TRAMOS_RECORRIDO:
            raise ValueError("A recorrido needs at least one tramo")
        self.points()

    def points(self) -> list[PosicionLV95]:
        points = [self._inicio]
        for tramo in self._tramos_recorrido:
            current_position = points[-1]
            tramo_points = tramo.points_from(current_position)
            points.extend(tramo_points[1:])
        return points

    def uses_only(self, tramos: frozenset[Tramo]) -> bool:
        for tramo in self._tramos_recorrido:
            if tramo not in tramos:
                return False
        return True