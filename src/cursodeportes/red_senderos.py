from dataclasses import dataclass
from typing import Final

from cursodeportes.parada import Parada
from cursodeportes.posicion_lv95 import PosicionLV95
from cursodeportes.tramo import MIN_PUNTOS_TRAMO, Tramo

MARGEN_DISTANCIA_KM: Final[float] = 1.0
DISTANCIA_MAXIMA_PARADA: Final[float] = 500.0
MARGEN_DESNIVEL_M: Final[float] = 50.0


@dataclass
class RedSenderos:
    _paradas: frozenset[Parada]
    _tramos: frozenset[Tramo]

    def __post_init__(self):
        for tramo in self._tramos:
            if len(tramo._puntos) < MIN_PUNTOS_TRAMO:
                raise ValueError("A tramo needs at least two points")
            for point in tramo._puntos:
                if point._altitud is None:
                    raise ValueError("All the points need an altitude")

    def distance_recorrido(self, recorrido) -> float:
        distance = 0.0
        points = self._points_recorrido(recorrido)
        for i in range(len(points) - 1):
            distance += points[i].distance_to(points[i + 1])
        return distance

    def desnivel_recorrido(self, recorrido) -> float:
        desnivel = 0.0
        points = self._points_recorrido(recorrido)
        for i in range(len(points) - 1):
            desnivel += points[i].climb_to(points[i + 1])
        return desnivel

    def _points_recorrido(self, recorrido) -> list[PosicionLV95]:
        tramos = recorrido._tramos_recorrido
        if not tramos:
            raise ValueError("A recorrido needs at least one tramo")
        for tramo in tramos:
            if tramo not in self._tramos:
                raise ValueError("All the tramos must be in the network")

        points = [recorrido._inicio]
        for tramo in tramos:
            current_position = points[-1]
            tramo_points = tramo.points_from(current_position)
            points.extend(tramo_points[1:])
        return points