from dataclasses import dataclass
import math


@dataclass(frozen=True)
class PosicionLV95:
    _lv95_east: float
    _lv95_north: float
    _altitud: float | None = None

    def distance_to(self, other: "PosicionLV95") -> float:
        return math.dist((self._lv95_east, self._lv95_north),
                         (other._lv95_east, other._lv95_north))

    def elevation_gain_to(self, other: "PosicionLV95") -> float:
        return max(0.0, other._altitud - self._altitud)

    def has_altitude(self) -> bool:
        return self._altitud is not None