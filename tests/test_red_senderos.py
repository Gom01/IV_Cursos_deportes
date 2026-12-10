import unittest

from cursodeportes.red_senderos import RedSenderos
from cursodeportes.tramo import Tramo
from cursodeportes.parada import Parada
from cursodeportes.posicion_lv95 import PosicionLV95
from cursodeportes.recorrido import Recorrido


class TestRedSenderos(unittest.TestCase):

    def setUp(self):
        self.tramo1 = Tramo((
            PosicionLV95(0, 0, 500),
            PosicionLV95(3, 4, 500)
        ))
        self.tramo2 = Tramo((
            PosicionLV95(3, 4, 500),
            PosicionLV95(6, 8, 520)
        ))
        self.tramo3 = Tramo((
            PosicionLV95(6, 8, 520),
            PosicionLV95(9, 12, 510)
        ))

        self.parada1 = Parada("Massongex", PosicionLV95(0, 0, 500))
        self.parada2 = Parada("Châtelat", PosicionLV95(9, 12, 510))

        self.red = RedSenderos(
            frozenset({self.parada1, self.parada2}),
            frozenset({self.tramo1, self.tramo2, self.tramo3})
        )

    def test_distance_is_the_sum_of_the_tramos(self):
        recorrido = Recorrido((self.tramo1, self.tramo2, self.tramo3))
        self.assertAlmostEqual(self.red.distance_recorrido(recorrido), 15)

    def test_elevation_gain_only_adds_the_climbs(self):
        recorrido = Recorrido((self.tramo1, self.tramo2, self.tramo3))
        self.assertAlmostEqual(self.red.desnivel_recorrido(recorrido), 20)

    def test_flat_route_has_no_elevation_gain(self):
        recorrido = Recorrido((self.tramo1,))
        self.assertAlmostEqual(self.red.desnivel_recorrido(recorrido), 0)

    def test_elevation_gain_depends_on_the_direction(self):
        recorrido = Recorrido((self.tramo3, self.tramo2, self.tramo1))
        self.assertAlmostEqual(self.red.desnivel_recorrido(recorrido), 10)