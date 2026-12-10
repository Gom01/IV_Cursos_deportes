from dataclasses import dataclass
import math
from typing import Final

from cursodeportes.parada import Parada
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
            p1 = points[i]
            p2 = points[i + 1]
            distance += math.dist(
                (p1._lv95_east, p1._lv95_north),
                (p2._lv95_east, p2._lv95_north)
            )
        return distance

    def desnivel_recorrido(self, recorrido) -> float:
        desnivel = 0.0
        points = self._points_recorrido(recorrido)
        for i in range(len(points) - 1):
            difference = points[i + 1]._altitud - points[i]._altitud
            if difference > 0:
                desnivel += difference
        return desnivel

    def _points_recorrido(self, recorrido) -> list:
        tramos = recorrido._tramos_recorrido
        if not tramos:
            raise ValueError("A recorrido needs at least one tramo")
        for tramo in tramos:
            if tramo not in self._tramos:
                raise ValueError("All the tramos must be in the network")

        points = list(tramos[0]._puntos)
        if len(tramos) > 1:
            second_tramo_points = tramos[1]._puntos
            if points[-1] not in (second_tramo_points[0],
                                  second_tramo_points[-1]):
                points.reverse()

        for tramo in tramos[1:]:
            new_points = list(tramo._puntos)
            if new_points[0] == points[-1]:
                points.extend(new_points[1:])
            elif new_points[-1] == points[-1]:
                new_points.reverse()
                points.extend(new_points[1:])
            else:
                raise ValueError("The tramos of a recorrido must be connected")
        return points