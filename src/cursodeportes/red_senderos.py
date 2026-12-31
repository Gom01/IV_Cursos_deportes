from dataclasses import dataclass

from cursodeportes.parada import Parada
from cursodeportes.posicion_lv95 import PosicionLV95
from cursodeportes.recorrido import Recorrido
from cursodeportes.tramo import Tramo


@dataclass
class RedSenderos:
    _paradas: frozenset[Parada]
    _tramos: frozenset[Tramo]

    def __post_init__(self):
        for tramo in self._tramos:
            if not tramo.is_usable():
                raise ValueError("A tramo needs at least two points, "
                                 "all with an altitude")

    def distance_recorrido(self, recorrido: Recorrido) -> float:
        distance = 0.0
        points = self._points_recorrido(recorrido)
        for i in range(len(points) - 1):
            distance += points[i].distance_to(points[i + 1])
        return distance

    def desnivel_recorrido(self, recorrido: Recorrido) -> float:
        desnivel = 0.0
        points = self._points_recorrido(recorrido)
        for i in range(len(points) - 1):
            desnivel += points[i].elevation_gain_to(points[i + 1])
        return desnivel

    def _points_recorrido(self, recorrido: Recorrido) -> list[PosicionLV95]:
        if not recorrido.uses_only(self._tramos):
            raise ValueError("All the tramos must be in the network")
        return recorrido.points()